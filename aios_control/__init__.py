"""AIOS executable control plane.

Operational mechanism, not canonical truth. Canonical truth remains:
`.aios/vision.md`, `.aios/architecture.md`, `.aios/repo_truth.md`.
"""

from .loop import MAX_REMEDIATION_ATTEMPTS, run_control_loop

__all__ = ["MAX_REMEDIATION_ATTEMPTS", "run_control_loop"]
