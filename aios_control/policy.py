"""Truth freshness, classification, risk, autonomy, routing, and gates."""

from __future__ import annotations

from pathlib import PurePosixPath
import re

from .capabilities import CapabilityStatus, resolve_capability
from .contracts import Objective, TaskContract, TruthSnapshot, valid_human_approval
from .acceptance import normalize_acceptance_requirements

FACTOR_RANK = {
    "low": 0,
    "isolated": 0,
    "reversible": 0,
    "narrow": 0,
    "medium": 1,
    "moderate": 1,
    "module": 1,
    "high": 2,
    "wide": 2,
    "irreversible": 2,
    "cross-cutting": 2,
    "critical": 3,
    "system": 3,
    "production": 3,
}

WORK_KINDS = (
    "documentation",
    "inspection",
    "architecture",
    "truth-sync",
    "implementation",
    "validation",
    "governance",
    "mixed",
)


def _commit_match(recorded: str | None, observed: str | None) -> bool:
    if not recorded or not observed:
        return False
    recorded_id = recorded.split()[0]
    observed_id = observed.split()[0]
    return recorded_id == observed_id or recorded_id.startswith(observed_id) or observed_id.startswith(recorded_id)


def assess_truth(snapshot: TruthSnapshot) -> str:
    if snapshot.project_truth_state in {"Partial", "Uninitialized", "Unknown"}:
        return "Unknown"
    if not (
        snapshot.vision_present
        and snapshot.architecture_present
        and snapshot.repo_truth_present
    ):
        return "Unknown"
    recorded_commit = snapshot.recorded_commit
    recorded_layout = snapshot.recorded_layout_signature
    if recorded_commit is None:
        return "Unknown"
    commit_match = _commit_match(recorded_commit, snapshot.commit)
    if recorded_layout is None:
        if snapshot.has_uncommitted_changes:
            return "Slightly Stale"
        return "Fresh" if commit_match else "Slightly Stale"

    layout_match = recorded_layout == snapshot.layout_signature
    if not layout_match:
        return "Stale"

    if snapshot.has_uncommitted_changes:
        return "Slightly Stale"

    if commit_match:
        return "Fresh"

    if snapshot.is_pure_sync:
        return "Fresh"

    return "Slightly Stale"


def classify(objective: Objective) -> str:
    if objective.kind in WORK_KINDS:
        return objective.kind
    return "implementation"


def _rank(value: str | None) -> int | None:
    if not isinstance(value, str):
        return None
    return FACTOR_RANK.get(value.lower().strip())


def assess_risk(objective: Objective) -> str:
    ranks = [
        _rank(objective.impact),
        _rank(objective.blast_radius),
        _rank(objective.uncertainty),
        _rank(objective.irreversibility),
    ]
    characteristic_rank = 0
    if objective.security_sensitive or objective.database_migration or objective.operational_change or objective.release_change:
        characteristic_rank = 2
    elif objective.material_ui or objective.shared_component_change or objective.specialized_domain or objective.performance_sensitive:
        characteristic_rank = 1
    highest_rank = max([rank for rank in ranks if rank is not None] + [characteristic_rank])
    if 3 in ranks:
        return "Critical"
    if any(rank is None for rank in ranks):
        return "High"
    if highest_rank >= 2:
        return "High"
    if highest_rank >= 1:
        return "Medium"
    return "Low"


def select_autonomy(risk: str, objective: Objective) -> str:
    if risk == "Critical":
        return "A0"
    if risk == "High":
        return "A1"
    if risk == "Medium":
        if (_rank(objective.blast_radius) or 0) >= 2:
            return "A1"
        return "A2"
    if objective.allow_remediation and _rank(objective.uncertainty) == 0:
        return "A3"
    return "A2"


def validation_for_risk(risk: str) -> list[str]:
    if risk == "Low":
        return ["check"]
    if risk == "Medium":
        return ["check", "test"]
    if risk == "High":
        return ["check", "test", "verify", "review"]
    return ["check", "test", "verify", "review", "independent-review"]


