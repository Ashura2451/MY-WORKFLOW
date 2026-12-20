---
name: data-integrity
description: Protect data invariants and recovery when changing schemas, persistence, transactions, ledgers, migrations, imports, or durable workflows.
---

# Data integrity capability

## Read-only status inspection

A bounded request to inspect migration history/status is not a migration or data
change. Use the project's existing read-only status command or query, identify
the target environment/database, report the exact command and observed result,
and make no writes or schema changes. Do not apply pending migrations, repair
records, create backups, or expand the request into a full integrity audit.
Distinguish repository migration inventory from the target database's applied
migration history; check that the status command is genuinely read-only for
the installed tool and configured environment. Do not equate local tests,
release packaging, and hosted schema state. Load the full procedure below
only when the task actually changes or repairs schemas, persisted data,
transactions, imports, or durable workflows, or when the read-only result
reveals a problem requiring such work. Escalate before any
mutation that is outside the authorized outcome.

## Procedure

1. Establish the current data owner, source of truth, business invariants,
   identity keys, authorization boundary, lifecycle/retention rules, and
   compatibility window from repository evidence. State which operation owns
   each invariant; a database constraint alone may not express the business
   rule.
2. Map the transition: old and new schema or representation, readers and
   writers, deployment order, existing-data treatment, derived data/indexes,
   external consumers, and a return-to-safe-state plan. Prefer expand →
   backfill → verify → switch reads/writes → contract when it materially
   reduces risk. Do not remove a compatibility path before every known reader
   has moved or the window is explicitly closed.
3. Define behavior for duplicates, retries, concurrent or stale writes,
   partial failure, invalid records, backfills, replay/reprocessing, and
   rollback. For money or ledgers, preserve precision, balancing,
   reconciliation, and immutable audit provenance. Do not claim transactions,
   atomicity, or exactly-once effects beyond the actual persistence boundary.
4. Make destructive work recoverable before it runs: bounded target selection,
   precondition/row-count or checksum checks, backup/restore feasibility,
   pause/cutover point, and a decision rule for stopping. A script is not a
   rollback plan without a known pre-state and a tested recovery procedure.
5. Verify representative legacy and new data, invalid input, duplicate/retry,
   concurrency where material, persistence after refresh/restart, authorization,
   migration counts/reconciliation, and recovery at the boundary most likely
   to fail. Keep fixtures isolated from customer data and distinguish simulated
   migration evidence from a real environment.
6. Return the invariant/transition map, execution order, integrity and
   recovery evidence separately from ordinary unit-test counts, and every
   unexercised destructive or production condition.

## Stop conditions

Stop for missing ownership, destructive or irreversible data operations,
unknown rollback, or a schema/behavior conflict with canonical architecture.
