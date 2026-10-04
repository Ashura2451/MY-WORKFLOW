"""Canonical capability registry and execution packet abstractions.

This module keeps a single defined capability source and renders actor-specific
projections without duplicating the underlying capability logic.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Iterable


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
    delivery: str = "inline-packet"
    delivery_status: CapabilityStatus = CapabilityStatus.AVAILABLE
    instructions: dict[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        self.name = _normalize_name(self.name)
        self.actor = (self.actor or "both").lower()
        self.inputs = list(self.inputs or [])
        self.outputs = list(self.outputs or [])
        self.validation = list(self.validation or [])

    @property
    def identifier(self) -> str:
        return self.name

    @property
    def status(self) -> CapabilityStatus:
        return self.delivery_status

    @status.setter
    def status(self, value: CapabilityStatus | str) -> None:
        self.delivery_status = CapabilityStatus(value)

    def render_planner(self) -> str:
        text = self.instructions.get("planner")
        if text:
            return text
        return (
            f"Planner projection for {self.name}: {self.purpose}. "
            f"Use this capability when {self.when_applicable or 'the objective requires it'}; "
            f"inputs={', '.join(self.inputs) or 'none'}; outputs={', '.join(self.outputs) or 'none'}."
        )

    def render_executor(self) -> str:
        text = self.instructions.get("executor")
        if text:
            return text
        return (
            f"Executor projection for {self.name}: {self.purpose}. "
            f"Deliver this capability only when {self.when_applicable or 'the execution packet names it'} and "
            f"validate with {', '.join(self.validation) or 'the required validation evidence'}."
        )

    def render_human(self, actor: str) -> str:
        if actor.lower() == "planner":
            return self.render_planner()
        if actor.lower() == "executor":
            return self.render_executor()
        return self.render_planner() + "\n" + self.render_executor()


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
    delivery: str = "inline-packet",
    status: CapabilityStatus = CapabilityStatus.AVAILABLE,
    planner_instruction: str | None = None,
    executor_instruction: str | None = None,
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
        instructions={
            "planner": planner_instruction,
            "executor": executor_instruction,
        },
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
        delivery="inline-packet",
    ),
    "audit": _capability(
        "audit",
        "Audit",
        "Evaluate evidence and drift against the contract and repository truth.",
        when_applicable="the result must be reviewed or uncertainty is high",
        inputs=["result packet", " repository evidence"],
        outputs=["audit outcome"],
        validation=["review"],
        delivery="inline-packet",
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
        delivery="inline-packet",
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
        delivery="inline-packet",
        planner_instruction=(
            "Planner projection for design: select for material UI work; provide "
            "the product objective and any known user, platform, or brand constraints. "
            "Do not prescribe ORCHESTRA's own visual style to the consumer product."
        ),
        executor_instruction=(
            "Executor design capability: inspect the consumer repository and its UI. "
            "Read the project-root DESIGN.md if present and valid. If it is absent, "
            "derive the existing system from UI code and tokens; for greenfield or "
            "insufficient evidence, research relevant references and create a "
            "product-specific DESIGN.md before material UI implementation. Keep the "
            "consumer design distinct from ORCHESTRA's own style, implement against "
            "that contract, and verify the rendered result against it."
        ),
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
        delivery="inline-packet",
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
        delivery="inline-packet",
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
        delivery="inline-packet",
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
        delivery="inline-packet",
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
        delivery="inline-packet",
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
        delivery="inline-packet",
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
        delivery="inline-packet",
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
        delivery="inline-packet",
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
        delivery="inline-packet",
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
        delivery="inline-packet",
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
        delivery="inline-packet",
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
        delivery="inline-packet",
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
        delivery="inline-packet",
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
                instruction=capability.render_executor(),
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
    files_changed: list[str] = field(default_factory=list)
    validation_evidence: list[str] = field(default_factory=list)
    actual_result: str = ""

    def __post_init__(self) -> None:
        self.files_changed = list(self.files_changed or [])
        self.validation_evidence = list(self.validation_evidence or [])
        if not self.actual_result:
            self.actual_result = self.summary

    @property
    def result_state(self) -> str:
        return self.status

    def render_human(self) -> str:
        return f"Result Packet\nTask ID: {self.task_id}\nStatus: {self.status}\nSummary: {self.summary}"

    def to_dict(self) -> dict[str, object]:
        return {
            "task_id": self.task_id,
            "status": self.status,
            "summary": self.summary,
            "files_changed": list(self.files_changed),
            "validation_evidence": list(self.validation_evidence),
            "actual_result": self.actual_result,
        }


def build_result_packet(**kwargs: object) -> ResultPacket:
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
