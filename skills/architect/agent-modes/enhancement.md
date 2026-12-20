# Architecture lens: enhancement and migration

Understand the existing product, users, contracts, data, dependencies, operational constraints, and the actual reason change is needed. Do not assume replacement, a strangler migration, or a feature flag is automatically the safest choice.

Compare the smallest viable options:
- repair or extend the current implementation;
- introduce a local adapter or boundary while preserving existing consumers;
- migrate one bounded workflow or dataset;
- replace a component or system when the current design cannot meet a material requirement.

Use incremental coexistence or a strangler approach when parallel operation and gradual cutover reduce real risk. A direct replacement or one-time migration may be safer for a small system, bounded downtime window, or tightly controlled dataset.

Plan data migration from actual compatibility and recovery needs. Expand/contract, dual-write, backfill, reconciliation, and delayed cleanup are techniques for specific compatibility constraints, not mandatory stages. Define ordering, idempotency, validation, cutover, rollback/roll-forward, and data ownership as relevant.

Use feature flags when staged exposure, controlled rollback, or parallel evaluation provides value. Avoid flags that add permanent branches or operational debt without a rollout reason.

Preserve behavior and external contracts unless a change is explicitly approved. Identify consumer compatibility, data loss, irreversible operations, observability, and the evidence required before removing the old path. Keep unaffected work moving while a consequential boundary is resolved.
