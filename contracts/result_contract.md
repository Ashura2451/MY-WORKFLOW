# Result Contract

> Canonical successor to the v1 implementation report schema.

Every executor result must be structured enough for audit without reopening the whole repository.

This is a human-readable Result Packet schema. It is the authority for the
fields the Planner needs from an Executor; it is not a machine protocol and
does not require preprocessing.

## Required Fields

- Task ID
- Status
- Summary
- Actual Scope
- Files Changed
- Architecture Impact
- Runtime Impact
- Research Performed, including sources/paths, observations, versions or
  context, and limitations
- Findings Applied to Design/Implementation Decisions
- Alternatives and Tradeoffs, when material
- Affected Screens, Interactions, Workflows, and Backend Operations Validated,
  when applicable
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
- Scope Assessment, source, and supporting evidence when scope is semantic
- Learning: assumptions proven or disproven, truth/architecture implications,
  debt changes, and bounded follow-up actions
- Unresolved Research Questions and Source Limitations
- Specified / Discovered / Observed Coverage Reconciliation
- Verification Source State: Starting Revision, State Under Test, Final Reviewed State, Working Tree / Diff Identity, and Environment
- Unchanged Consumers and Regression Surfaces Considered
- Independent Challenge: Reviewer Identity or Relationship, or Explicitly Unavailable
- Capability Resolution and Application: selected/added capability, local path
  or `MISSING`, decision/check changed, and evidence or limitation

## Status Values

- Completed
- Completed with Follow-up Required
- Partially Completed
- Blocked
- Failed
- Cancelled

## Evidence Rules

For material work, `acceptance_evidence` is a criterion-level matrix. Each
record names a stable criterion, state (`PASS`, `FAIL`, `BLOCKED`, `SKIPPED`,
or `NOT VERIFIED`), method, environment, observed result, and provenance.
Aggregate test counts do not satisfy a required workflow. Simulated evidence
must remain labeled as simulated and cannot be reported as live functional,
experience, operational, or Business Owner proof. A missing or blocked
mandatory criterion prevents full acceptance.

For material work, the Result Packet must preserve the specified/discovered/
observed reconciliation and every material discrepancy's disposition. It must
also identify the verification source state: starting revision, state actually
tested, final reviewed state, working-tree or diff identity, and environment.
Later changes invalidate affected evidence until the relevant checks are
rerun. A commit hash identifies a revision; it does not authenticate a person,
tool, or review. A same-model self-review must not be reported as an
independent challenge. If an independent challenge was unavailable, say so.

The research report must distinguish Planner findings from the Executor's
independent investigation and show how relevant findings affected the selected
approach. A claim that research occurred or a URL list without decision evidence
is insufficient. Material UI and backend criteria require outcome evidence
from the affected experience or operation; if the necessary environment or
source is unavailable, state the limitation and keep the affected criterion
blocked or not verified.

- Completed results must contain substantive Actual Scope, Validation Evidence,
  and AIOS Handoff content.
- Files Changed is required for implementation/documentation work unless task
  semantics explicitly allow a no-code result.
- Risks and Unknowns must either list real issues or explicitly state none
  identified; empty lists are not enough for completed work.
- Validation evidence must list only commands actually executed.
- Evidence from an earlier revision or pre-change working tree is not evidence
  for later changed content unless the affected validation was rerun.
- Each validation record must identify the executed command, a positive result
  (or successful exit code), `observed: true`, and an `observed_by` or
  `evidence_origin` source. String values such as `"false"` do not count as
  observed. Recognized sources are classified separately as executor-reported,
  control-plane-observed, independently re-run, independent-review, or
  reference simulation; a provenance label describes a claim and does not
  authenticate it.
- Audit checks Result Contract task identity against the Task Contract ID.
- Explicit included and excluded paths are evaluated against declared changed
  paths. Semantic scope needs an assessment, supporting evidence, and a
  recognized source; missing or unsupported evidence cannot pass.
- Failed or skipped validation must be explicit.
- Unknowns are acceptable; hidden assumptions are not.
- Technical debt must be classified as None, Intentional, Transitional, Accidental, or Unknown.
- Recommendations are evidence for audit, not final architectural decisions.
