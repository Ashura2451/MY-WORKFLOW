# Completion Report Contract

This file retains the historical `result_contract.md` path for compatible
installations. The active report is the proportional Completion Report in
[HANDOFF.md](../HANDOFF.md). It is human-readable evidence, not a machine
protocol and not a mandatory Planner approval gate.

## Status values

- `Completed`
- `Completed with Follow-up Required`
- `Partially Completed`
- `Blocked`
- `Failed`
- `Cancelled`

## Required report content

The Executor reports only what it actually did and observed:

- outcome identity, status, delivered capability, actual scope, and files
  changed;
- material technical decisions, alternatives, architecture/runtime/data
  impact, and task-related cleanup;
- independent research, sources/paths, findings applied, limitations, and
  unresolved questions;
- user journeys or system operations actually exercised;
- commands actually executed, results, failures, bounded recovery, risks,
  unknowns, and missing capabilities;
- updates to local truth or operational context, if authorized;
- source-state identity: starting revision, state tested, final reviewed state,
  working-tree/diff identity, and environment;
- specified/discovered/observed reconciliation and unchanged consumers or
  regression surfaces considered;
- next safe action and decisions requiring Business Owner authorization.

Outcome identity is traceability metadata for the report. It does not imply
that permanent source files, tests, or components should carry the same
identifier.

## Criterion evidence

For material outcomes, each mandatory criterion has a stable ID and a record:

```text
criterion_id | PASS | FAIL | BLOCKED | SKIPPED | NOT VERIFIED
method:
environment:
observed result:
provenance / reviewer relationship:
```

`PASS` requires an observed result and provenance. A command, test count,
successful HTTP response, mock, screenshot, or report structure alone does not
prove the intended user or business outcome. Simulated evidence cannot be
reported as live functional, experience, operational, or owner proof. A missing
browser, runtime, credential, external service, domain expert, or owner check
keeps the affected criterion `BLOCKED` or `NOT VERIFIED`.

## Coverage reconciliation

For a meaningful outcome, compare:

| View | Required contents |
| --- | --- |
| `SPECIFIED` | brief, approved truth, decisions, and success criteria |
| `DISCOVERED` | repository/domain inventory, roles, states, consumers, and failure paths |
| `OBSERVED` | executed checks, runtime/rendered observation, and review evidence |

Classify each material discrepancy as specified-but-not-implemented,
implemented-but-not-verified, discovered-but-omitted, simulated-only,
unauthorized, contradicted by reality, or uncovered affected behavior. Give it
an explicit disposition; `No evidence` is not the same claim as `No behavior`.

## Research and independence

The report distinguishes Planner context from Executor investigation and states
how findings changed the implementation or design. A list of URLs is not
research evidence. A same-model or same-thread self-review is not independent;
name the independent reviewer or say that the challenge was unavailable.

The report is a factual technical delivery record. Routine completion does not
need Planner ratification. A separately requested product-fitness review may
use the report to identify gaps, acceptance advice, or the next outcome.

## Proportionality

Trivial work may use a short report with the objective, files, checks, result,
and limitation. Consequential work expands the evidence to the dimensions that
can affect its outcome: implementation, engineering, functional, experience,
security, operational, data integrity, performance, or Business Owner approval.
Do not create a duplicate evidence archive unless a regulatory, security,
migration, release, operational, or similarly material boundary justifies it.
