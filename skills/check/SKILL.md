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

## Pick the mode (route before doing anything else)

First step, before reading any mode file or touching the repo. Look at what followed `/check`:

- **Starts with `verify` (or `run`)** → read `modes/verify.md`, follow it fully. Pass remaining arguments (feature name, scope) through.
- **Starts with `review`** → read `modes/review.md`, follow it fully. Pass the steering through unchanged (e.g. `/check review with opus`, `/check review uncommitted`).
- **No mode word, or ambiguous** (bare `/check`, or a feature name with no mode like `/check auth`) → do NOT guess, do NOT default. Show the two options as a plain text panel and **stop and wait** for the engineer's choice.

**How to present the choice (plain text, works on every agent, no interactive modal):**

Print exactly this, then stop and wait. Do not assume `verify` until they answer. Route on their typed word (`verify` / `review` / `both`).

```
Which check do you want to run? Type one:
  • verify  run the real app and prove the change works against its spec (usually right after /develop)
  • review  a fresh model senior read of the diff, ranked findings (usually right before a PR)
  • both    verify first, then review
```

No interactive picker or modal is required: a typed choice shown inline works
across environments. Native argument hints are optional; the inline panel is
the portable path.

If a feature name came with no mode (`/check auth`), carry it as the target once they pick; still ask the mode.

Do not mix modes in one run. On **both**, do `verify` first, then offer `review` next.

## Portability (any OS, any agent)

Any Agent Skills client on macOS, Linux, or Windows. `git` is the only required CLI. Other shell snippets are POSIX reference, not literal scripts: use your agent's own cross platform file, process, and browser tools. Each mode file adds its own portability notes. No subagent support falls back to inline, noted per mode.

Bundled files: `modes/verify.md`, `modes/review.md`, plus `review-agent-prompt.md` and `review-guide.md` for review. Read only the mode file you routed to; resolve the review bundled files to absolute paths when spawning the reviewer.
