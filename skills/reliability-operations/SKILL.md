---
name: reliability-operations
description: Engineer observable, recoverable behavior for services, workers, and operationally important workflows. Use when availability, degradation, incident recovery, capacity, background processing, or operational evidence is materially affected.
---

# Reliability and operations engineering

This capability makes service behavior diagnosable and recoverable at a
proportionate level. It is not a mandate for a particular cloud, monitoring
vendor, SLO, or production access.

Do not select it for an isolated deterministic defect, a one-off benchmark, or
release promotion alone: use `debug`, `performance`, or `release` respectively
unless the task also changes ongoing failure detection or recovery behavior.

## Procedure

1. Identify the operation, users or dependent systems, critical path, owner,
   dependencies, durable state, and consequence of delay, loss, duplication,
   or wrong output. Establish the relevant service expectation (availability,
   latency, freshness, recovery time, or throughput) or state that it is not
   defined.
2. Trace failure and recovery behavior across the operation: dependency loss,
   bad configuration, resource exhaustion, worker crash/restart, poison work,
   backlog, partial completion, and degraded-but-safe operation. Specify who
   detects it, what is safe to retry, what must be reconciled, and when a human
   must intervene.
3. Ensure proportionate observability at the owning boundary: actionable
   error/context without secrets, health/readiness semantics where relevant,
   meaningful metrics or state inspection, correlation information for a
   multi-step operation, and alert/runbook references if the project operates
   them. Avoid logging sensitive payloads or adding noisy, unactionable data.
4. Make the recovery path executable: startup/retry behavior, idempotent or
   reconciled reprocessing, safe degradation, capacity/backpressure controls,
   and rollback/roll-forward interaction. Do not announce resilience based on
   a library option that has not been configured and exercised.
5. Verify the highest-consequence credible failure in a safe environment, or
   explain why it cannot be simulated. Confirm detection, user/system-visible
   behavior, recovery, persistent-state integrity, and evidence after restart
   where applicable. Separate local fault injection from staging/production
   evidence.

## Handoff evidence

Report the operation/failure map, expected signal and recovery owner, checks
actually performed, observed recovery/degradation, capacity assumptions, and
missing signals or runbook gaps. Select `release` for promotion and rollback,
`data-integrity` for durable correctness, and `integration-contracts` for
cross-boundary delivery semantics.

## Stop conditions

Stop for an unknown recovery owner, an operation whose safe failure mode is
unknown, a requested availability claim without evidence, a production-only
test that lacks approval, or a required operational control that cannot be
accessed in the current environment.