def route_capabilities(
    objective: Objective,
    classification: str,
    risk: str,
    truth_status: str,
) -> list[str]:
    capabilities: list[str] = ["governance"]
    if objective.required_capability:
        capabilities.append(objective.required_capability)
    signals = objective_signals(objective)
    if signals["ui"]:
        capabilities.append("design")
    if signals["security"]:
        capabilities.extend(["security", "review"])
    if signals["shared"]:
        capabilities.extend(["impact-analysis", "review"])
    if signals["data"]:
        capabilities.extend(["data-integrity", "test", "verify"])
    if signals["operations"]:
        capabilities.extend(["release", "verify", "review"])
    if signals["domain"]:
        capabilities.append("domain-research")
    if signals["performance"]:
        capabilities.extend(["performance", "verify"])
    canonicalized: list[str] = []

    def _capability_name(name: str) -> str | None:
        try:
            return resolve_capability(name).name
        except ValueError:
            return None

    if classification == "truth-sync":
        capabilities.extend(["sync", "check", "review"])
        return _unique([name for name in capabilities if _capability_name(name)])
    if truth_status in {"Stale", "Unknown"}:
        capabilities.append("audit")
        return _unique([name for name in capabilities if _capability_name(name)])
    if classification == "architecture" or (
        objective.load_bearing
        and objective.architectural_decision_state not in {"Decided", "Assumed"}
    ):
        capabilities.append("architect")
        return _unique([name for name in capabilities if _capability_name(name)])
    if classification == "inspection":
        capabilities.append("audit")
        return _unique([name for name in capabilities if _capability_name(name)])
    if classification == "documentation":
        capabilities.extend(["document", "check"])
    elif classification == "validation":
        capabilities.extend(["check", "test"])
    else:
        capabilities.extend(["scope", "develop"])
        capabilities.extend(validation_for_risk(risk))
        if risk in {"High", "Critical"}:
            capabilities.append("audit")
    if risk != "Low":
        capabilities.append("sync")
    for item in capabilities:
        resolved = _capability_name(item)
        if resolved:
            canonicalized.append(resolved)
    return _unique(canonicalized)


def objective_signals(objective: Objective) -> dict[str, bool]:
    """Infer routing triggers from task characteristics without provider rules.

    Explicit flags are the strongest signal; conservative vocabulary catches
    ordinary Planner packets that did not repeat a flag.  Classification still
    comes from ``Objective.kind`` and is never inferred from keywords.
    """

    text = " ".join(
        [
            objective.statement,
            objective.rationale,
            objective.expected_outcome,
            " ".join(objective.included_scope),
        ]
    ).lower()

    def has(*terms: str) -> bool:
        return any(re.search(rf"(?<![a-z0-9]){re.escape(term)}(?![a-z0-9])", text) for term in terms)

    return {
        "ui": objective.material_ui or (
            objective.kind not in {"documentation", "inspection", "governance"}
            and has(
                "ui", "ux", "frontend", "screen", "page", "layout", "responsive",
                "accessibility", "interface", "visual", "interaction", "navigation",
            )
        ),
        "security": objective.security_sensitive or has(
            "security", "authentication", "authorization", "permission", "credential",
            "secret", "privacy", "encryption", "tenant isolation", "access control",
        ),
        "shared": objective.shared_component_change or has(
            "shared component", "design system", "theme token", "shared navigation", "shared form"
        ),
        "data": objective.database_migration or has(
            "database", "schema migration", "data migration", "transaction", "ledger",
            "persistence", "data integrity", "sql",
        ),
        "operations": objective.operational_change or objective.release_change or has(
            "deploy", "deployment", "release", "production", "staging", "infrastructure",
            "rollback", "runbook", "environment configuration",
        ),
        "domain": objective.specialized_domain or bool(objective.domain.strip()) or has(
            "regulated", "clinical", "healthcare", "financial", "trading", "geospatial",
            "logistics", "legal", "insurance", "manufacturing", "energy", "scientific",
        ),
        "performance": objective.performance_sensitive or has(
            "performance", "latency", "throughput", "bundle size", "memory usage", "load time"
        ),
    }


def _unique(items: list[str]) -> list[str]:
    seen: list[str] = []
    for item in items:
        if item not in seen:
            seen.append(item)
    return seen


