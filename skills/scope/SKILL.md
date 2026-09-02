---
name: scope
description: Turn a business objective into a bounded, reviewable scope with clear included and excluded work. Use when starting a task, clarifying requirements, or updating the active objective.
---

# Scope

Use this skill to turn an objective into a manageable slice of work without creating a second source of architectural truth.

## Goal

Create or refresh the current scope for the active objective:

- objective statement
- included scope
- excluded scope
- acceptance criteria
- risk and uncertainty notes
- dependencies or assumptions

## Procedure

1. Read the active objective and the canonical truth files: `.aios/vision.md`, `.aios/architecture.md`, and `.aios/repo_truth.md`.
2. Decide what is in scope and what is explicitly out of scope.
3. Record only the needed facts for this objective; do not add roadmap-level detail unless it materially affects the current work.
4. Mark assumptions, dependencies, and unknowns separately from facts.
5. Keep the scope updateable across sessions and attach it to the active objective.

## What to produce

- concise objective summary
- included scope list
- excluded scope list
- acceptance criteria
- dependencies and assumptions
- decision points that still need architecture review

## Guardrails

- Scope is subordinate to canonical truth.
- Do not rewrite vision or architecture as part of a scope update.
- If the work would force an architecture decision, route to `architect`.
- If the project is a prototype or a tiny task, keep the scope deliberately small and avoid GA-level ceremony.

## Workflow depth

Use the AIOS depth model:

- Prototype: tiny experiments and disposable work
- Alpha: narrow internal validation
- Beta: normal feature work with tests
- GA: critical or high-risk work with deeper verification

The depth is advisory and must never replace risk or governance gates.
