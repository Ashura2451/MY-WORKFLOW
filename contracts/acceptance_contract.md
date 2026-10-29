# Acceptance Contract

This contract defines the smallest common language for completion proof. It
does not replace Planner judgment or Business Owner approval.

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

## Completion states

Keep these states distinct:

`IMPLEMENTED`, `LOCALLY TESTED`, `FUNCTIONALLY ACCEPTED`, `VISUALLY ACCEPTED`,
`BUSINESS OWNER APPROVED`, `RELEASE CANDIDATE READY`, `STAGING DEPLOYED`,
`STAGING VERIFIED`, `PRODUCTION READY`, and `PRODUCTION DEPLOYED`.

Do not infer a later state from an earlier one. Aggregate test counts never
replace criterion-level evidence.
