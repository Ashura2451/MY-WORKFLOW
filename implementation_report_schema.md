# MY-WORKFLOW v2 Result Contract

This compatibility file points executors to the canonical Result Contract:

`.aios/contracts/result_contract.md`

The Result Contract is the canonical successor to the v1 implementation report schema. It preserves the v1 reporting requirements for objective status, scope, summary, files changed, engineering impact, validation evidence, risks, decisions required, unexpected findings, technical debt, known unknowns, recommendation, and AIOS handoff.

The Executor returns this Result to the Business Owner, who can provide it to
the Planner / Auditor together with the original Execution Brief. This keeps
the Planner's repository claims grounded in evidence supplied by the Executor.

Executors must return an implementation result that includes:

- Task ID
- Status
- Summary
- Actual Scope
- Files Changed
- Architecture Impact
- Runtime Impact
- Validation Evidence
- Failures
- Risks
- Unknowns
- Technical Debt Created
- Technical Debt Removed
- Architectural Drift
- Decisions Required
- Recommendation
- AIOS Handoff

Rules:

- Report repository reality after implementation, not intended outcomes.
- Never claim validation succeeded unless it was executed.
- List skipped validation and reasons.
- Keep unknowns explicit.
- Treat executor recommendations as evidence for audit, not architectural authority.
- Preserve the authority model in `.aios/governance/authority.md`.
