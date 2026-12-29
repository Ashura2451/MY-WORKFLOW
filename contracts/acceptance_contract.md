# Acceptance Contract

This contract defines the smallest common language for completion proof. It
does not create a mandatory Planner approval loop or replace Business Owner
approval where the owner retains that authority. The Executor uses it to
verify the approved outcome; an optional Planner product-fitness review may
use the resulting evidence for consequential boundaries.

## Outcome fit, not instruction compliance

Acceptance checks the approved outcome, not merely the completion of listed
implementation steps. For material behavioral changes, exercise a representative
user or system outcome and compare the observed result with the approved objective.
For trivial or non-behavioral work, verify the proportionate observable result
(for example, the intended document, configuration, or code change) without
inventing a user journey. Instructions, screenshots, test counts, and completed
checkboxes are evidence inputs, not substitutes for the intended result. If the
steps were followed but the material outcome is ineffective, incomplete,
confusing, or materially different from the objective, record the discrepancy
and keep the affected criterion failed or unverified. Do not silently rewrite
the objective or expand scope; resolve a genuine product-intent conflict with
the responsible authority.

## Acceptance dimensions

Use only dimensions that can affect the objective:

- **Implementation** — the approved change exists in the intended scope.
- **Engineering** — relevant static checks, tests, and integration contracts
  pass.
- **Functional** — users or callers can complete the intended workflow,
  including applicable API/message contracts, business rules and state
  transitions, persistence/readback, invalid actions, authorization, and
  recovery.
- **Experience** — the interface and interaction are understandable,
  accessible, responsive, and visually reviewed when the change is material.
- **Security** — trust boundaries, authorization, privacy, secrets, and data
  integrity remain protected.
- **Operational** — the correct environment, artifact, runtime behavior,
  health checks, configuration, and recovery evidence exist.
- **Business** — the Business Owner has explicitly approved a decision that is
  reserved to them. An AI-generated record is not authentication of approval.

Trivial work may use only implementation and engineering. A material UI task
normally adds functional and experience. Migrations add security/integrity and
operational considerations. Release work adds operational acceptance.

For material frontend work, criteria name affected roles, routes/screens,
journeys, interactions and relevant states, intended outcomes, and the
observable evidence needed; rendered behavior is reviewed when the environment
supports it. For backend work, derive criteria from the operation's actual contracts,
business invariants, validation/errors, data ownership and durable state,
caller and authorization boundaries, applicable transactions, concurrency,
retries/idempotency, integrations/queues/background work, partial failures,
migration/rollback safety, and recovery. State why a material dimension is not
applicable. A successful HTTP status, mock, build, unit-test count, or test
count alone does not demonstrate that a business operation succeeded.

## Systemic defect-resolution acceptance

For a reported defect, the observed symptom alone is not the full acceptance boundary when evidence establishes a shared cause. Derive criteria from the violated business/technical invariant, the confirmed affected defect class and necessary adjacent behavior. Evidence should cover the original reproduction, restoration at the governing boundary when applicable, representative affected consumers and high-consequence regressions. Separate proven reach from plausible but unverified exposure. Do not claim systemic resolution if a materially affected consumer remains broken, blocked or unverified; do not require exhaustive unrelated regression coverage for an isolated correction. Escalate consequential policy, contract, access or data changes through the existing authority model rather than silently changing acceptance expectations.

## Criterion evidence

Each required criterion has a stable `criterion_id` such as
`functional-1` and one or more evidence records containing:

- `status`: `PASS`, `FAIL`, `BLOCKED`, `SKIPPED`, or `NOT VERIFIED`;
- what was tested and how;
- environment, identity, viewport, or provider when relevant;
- observed result and limits;
- provenance: executor-reported, directly observed, independently reviewed,
  independently re-run, or simulated.

`PASS` without attributable provenance or an observed result is not proof.
Simulation may prove a control-plane fixture but cannot prove a live user,
experience, operational, or Business Owner outcome. A mandatory criterion that
is skipped, blocked, not verified, or missing evidence prevents full
acceptance.

When a criterion relies on a generated or packaged evidence artifact, verify
that each relied-on artifact exists, is non-empty, opens or decodes as its
claimed type, and contains the expected evidence. Inspect every screenshot
used for visual acceptance and confirm its route, state, viewport, and tested
source revision. For an archive, validate the archive and its expected entries,
then inspect the files relied on inside it. A capture count, file name, or
archive integrity check alone is not proof. Reuse evidence while its source
and relevant state remain unchanged.

## Coverage reconciliation

For material objectives, compare three views before reporting completion or
requesting a product-fitness review:

| View | Required contents |
|---|---|
| `SPECIFIED` | approved objective, architecture, requirements, and acceptance criteria |
| `DISCOVERED` | repository/domain inventory, affected consumers, roles, permissions, states, transitions, and relevant failure/recovery paths |
| `OBSERVED` | executed tests, direct runtime or rendered observation, review, and other attributable evidence |

Classify every material discrepancy as applicable, including:

- specified but not implemented;
- implemented but not verified;
- discovered but omitted;
- simulated only;
- unauthorized changed behavior;
- contradicted by repository or runtime reality;
- known affected behavior not covered by acceptance.

No material discrepancy may be silently treated as a pass. Give it an explicit
disposition, owner, and evidence requirement. `No evidence` is not the same
claim as `No behavior`; preserve that distinction in the acceptance matrix.

## Material UI design evidence and decision

For meaningful greenfield UI and material redevelopment, use the optional
design handoff in `HANDOFF.md`. The applicable evidence depends on the starting
point:

- Existing interface: a factual baseline for affected roles, routes/screens,
  journeys, reachable states, relevant viewport/device sizes, navigation
  paths, and existing design conventions. Screenshots are captured from the
  actual running interface when available, mapped to their route/state and
  source revision, and handled with synthetic data and appropriate redaction.
- Greenfield interface: users, roles, tasks, journeys, information architecture,
  content requirements, brand constraints, platform/device expectations,
  accessibility needs, and applicable interaction states. Do not require or
  invent before-build screenshots.

For a consequential new visual direction, substantial production implementation
must be based on an identifiable Design Proposal revision explicitly approved
by the Business Owner, or on a bounded design decision explicitly delegated by
the owner. Reuse of a current applicable approved direction and routine
corrections do not require repeated approval. Silence, an AI-generated record,
or an unrelated prior approval is not authorization.

For material UI acceptance, compare the actual implemented experience with
the applicable baseline and approved compositions using comparable affected
routes, roles, states, and viewports where the environment permits. Verify
that relied-on screenshots actually open and show the claimed source revision,
route/state, viewport, synthetic identity, and relevant visual content. A
screenshot set does not prove interactions or a completed user journey;
functional evidence remains separate. Fix material deviations before visual
acceptance, or obtain an explicit Business Owner decision accepting a bounded
deviation without weakening product behavior or protected invariants. Record
the disposition and unavailable captures honestly.

Keep these outcomes distinct: implementation, functional acceptance, visual
acceptance, and Business Owner approval. Planner review is not independent
when the same reasoning thread prepared the proposal; preserve that provenance.

## Completion states

Keep these states distinct:

`IMPLEMENTED`, `LOCALLY TESTED`, `FUNCTIONALLY ACCEPTED`, `VISUALLY ACCEPTED`,
`BUSINESS OWNER APPROVED`, `RELEASE CANDIDATE READY`, `STAGING DEPLOYED`,
`STAGING VERIFIED`, `PRODUCTION READY`, and `PRODUCTION DEPLOYED`.

Do not infer a later state from an earlier one. Aggregate test counts never
replace criterion-level evidence.
