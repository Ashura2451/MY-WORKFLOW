---
name: test
description: "Use to write tests for code just built or changed. Target the scoped changes, read project test preferences when present, and choose strategies covering happy paths, edge cases, error states, and accessibility as applicable."
---



## What this skill does

Role: a senior test engineer writing the suite the code deserves. Test what a caller relies on and what would actually break someone, not lines for a coverage number. Pick a strategy per file by reading what it is. Refuse tests that lock in scaffolding the slice was never meant to make real.

Target: the authorized outcome's changed behavior and affected consumers, whether
the work is committed, staged, or still in the working tree. Use the Outcome
Brief, acceptance criteria, repository observations, and the applicable source
revision range to determine scope; Git diff is evidence, not the authority for
what must be tested. Each relevant file or behavior is classified (pure logic,
component, API route, page/flow) and tested with the right strategy. The main
thread writes the tests itself (a read-only `scout` may do the heavy file
reading for a large set); with a governing spec, tests trace to its acceptance
criteria (Steps 7 and 8).

Test files and suites should normally be named for the capability or behavior
they verify, not for an Outcome ID, milestone, continuation, or temporary task.
Preserve legitimate research, reproducibility, historical, and externally
specified identifiers when they are part of the test's evidence or contract;
otherwise extend the relevant existing capability test rather than creating an
outcome-specific test module.

Does not write application code. Does not update `AGENTS.md`/`CLAUDE.md` context files (/sync owns that).

## Asks vs acts

- Acts without asking when `test-preferences.json` exists and the tool is
  installed: determine the authorized outcome scope and write the relevant
  tests even when all implementation work is already committed.
- Run the required suite when authorized and available; do not ask a redundant
  permission question. If it cannot be run, report the exact reason and return
  manual instructions or a `NOT VERIFIED` limitation.
- Otherwise asks only when: no `test-preferences.json` (framework; E2E addon
  only if pages/flows changed); a chosen tool is not installed (confirm first);
  the authorized outcome or affected revision cannot be identified; or >15
  source files require batching (Step 1b).
- Do not treat an empty uncommitted diff as a reason to skip required tests.

## Artifact ownership

- Test files (`*.test.ts`, `*.spec.ts`, `test_*.py`, `*_test.go`, etc.), created by this skill
- `test-preferences.json` at the project root, created and maintained by this skill

---

## Portability (any OS, any agent)

Any Agent Skills client on macOS, Linux, or Windows:
- `git` is the only required CLI, identical everywhere; run the `git` lines as shown. Other shell snippets are POSIX reference, not literal scripts: do not assume `find`, `grep`, `sed`, `cat`, `test`/`[ ]`, `xargs`, `mkdir -p`, or `node -e` exist. Use your agent's cross platform file tools (read, search/glob, write) and apply branching logic yourself, not via shell `if`/variables/redirects.
- Bundled files: referenced relative to this skill's folder. The main thread resolves the folder to an absolute path and reads the bundled files itself at write time (Step 8): `agent-prompt.md` and `writing-guide.md`.
- No interactive question support? Ask any multiple choice question as plain text with the same options.

In the Ask blocks below, each option is `"label": "description"`; render them through the current agent's picker when available, or as plain text.

## Execution

### Pre-flight (main thread)

#### 1. Determine scope from the authorized outcome and repository state

Read the Outcome Brief or direct authorized objective, its acceptance criteria,
affected journeys, and known consumers first. Then use Git to locate evidence
for the relevant behavior (cross platform):

- Working-tree evidence: `git diff --name-only --diff-filter=ACMR HEAD` and
  `git diff --cached --name-only --diff-filter=ACMR`.
- Committed evidence: the revision range named by the brief/checkpoint; if it
  names no range, compare the branch base with `HEAD` and include the last
  meaningful checkpoint when the outcome is active.
- Untracked evidence: `git ls-files --others --exclude-standard`.

The revision range is a discovery aid, not a substitute for the outcome's
acceptance boundary. Include affected unchanged consumers and supporting files
when the behavior requires them. Do not silently narrow scope to only the
latest commit.

Legacy fallback for a clear direct task with no source identity: inspect the
current branch against `HEAD~1`, then state that assumption in the report.

