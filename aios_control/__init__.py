"""AIOS executable control plane.

Operational mechanism, not canonical truth. Canonical truth remains:
`.aios/vision.md`, `.aios/architecture.md`, `.aios/repo_truth.md`.
"""

from .loop import MAX_REMEDIATION_ATTEMPTS, run_control_loop
from .repo import observe_repository

__all__ = ["MAX_REMEDIATION_ATTEMPTS", "observe_repository", "run_control_loop"]