def evaluate_gates(
    objective: Objective,
    truth_status: str,
    risk: str,
    autonomy: str,
    capabilities: list[str],
) -> tuple[str, str] | None:
    """Return (gate_id, message) when implementation must stop."""
    if objective.kind == "truth-sync" and not _authorized_truth_sync(objective):
        return (
            "truth-sync-authorization",
            "STOP: truth synchronization requires explicit instructions, canonical targets, "
            "and a ratified authorized architecture decision for architecture changes.",
        )
    if truth_status in {"Stale", "Unknown"}:
        if objective.kind != "truth-sync":
            return (
                "stale-truth",
                "STOP: establish missing or uninitialized project truth and inspect or refresh "
                "`.aios/repo_truth.md` before implementation.",
            )
    if objective.load_bearing and objective.architectural_decision_state not in {"Decided", "Assumed"}:
        return (
            "architecture-required",
            "STOP / ROUTE TO ARCHITECTURE: load-bearing decision is unresolved.",
        )
    if not objective.input_coverage_complete and objective.load_bearing:
        return (
            "input-coverage",
            "STOP / ROUTE TO ARCHITECTURE: required inputs lack a named source.",
        )
    if risk == "Critical" and (
        autonomy != "A0" or not valid_human_approval(objective)
    ):
        return (
            "critical-approval",
            "STOP: critical risk requires task-bound, valid human approval before execution.",
        )
    if objective.required_capability:
        try:
            required = resolve_capability(objective.required_capability)
        except ValueError:
            return (
                "capability-unavailable",
                f"STOP: required capability `{objective.required_capability}` is unavailable.",
            )
        if (
            required.delivery_status != CapabilityStatus.AVAILABLE
            or objective.required_capability in (objective.unavailable_capabilities or [])
        ):
            return (
                "capability-unavailable",
                f"STOP: required capability `{objective.required_capability}` is unavailable.",
            )
    if (
        objective.functional_acceptance_criteria
        and not validation_for_risk(risk)
        and "check" not in capabilities
    ):
        return (
            "unprovable-acceptance",
            "STOP: acceptance criteria cannot be proven with available validation.",
        )
    if objective.security_sensitive and objective.uncertainty == "high":
        return (
            "security-uncertainty",
            "STOP: security-sensitive uncertainty requires architect review.",
        )
    return None


def _authorized_truth_sync(objective: Objective) -> bool:
    allowed_targets = {".aios/architecture.md", ".aios/repo_truth.md"}
    targets = set(objective.included_paths)
    instruction_text = "\n".join(objective.truth_sync_instructions)
    if (
        not objective.truth_sync_instructions
        or not targets
        or not targets.issubset(allowed_targets)
        or any(target not in instruction_text for target in targets)
    ):
        return False
    if ".aios/architecture.md" in targets:
        return (
            objective.architecture_authorized
            and objective.architectural_decision_state == "Decided"
            and bool(objective.architectural_decision.strip())
            and bool(objective.decision_rationale.strip())
        )
    return True


def default_escalation_conditions(risk: str) -> list[str]:
    return [
        "architectural decision unresolved",
        "repository truth stale",
        "ownership conflict",
        "critical risk without sufficient validation",
        "acceptance criteria impossible to prove",
        "executor reports architectural drift",
        "required capability unavailable",
        "security-sensitive uncertainty",
        "repeated remediation failure",
        f"risk is {risk} and autonomy bounds are exceeded",
    ]


def risk_rationale(objective: Objective, risk: str) -> str:
    factors = {
        "impact": objective.impact,
        "blast_radius": objective.blast_radius,
        "uncertainty": objective.uncertainty,
        "irreversibility": objective.irreversibility,
    }
    unknown = [name for name, value in factors.items() if _rank(value) is None]
    if unknown:
        return f"{risk}: unknown governance factors ({', '.join(unknown)}) fail closed."
    highest = max(_rank(value) or 0 for value in factors.values())
    drivers = [name for name, value in factors.items() if (_rank(value) or 0) == highest]
    return f"{risk}: highest factor rank is {highest}, driven by {', '.join(drivers)}."


def autonomy_rationale(objective: Objective, risk: str, autonomy: str) -> str:
    if risk == "Critical":
        return f"{autonomy}: critical risk requires approval-constrained execution."
    if risk == "High":
        return f"{autonomy}: elevated or unknown risk limits autonomy."
    if autonomy == "A3":
        return f"{autonomy}: explicit low-risk evidence permits bounded automation."
    return f"{autonomy}: risk and remediation policy determine bounded execution."


