"""Executable Task Contract and Result Contract.

These structures are the machine-readable form of
`.aios/contracts/task_contract.md` and `.aios/contracts/result_contract.md`.
They are protocol instances, not additional canonical truth.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any

from .capabilities import ExecutionPacket, ResultPacket

DECISION_STATES = ("Decided", "Assumed", "Unknown", "Conflicted")
RESULT_STATUSES = (
    "Completed",
    "Completed with Follow-up Required",
    "Partially Completed",
    "Blocked",
    "Failed",
    "Cancelled",
)
RISK_LEVELS = ("Low", "Medium", "High", "Critical")
AUTONOMY_LEVELS = ("A0", "A1", "A2", "A3")
TRUTH_STATUSES = ("Fresh", "Slightly Stale", "Stale", "Unknown")
AUDIT_OUTCOMES = ("PASS", "REMEDIATE", "ESCALATE")
DEBT_CLASSES = ("None", "Intentional", "Transitional", "Accidental", "Unknown")

DECISION_CONTRACT_MAP = {
    "Ratified": "Decided",
    "Assumed": "Assumed",
    "Proposed": "Unknown",
    "Superseded": "Unknown",
    "Rejected": "Conflicted",
}

TASK_REQUIRED_FIELDS = (
    "task_id",
    "parent_objective",
    "objective",
    "rationale",
    "expected_outcome",
    "current_vision",
    "current_architecture",
    "repository_reality",
    "architectural_decision",
    "architectural_decision_state",
    "decision_rationale",
    "confidence",
    "assumptions",
    "included_scope",
    "excluded_scope",
    "functional_acceptance_criteria",
    "architectural_acceptance_criteria",
    "operational_acceptance_criteria",
    "constraints",
    "risk",
    "impact",
    "blast_radius",
    "uncertainty",
    "irreversibility",
    "autonomy_level",
    "required_capabilities",
    "validation_requirements",
    "escalation_conditions",
    "expected_result",
)

RESULT_REQUIRED_FIELDS = (
    "task_id",
    "status",
    "summary",
    "actual_scope",
    "files_changed",
    "architecture_impact",
    "runtime_impact",
    "validation_evidence",
    "failures",
    "risks",
    "unknowns",
    "technical_debt_created",
    "technical_debt_removed",
    "architectural_drift",
    "decisions_required",
    "recommendation",
    "aios_handoff",
)


@dataclass
class Objective:
    id: str
    statement: str
    parent_objective: str = ""
    kind: str = "implementation"
    rationale: str = ""
    expected_outcome: str = ""
    impact: str | None = None
    blast_radius: str | None = None
    uncertainty: str | None = None
    irreversibility: str | None = None
    architectural_decision: str = ""
    architectural_decision_state: str = "Unknown"
    architecture_authorized: bool = False
    decision_rationale: str = ""
    load_bearing: bool = False
    included_scope: list[str] = field(default_factory=list)
    excluded_scope: list[str] = field(default_factory=list)
    functional_acceptance_criteria: list[str] = field(default_factory=list)
    architectural_acceptance_criteria: list[str] = field(default_factory=list)
    operational_acceptance_criteria: list[str] = field(default_factory=list)
    constraints: list[str] = field(default_factory=list)
    assumptions: list[str] = field(default_factory=list)
    required_capability: str | None = None
    unavailable_capabilities: list[str] = field(default_factory=list)
    allow_remediation: bool = True
    input_coverage_complete: bool = True
    security_sensitive: bool = False
    material_ui: bool = False


@dataclass
class TruthSnapshot:
    commit: str | None
    layout_signature: str
    recorded_commit: str | None = None
    recorded_layout_signature: str | None = None
    vision_present: bool = True
    architecture_present: bool = True
    repo_truth_present: bool = True
    is_pure_sync: bool = False
    has_uncommitted_changes: bool = False
    has_uncommitted_sync_changes: bool = False
    has_uncommitted_reality_changes: bool = False
    has_uncommitted_structural_changes: bool = False


@dataclass
class TaskContract:
    task_id: str
    parent_objective: str
    objective: str
    rationale: str
    expected_outcome: str
    current_vision: str
    current_architecture: str
    repository_reality: str
    architectural_decision: str
    architectural_decision_state: str
    decision_rationale: str
    confidence: str
    assumptions: list[str]
    included_scope: list[str]
    excluded_scope: list[str]
    functional_acceptance_criteria: list[str]
    architectural_acceptance_criteria: list[str]
    operational_acceptance_criteria: list[str]
    constraints: list[str]
    risk: str
    impact: str | None
    blast_radius: str | None
    uncertainty: str | None
    irreversibility: str | None
    autonomy_level: str
    required_capabilities: list[str]
    validation_requirements: list[str]
    escalation_conditions: list[str]
    expected_result: str
    classification: str = "implementation"
    truth_status: str = "Fresh"
    work_kind: str = "implementation"
    architecture_authorized: bool = False
    security_sensitive: bool = False
    material_ui: bool = False

    def missing_fields(self) -> list[str]:
        payload = asdict(self)
        missing = []
        for name in TASK_REQUIRED_FIELDS:
            value = payload.get(name)
            if value is None or value == "" or value == []:
                missing.append(name)
        return missing

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class ResultContract:
    task_id: str
    status: str
    summary: str
    actual_scope: list[str]
    files_changed: list[str]
    architecture_impact: str
    runtime_impact: str
    validation_evidence: list[dict[str, Any]]
    failures: list[str]
    risks: list[str]
    unknowns: list[str]
    technical_debt_created: str
    technical_debt_removed: str
    architectural_drift: str
    decisions_required: list[str]
    recommendation: str
    aios_handoff: dict[str, Any]
    architecture_changed: bool = False
    repo_truth_materially_changed: bool = False
    truth_synchronized: bool = False
    validation_passed: bool = True

    def missing_fields(self, *, require_files_changed: bool = False) -> list[str]:
        payload = asdict(self)
        missing = []
        for name in RESULT_REQUIRED_FIELDS:
            value = payload.get(name)
            if value is None or value == "":
                missing.append(name)
        if self.status in {"Completed", "Completed with Follow-up Required"}:
            for name in ("actual_scope", "validation_evidence", "risks", "unknowns"):
                value = payload.get(name)
                if not _substantive_sequence(value):
                    missing.append(name)
            if not _substantive_mapping(payload.get("aios_handoff")):
                missing.append("aios_handoff")
            if require_files_changed and not _substantive_sequence(payload.get("files_changed")):
                missing.append("files_changed")
            for name in ("technical_debt_created", "technical_debt_removed", "architectural_drift", "recommendation"):
                if not _substantive_text(payload.get(name)):
                    missing.append(name)
        return list(dict.fromkeys(missing))

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _substantive_text(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _substantive_sequence(value: object) -> bool:
    if not isinstance(value, list) or not value:
        return False
    for item in value:
        if isinstance(item, str) and item.strip():
            return True
        if isinstance(item, dict) and _substantive_mapping(item):
            return True
        if item not in (None, "", [], {}):
            return True
    return False


def _substantive_mapping(value: object) -> bool:
    if not isinstance(value, dict) or not value:
        return False
    return any(item not in (None, "", [], {}) for item in value.values())


@dataclass
class AuditFinding:
    objective_satisfied: bool
    scope_respected: bool
    architecture_respected: bool
    repository_truth_accurate: bool
    canonical_ownership_preserved: bool
    unnecessary_complexity: bool
    acceptance_criteria_satisfied: bool
    required_validation_performed: bool
    security_or_regression_concern: bool
    technical_debt_impact: str
    architectural_drift: str
    safe_continuation: bool
    outcome: str
    reasons: list[str]


@dataclass
class StageRecord:
    name: str
    outcome: str
    evidence: str


@dataclass
class LoopOutcome:
    status: str
    audit_outcome: str | None
    gate: str | None
    task: TaskContract | None
    result: ResultContract | None
    audit: AuditFinding | None
    attempts: int
    stages: list[StageRecord]
    synchronized: bool
    message: str
    execution_packet: ExecutionPacket | None = None
    result_packet: ResultPacket | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "status": self.status,
            "audit_outcome": self.audit_outcome,
            "gate": self.gate,
            "task": self.task.to_dict() if self.task else None,
            "result": self.result.to_dict() if self.result else None,
            "execution_packet": self.execution_packet.to_dict() if self.execution_packet else None,
            "result_packet": self.result_packet.to_dict() if self.result_packet else None,
            "audit": asdict(self.audit) if self.audit else None,
            "attempts": self.attempts,
            "stages": [asdict(stage) for stage in self.stages],
            "synchronized": self.synchronized,
            "message": self.message,
        }
