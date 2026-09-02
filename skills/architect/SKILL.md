---
name: architect
description: Resolve load-bearing architectural uncertainty by creating a clear decision artifact, rationale, and acceptance criteria. Use when the design choice is unknown, conflicted, or materially important.
---

# Architect

Use this skill when a consequential technical choice is unresolved or when implementation would otherwise invent hidden design assumptions.

## Trigger

Route here when:

- a load-bearing decision is `Unknown` or `Conflicted`
- scope or implementation depends on a missing design rule
- architecture is insufficient to proceed safely
- a technical risk requires a deliberate choice

## Required behavior

1. Read the objective, scope, current truth artifacts, and any relevant repo context.
2. Identify the missing decision and its consequences.
3. Decide on the simplest valid option that keeps the system coherent.
4. Write a persistent decision artifact in `.aios/decisions/` or the repo’s approved decision format.
5. Record the decision status, rationale, and the constraints it imposes on development.
6. Specify enough detail for development to continue without re-opening the same question.

## Decision record contents

- decision title
- context and tradeoff
- chosen option
- alternatives considered
- consequences and risks
- acceptance criteria
- owner and status

## Guardrails

- Architectural decisions are persistent artifacts, not chat-only opinions.
- The decision must not become a second source of canonical truth.
- Development must stop if the decision remains unresolved.
- Do not allow an executor to silently make the architecture decision during implementation.

## Success condition

The repo has a clear, durable decision that can be referenced by the next task contract without ambiguity.