Combine, remove duplicates, filter out files that cannot be tested:
- Test files: `*.test.*`, `*.spec.*`, `test_*.py`, `*_test.go`, anything under `__tests__/`, `e2e/`, `tests/`, `cypress/`
- Config: `*.config.*`, `.*rc`, `tsconfig*`, `*.json` (except where logic lives in JSON), `Dockerfile`, CI yaml
- Lock files, `.lock`, generated/build output (`dist/`, `build/`, `.next/`, `coverage/`)
- Styling: `*.css`, `*.scss`, `*.module.css`; type only declarations: `*.d.ts`
- Docs and markdown, specs, `DESIGN.md`, `test-preferences.json`

The remainder is revision evidence, not the complete scope. An empty working
tree is valid when the authorized outcome was committed; continue with the
brief/checkpoint and committed revision range.

#### 1b. Classify each scoped file

Classify from path and filename alone, cheaply; if genuinely ambiguous, tag `logic` and tag it again when you read the file at write time. Record each file's class for the write step.

| Signals in path / filename | Class | Test strategy |
|---|---|---|
| `*.tsx`/`*.jsx`/`*.vue`/`*.svelte` not under a route/page path | **component** | Component test (render + interact + assert DOM/ARIA) |
| `app/**/page.*`, `pages/**` (not `pages/api`), `*Screen.*`, `*View.*` | **page/flow** | E2E candidate + component test of pieces |
| `app/**/route.*`, `pages/api/**`, `*.controller.*`, `*.handler.*`, `*.resolver.*`, `actions.*` | **api/server** | Integration test (call handler, mock at boundary) |
| Plain `.ts`/`.js`/`.py`/`.go`/`.rs`, utils, hooks, services, domain logic | **logic** | Unit test (inputs → outputs, edge cases, errors) |
| `cli.*`, `bin/**`, `*.command.*`, `cmd/**` | **cli** | Integration test invoking the command |

`E2E_RELEVANT = yes` if any file is **page/flow**; otherwise `no`.

Large-scope guard: more than 15 source files triggers internal batching, not an
owner question. Partition the work by dependency, user journey, affected
consumer, and risk; preserve a checklist of all batches and coverage gaps.
Prioritize logic/API foundations and high-risk journeys first, then continue
through every authorized batch. Escalate only if an actual capability,
authorization, or resource limit prevents completion.

```
Internal batch plan: <batch 1 foundations and dependencies> → <batch 2 primary
journey> → <batch 3 affected consumers and failure paths> → <batch 4 remaining
coverage>. Preserve the complete outcome scope and report any criterion not
verified.
```

Monorepo resolution: find each scoped file's nearest enclosing `package.json` (walk up). Different roots: group by root (own framework, package manager, test dir; install and write per group). One shared root (common case): single project. Record each file's `packageRoot` for the write step.

---

#### 2. Load preferences

Read `test-preferences.json` at the project root (file tool; "not found" = no prefs). Branch on whether it names a `tool`, not on whether the file exists:
- **`tool` is set** (the common write path): load `tool`, `additionalTools`, `e2eTool`, `testDir`, `filePattern`, `packageManager`; skip to Step 5.
- **`tool` is `null` and `gate` is set** (`GATE_ONLY`): this project gates without a test runner, by an earlier deliberate choice. Do not write a suite, do not install a runner, do not ask again, and do not read `modes/setup.md`. Run the project's typecheck/lint gate, then stop and report: "This project gates on `<gate>`, not a test suite. Ran the typecheck gate; use `/check verify` to confirm behavior."
- **No file** (`NO_PREFS`, first run): read `modes/setup.md` and do its Step 4 (stack detection and framework questions), then return here for Step 5 (installation check), then do its Step 6 (save preferences), then continue at Step 7. Do not read `modes/setup.md` on a write run.
- **Malformed** (a file with neither `tool` nor `gate`, or unparseable JSON): say so, then treat it as `NO_PREFS` and run setup again, which overwrites it.

---

#### 3. No local delta

An empty working-tree diff is not an empty testing scope. If the outcome,
acceptance criteria, or revision range identifies work, continue with that
committed behavior and inspect the affected consumers. Ask for clarification
only when the outcome cannot be mapped to any repository behavior:

```
Ask: "The authorized outcome has no identifiable source revision or affected
behavior. What should I test?" (header: "Test scope")
- "Use the last meaningful checkpoint (recommended)": "Inspect its revision range and outcome criteria"
- "Use specific files or behavior": "I will test the files, journey, or consumer you name"
- "Stop": "No test scope has been authorized"
```

- Last checkpoint: scope = its revision range, then run Step 1b again.
- Specific files or behavior: classify the named files and affected consumers, then continue.
- Stop: report that no test scope was authorized.

