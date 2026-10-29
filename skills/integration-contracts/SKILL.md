---
name: integration-contracts
description: Analyze and safely change APIs, webhooks, queues, events, protocols, and third-party service boundaries. Use when a task can change messages, compatibility, delivery semantics, or an integration's failure behavior.
---

# Integration and contract engineering

Use this capability for a boundary between independently deployable, owned, or
versioned components. It applies to internal APIs as well as third parties. It
does not authorize a new provider, protocol, public API, or data-sharing
purpose; escalate those decisions to the Planner/Business Owner.

Do not select it for a private, local implementation detail with no externally
consumed or independently owned boundary; use `impact-analysis` only when the
shared-surface inventory is the actual concern.

## Procedure

1. Map the boundary from repository evidence: producer, consumer, owner,
   identity/authorization, data classification, schema or protocol version,
   synchronous/asynchronous transport, and source of truth. Inspect actual
   callers and representative failure handling rather than assuming a client
   library's defaults.
2. Write the contract that must remain true: request/event shape, required and
   optional fields, validation, status/error semantics, compatibility window,
   ordering, duplicate delivery, idempotency key or natural deduplication, and
   ownership of retries and dead-letter/reconciliation behavior. Mark each item
   `not applicable` only with a reason.
3. Model boundary failures before changing code: timeout, cancellation,
   partial success, retry storm, rate limit, unavailable dependency, malformed
   or stale payload, duplicate/out-of-order event, version skew, and lost or
   delayed acknowledgement. Put a control at the owning boundary; do not mask
   a failure by treating an unknown result as success.
4. Choose the smallest compatible evolution. Prefer additive fields and
   tolerant readers when a compatibility window exists. Coordinate a breaking
   change, consumer migration, rollout order, and recovery/reconciliation plan
   before implementation. Do not claim exactly-once delivery unless the whole
   boundary provides it and it was verified.
5. Verify at the boundary when feasible: valid and invalid messages, an
   unchanged consumer, authentication/authorization, timeout/retry behavior,
   repeated delivery, relevant ordering, persistence/readback, and observable
   errors. Use controlled fakes only for unavailable systems and label their
   limits; tests of one side alone are not contract proof.

## Handoff evidence

Return the boundary map, compatibility decision, failure cases exercised,
unchanged consumers considered, commands/environment, observed result, and
unverified external behavior. Pair with `data-integrity`, `security`,
`reliability-operations`, `performance`, or `release` when their distinct
risks are present.

## Stop conditions

Stop and escalate for an unknown boundary owner, unapproved external data
sharing, an incompatible consumer with no migration decision, ambiguous money
or durable-state semantics, unavailable credentials needed for a mandatory
check, or an unknown recovery path after a partial external effect.
