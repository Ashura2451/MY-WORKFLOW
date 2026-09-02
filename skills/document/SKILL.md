---
name: document
description: Produce the documentation that matches actual repo changes: changelog, release note, summary, or implementation report. Use when the work is complete and needs to be communicated clearly.
---

# Document

This skill creates repository-appropriate documentation from actual changes rather than generic templates.

## When to run

- after a feature or fix is validated
- when scope or architecture changed materially
- when a release or handoff needs a summary
- when a postmortem or implementation report is necessary

## Prefer outputs that match the real change

- changelog entry
- release note
- implementation summary
- PR summary
- postmortem or remediation note

## Procedure

1. Read the actual diff or code changes.
2. Summarize what changed, why, and what validation proved it.
3. Note any unresolved risks or decisions required.
4. Keep the document brief and factual.

## Guardrails

- Do not generate documentation for every tiny patch.
- Do not document speculative future behavior.
- Do not replace the canonical truth files with prose.
