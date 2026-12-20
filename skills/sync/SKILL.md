---
name: sync
description: "Use when an authorized change leaves durable project context, an existing scope record, or an applicable spec status out of date. Reconcile conservatively without inventing context files or overriding canonical truth."
---

## What this skill does

Closes the loop on a completed change only when material durable context or
an existing work-state record actually needs reconciliation. No context file,
scope checkbox or spec is required merely because code changed. The Boundaries
table limits what may be updated when those artifacts exist.

**`agent-prompt.md`** is the single source of truth for the maintenance rules; SKILL.md covers only orchestration. The main thread reads it and does the maintenance itself (see Step 3).

**Project context:** `AGENTS.md` is an optional tool-agnostic home for concise,
durable operating context when it adds value beyond manifests, scripts,
canonical truth, and existing documentation. It is not canonical project truth
and is not required in every repository. Provider-specific entrypoint files
are optional pointers; create or maintain them only when already present,
requested, or required by a selected provider adapter. Do not duplicate
project truth across context files.

When a Planner identifies a required update to canonical project truth, that
decision travels in a Truth Sync Instruction. The repository-capable Executor
applies and validates the repository-file mutation; this skill does not grant
the Planner repository-writing authority. Canonical truth remains exactly
`.aios/vision.md`, `.aios/architecture.md`, and `.aios/repo_truth.md`.
A missing `AGENTS.md` is not a context gap by itself. Add or update one only
when the change reveals durable, non-obvious knowledge that future work cannot
reliably infer from the repository, existing documentation, or canonical truth.


## Boundaries

| Action                                                                                                                                                                                                                                              | /sync                                                                                                                      | Owner      |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- | ---------- |
| Edit existing root/nested AGENTS.md                                                                                                                                                                                                                 | ✅ maintains                                                                                                               | /sync      |
| Check an existing root AGENTS.md build-approach claim against actual authorized scope; do not require or create a heading                                                                                                                      | ✅ maintains; flags a curated divergence                                                                                   | /sync      |
| Add a one line pointer to `DESIGN.md` (the UI design system) in the nearest AGENTS.md when a change establishes one                                                                                                                                 | ✅ maintains (pointer only)                                                                                                | /sync      |
| Consider nested `<area>/AGENTS.md` only for a net-new area with distinct durable context                                                                                                                                                               | ✅ optional when future work cannot infer it and a pointer is useful                                                                  | /sync      |
| Add context to an already existing undocumented area | Do not create an automatic context file; recommend one only when justified | /audit |
| Create or restructure the **root** AGENTS.md                                                                                                                                                                                                        | ❌ flags "run /audit"                                                                                                      | /audit     |
| Reconcile a spec's `**Status**:` line to its feature's scope status (`planned`→`Proposed`, `in-progress`→`In Progress`, `done`→`Accepted`; an `Assumed` spec is the exception: leave it `Assumed` and surface it, never reconcile it to `Accepted`) | ✅ Status line only                                                                                                        | /sync      |
| Clear an `Assumed` spec (move it out of `Assumed`)                                                                                                                                                                                                  | ❌ flags as decision debt "run /architect to ratify" (never reconciled to the feature status; only ratification clears it) | /architect |
| Edit a spec's **content** / supersede it                                                                                                                                                                                                            | ❌ flags as stale                                                                                                          | /architect |
| Reconcile the scope, for the **relevant workspace's** scope file only (not all of `docs/scope/`), tick **any** completed sub task from repo **evidence** (code, tests, AGENTS.md), advance status                                                   | ✅ corrects                                                                                                                | /sync      |
| Add / reorder features or sub tasks in the scope                                                                                                                                                                                                    | ❌ leaves alone                                                                                                            | /scope     |
| Overwrite or rewrite curated AGENTS.md prose                                                                                                                                                                                                        | ❌ flags conflict instead                                                                                                  | human      |

The dividing line on creation is **context, not policy**: create only when this change shows you the whole area; defer to /audit when the area predates the change and you've seen only a slice. When unsure, **flag instead of creating**.

## Asks vs acts

**Acts.** Pauses only when there is **nothing to sync** (empty change set). Every edit to curated files is listed in the report so you can review or revert.

