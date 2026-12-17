# Architectural Decision Contract

Persistent architectural decisions use this contract.

## Fields

- Decision
- Context
- Options Considered
- Selected Approach
- Rationale
- Tradeoffs
- Consequences
- Confidence
- Assumptions
- Acceptance Criteria
- Status

## Decision authority

ORCHESTRA's default operating roles are Business Owner, Planner, and Executor.
The Planner may perform architecture analysis and recommend a decision; the
Executor may choose ordinary, reversible implementation details within the
approved outcome and existing project boundaries. A consequential
architectural decision belongs to the Business Owner or an authority the
Business Owner has explicitly delegated under the consumer project's
governance.

An independent reviewer supplies challenge and evidence, not decision
authority. 'Architect' may describe a specialist capability or the Planner's
work, but it is not a separate universal approval role. 'Auditor' is not a
standing ORCHESTRA authority. A consumer may define additional roles and
delegations in its own governance, but this contract does not invent them.

## Status values

- **Proposed**: a recommendation awaiting the responsible authority's decision.
- **Assumed**: an explicitly bounded, unresolved assumption under which
  authorized reversible work may proceed.
- **Ratified**: the responsible authority has actually approved the decision.
- **Superseded**: a later authorized decision replaces it.
- **Rejected**: the responsible authority declined it.

## Rules

- An Assumed decision permits only the bounded work explicitly authorized by
  the Outcome Brief or applicable project governance, where the risk is
  acceptable. It is not approval and cannot support a full acceptance claim
  while the load-bearing uncertainty remains unresolved.
- Record who made a consequential decision and the evidence of that authority
  using the consumer project's normal decision-record practice. A document,
  status label, AI-generated statement, or independent review does not itself
  grant or prove approval.
- Keep uncertainty and rejected alternatives explicit until the responsible
  authority resolves them.
- Executor reports may recommend decisions, but do not ratify consequential
  architecture on behalf of the Business Owner.
