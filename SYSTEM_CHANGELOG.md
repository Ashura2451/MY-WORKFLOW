# SYSTEM_CHANGELOG

> Operational evidence. This file is not canonical truth.

Canonical truth remains `.aios/vision.md`, `.aios/architecture.md`, and `.aios/repo_truth.md`.

## 2026-09-02 — Executable control-loop proof

- What changed: Added a stdlib Python control plane (`aios_control`) that executes the documented objective → truth → classification → risk → autonomy → task contract → routing → executor adapter → result contract → audit → pass/remediate/escalate → sync loop. Added a deterministic proof harness covering scenarios A–G and extended `scripts/validate_aios_v2.sh`.
- Architectural significance: The control loop is now a real mechanism rather than documentation-only. No new canonical truth file, no vendor runtime, and no parallel contract system were introduced.
- Validation result: `scripts/validate_aios_v2.sh` passed, including 9 proof-harness tests. `git diff --check` produced no errors.
- Decisions: Python 3 stdlib is the executable vehicle because the repository has no package manager or runtime and the loop must be testable without a vendor agent.
- Notable risks: Live executors still require a human or vendor agent behind the generic adapter; the reference adapter proves control-plane behaviour, not coding-agent quality.
- Complexity: Increased slightly by adding an executable package; decreased by collapsing implementation-report dualism to a compatibility pointer and avoiding queues, servers, and vendor adapters.