## Artifact ownership

Owns exactly what the Boundaries table grants and writes nothing else. As the **universal sub task reconciler** it ticks any scope sub task it can verify from repo evidence (sweeping the `/test`/`/audit`/`/sync` sub tasks other skills don't tick) and advances feature status; exact rules in `agent-prompt.md`.

**Artifact base.** specs and the scope live under `docs/` by default, or `.workflow/` if `docs/` is a published docs site; use whichever base exists in the repo (paths here assume `docs/`).

---

## Portability (any OS, any agent)

- **Commands**: `git` is the only required CLI and behaves the same on every OS, run the `git` lines as shown. Other shell snippets are POSIX **reference**, not literal scripts: don't assume `find`, `grep`, `sed`, `cat`, `test`/`[ ]`, `ls`, or `xargs` exist; use your agent's cross platform file tools and apply branching logic yourself rather than shell `if`/variables/redirects.
- **Bundled files**: referenced by paths relative to this skill's folder. Resolve the folder to an absolute path (you already resolve these relative paths) and read `agent-prompt.md` yourself at write time (Step 3), not during the earlier steps.
- The whole maintenance runs inline on the main thread, following the exact rules in **`agent-prompt.md`** (authoritative).

## Execution

### 1. Scope the change set (cheap, with per file status)

**Freshness (teams):** when the assignment and applicable project policy
authorize remote synchronization, fetch the configured upstream and compare
HEAD with that actual tracking ref. Do not hardcode a remote name or base
branch. If behind, inspect whether incoming changes overlap the paths or
assumptions being synchronized. Warn and avoid overwriting teammate work;
request a pull or reconciliation only when overlap makes it necessary. Without
remote authorization, inspect local refs and report remote freshness as
unverified; do not contact the remote merely to check.

Current branch: `git rev-parse --abbrev-ref HEAD`. Resolve the base using an explicit task/PR base, hosting metadata, or a locally known remote default-branch reference, then the configured upstream when it is the intended comparison target. Do not assume `main` or `master`; do not contact a remote merely to discover a base. Use `--name-status` (not `--name-only`); the net new area and orphan cleanup logic need **A**dded vs **M**odified vs **D**eleted per file.

- Current branch **is** the base, mode `uncommitted`: `git diff --name-status HEAD`.
- Otherwise, mode `branch`: `git merge-base "$BASE" HEAD`, then `git diff --name-status <merge-base>`.

Either way, add untracked files from `git ls-files --others --exclude-standard`, each prefixed with an `A` status (matching the `--name-status` format). Note the mode, base, and merge base for the write step.

Remove duplicates, then **filter to source files** to sync _from_:

- **Drop documentation and config** (`AGENTS.md` at any level, `docs/**`, `*.md`, `test-preferences.json`, lock files, generated output); /sync reads these as targets/context, never as a change source.
- **Drop test files** (`*.test.*`, `*.spec.*`, `__tests__/`, etc.); tests aren't durable area conventions.
- **Keep the `D` (deleted) entries** in a separate list; they drive orphan cleanup (Step 3) though they aren't synced _from_.
- **Keep dependency manifest changes in a separate list** for tool discovery, even if they are config rather than source: `package.json`, `pyproject.toml`, `requirements*.txt`, `go.mod`, `Cargo.toml`, `composer.json`, `Gemfile`, `pubspec.yaml`, `mix.exs`, `*.csproj`, and equivalent package manifests. Lock files are signals only; do not pass lockfile contents.

**If no source files and no dependency manifest changes remain** (only docs/tests/lock/generated files changed), stop, nothing to sync. Do not spawn.

### 2. Locate the context files and specs (paths only, do NOT read them here)

Using your agent's file search/glob tools:

- Note whether a root `AGENTS.md` exists.
- Find every `AGENTS.md` (root + nested), excluding `node_modules/` and `.git/`.
- Find all specs under `docs/specs/` whose names start with a digit, sorted.
- Find the scope file(s) whose workspace/features the diff actually touches (in a monorepo, a changed file's workspace `apps/<x>/…` selects `docs/scope/<x>/`); never read or pass all of `docs/scope/`.

Note the **paths** plus the changed file list and diff command; read the files at write time. Read root AGENTS.md contents, if present, as project context only (short and useful to anchor on). Check the relevant `.aios/` truth separately when the task touches business intent, architecture, or repository reality. For each changed file, note its nearest enclosing directory with a `AGENTS.md` (root or nested); that's the context file most likely to need an update.

### 2.5 Optional capability discovery

Consider discovery only when a significant new dependency introduces conventions
or a capability gap that existing project documentation and connected tools do
not cover, or when the owner asks for Agent Skills/MCP candidates. Do not make
registry search or a consent questionnaire a mandatory step for every manifest
change.

Inspect existing manifests, skills, connected tools, and project context first.
Search only the specific capability that could materially improve the authorized
work. Prefer official registries and documentation. A candidate is not authority:
explain what it adds and its access, data, cost, portability, and maintenance
implications. Never install a skill, connect an MCP, or grant permissions without
the owner's explicit action and required authorization. If no relevant
discovery capability exists, continue and record the limitation only when it
matters.

Record a newly selected capability in project context only when a useful
context file exists or is being written for an independent reason. Do not
create AGENTS.md solely to list tools; if no appropriate context file exists,
summarize the candidate in the completion report instead.

### 3. Do the maintenance (main thread)

The main thread does the maintenance itself; it never hands the `AGENTS.md` / scope / spec status edits to a subagent. Read `agent-prompt.md` now (only now, at write time) and follow it exactly; it is authoritative for the maintenance rules. The diff reading is the one thing you may offload, and only for a large change set, to a read-only helper using an efficient model supported by the current executor without inheriting the session model. Require it to return a compact map. Stay within the same boundaries the old tool grant expressed: use available edit capability for existing docs, scope, and spec `**Status**:` lines; use write capability strictly for a **net new area** nested AGENTS.md; no root creation, no spec _content_ edits (Status line only), no shallow nested docs for established areas (these are rules in `agent-prompt.md`).

The inputs to apply:

1. `MODE`, `BASE`, `MERGE_BASE`, `CHANGED_FILES` (name status changed source list), `DIFF_COMMAND` (exact `git diff` command)
2. `DELETED_PATHS` (deleted paths, for orphan cleanup)
3. `ROOT_AGENTS_MD` (root AGENTS.md contents), `NESTED_PATHS` (nested AGENTS.md paths)
4. `SPEC_PATHS` (all spec paths, for Status line reconciliation and staleness flagging)
5. `FILE_TO_CONTEXT_MAP` (changed file → nearest context file)
6. `SCOPE_PATH_OR_NONE` (relevant workspace scope path(s), not all of `docs/scope/`; also the source of each linked feature's status for spec Status line reconciliation)
7. `INSTALLED_SKILLS_OR_NONE`, `MCP_SERVERS_OR_NONE`, `DECLINED_TOOLS_OR_NONE` from Step 2.5

### 4. Relay the result

**If the maintenance failed or produced no parseable summary**, report that and do it again, don't fabricate a result (a genuine `NOTHING_TO_SYNC` is a valid success; a crash or empty output is not). Otherwise relay the compact summary:

Lead with what it reconciled in one line; then list only what needs the engineer (using the consumer project's actual reporting conventions, if any). The edits themselves are in the files. Template:

```
## /sync complete · reconciled <N> changed files

**Updated <AGENTS.md files · scope features · spec statuses> to match the diff.**   (or "everything already current, nothing to sync")
Heads up (need you):
- Stale spec → /architect: `<file>` (<why, or a status mismatch /sync couldn't safely resolve>)
- Assumed, not ratified → /architect: `<file>` (<feature>; blocks `done` and `Accepted`)
- Context gap → /audit: `<area>` (established area /sync can't document from the diff alone)
- Conflict, decide manually: `<path>` (<curated content that would need rewriting>)
```

Drop any Heads up bullet with no items, and drop the whole Heads up block if there are none. What `/sync` did (AGENTS.md lines, scope ticks, orphan cleanup, status reconciliation) is in the files; don't list it. `/sync` does not run `/architect` or `/audit` for you; it points, you decide.

---

## Subagent prompt template

See `agent-prompt.md`.