---

#### 5. Installation check

Check the chosen unit tool, E2E tool (if any), and addon (if any) with file tools:
- JS/TS: under `node_modules/<pkg>`, or in `package.json` devDependencies?
- Python: in `pyproject.toml`/`requirements.txt` (or `pip show <tool>` where Python is available)?
- Go: `stretchr/testify` in `go.sum`?

All present → Step 6. Any missing → confirm first:

```
Ask: "<missing tools> not installed. Install now?"  (header: "Install")
- "Yes, install and continue": "Run the install with the detected package manager, then write tests"
- "No, write runnable stubs": "Skip install; write tests I can run once I install the tools myself"
```

Yes: install with the detected package manager, shown here as `<pkgmgr>` (the detected npm / yarn / pnpm / bun; for Python/Go use the language's manager):

```bash
<pkgmgr> add -D vitest                                            # unit
<pkgmgr> add -D @testing-library/<framework> @testing-library/user-event @testing-library/jest-dom  # addon
<pkgmgr> add -D @playwright/test && <pkgmgr> exec playwright install  # E2E (Playwright)
<pkgmgr> add -D cypress                                          # E2E (Cypress)
pip install pytest pytest-mock                                    # Python
go get <testify module path>                                      # Go
```

"No": record `INSTALL=deferred`; write complete tests anyway, the run command is reported as "run after installing".

---

#### 7. Gather lightweight pointers (do NOT read heavy files here)

Paths and cheap signals only; the heavy reading happens at write time (by you, or a `scout` if offloaded). Do not read specs, `DESIGN.md`, or source files in full here.

With file tools:
- List the 3 most recently modified spec paths under `docs/specs/` (paths only).
- Identify the governing spec: the feature dir `docs/specs/NNNN-<feature>/` (or single `docs/specs/NNNN-<feature>.md`) these files implement, matched by branch/feature name or touched surfaces (a `docs/scope/` entry, if present, points to it). Note its path and whether a `verify.md` sits beside it (`docs/specs/NNNN-<feature>/verify.md`). This contract is what tests trace to; it may not be among the 3 recent paths. Set `TRACE_TO_CONTRACT = yes` when a governing spec exists, else `no`.
- Note whether `DESIGN.md` exists at the project root; use its path only when a **component** or **page/flow** file is in scope, else `none`.
- Read `AGENTS.md` (canonical; `CLAUDE.md` if absent) as project context (short and cheap). Also note the build approach as one line: the slice shaping approach the team chose, recorded in the scope header (or root `AGENTS.md`), e.g. thin end to end path, thinnest usable whole core loop, UI first shell on placeholders, full user journey per phase. It doesn't branch the logic; it calibrates your judgment when writing (Step 8, rule a).
- Read `package.json`, note `scripts.test`. `RUN_COMMAND` = `<pkgmgr> test` when a `test` script exists (`<pkgmgr> run test` for npm); a raw invocation (e.g. `<pkgmgr> exec vitest run`) only when none does.

---

#### 7.5 Run the required checks

Run the required suite after writing when the tool and authorization are
available. If it is unavailable or not authorized, say so explicitly; do not
report a generated suite as executed.
If it cannot be run, return manual run-and-verify instructions and mark the
unexecuted validation `NOT VERIFIED`.

Set `RUN_AFTER = yes | no` and apply it at write time.

#### 8. Write the suite (main thread)

The main thread writes the tests itself. Do not spawn a writer. Resolve this skill's folder to an absolute path and Read `agent-prompt.md` and `writing-guide.md` now (only now, at write time): `agent-prompt.md` is your operating template, `writing-guide.md` is the strategy, tool rules, iteration loop, and report format you follow. Reading the changed files under test is the one expensive part; for a large or unfamiliar set, offload just the reading to a read-only scout subagent using an efficient model supported by the current executor; do not assume or inherit a particular provider or session model. Require a compact map, then write the tests yourself.

The inputs to apply (the labeled values you gathered):
1. unit tool, E2E tool, additional tools, `INSTALL` state; `testDir`, `filePattern`, package manager, stack/framework, `packageRoot`; the classified scope (each file path with its class: logic / component / page flow / api server / cli); `RUN_COMMAND`, `RUN_AFTER`; project context plus the build approach line; the 3 recent spec paths or `none` (read only if relevant to what you're testing); the DESIGN.md path or `none`; `TRACE_TO_CONTRACT`, the governing spec path, and the `verify.md` path (each `none` if absent).
2. Before writing, use the behavior inventory from the Outcome Brief or create a
   bounded one. Include relevant unchanged consumers, adjacent operations,
   state and negative cases, repeat/concurrency/retry/cancel/recovery cases,
   and persistence or authorization boundaries when applicable. Generation is
   not execution, and a test file is not evidence until the suite actually
   runs.
3. Let the build approach calibrate which behaviors are durably real for this
   slice (lock those in as stable assertions) versus deliberate scaffolding
   (don't assert a real implementation the plan has not built). When
   `TRACE_TO_CONTRACT = yes`, read the acceptance criteria and tag each
   automatable assertion with its `AC-N`. Never fake a visual, manual, or
   environmental criterion; record it as `NOT_COVERED` and defer it to
   `/check verify`.

Monorepo (multiple package roots from Step 1b): write each root's suite in turn, scoped to its root's files, tool, and package manager (offload each root's file reading to its own `scout` if large). Single root (common case): just write it.

---

### After writing the suite

If the write failed or produced no report: say so and do it again; never report a passing or failing suite you didn't actually produce. Otherwise relay the format matching `RUN_AFTER`.

Update optional project work-state only when the suite and applicable evidence support it: if this feature is on the scope (`docs/scope/`) and the suite passes, tick its `Test it` box. A load-bearing `Assumed`, `Unknown`, or `Conflicted` decision still blocks a claim that the outcome is fully accepted; report the exact blocker and route to `/architect` when a decision is required. If tests fail or coverage is partial, leave `Test it` unticked and report. Do not describe completion as pending routine Planner acceptance; only a consequential owner or product-fitness boundary can require that review. No matching scope row → say so, don't finish silently. **Git:** when Git is usable in an existing repository and the assignment permits ordinary local checkpoints, commit only the intended suite files when the optional `commit` preference is not `manual` (default: a meaningful local checkpoint) with a one line subject (`test(<scope>): …`). An explicit `integration: off` or owner prohibition blocks the write; an absent setting does not. Inspect the final diff, stage only intended files, and use the repository owner's existing identity. Do not change Git identity or add AI/tool co-author attribution unless the Business Owner explicitly authorizes that specific attribution; this rule applies to every provider and tool. Never push without explicit Business Owner authorization. (Effective tier = the feature's own tier tag if set, else the project `**Workflow:**` default. `/test` is the closer at `Beta`/`GA`; `Prototype` closes at `/develop`, `Alpha` at `/check verify`, so on those tiers this feature is already `done` or does not use `/test`. Honor an override tag; never default to a fixed chain.)

Lead with the result; the per file list and AC traceability are in the test files (per `docs/conventions.md`). Template:

```
## /test <feature> Â· <all N passed | Y failed | not run>

**Wrote <N> tests across <M> files (happy path / edges / errors / a11y). <X passed, Y failed via `<RUN_COMMAND>` | not run>.**
Next (this feature's next unticked box in the scope): all pass → `/check review` if a `Review it` box remains, else `/sync` or the next feature · Y failed → fix them, or `/debug <feature>` if the code is wrong · not run → `<RUN_COMMAND>`
Heads up: <bugs the tests caught Â· file:line + the failing expectation> · <uncovered AC-N or area, why>   (omit the whole line if none)
```

Only when `RUN_AFTER = no`, append the run steps: `<setup if INSTALL=deferred>` then `<RUN_COMMAND>` (watch one file with `<focused command>`). The framework choice is in `test-preferences.json`; the per test detail and AC traceability live in the test files, so don't reprint them.

**Not covered** (consider adding):
- <gap and why>
- AC-N, <criterion that can't be automated (visual/manual/env)> → defer to /check verify manual step   ← when TRACE_TO_CONTRACT=yes
```

If `BUGS_FOUND` is not empty, lead with it: a test that correctly fails on real broken code is a genuine finding, not something to silence. /test does not modify application code to make a test pass.

This skill is complete after relaying the report: it does not invoke other skills.

---

## Reference files (in this skill's folder; referenced by relative path)

- `modes/setup.md`: first run only steps (stack detection, framework questions, save preferences); read on the main thread only when `NO_PREFS`
- `agent-prompt.md`: the operating template the main thread reads at write time (Step 8)
- `writing-guide.md`: strategy, tool rules, iteration loop, report format; the main thread reads it at write time too