def form_task_contract(
    objective: Objective,
    classification: str,
    truth_status: str,
    risk: str,
    autonomy: str,
    capabilities: list[str],
) -> TaskContract:
    confidence = {
        "Decided": "high",
        "Assumed": "medium",
        "Unknown": "low",
        "Conflicted": "low",
        None: "low",
    }.get(objective.architectural_decision_state, "low")
    assumptions = list(objective.assumptions)
    if objective.architectural_decision_state == "Assumed":
        assumptions.append("Architectural decision is Assumed, not Ratified.")
    scope_items = objective.included_scope or (
        [] if objective.included_paths else [objective.statement]
    )
    inferred_paths = [item for item in scope_items if _is_explicit_path(item)]
    semantic_scope = [item for item in scope_items if item not in inferred_paths]
    included_paths = list(dict.fromkeys([*inferred_paths, *objective.included_paths]))
    return TaskContract(
        task_id=objective.id,
        parent_objective=objective.parent_objective or objective.id,
        objective=objective.statement,
        rationale=objective.rationale or "Advance the stated objective within AIOS bounds.",
        expected_outcome=objective.expected_outcome or "Validated result with audit outcome.",
        current_vision=".aios/vision.md",
        current_architecture=".aios/architecture.md",
        repository_reality=".aios/repo_truth.md",
        architectural_decision=objective.architectural_decision or "None required",
        architectural_decision_state=objective.architectural_decision_state,
        decision_rationale=objective.decision_rationale or "See architectural decision state.",
        confidence=confidence,
        assumptions=assumptions or ["None beyond recorded decision state."],
        included_scope=objective.included_scope or [objective.statement],
        excluded_scope=objective.excluded_scope or ["Unrelated architectural redesign"],
        functional_acceptance_criteria=objective.functional_acceptance_criteria
        or ["Result Contract returned", "Audit outcome recorded"],
        architectural_acceptance_criteria=objective.architectural_acceptance_criteria
        or ["No unauthorized architectural drift"],
        operational_acceptance_criteria=objective.operational_acceptance_criteria
        or ["Validation evidence lists executed commands only"],
        constraints=objective.constraints
        or ["Do not introduce a fourth canonical truth artifact"],
        risk=risk,
        impact=objective.impact,
        blast_radius=objective.blast_radius,
        uncertainty=objective.uncertainty,
        irreversibility=objective.irreversibility,
        autonomy_level=autonomy,
        required_capabilities=capabilities,
        validation_requirements=validation_for_risk(risk),
        escalation_conditions=default_escalation_conditions(risk),
        expected_result="Result Contract suitable for AIOS audit.",
        classification=classification,
        truth_status=truth_status,
        work_kind=classification,
        architecture_authorized=objective.architecture_authorized,
        truth_sync_instructions=list(objective.truth_sync_instructions),
        security_sensitive=objective.security_sensitive,
        material_ui=objective.material_ui,
        shared_component_change=objective.shared_component_change,
        database_migration=objective.database_migration,
        operational_change=objective.operational_change,
        specialized_domain=objective.specialized_domain,
        performance_sensitive=objective.performance_sensitive,
        release_change=objective.release_change,
        acceptance_matrix_required=(
            objective.acceptance_matrix_required
            or any(
                (
                    objective.material_ui,
                    objective.security_sensitive,
                    objective.shared_component_change,
                    objective.database_migration,
                    objective.operational_change,
                    objective.specialized_domain,
                    objective.performance_sensitive,
                    objective.release_change,
                )
            )
        ),
        acceptance_requirements=normalize_acceptance_requirements(
            objective.acceptance_requirements,
            functional=objective.functional_acceptance_criteria,
            architectural=objective.architectural_acceptance_criteria,
            operational=objective.operational_acceptance_criteria,
        ),
        domain=objective.domain,
        included_paths=included_paths,
        excluded_paths=list(
            dict.fromkeys(
                [
                    *[item for item in objective.excluded_scope if _is_explicit_path(item)],
                    *objective.excluded_paths,
                ]
            )
        ),
        semantic_scope=semantic_scope,
        human_approval=objective.human_approval,
        problem_statement=objective.problem_statement or objective.statement,
        do_nothing_consequence=objective.do_nothing_consequence or "Not assessed",
        epistemic_notes=list(objective.epistemic_notes),
        applicable_dimensions=dict(objective.applicable_dimensions),
        requirements={name: list(values) for name, values in objective.requirements.items()},
        alternatives_considered=[dict(item) for item in objective.alternatives_considered],
        decision_criteria=list(objective.decision_criteria),
        research_questions=list(objective.research_questions),
        business_decisions=list(objective.business_decisions),
        unresolved_blockers=list(objective.unresolved_blockers),
        failure_modes=list(objective.failure_modes),
        implementation_strategy=list(objective.implementation_strategy),
        rollout_strategy=list(objective.rollout_strategy),
    )


def _is_explicit_path(value: str) -> bool:
    if not isinstance(value, str) or not value or any(char.isspace() for char in value):
        return False
    return (
        value.startswith((".", "/"))
        or "/" in value
        or bool(PurePosixPath(value).suffix)
    )
