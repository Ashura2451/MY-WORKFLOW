---
name: data-integrity
description: Protect data invariants and recovery when changing schemas, persistence, transactions, ledgers, migrations, imports, or durable workflows.
---

# Data integrity capability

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
