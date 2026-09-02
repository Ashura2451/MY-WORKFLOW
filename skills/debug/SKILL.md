---
name: debug
description: Find the root cause of a defect, fix it, add a regression check, and re-run validation. Use whenever implementation fails or a user-visible bug is discovered.
---

# Debug

Use this skill to follow a disciplined failure loop.

## Root-cause loop

1. Reproduce the failure or observe the defect.
2. Identify the root cause, not just the symptom.
3. Fix the underlying issue.
4. Add or update a regression test or validation check.
5. Re-run the relevant validations and confirm the fix.

## Guardrails

- Do not let a retry loop continue without evidence.
- Do not patch blindly or re-run the same command without a hypothesis.
- If the defect is architectural, route to `architect`.
- If the fix changes scope materially, re-open the task contract.

## Output

- root cause statement
- fix summary
- regression test or new validation
- re-check evidence
- remaining risk or follow-up
