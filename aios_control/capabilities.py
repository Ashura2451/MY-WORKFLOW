"""Canonical capability registry and execution packet abstractions.

This module keeps one capability registry and maps each capability to its full
project-local context material.
"""

from __future__ import annotations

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
    actor: str = "both"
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
        self.actor = (self.actor or "both").lower()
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

    def to_dict(self) -> dict[str, str]:
        return {
            "capability_name": self.capability_name,
            "why_selected": self.why_selected,
            "actor": self.actor,
            "delivery_method": self.delivery_method,
            "instruction": self.instruction,
            "status": self.status.value,
        }


def _capability(
    name: str,
    title: str,
    purpose: str,
    *,
    actor: str = "both",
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
        actor="both",
        when_applicable="material UI work or product presentation changes need explicit design direction",
        inputs=["project DESIGN.md", "product context"],
        outputs=["design guidance", "UI acceptance criteria"],
        validation=["check", "verify"],
        risk="Medium",
        delivery="project-context",
        context_paths=["skills/design/SKILL.md", "skills/design/guides/research.md", "skills/design/guides/review.md"],
    ),
    "develop": _capability(
        "develop",
        "Develop",
        "Implement the approved change in the repository.",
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
            )
        )
    return deliveries


@dataclass
class ExecutionPacket:
    task_id: str = ""
    objective: str = ""
    approved_scope: list[str] = field(default_factory=list)
    key_decisions: list[str] = field(default_factory=list)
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
        self.key_decisions = list(self.key_decisions or [])
        self.project_truth = list(self.project_truth or [])
        self.repository_evidence = list(self.repository_evidence or [])
        self.acceptance_criteria = list(self.acceptance_criteria or [])
        self.validation_requirements = list(self.validation_requirements or [])
        self.escalation_rules = list(self.escalation_rules or [])
        self.truth_sync_instructions = list(self.truth_sync_instructions or [])
        self.implementation_constraints = list(self.implementation_constraints or [])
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
            if (
                delivery.capability_name in acknowledged
                and delivery.status == CapabilityStatus.DELIVERED
            ):
                delivery.status = CapabilityStatus.ACKNOWLEDGED
        return [
            delivery.capability_name
            for delivery in self.capability_deliveries
            if delivery.status != CapabilityStatus.ACKNOWLEDGED
        ]

    def render_human(self) -> str:
        lines = [
            "Execution Packet",
            f"Task ID: {self.task_id or 'not assigned'}",
            f"Objective: {self.objective}",
            f"Approved scope: {', '.join(self.approved_scope) if self.approved_scope else 'not specified'}",
            f"Selected capabilities: {', '.join(self.selected_capabilities) if self.selected_capabilities else 'none'}",
            *[
                f"Capability delivery: {item.capability_name} to {item.actor} via {item.delivery_method} [{item.status.value}] because {item.why_selected}"
                for item in self.capability_deliveries
            ],
            *[f"Capability instruction: {item.instruction}" for item in self.capability_deliveries],
            f"Acceptance criteria: {', '.join(self.acceptance_criteria) if self.acceptance_criteria else 'not specified'}",
            f"Security-sensitive: {'yes' if self.security_sensitive else 'no'}",
        ]
        return "\n".join(lines)

    def to_dict(self) -> dict[str, object]:
        return {
            "task_id": self.task_id,
            "objective": self.objective,
            "approved_scope": list(self.approved_scope),
            "key_decisions": list(self.key_decisions),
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
    validation_passed: bool = True
    actual_result: str = ""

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
        if not self.actual_result:
            self.actual_result = self.summary

    @property
    def result_state(self) -> str:
        return self.status

    def render_human(self) -> str:
        return "\n".join(
            [
                "Result Packet",
                f"Task ID: {self.task_id}",
                f"Status: {self.status}",
                f"Summary: {self.summary}",
                f"Actual scope: {', '.join(self.actual_scope) if self.actual_scope else 'none reported'}",
                f"Files changed: {', '.join(self.files_changed) if self.files_changed else 'none'}",
                f"Validation evidence: {len(self.validation_evidence)} record(s)",
                f"Risks: {', '.join(self.risks) if self.risks else 'not reported'}",
                f"Unknowns: {', '.join(self.unknowns) if self.unknowns else 'not reported'}",
                f"Technical debt created: {self.technical_debt_created or 'not reported'}",
                f"Technical debt removed: {self.technical_debt_removed or 'not reported'}",
                f"Architectural drift: {self.architectural_drift or 'not reported'}",
                f"Decisions required: {', '.join(self.decisions_required) if self.decisions_required else 'none'}",
                f"Recommendation: {self.recommendation or 'not reported'}",
                f"AIOS handoff: {self.aios_handoff if self.aios_handoff else 'not reported'}",
                f"Truth synchronized: {self.truth_synchronized}",
            ]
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
            validation_passed=bool(getattr(result, "validation_passed", True)),
            actual_result=str(getattr(result, "summary", "")),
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
