"""Small, fail-closed acceptance and evidence helpers.

The Planner decides which acceptance dimensions matter.  This module only
checks the transported contract: each required criterion must have an
explicit, attributable result.  It deliberately does not decide whether a
product is good or authenticate a human; those remain Planner and Business
Owner responsibilities.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping


ACCEPTANCE_DIMENSIONS = (
    "implementation",
    "engineering",
    "functional",
    "experience",
    "security",
    "operational",
    "business",
)

ACCEPTANCE_STATES = ("PASS", "FAIL", "BLOCKED", "SKIPPED", "NOT VERIFIED")
NON_PROVING_STATES = {"FAIL", "BLOCKED", "SKIPPED", "NOT VERIFIED"}


@dataclass(frozen=True)
class AcceptanceAudit:
    """Criterion-level audit result used by the executable audit layer."""

    required: bool
    satisfied: bool
    status_by_criterion: dict[str, str] = field(default_factory=dict)
    evidence_by_criterion: dict[str, list[dict[str, Any]]] = field(default_factory=dict)
    reasons: list[str] = field(default_factory=list)


def normalize_acceptance_requirements(
    requirements: Mapping[str, Any] | None,
    *,
    functional: list[str] | None = None,
    architectural: list[str] | None = None,
    operational: list[str] | None = None,
) -> dict[str, list[str]]:
    """Normalize structured requirements while keeping the legacy fields usable."""

    normalized: dict[str, list[str]] = {}
    for dimension, values in (requirements or {}).items():
        name = str(dimension).strip().lower().replace("-", "_")
        if name not in ACCEPTANCE_DIMENSIONS:
            continue
        if isinstance(values, str):
            values = [values]
        normalized[name] = [str(value).strip() for value in (values or []) if str(value).strip()]

    legacy = {
        "functional": functional or [],
        "engineering": architectural or [],
        "operational": operational or [],
    }
    for dimension, values in legacy.items():
        if values and dimension not in normalized:
            normalized[dimension] = [str(value).strip() for value in values if str(value).strip()]
    return normalized


def criterion_id(dimension: str, index: int) -> str:
    return f"{dimension}-{index + 1}"


def _criterion_matches(record: Mapping[str, Any], expected_id: str, statement: str) -> bool:
    identifiers = {
        str(record.get("criterion_id", "")).strip(),
        str(record.get("criterion", "")).strip(),
        str(record.get("id", "")).strip(),
    }
    return expected_id in identifiers or statement in identifiers


def _origin(record: Mapping[str, Any]) -> str:
    return str(
        record.get("evidence_origin")
        or record.get("provenance")
        or record.get("observed_by")
        or ""
    ).strip().lower()


def _has_proof(record: Mapping[str, Any], dimension: str) -> bool:
    state = str(record.get("status", "")).strip().upper().replace("_", " ")
    if state in {"PASSED", "SUCCESS", "SUCCESSFUL", "OK"}:
        state = "PASS"
    if state != "PASS":
        return False
    origin = _origin(record)
    if not origin:
        return False
    if not str(record.get("environment", "")).strip():
        return False
    if origin in {"simulated", "reference-simulation", "reference simulation"}:
        # A simulation can document a control-plane test, but cannot prove a
        # live user, operational, or Business Owner outcome.
        return dimension not in {"functional", "experience", "operational", "business"}
    if dimension == "business":
        return bool(str(record.get("approved_by", "")).strip()) and origin in {
            "business-owner",
            "business owner",
            "human-approval",
        }
    if dimension == "experience" and origin not in {
        "directly-observed",
        "direct observation",
        "independent-review",
        "independently-reviewed",
    } and not bool(record.get("visual_reviewed")):
        return False
    return True


def audit_acceptance(task: object, result: object) -> AcceptanceAudit:
    """Audit a required acceptance matrix without conflating test counts and proof."""

    required = bool(getattr(task, "acceptance_matrix_required", False))
    if not required:
        return AcceptanceAudit(required=False, satisfied=True)

    structured = getattr(task, "acceptance_requirements", {}) or {}
    requirements = normalize_acceptance_requirements(
        structured,
        # A non-empty structured matrix is authoritative. This prevents
        # generated legacy defaults from silently adding proof obligations.
        functional=[] if structured else list(getattr(task, "functional_acceptance_criteria", []) or []),
        architectural=[] if structured else list(getattr(task, "architectural_acceptance_criteria", []) or []),
        operational=[] if structured else list(getattr(task, "operational_acceptance_criteria", []) or []),
    )
    evidence = [
        item for item in (getattr(result, "acceptance_evidence", []) or [])
        if isinstance(item, Mapping)
    ]
    status_by_criterion: dict[str, str] = {}
    evidence_by_criterion: dict[str, list[dict[str, Any]]] = {}
    reasons: list[str] = []

    for dimension, statements in requirements.items():
        for index, statement in enumerate(statements):
            expected_id = criterion_id(dimension, index)
            matches = [
                dict(item)
                for item in evidence
                if _criterion_matches(item, expected_id, statement)
            ]
            evidence_by_criterion[expected_id] = matches
            if not matches:
                status_by_criterion[expected_id] = "NOT VERIFIED"
                reasons.append(f"acceptance criterion {expected_id} has no evidence")
                continue
            statuses = []
            for item in matches:
                value = str(item.get("status", "NOT VERIFIED")).upper().replace("_", " ")
                statuses.append({"PASSED": "PASS", "SUCCESS": "PASS", "SUCCESSFUL": "PASS", "OK": "PASS"}.get(value, value))
            status = "PASS" if any(value == "PASS" and _has_proof(item, dimension) for value, item in zip(statuses, matches)) else statuses[-1]
            status_by_criterion[expected_id] = status
            if status != "PASS":
                reasons.append(f"acceptance criterion {expected_id} is {status}")
            elif not any(_has_proof(item, dimension) for item in matches):
                reasons.append(f"acceptance criterion {expected_id} has invalid or simulated proof")
            elif not any(str(item.get("method") or item.get("evidence") or item.get("observed_result", "")).strip() for item in matches):
                reasons.append(f"acceptance criterion {expected_id} does not describe what was observed")

    return AcceptanceAudit(
        required=True,
        satisfied=not reasons,
        status_by_criterion=status_by_criterion,
        evidence_by_criterion=evidence_by_criterion,
        reasons=reasons,
    )


__all__ = [
    "ACCEPTANCE_DIMENSIONS",
    "ACCEPTANCE_STATES",
    "AcceptanceAudit",
    "audit_acceptance",
    "criterion_id",
    "normalize_acceptance_requirements",
]
