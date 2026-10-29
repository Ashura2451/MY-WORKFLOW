# Task Contract

> Human-readable planning schema for meaningful implementation work. The
> Planner renders these fields directly into the copyable Execution Packet.

## Required Fields

- Task ID
- Parent Objective
- Objective
- Rationale
- Expected Outcome
- Current Vision
- Current Architecture
- Repository Reality
- Architectural Decision
- Architectural Decision State
- Decision Rationale
- Confidence
- Assumptions
- Planner research findings, source/provenance, limitations, and unresolved
  questions
- Executor independent research questions and relevant alternatives
- Affected users, routes/screens, workflows, and backend operations, when
  applicable
- Included Scope
- Excluded Scope
- Included Paths and Excluded Paths, when the task can be bounded mechanically
- Functional Acceptance Criteria
- Architectural Acceptance Criteria
- Operational Acceptance Criteria
- Acceptance dimensions and criterion-level proof requirements, when material
- Constraints
- Risk
- Impact
- Blast Radius
- Uncertainty
- Irreversibility
- Autonomy Level
- Required Capabilities
- Validation Requirements
- Escalation Conditions
- Expected Result
- Specified Behavior / Intended Operation
- Discovered Behavior and Affected Consumers
- Coverage Reconciliation and Explicit Omissions
- Verification Boundary and Source Revision

## Adaptive Reasoning Record

For meaningful work, the Planner records these fields when applicable rather
than treating them as a universal checklist:

- Problem Statement and Do-Nothing Consequence
- Epistemic Notes and Applicability Classification
- Requirements by dimension
- Alternatives Considered and Decision Criteria
- Research Questions, Business Decisions, and Unresolved Blockers
- Failure Modes
- Implementation Strategy and Rollout/Rollback Strategy

An explicit `not applicable` classification is valid. An empty field without
that classification is an evidence gap, not permission to invent an answer.

For material work, the Planner must reconcile what was specified with what
repository or domain research discovers and what can later be observed. A
material discovered behavior, affected consumer, state, permission boundary,
or failure path may be excluded only with an explicit `not applicable`,
approved exclusion, or recorded disposition. Silent omission is a coverage
gap, not a scope decision.

## Architectural Decision State

Where architectural uncertainty matters, the Task Contract records one of:

- `Decided`: a ratified architectural decision exists, or no load-bearing decision is required.
- `Assumed`: progress is permitted on an explicit Assumed decision.
- `Unknown`: a load-bearing decision is missing.
- `Conflicted`: competing or rejected decisions block implementation.

These states map to `contracts/architectural_decision_contract.md`:

| Task Contract state | Decision Contract status             |
| ------------------- | ------------------------------------ |
| Decided             | Ratified, or no decision required    |
| Assumed             | Assumed                              |
| Unknown             | Proposed, Superseded, or missing     |
| Conflicted          | Rejected, or contradictory decisions |

Load-bearing `Unknown` or `Conflicted` states must stop implementation and route to architecture.

## Bounded Truth Maintenance

Truth-maintenance instructions are optional Task Contract data and are carried
to the Executor in the existing Execution Packet along with the architectural
decision state, authorization declaration, and decision rationale. Each
instruction names one canonical target and its intended update, evidence,
uncertainty to preserve, and validation. A single bounded task may contain
multiple instructions when it must update more than one authorized target.

The narrow `truth-sync` work kind may establish `.aios/repo_truth.md` while
ordinary work is blocked by Stale or Unknown truth. Its approved paths are
limited to `.aios/repo_truth.md` and, when authorized, `.aios/architecture.md`;
it never uses this exception to update `.aios/vision.md`. An architecture
target requires a `Decided` state, explicit architecture authorization, a
named ratified decision, and its rationale. Missing instructions, unapproved
paths, or a missing architecture decision block execution. The operator's
metadata-only `sync-repo-truth` command is not semantic inspection or
architecture authorization.

The Task Contract is a reasoning checklist, not a second runtime or authority
system. The Planner may omit fields that are explicitly not applicable.
The research pass itself is never inapplicable: every task carries a focused
Planner research summary and enough direction for the Executor's independent
pass. The depth and packet detail remain proportional.

## Rules

Acceptance is adaptive and dimension-specific. A small documentation change
does not need browser or release acceptance; material UI, security, migration,
shared-component, integration/contract, reliability/recovery, AI-product,
domain, performance, and operational work must name the relevant proof
dimensions and stopping conditions. The Executor reports the evidence; the
Planner audits it, and Business Owner approval remains explicit.
Material frontend criteria identify affected roles, screens, user journeys,
interactions, expected outcome, and observable evidence. Backend criteria
derive from applicable contracts, business rules, persistence, authorization,
and failure behavior; test counts and HTTP status codes alone are not outcome
proof.

- A Task Contract must distinguish facts from assumptions.
- A Task Contract must distinguish `specified`, `discovered`, and `observed`
  behavior. A material discrepancy between them requires a disposition,
  owner, and evidence requirement before acceptance.
- Scope must be bounded enough to implement, validate, audit, and reverse.
- Risk determines autonomy and validation strength.
- The Planner renders the Execution Packet from this contract.
- The Planner uses actual capability paths only when supplied installation or
  profile evidence establishes them; otherwise it labels paths `EXPECTED` or
  `UNRESOLVED`. The Executor resolves selected capability names from actual
  local or manually supplied context and reports the result.
- Every selected capability records why it was selected, its resolved local
  path or `MISSING` state, the procedure or decision it changed, and the
  resulting evidence or limitation. A skill name alone is not application.
- A typed material-UI objective routes through the canonical `design`
  capability; routing must not depend on objective keyword matching.
- API, webhook, queue, event, protocol, or third-party boundary work routes
  through `integration-contracts`; availability, recovery, observability, or
  background-work reliability routes through `reliability-operations`; model,
  retrieval, tool-use, evaluation, or probabilistic automation routes through
  `ai-systems` when applicable.
- Adapters and provider-specific entrypoints must not redefine business or architectural authority.
- Semantic scope requires a recorded assessment and supporting evidence;
  explicit included/excluded paths are checked against the result's declared
  changed-file paths.
- Critical-risk execution requires an explicit task-bound Human Approval record
  matching the objective fingerprint. The record is approval evidence, not a
  cryptographic identity assertion.
