---
name: data-integrity
description: Protect data invariants and recovery when changing schemas, persistence, transactions, ledgers, migrations, imports, or durable workflows.
---

# Data integrity capability

## Procedure

1. Establish the current data owner, invariants, identity keys, authorization
   boundary, compatibility window, and source of truth from repository
   evidence.
2. Define behavior for duplicates, retries, concurrent or stale writes,
   partial failure, invalid records, backfills, and rollback. For monetary or
   ledger data, preserve precision, reconciliation, and audit provenance.
3. Prefer an additive or staged migration when it materially reduces risk.
   Do not invent rollback commands or claim recoverability without a tested
   procedure and known pre-migration state.
4. Verify representative existing data, persistence after refresh/restart,
   authorization, idempotency, and recovery at the boundary most likely to
   fail. Keep fixtures isolated from customer data.
5. Return migration and recovery evidence separately from ordinary unit-test
   counts, including what was not exercised.

## Stop conditions

Stop for missing ownership, destructive or irreversible data operations,
unknown rollback, or a schema/behavior conflict with canonical architecture.
