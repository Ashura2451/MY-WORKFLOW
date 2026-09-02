# Decision: Executable control plane

- Decision: Implement the AIOS control loop as a Python 3 standard-library package (`aios_control`) with a generic executor adapter and one in-process reference adapter.
- Context: v2 architecture, contracts, and governance existed as Markdown. Structure validation could not prove routing, gates, remediation bounds, or audit outcomes.
- Options considered: keep documentation-only; POSIX shell plus JSON files; Python stdlib; add a server/queue/runtime.
- Selected approach: Python stdlib package plus unittest proof harness.
- Rationale: Deterministic tests, JSON-friendly contracts, no new infrastructure, no package manager.
- Tradeoffs: Introduces a language where the repo was previously Markdown-first. Accepted because executability is the checkpoint requirement.
- Consequences: `python3 -m aios_control` and `tests/test_proof_harness.py` become operator entry points. Vendor adapters remain optional and isolated.
- Confidence: High.
- Assumptions: Python 3 is available in operator environments.
- Acceptance criteria: Scenarios A–G pass; validator remains green; three-truth invariant holds.
- Status: Ratified
