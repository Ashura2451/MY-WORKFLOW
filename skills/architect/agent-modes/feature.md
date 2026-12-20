# Architecture lens: feature and domain behavior

Use only the dimensions that can change this feature's correctness, safety, or operating cost. This is a decision aid, not a universal specification or a reason to ask the owner each item.

- **Domain and ownership:** identify important entities, invariants, state transitions, sources of truth, and who may perform each action.
- **Data:** choose representation and persistence from relationships, queries, transaction boundaries, consistency, scale, and retention. Do not design tables or collections before understanding behavior.
- **Contracts:** define inputs, outputs, errors, compatibility, and versioning where other components or parties depend on them.
- **Identity and access:** inspect authentication, authorization, tenant/resource ownership, privilege transitions, and abuse cases when relevant. UI visibility is never a security boundary.
- **Concurrency and retries:** consider duplicate, replay, out-of-order, concurrent, and partial operations where they can occur. Use idempotency keys or deduplication where side effects and retry semantics require them, not as a ritual for every mutation.
- **Lists and public interfaces:** add pagination, filtering, quotas, rate limits, and input bounds when size, exposure, or abuse risk makes them necessary.
- **Audit and history:** preserve provenance for money, access changes, regulated events, or important disputes when the domain requires it. Do not log every mutation by default.
- **Deletion and retention:** choose hard delete, soft delete, archival, or retention according to recovery, legal, privacy, and query requirements.
- **Failure and recovery:** define retry, compensation, reconciliation, timeout, and manual intervention only for failure modes the workflow can encounter.
- **Verification:** state the user-visible or operational result and evidence needed to prove it. Generated tests are not executed evidence.

Recommend the least complex approach that satisfies actual invariants and the operating environment. Mark assumptions rather than turning them into product requirements.
