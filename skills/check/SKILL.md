---
name: check
description: "Confirm a change before merge by verifying observable behavior against the spec and, when available, obtaining an independent review from a model or reviewer that did not write the change. Write findings to docs/reviews/ when required; never edit application code."
---





## What this skill does

Verification and review produce evidence for the Executor's Completion Report
and any optional product-fitness review; they do not by themselves ratify
business acceptance. For material work, map every mandatory
criterion to `PASS`, `FAIL`, `BLOCKED`, `SKIPPED`, or `NOT VERIFIED` with
method, environment, observed result, and provenance.

Verify the intended user or business outcome at the relevant runtime boundary.
For material UI, exercise the affected journey and inspect the rendered
screens/states; for backend work, verify applicable contracts, persistence,
authorization, and failure behavior. Tests and status codes support but do not
replace outcome evidence.

When a change affects permanent code organization or renames components,
include a proportional architecture check: names and boundaries reflect actual
responsibilities, existing reusable capability was considered, temporary
assignment or research identity did not leak into production, and affected
interfaces and compatibility surfaces remain intact. Use semantic review;
static naming searches are discovery aids, not enforcement.

For an authorized comprehensive rationalization, verification must also inspect
the relevant physical repository after behavior checks: confirmed obsolete
material is absent, compatibility and protected data remain intact, and normal
build/test/runtime workflows do not recreate retired artifacts. A passing test
suite or clean Git status is not sufficient by itself.

`/check` supplies verification and review evidence at the relevant acceptance
boundary. These are distinct activities, not an obligatory pair on every
change:

- **`verify`** (runtime proof): run the real app and watch the change behave. Observes the changed runtime behavior and checks applicable acceptance criteria that static tests cannot establish; report any criterion not exercised. Read only on code, no durable files, main thread. Typically after `/develop`.
- **`review`** (critical diff review): challenge implementation, compatibility,
  security, and maintainability, ideally using a genuinely distinct reviewer.
  Record actionable findings with provenance; a `docs/reviews/` file is optional
  unless project policy requires it. Typically used for material changes.

For substantial UI work, verification checks the actual runtime appearance against the applicable approved Design Proposal and current product direction, including `DESIGN.md` only when present and relevant. A green test suite is not enough for material visual work.

Neither mode edits code. `verify` points failures at `/debug` or `/develop`; `review` reports findings to fix.

Independent challenge is a provenance claim, not a label: it requires a
distinct reviewer person or model with a meaningfully separate environment or
execution context. The same model reviewing its own change is self-review, not
independent review. If no distinct reviewer is available, record the
limitation, keep the review evidence separate, and do not imply the
independence gate passed. Review and verify records must identify the source
revision/working-tree state; if affected files change after validation, rerun
the affected checks before relying on them.

## Select verification and review from the actual outcome

Honor an explicitly requested `verify`, `review`, or `both` mode. Otherwise,
infer the needed activity from the authorized task and its acceptance boundary:

- Verify when the request is to demonstrate that a change works in the actual
  runtime or to confirm observable acceptance criteria after implementation.
- Review when the request is to critique a diff, pull request, implementation
  quality, or readiness for merge.
- Do both when the material outcome genuinely needs runtime evidence and an
  independent implementation challenge, using existing valid evidence where
  possible rather than automatically repeating it.

For a bare `/check` or `/check <feature>`, use the available assignment,
Completion Report, risk and repository state to make a reasonable choice and
state which activity is being performed. If the distinction would materially
change the work and cannot be established from context, ask one focused
question. Do not present a mandatory menu for an otherwise clear assignment.

Read only the selected guide (`modes/verify.md` or `modes/review.md`). If both
are relevant, perform verification first when practical, then review. The
activities remain distinct and must report their own evidence; performing one
never establishes that the other passed. Do not manufacture an independent
reviewer or rerun adequate, revision-matched verification solely to complete
a fixed sequence.

## Portability (any OS, any agent)

Any Agent Skills client on macOS, Linux, or Windows. `git` is the only required CLI. Other shell snippets are POSIX reference, not literal scripts: use your agent's own cross platform file, process, and browser tools. Each mode file adds its own portability notes. No subagent support falls back to inline, noted per mode.

Bundled files: `modes/verify.md`, `modes/review.md`, plus `review-agent-prompt.md` and `review-guide.md` for review. Read only the mode file you routed to; resolve the review bundled files to absolute paths when spawning the reviewer.
