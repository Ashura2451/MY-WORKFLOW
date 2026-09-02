# Result Contract

> Canonical successor to the v1 implementation report schema.

Every executor result must be structured enough for audit without reopening the whole repository.

The executable Result Contract lives in `aios_control/contracts.py`. Root `implementation_report_schema.md` is a compatibility pointer to this document, not a parallel schema.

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

- Validation evidence must list only commands actually executed.
- Failed or skipped validation must be explicit.
- Unknowns are acceptable; hidden assumptions are not.
- Technical debt must be classified as None, Intentional, Transitional, Accidental, or Unknown.
- Recommendations are evidence for audit, not final architectural decisions.

