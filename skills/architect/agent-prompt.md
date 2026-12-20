# Architecture decision record writing guide

Use this guide only when a durable decision record is justified. The Planner writes from the Outcome Brief, canonical project truth, supplied repository evidence, and research actually performed.

## Principles

- Use the project's existing decision-record location, naming, and format when available.
- Otherwise prefer one concise Markdown record. Do not create a numbered spec lifecycle, directory/umbrella structure, supporting rationale file, or scope entry unless the project already uses it or the decision genuinely requires that organization.
- Omit non-applicable sections. The optional spec template is a starting point, not a mandatory schema.
- Do not invent repository facts, approval, measurements, citations, or test results.
- Record who owns the decision. A Planner recommendation is not Business Owner approval.
- Record assumptions and the exact operation they constrain. Do not label an unresolved assumption as accepted.
- Preserve existing curated records. A new record does not silently supersede an older approved decision.
- The Executor owns implementation details and repository validation. Do not turn the record into a list of Planner-approved coding steps.

## Suggested structure

```markdown
# <Decision>

**Status:** <only if the project uses a status convention>
**Decision owner:** <role/person>
**Scope:** <systems, product area, and exclusions>

## Outcome and constraints
<What must be true, who is affected, and which constraints already apply.>

## Evidence
<Observed or supplied facts, sources actually inspected, assumptions, and gaps.>

## Alternatives
<Only meaningful alternatives, including the current approach or simplest baseline.>

## Decision
<Approved decision or recommendation, authority, and rationale.>

## Consequences and safeguards
<Trade-offs, compatibility, security, operational burden, recovery, and verification.>

## Open questions
<Only unresolved owner decisions or missing evidence, with the affected operation.>
```

## Final check

Ensure the recommendation follows from the evidence, no owner decision is presented as approved without evidence, and the Executor can implement the authorized outcome without routine Planner permission.
