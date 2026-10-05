# Result Contract

> Canonical successor to the v1 implementation report schema.

Every executor result must be structured enough for audit without reopening the whole repository.

The executable Result Contract lives in `aios_control/contracts.py`. This
machine-facing contract is the authority for executor results.

## Required Fields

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

## Status Values

- Completed
- Completed with Follow-up Required
- Partially Completed
- Blocked
- Failed
- Cancelled

## Evidence Rules

- Completed results must contain substantive Actual Scope, Validation Evidence,
  and AIOS Handoff content.
- Files Changed is required for implementation/documentation work unless task
  semantics explicitly allow a no-code result.
- Risks and Unknowns must either list real issues or explicitly state none
  identified; empty lists are not enough for completed work.
- Validation evidence must list only commands actually executed.
- Each validation record must include `observed: true` and an `observed_by` provenance value from `reference-simulation`, `control-plane`, or `executor`; an executor assertion without provenance does not count as observed evidence.
- Failed or skipped validation must be explicit.
- Unknowns are acceptable; hidden assumptions are not.
- Technical debt must be classified as None, Intentional, Transitional, Accidental, or Unknown.
- Recommendations are evidence for audit, not final architectural decisions.
