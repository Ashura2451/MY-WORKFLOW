"""AIOS executable control plane.

Operational mechanism, not consumer-project truth. Consumer projects own
their canonical `.aios/vision.md`, `.aios/architecture.md`, and
`.aios/repo_truth.md`; this framework repository owns only generic templates.
"""

from .capabilities import (
    CANONICAL_CAPABILITIES,
    Capability,
    CapabilityDelivery,
    CapabilityStatus,
    CapabilityUnavailableError,
    DeliveryStatus,
    EvidencePacket,
    ExecutionPacket,
    ResultPacket,
    available_capabilities,
    build_capability_deliveries,
    build_evidence_packet,
    build_execution_packet,
    build_result_packet,
    canonical_capability,
    resolve_capability,
)
from .acceptance import (
    ACCEPTANCE_DIMENSIONS,
    ACCEPTANCE_STATES,
    AcceptanceAudit,
    audit_acceptance,
)
from .loop import MAX_REMEDIATION_ATTEMPTS, run_control_loop
from .repo import observe_repository

__all__ = [
    "MAX_REMEDIATION_ATTEMPTS",
    "observe_repository",
    "run_control_loop",
    "Capability",
    "CapabilityDelivery",
    "CapabilityStatus",
    "CapabilityUnavailableError",
    "DeliveryStatus",
    "ExecutionPacket",
    "ResultPacket",
    "EvidencePacket",
    "CANONICAL_CAPABILITIES",
    "available_capabilities",
    "build_capability_deliveries",
    "build_execution_packet",
    "build_result_packet",
    "build_evidence_packet",
    "canonical_capability",
    "resolve_capability",
    "ACCEPTANCE_DIMENSIONS",
    "ACCEPTANCE_STATES",
    "AcceptanceAudit",
    "audit_acceptance",
]
