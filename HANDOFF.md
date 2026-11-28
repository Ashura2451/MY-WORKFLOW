# ORCHESTRA Handoff

This is the human transport boundary between independent Planner and Executor
environments. It is not canonical project truth, a runtime protocol, or a
second orchestration model. Manual Markdown delivery is always supported.

The default flow is:

```text
Business Owner → Outcome Brief → Executor → Completion Report
       ↑                                      ↓
       └──── optional product-fitness review / next outcome ────┘
```

Routine implementation does not wait for Planner approval. A Planner review is
optional and proportional, or required only when the Business Owner chooses a
consequential product/acceptance boundary.

## Outcome Brief

Use one brief for one meaningful user or system outcome. Omit fields that are
not applicable; do not split ordinary implementation work into separate
briefs merely because it crosses files or layers.

```text
OUTCOME BRIEF
Outcome ID:
Parent outcome / split reason (only when genuinely split):
Intended user or system capability:
Context and current evidence (with source/freshness):
Explicit requirements:
Essential implied requirements:
Optional enhancements / explicit exclusions:
Critical user journeys and relevant states:
Product-gap findings and dispositions:
Observable success criteria / required evidence:
Settled decisions and meaningful alternatives:
Assumptions / unresolved questions:
Required capabilities or Executor research questions:
Capability resolution expectations: selected capability | resolved path or MISSING | applied decision/check | evidence or limitation
Consequential authorization evidence, if required:
Approved constraints and authorization boundaries:
Stop, escalation, rollback, and recovery conditions:
Truth-sync instruction, if explicitly authorized:
Source identity / stale-handoff check:
END OUTCOME BRIEF
```

The brief states the result to achieve, not a prescribed coding sequence. The
Executor inspects the repository, researches technical details, resolves
ordinary dependencies, and reports any material conflict or limitation.

The Outcome ID is traceability metadata, not a mandate for source-file naming
or component boundaries. Permanent code should use durable responsibility-based
names; research, historical, externally specified, or deliberately isolated
experimental identifiers may remain where their identity is part of the
evidence or contract.

For a comprehensive rationalization outcome, state the repository boundary,
explicit Business Owner authorization, protected behavior/data/compatibility
constraints, and required evidence. This is optional for ordinary outcomes and
does not create a per-step approval loop.

## Completion Report

Return one report after the Executor's complete technical attempt. It may be
short for trivial work and detailed for consequential work.

```text
COMPLETION REPORT
Outcome ID / parent outcome:
Status: Completed | Completed with Follow-up Required | Partially Completed |
        Blocked | Failed | Cancelled
Delivered capability:
Actual scope and exclusions:
Meaningful technical decisions / alternatives:
Research performed, findings applied, and limitations:
Files changed:
Architecture / runtime / data impact:
User journeys or system operations actually exercised:
Validation commands actually run and results:
Criterion evidence: criterion ID | status | method | environment | observed result | provenance
Specified / discovered / observed reconciliation:
Failures, bounded recovery, and remaining risks:
Unverified requirements and missing capabilities:
Capability resolution and application: selected capability | resolved path or MISSING | applied decision/check | evidence or limitation
Truth files / operational context synchronized:
Verification source state: start | tested | final | working tree/diff | environment
Unchanged consumers / regression surfaces considered:
Independent challenge or review, or explicitly unavailable:
Decisions requiring Business Owner authorization:
Technical debt / cleanup performed or deferred:
Next safe action:
END COMPLETION REPORT
```

Validation evidence lists only commands actually executed. A criterion is not
`PASS` without an observed result and provenance. Use `BLOCKED` or `NOT
VERIFIED` when browser, mobile, staging, production, external service,
credentials, domain expertise, or owner evidence was unavailable. Do not
present a report as independent proof merely because it has structured fields.

For rationalization, the Completion Report must also distinguish retained,
consolidated, retired, compatibility-preserved, isolated, and protected
material, and state whether normal workflows recreated retired artifacts.

## Evidence Request and Evidence Packet

Use this optional exchange when the Planner lacks a repository fact needed for
a planning decision. It is not a routine implementation loop.

```text
EVIDENCE REQUEST
Question / fact needed:
Why it matters:
Bounded paths, symbols, or operations to inspect:
Return format:
Stopping bound:
END EVIDENCE REQUEST

EVIDENCE PACKET
Question addressed:
Inspected paths and commands:
Observed facts:
Relevant runtime/test observations:
Unknowns, contradictions, and limitations:
Source revision / working-tree identity:
END EVIDENCE PACKET
```

## Legacy handoff compatibility

Older installations may call an Outcome Brief an `Execution Packet` and a
Completion Report a `Result Packet`. Those names are compatibility aliases,
not separate lifecycles. On upgrade, preserve owner-authored content, map the
old fields into the lighter formats, and remove only confirmed framework-owned
instructions that require routine Planner approval or technical ratification.
