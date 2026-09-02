---
name: test
description: Create or improve tests that protect behavior and catch regressions. Use after implementation or bug-fix work when validation needs stronger evidence.
---

# Test

Use this skill to focus on the behavior that changed and to guard against regressions.

## What to inspect

- changed code and related modules
- existing tests in the repo
- acceptance criteria and current risk level

## Procedure

1. Determine whether the repository already has the right test stack.
2. Choose the minimal test that proves the changed behavior.
3. Add coverage for the relevant contract, bug, or risk condition.
4. Run the repo’s actual tests and record referenceable evidence.
5. If a fix is needed, keep the regression test with the fix.

## Guardrails

- Do not prescribe a universal test framework.
- Prefer behavior-focused tests over mock-heavy tests.
- Do not reduce testing to a broad, slow suite when a targeted regression test is enough.

## Depth guidance

- Prototype: none or light self-check
- Alpha: targeted checks
- Beta: regression coverage for normal feature work
- GA: broader protection and explicit review evidence
