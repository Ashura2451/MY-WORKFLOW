"""Canonical capability registry and execution packet abstractions.

This module keeps one capability registry and maps each capability to its full
project-local context material.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Iterable, Mapping


class CapabilityStatus(str, Enum):
    DEFINED = "DEFINED"
    AVAILABLE = "AVAILABLE"
    DELIVERED = "DELIVERED"
    ACKNOWLEDGED = "ACKNOWLEDGED"


class CapabilityUnavailableError(ValueError):
    """Raised when a required capability is not present in the canonical registry."""


DeliveryStatus = CapabilityStatus


def _normalize_name(value: str) -> str:
    return value.strip().lower().replace("_", "-")


@dataclass
class Capability:
    name: str
    title: str
    purpose: str
    # Ownership is semantic metadata, not a second routing system.  A
    # capability may be delivered to an Executor as a named instruction even
    # when the reasoning that selected it belongs to the Planner.
    actor: str = "shared"
    when_applicable: str = ""
    inputs: list[str] = field(default_factory=list)
    outputs: list[str] = field(default_factory=list)
    validation: list[str] = field(default_factory=list)
    risk: str = "Low"
    delivery: str = "project-context"
    delivery_status: CapabilityStatus = CapabilityStatus.AVAILABLE
    context_paths: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.name = _normalize_name(self.name)
        self.actor = (self.actor or "shared").lower()
        if self.actor == "both":
            self.actor = "shared"
        if self.actor not in {"planner", "executor", "shared"}:
            raise ValueError(
                "capability actor must be planner, executor, or shared"
            )
        self.inputs = list(self.inputs or [])
        self.outputs = list(self.outputs or [])
        self.validation = list(self.validation or [])
        self.context_paths = list(self.context_paths or [])

    @property
    def identifier(self) -> str:
        return self.name

    @property
    def status(self) -> CapabilityStatus:
        return self.delivery_status

    @status.setter
    def status(self, value: CapabilityStatus | str) -> None:
        self.delivery_status = CapabilityStatus(value)

@dataclass
class CapabilityDelivery:
    capability_name: str
    why_selected: str
    actor: str
    delivery_method: str
    instruction: str
    status: CapabilityStatus = CapabilityStatus.AVAILABLE
    owner: str = "executor"

    def to_dict(self) -> dict[str, str]:
        return {
            "capability_name": self.capability_name,
            "why_selected": self.why_selected,
            "actor": self.actor,
            "delivery_method": self.delivery_method,
            "instruction": self.instruction,
            "status": self.status.value,
            "owner": self.owner,
        }


def _capability(
    name: str,
    title: str,
    purpose: str,
    *,
    actor: str = "shared",
    when_applicable: str,
    inputs: Iterable[str] | None = None,
    outputs: Iterable[str] | None = None,
    validation: Iterable[str] | None = None,
    risk: str = "Low",
    delivery: str = "project-context",
    status: CapabilityStatus = CapabilityStatus.AVAILABLE,
    context_paths: Iterable[str] = (),
) -> Capability:
    return Capability(
        name=name,
        title=title,
        purpose=purpose,
        actor=actor,
        when_applicable=when_applicable,
        inputs=list(inputs or []),
        outputs=list(outputs or []),
        validation=list(validation or []),
        risk=risk,
        delivery=delivery,
        delivery_status=status,
        context_paths=list(context_paths),
    )


CANONICAL_CAPABILITIES: dict[str, Capability] = {
    "scope": _capability(
        "scope",
        "Scope",
        "Bound the objective and acceptance criteria before implementation.",
        actor="planner",
        when_applicable="the objective is unclear, broad, or requires explicit approval boundaries",
        inputs=["objective", "project truth"],
        outputs=["approved scope", "acceptance criteria"],
        validation=["check"],
        context_paths=["skills/scope/SKILL.md"],
        delivery="project-context",
    ),
    "audit": _capability(
        "audit",
        "Audit",
        "Evaluate evidence and drift against the contract and repository truth.",
        actor="planner",
        when_applicable="the result must be reviewed or uncertainty is high",
        inputs=["result packet", " repository evidence"],
        outputs=["audit outcome"],
        validation=["review"],
        context_paths=["skills/audit/SKILL.md"],
        delivery="project-context",
    ),
    "architect": _capability(
        "architect",
        "Architect",
        "Resolve load-bearing technical decisions and record the decision basis.",
        actor="planner",
        when_applicable="a design decision affects architecture, interfaces, or boundaries",
        inputs=["objective", "truth", "decision context"],
        outputs=["approved architecture decision"],
        validation=["review"],
        risk="High",
        context_paths=["skills/architect/SKILL.md"],
        delivery="project-context",
    ),
    "design": _capability(
        "design",
        "Design",
        "Establish product-specific visual and interaction guidance before implementation.",
        actor="shared",
        when_applicable="material UI work or product presentation changes need explicit design direction",
        inputs=["project DESIGN.md", "product context"],
        outputs=["design guidance", "UI acceptance criteria"],
        validation=["check", "verify"],
        risk="Medium",
        delivery="project-context",
        context_paths=["skills/design/SKILL.md", "skills/design/guides/research.md", "skills/design/guides/review.md"],
    ),
    "security": _capability(
        "security",
        "Security",
        "Reason about trust boundaries, secrets, authorization, abuse, and secure implementation evidence.",
        actor="shared",
        when_applicable="security-sensitive, privacy-sensitive, authentication, authorization, or trust-boundary work is present",
        inputs=["approved scope", "trust boundaries", "repository evidence"],
        outputs=["security requirements", "threat findings", "security evidence"],
        validation=["review", "verify"],
        risk="High",
        delivery="project-context",
        context_paths=["skills/security/SKILL.md"],
    ),
    "impact-analysis": _capability(
        "impact-analysis",
        "Impact Analysis",
        "Identify consumers, compatibility obligations, and regression surfaces for shared changes.",
        actor="executor",
        when_applicable="a shared component, cross-cutting contract, navigation surface, or design token changes",
        inputs=["repository consumers", "changed contract"],
        outputs=["affected-surface inventory", "regression evidence"],
        validation=["review", "test"],
        risk="Medium",
        delivery="project-context",
        context_paths=["skills/impact-analysis/SKILL.md"],
    ),
    "data-integrity": _capability(
        "data-integrity",
        "Data Integrity",
        "Protect data ownership, invariants, migration safety, idempotency, and recovery behavior.",
        actor="executor",
        when_applicable="a schema, database, persistence, ledger, transaction, or migration concern is present",
        inputs=["data model", "migration plan", "rollback/recovery evidence"],
        outputs=["integrity invariants", "migration proof", "recovery evidence"],
        validation=["test", "verify", "review"],
        risk="High",
        delivery="project-context",
        context_paths=["skills/data-integrity/SKILL.md"],
    ),
    "release": _capability(
        "release",
        "Release Safety",
        "Validate release identity, environment boundaries, promotion, health checks, and rollback readiness.",
        actor="executor",
        when_applicable="deployment, release, staging, production, infrastructure, or operational recovery work is present",
        inputs=["release target", "artifact identity", "existing deployment procedure"],
        outputs=["release evidence", "rollback readiness", "operational unknowns"],
        validation=["verify", "review"],
        risk="High",
        delivery="project-context",
        context_paths=["skills/release/SKILL.md"],
    ),
    "domain-research": _capability(
        "domain-research",
        "Domain Research",
        "Reduce specialized or regulated-domain uncertainty before committing to implementation assumptions.",
        actor="planner",
        when_applicable="domain terminology, regulation, safety, industry workflow, or specialized acceptance may affect the objective",
        inputs=["business objective", "unknowns", "authoritative external sources"],
        outputs=["bounded research findings", "remaining unknowns", "domain acceptance criteria"],
        validation=["review"],
        risk="Medium",
        delivery="project-context",
        context_paths=["skills/domain-research/SKILL.md"],
    ),
    "performance": _capability(
        "performance",
        "Performance",
        "Measure meaningful performance behavior with reproducible methodology and valid observations.",
        actor="executor",
        when_applicable="performance, latency, throughput, bundle, memory, or responsiveness is part of the objective",
        inputs=["user/system performance target", "measurement environment"],
        outputs=["methodology", "measurements", "limits and tradeoffs"],
        validation=["test", "verify"],
        risk="Medium",
        delivery="project-context",
        context_paths=["skills/performance/SKILL.md"],
    ),
    "develop": _capability(
        "develop",
        "Develop",
        "Implement the approved change in the repository.",
        actor="executor",
        when_applicable="the task has an approved scope and implementation path",
        inputs=["execution packet", "repository reality"],
        outputs=["repository changes"],
        validation=["check"],
        risk="Low",
        context_paths=["skills/develop/SKILL.md", "skills/develop/ui-guide.md", "skills/develop/logical-guide.md"],
        delivery="project-context",
    ),
    "check": _capability(
        "check",
        "Check",
        "Perform fast static or structural validation after changes.",
        actor="executor",
        when_applicable="a code change needs immediate validation",
        inputs=["changed files"],
        outputs=["validation result"],
        validation=["check"],
        risk="Low",
        context_paths=["skills/check/SKILL.md"],
        delivery="project-context",
    ),
    "verify": _capability(
        "verify",
        "Verify",
        "Prove the real system behavior satisfies the acceptance criteria.",
        actor="executor",
        when_applicable="runtime proof is required for the feature or change",
        inputs=["running behavior", "acceptance criteria"],
        outputs=["verification evidence"],
        validation=["verify"],
        risk="Medium",
        context_paths=["skills/check/SKILL.md", "skills/check/modes/verify.md"],
        delivery="project-context",
    ),
    "review": _capability(
        "review",
        "Review",
        "Independently inspect implementation quality and risk-sensitive changes.",
        actor="executor",
        when_applicable="the risk policy requires independent implementation review",
        inputs=["repository changes", "acceptance criteria"],
        outputs=["review findings"],
        validation=["review"],
        risk="High",
        context_paths=["skills/check/SKILL.md", "skills/check/modes/review.md"],
        delivery="project-context",
    ),
    "test": _capability(
        "test",
        "Test",
        "Exercise the relevant behavior with deterministic validation.",
        actor="executor",
        when_applicable="a behavioral change must be preserved or verified",
        inputs=["test suite", "objective"],
        outputs=["test evidence"],
        validation=["test"],
        risk="Medium",
        context_paths=["skills/test/SKILL.md", "skills/test/writing-guide.md"],
        delivery="project-context",
    ),
    "debug": _capability(
        "debug",
        "Debug",
        "Diagnose a failure and narrow the root cause before remediating.",
        actor="executor",
        when_applicable="runtime or validation fails and the cause is not yet known",
        inputs=["failure evidence"],
        outputs=["root cause", "remediation plan"],
        validation=["verify"],
        risk="Medium",
        context_paths=["skills/debug/SKILL.md"],
        delivery="project-context",
    ),
    "document": _capability(
        "document",
        "Document",
        "Keep the authoritative documentation aligned with the implemented change.",
        actor="executor",
        when_applicable="behavior, architecture, or operating guidance changed",
        inputs=["result packet"],
        outputs=["updated docs"],
        validation=["check"],
        risk="Low",
        context_paths=["skills/document/SKILL.md"],
        delivery="project-context",
    ),
    "sync": _capability(
        "sync",
        "Sync",
        "Align repository truth with the authorized outcome.",
        actor="executor",
        when_applicable="a material truth update is required and approved",
        inputs=["result packet", "truth snapshot"],
        outputs=["truth sync result"],
        validation=["review"],
        risk="Medium",
        context_paths=["skills/sync/SKILL.md"],
        delivery="project-context",
    ),
    "governance": _capability(
        "governance",
        "Governance",
        "Apply authority, risk, autonomy, approval, and escalation policy.",
        actor="shared",
        when_applicable="every objective needs policy gate enforcement",
        inputs=["objective", "risk factors"],
        outputs=["autonomy decision", "gates"],
        validation=["review"],
        risk="Low",
        context_paths=["skills/aios-governance/SKILL.md"],
        delivery="project-context",
    ),
    "aios-audit": _capability(
        "aios-audit",
        "AIOS Audit",
        "Audit the result against contract completeness and workflow requirements.",
        actor="planner",
        when_applicable="a result packet is ready for formal review",
        inputs=["task contract", "result packet"],
        outputs=["audit decision"],
        validation=["review"],
        risk="Medium",
        context_paths=["skills/aios-audit/SKILL.md"],
        delivery="project-context",
    ),
    "handoff": _capability(
        "handoff",
        "Handoff",
        "Transfer a bounded packet between Planner and Executor without losing context.",
        actor="shared",
        when_applicable="a human boundary requires a clean transfer between actors",
        inputs=["objective", "evidence"],
        outputs=["packet transfer"],
        validation=["check"],
        risk="Low",
        context_paths=["skills/aios-handoff/SKILL.md"],
        delivery="project-context",
    ),
    "convergence": _capability(
        "convergence",
        "Convergence",
        "Reduce drift between repository reality and canonical truth.",
        actor="executor",
        when_applicable="truth, drift, or architecture has diverged",
        inputs=["repo truth", "evidence"],
        outputs=["reconciliation plan"],
        validation=["review"],
        risk="Medium",
        context_paths=["skills/aios-convergence/SKILL.md"],
        delivery="project-context",
    ),
    "bounded-remediation": _capability(
        "bounded-remediation",
        "Bounded Remediation",
        "Retry the failed validation within a bounded, governed budget.",
        actor="executor",
        when_applicable="the validation failed but the task remains salvageable within guardrails",
        inputs=["failure evidence", "retry budget"],
        outputs=["remediation result"],
        validation=["verify"],
        risk="Medium",
        context_paths=["skills/aios-remediation/SKILL.md"],
        delivery="project-context",
    ),
}


def resolve_capability(name: str) -> Capability:
    normalized = _normalize_name(name)
    try:
        return CANONICAL_CAPABILITIES[normalized]
    except KeyError as exc:  # pragma: no cover - exercised by tests
        raise CapabilityUnavailableError(f"Capability '{name}' is unavailable or undefined.") from exc


def canonical_capability(name: str) -> Capability:
    return resolve_capability(name)


def available_capabilities() -> list[str]:
    return sorted(
        name
        for name, capability in CANONICAL_CAPABILITIES.items()
        if capability.delivery_status == CapabilityStatus.AVAILABLE
    )


def build_capability_deliveries(
    names: Iterable[str], why_selected: str, recipient: str = "executor"
) -> list[CapabilityDelivery]:
    deliveries = []
    for name in names:
        capability = resolve_capability(name)
        if capability.delivery_status != CapabilityStatus.AVAILABLE:
            raise CapabilityUnavailableError(
                f"Capability '{capability.name}' is defined but not available for delivery."
            )
        deliveries.append(
            CapabilityDelivery(
                capability_name=capability.name,
                why_selected=(
                    f"{why_selected}; capability applies when "
                    f"{capability.when_applicable or 'the objective requires it'}."
                ),
                actor=recipient,
                delivery_method=capability.delivery,
                instruction=(
                    f"Read the full capability material: "
                    f"{', '.join('.orchestra/' + path for path in capability.context_paths)}."
                ),
                status=CapabilityStatus.AVAILABLE,
                owner=capability.actor,
            )
        )
    return deliveries


@dataclass
class ExecutionPacket:
    task_id: str = ""
    objective: str = ""
    approved_scope: list[str] = field(default_factory=list)
    approved_paths: list[str] = field(default_factory=list)
    excluded_paths: list[str] = field(default_factory=list)
    key_decisions: list[str] = field(default_factory=list)
    architectural_decision_state: str = "Unknown"
    architecture_authorized: bool = False
    decision_rationale: str = ""
    project_truth: list[str] = field(default_factory=list)
    repository_evidence: list[str] = field(default_factory=list)
    selected_capabilities: list[str] = field(default_factory=list)
    capability_deliveries: list[CapabilityDelivery] = field(default_factory=list)
    acceptance_criteria: list[str] = field(default_factory=list)
    validation_requirements: list[str] = field(default_factory=list)
    escalation_rules: list[str] = field(default_factory=list)
    truth_sync_instructions: list[str] = field(default_factory=list)
    implementation_constraints: list[str] = field(default_factory=list)
    security_sensitive: bool = False
    approval_evidence: dict[str, str] | None = None
    planning_basis: list[str] = field(default_factory=list)
    requirements: dict[str, list[str]] = field(default_factory=dict)
    alternatives_considered: list[dict[str, str]] = field(default_factory=list)
    failure_modes: list[str] = field(default_factory=list)
    implementation_strategy: list[str] = field(default_factory=list)
    rollout_strategy: list[str] = field(default_factory=list)
    business_decisions_required: list[str] = field(default_factory=list)
    unresolved_blockers: list[str] = field(default_factory=list)
    acceptance_matrix_required: bool = False
    acceptance_requirements: dict[str, list[str]] = field(default_factory=dict)

    @property
    def capabilities(self) -> list[str]:
        return self.selected_capabilities

    @property
    def transport_name(self) -> str:
        return "Execution Packet"

    @property
    def capability_instructions(self) -> list[str]:
        return [delivery.instruction for delivery in self.capability_deliveries]

    def __post_init__(self) -> None:
        self.task_id = str(self.task_id or "").strip()
        self.selected_capabilities = [
            _normalize_name(item) for item in (self.selected_capabilities or [])
        ]
        self.capability_deliveries = list(self.capability_deliveries or [])
        if not self.capability_deliveries and self.selected_capabilities:
            self.capability_deliveries = build_capability_deliveries(
                self.selected_capabilities,
                "Selected by the packet's declared task policy",
            )
        delivery_names = [item.capability_name for item in self.capability_deliveries]
        if self.capability_deliveries:
            self.selected_capabilities = delivery_names
        self.approved_scope = list(self.approved_scope or [])
        self.approved_paths = list(self.approved_paths or [])
        self.excluded_paths = list(self.excluded_paths or [])
        self.key_decisions = list(self.key_decisions or [])
        self.project_truth = list(self.project_truth or [])
        self.repository_evidence = list(self.repository_evidence or [])
        self.acceptance_criteria = list(self.acceptance_criteria or [])
        self.validation_requirements = list(self.validation_requirements or [])
        self.escalation_rules = list(self.escalation_rules or [])
        self.truth_sync_instructions = list(self.truth_sync_instructions or [])
        self.implementation_constraints = list(self.implementation_constraints or [])
        self.approval_evidence = dict(self.approval_evidence or {}) or None
        self.planning_basis = list(self.planning_basis or [])
        self.requirements = {
            str(name): list(values or [])
            for name, values in (self.requirements or {}).items()
        }
        self.alternatives_considered = [dict(item) for item in (self.alternatives_considered or [])]
        self.failure_modes = list(self.failure_modes or [])
        self.implementation_strategy = list(self.implementation_strategy or [])
        self.rollout_strategy = list(self.rollout_strategy or [])
        self.business_decisions_required = list(self.business_decisions_required or [])
        self.unresolved_blockers = list(self.unresolved_blockers or [])
        self.acceptance_requirements = {
            str(name): list(values or [])
            for name, values in (self.acceptance_requirements or {}).items()
        }
        if not self.task_id and self.objective:
            base = "".join(ch if ch.isalnum() else "-" for ch in self.objective.lower()).strip("-")
            self.task_id = (base or "execution-packet")[:24]

    def mark_delivered(self) -> None:
        for delivery in self.capability_deliveries:
            if delivery.status == CapabilityStatus.AVAILABLE:
                delivery.status = CapabilityStatus.DELIVERED

    def acknowledge_capabilities(self, names: Iterable[str]) -> list[str]:
        acknowledged = {_normalize_name(name) for name in names}
        for delivery in self.capability_deliveries:
            if delivery.status == CapabilityStatus.DELIVERED and delivery.capability_name in acknowledged:
                delivery.status = CapabilityStatus.ACKNOWLEDGED
        return [
            delivery.capability_name
            for delivery in self.capability_deliveries
            if delivery.status not in {CapabilityStatus.ACKNOWLEDGED}
        ]

    def reset_capability_state(self) -> None:
        for delivery in self.capability_deliveries:
            if delivery.status in {CapabilityStatus.DELIVERED, CapabilityStatus.ACKNOWLEDGED}:
                delivery.status = CapabilityStatus.AVAILABLE

    def render_human(self) -> str:
        return "Execution Packet\n" + json.dumps(
            self.to_dict(), indent=2, sort_keys=True, ensure_ascii=False
        )

    def to_dict(self) -> dict[str, object]:
        return {
            "task_id": self.task_id,
            "objective": self.objective,
            "approved_scope": list(self.approved_scope),
            "approved_paths": list(self.approved_paths),
            "excluded_paths": list(self.excluded_paths),
            "key_decisions": list(self.key_decisions),
            "architectural_decision_state": self.architectural_decision_state,
            "architecture_authorized": self.architecture_authorized,
            "decision_rationale": self.decision_rationale,
            "project_truth": list(self.project_truth),
            "repository_evidence": list(self.repository_evidence),
            "selected_capabilities": list(self.selected_capabilities),
            "capability_deliveries": [item.to_dict() for item in self.capability_deliveries],
            "acceptance_criteria": list(self.acceptance_criteria),
            "validation_requirements": list(self.validation_requirements),
            "escalation_rules": list(self.escalation_rules),
            "truth_sync_instructions": list(self.truth_sync_instructions),
            "implementation_constraints": list(self.implementation_constraints),
            "security_sensitive": self.security_sensitive,
            "approval_evidence": dict(self.approval_evidence) if self.approval_evidence else None,
            "planning_basis": list(self.planning_basis),
            "requirements": {name: list(values) for name, values in self.requirements.items()},
            "alternatives_considered": [dict(item) for item in self.alternatives_considered],
            "failure_modes": list(self.failure_modes),
            "implementation_strategy": list(self.implementation_strategy),
            "rollout_strategy": list(self.rollout_strategy),
            "business_decisions_required": list(self.business_decisions_required),
            "unresolved_blockers": list(self.unresolved_blockers),
            "acceptance_matrix_required": self.acceptance_matrix_required,
            "acceptance_requirements": {
                name: list(values) for name, values in self.acceptance_requirements.items()
            },
        }


def build_execution_packet(**kwargs: object) -> ExecutionPacket:
    return ExecutionPacket(**kwargs)


@dataclass
class ResultPacket:
    task_id: str = ""
    status: str = "PENDING"
    summary: str = ""
    actual_scope: list[str] = field(default_factory=list)
    files_changed: list[str] = field(default_factory=list)
    architecture_impact: str = ""
    runtime_impact: str = ""
    validation_evidence: list[dict[str, Any]] = field(default_factory=list)
    failures: list[str] = field(default_factory=list)
    risks: list[str] = field(default_factory=list)
    unknowns: list[str] = field(default_factory=list)
    technical_debt_created: str = ""
    technical_debt_removed: str = ""
    architectural_drift: str = ""
    decisions_required: list[str] = field(default_factory=list)
    recommendation: str = ""
    aios_handoff: dict[str, Any] = field(default_factory=dict)
    architecture_changed: bool = False
    repo_truth_materially_changed: bool = False
    truth_synchronized: bool = False
    validation_passed: bool = False
    actual_result: str = ""
    scope_assessment: str = "unassessed"
    scope_assessment_source: str = "unsupported"
    scope_assessment_evidence: list[str] = field(default_factory=list)
    learned: list[str] = field(default_factory=list)
    assumptions_validated: list[str] = field(default_factory=list)
    assumptions_invalidated: list[str] = field(default_factory=list)
    truth_changes_proposed: list[str] = field(default_factory=list)
    follow_up_actions: list[str] = field(default_factory=list)
    contradictions: list[str] = field(default_factory=list)
    acceptance_evidence: list[dict[str, Any]] = field(default_factory=list)
    acceptance_status: dict[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        self.actual_scope = list(self.actual_scope or [])
        self.files_changed = list(self.files_changed or [])
        self.validation_evidence = [
            dict(item) if isinstance(item, Mapping) else {"evidence": item}
            for item in (self.validation_evidence or [])
        ]
        self.failures = list(self.failures or [])
        self.risks = list(self.risks or [])
        self.unknowns = list(self.unknowns or [])
        self.decisions_required = list(self.decisions_required or [])
        self.aios_handoff = dict(self.aios_handoff or {})
        self.scope_assessment_evidence = list(self.scope_assessment_evidence or [])
        self.learned = list(self.learned or [])
        self.assumptions_validated = list(self.assumptions_validated or [])
        self.assumptions_invalidated = list(self.assumptions_invalidated or [])
        self.truth_changes_proposed = list(self.truth_changes_proposed or [])
        self.follow_up_actions = list(self.follow_up_actions or [])
        self.contradictions = list(self.contradictions or [])
        self.acceptance_evidence = [
            dict(item) if isinstance(item, Mapping) else {"evidence": item}
            for item in (self.acceptance_evidence or [])
        ]
        self.acceptance_status = {
            str(key): str(value) for key, value in (self.acceptance_status or {}).items()
        }
        if not self.actual_result:
            self.actual_result = self.summary

    @property
    def result_state(self) -> str:
        return self.status

    def render_human(self) -> str:
        return "Result Packet\n" + json.dumps(
            self.to_dict(), indent=2, sort_keys=True, ensure_ascii=False
        )

    def missing_fields(self) -> list[str]:
        required = (
            "task_id",
            "status",
            "summary",
            "actual_scope",
            "validation_evidence",
            "risks",
            "unknowns",
            "architecture_impact",
            "runtime_impact",
            "technical_debt_created",
            "technical_debt_removed",
            "architectural_drift",
            "recommendation",
            "aios_handoff",
            "scope_assessment",
            "scope_assessment_source",
            "scope_assessment_evidence",
        )
        payload = self.to_dict()
        missing: list[str] = []
        for name in required:
            value = payload.get(name)
            if value in (None, "", [], {}):
                missing.append(name)
        return missing

    @classmethod
    def from_result_contract(cls, result: object) -> "ResultPacket":
        return cls(
            task_id=str(getattr(result, "task_id", "")),
            status=str(getattr(result, "status", "")),
            summary=str(getattr(result, "summary", "")),
            actual_scope=list(getattr(result, "actual_scope", []) or []),
            files_changed=list(getattr(result, "files_changed", []) or []),
            architecture_impact=str(getattr(result, "architecture_impact", "")),
            runtime_impact=str(getattr(result, "runtime_impact", "")),
            validation_evidence=[
                dict(item) if isinstance(item, Mapping) else {"evidence": item}
                for item in (getattr(result, "validation_evidence", []) or [])
            ],
            failures=list(getattr(result, "failures", []) or []),
            risks=list(getattr(result, "risks", []) or []),
            unknowns=list(getattr(result, "unknowns", []) or []),
            technical_debt_created=str(getattr(result, "technical_debt_created", "")),
            technical_debt_removed=str(getattr(result, "technical_debt_removed", "")),
            architectural_drift=str(getattr(result, "architectural_drift", "")),
            decisions_required=list(getattr(result, "decisions_required", []) or []),
            recommendation=str(getattr(result, "recommendation", "")),
            aios_handoff=dict(getattr(result, "aios_handoff", {}) or {}),
            architecture_changed=bool(getattr(result, "architecture_changed", False)),
            repo_truth_materially_changed=bool(getattr(result, "repo_truth_materially_changed", False)),
            truth_synchronized=bool(getattr(result, "truth_synchronized", False)),
            validation_passed=bool(getattr(result, "validation_passed", False)),
            actual_result=str(getattr(result, "summary", "")),
            scope_assessment=str(getattr(result, "scope_assessment", "unassessed")),
            scope_assessment_source=str(
                getattr(result, "scope_assessment_source", "unsupported")
            ),
            scope_assessment_evidence=list(
                getattr(result, "scope_assessment_evidence", []) or []
            ),
            learned=list(getattr(result, "learned", []) or []),
            assumptions_validated=list(getattr(result, "assumptions_validated", []) or []),
            assumptions_invalidated=list(getattr(result, "assumptions_invalidated", []) or []),
            truth_changes_proposed=list(getattr(result, "truth_changes_proposed", []) or []),
            follow_up_actions=list(getattr(result, "follow_up_actions", []) or []),
            contradictions=list(getattr(result, "contradictions", []) or []),
            acceptance_evidence=[
                dict(item) if isinstance(item, Mapping) else {"evidence": item}
                for item in (getattr(result, "acceptance_evidence", []) or [])
            ],
            acceptance_status=dict(getattr(result, "acceptance_status", {}) or {}),
        )

    def to_dict(self) -> dict[str, object]:
        return {
            "task_id": self.task_id,
            "status": self.status,
            "summary": self.summary,
            "actual_scope": list(self.actual_scope),
            "files_changed": list(self.files_changed),
            "architecture_impact": self.architecture_impact,
            "runtime_impact": self.runtime_impact,
            "validation_evidence": [dict(item) for item in self.validation_evidence],
            "failures": list(self.failures),
            "risks": list(self.risks),
            "unknowns": list(self.unknowns),
            "technical_debt_created": self.technical_debt_created,
            "technical_debt_removed": self.technical_debt_removed,
            "architectural_drift": self.architectural_drift,
            "decisions_required": list(self.decisions_required),
            "recommendation": self.recommendation,
            "aios_handoff": dict(self.aios_handoff),
            "architecture_changed": self.architecture_changed,
            "repo_truth_materially_changed": self.repo_truth_materially_changed,
            "truth_synchronized": self.truth_synchronized,
            "validation_passed": self.validation_passed,
            "actual_result": self.actual_result,
            "scope_assessment": self.scope_assessment,
            "scope_assessment_source": self.scope_assessment_source,
            "scope_assessment_evidence": list(self.scope_assessment_evidence),
            "learned": list(self.learned),
            "assumptions_validated": list(self.assumptions_validated),
            "assumptions_invalidated": list(self.assumptions_invalidated),
            "truth_changes_proposed": list(self.truth_changes_proposed),
            "follow_up_actions": list(self.follow_up_actions),
            "contradictions": list(self.contradictions),
            "acceptance_evidence": [dict(item) for item in self.acceptance_evidence],
            "acceptance_status": dict(self.acceptance_status),
        }


def build_result_packet(**kwargs: object) -> ResultPacket:
    result_contract = kwargs.pop("result_contract", None)
    if result_contract is not None:
        if kwargs:
            raise TypeError("result_contract projection does not accept additional ResultPacket fields")
        return ResultPacket.from_result_contract(result_contract)
    return ResultPacket(**kwargs)


@dataclass
class EvidencePacket:
    scope: str = ""
    repository_facts: list[str] = field(default_factory=list)
    inspected_paths: list[str] = field(default_factory=list)
    commands: list[str] = field(default_factory=list)
    unknowns: list[str] = field(default_factory=list)
    max_items: int | None = None

    def __post_init__(self) -> None:
        self.repository_facts = list(self.repository_facts or [])
        self.inspected_paths = list(self.inspected_paths or [])
        self.commands = list(self.commands or [])
        self.unknowns = list(self.unknowns or [])
        if self.max_items is not None:
            self.repository_facts = self.repository_facts[: self.max_items]

    @property
    def bounded_repository_evidence(self) -> list[str]:
        return self.repository_facts

    def render_human(self) -> str:
        return "\n".join(
            [
                "Evidence Packet",
                f"Scope: {self.scope}",
                f"Inspected paths: {', '.join(self.inspected_paths) if self.inspected_paths else 'none'}",
                f"Commands: {', '.join(self.commands) if self.commands else 'none'}",
                f"Facts: {', '.join(self.repository_facts) if self.repository_facts else 'none'}",
                f"Unknowns: {', '.join(self.unknowns) if self.unknowns else 'none'}",
            ]
        )

    def to_dict(self) -> dict[str, object]:
        return {
            "scope": self.scope,
            "repository_facts": list(self.repository_facts),
            "inspected_paths": list(self.inspected_paths),
            "commands": list(self.commands),
            "unknowns": list(self.unknowns),
            "max_items": self.max_items,
        }


def build_evidence_packet(**kwargs: object) -> EvidencePacket:
    return EvidencePacket(**kwargs)


__all__ = [
    "Capability",
    "CapabilityStatus",
    "CapabilityUnavailableError",
    "CapabilityDelivery",
    "DeliveryStatus",
    "ExecutionPacket",
    "EvidencePacket",
    "ResultPacket",
    "CANONICAL_CAPABILITIES",
    "available_capabilities",
    "build_capability_deliveries",
    "build_evidence_packet",
    "build_execution_packet",
    "build_result_packet",
    "canonical_capability",
    "resolve_capability",
]
