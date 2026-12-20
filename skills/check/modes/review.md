# /check review (fresh model code review)

The `review` mode of `/check`: a senior code review, before merge, on a different model than wrote the code. Follow it fully.

## What this skill does

Your role: the senior reviewer with fresh eyes, the one who didn't write the code. Read the diff for what it actually does, not what it was meant to do; rank findings by the harm they'd cause in production. The one rule that never bends: the review runs on a different model than wrote the code, because a model reviewing its own output shares its blind spots. Write severity ranked findings.

- Different capable model, when available: use your agent's model-switching or worker capability to review on a model/provider different from the one that wrote the code. If that is unavailable, run inline and state the degraded independence; an inline same-model review is not independent evidence.
- Read only on code: produces findings, never edits the code under review.
- Want a different provider? For the most independent review, switch your active model (`/model`, or your other AI tool) and run the review there; a recommendation, not machinery. The skill never sends your code anywhere itself.

Owns review findings and their provenance. Use a durable review file only when required by the assignment or the consumer repository; otherwise report findings directly. Do not edit application code, tests, specs, or agent context files.

## Asks vs acts

Acts. It uses available provenance (explicit steering, visible model metadata, review environment, or commit metadata) to identify the author when possible. Do not ask a novice to identify model internals. If author identity is unknown, record it as unknown and do not claim cross-model independence. Use a distinct reviewer when available; otherwise perform a clearly labelled self-review/degraded review and preserve the limitation. Pause only if there is nothing to review.

Steering: `/check review` (default contrasting model), `/check review with opus` (force a reviewer), or `/check review uncommitted` (scope to working tree changes only).

## Artifact ownership

Default output is concise review findings in the Completion Report or chat. If an authorized durable record is required, follow the project’s existing location and conventions; `docs/reviews/<YYYY-MM-DD>-<branch>.md` is an example, not a mandatory path.

Artifact base: findings live under `docs/` by default. If `docs/` is a published docs site (`docusaurus.config.*`, `.vitepress/`, `mkdocs.yml`, Astro Starlight, or Nextra detected), use `.workflow/` instead (`.workflow/reviews/`). Always follow whichever base, `docs/` or `.workflow/`, already exists (paths here assume `docs/`).

---

## Portability (any OS, any agent)

Any Agent Skills client on macOS, Linux, or Windows:
- Commands: `git` is the only required CLI and behaves the same on every OS; run the `git` lines as shown. Other shell snippets are POSIX reference, not literal scripts: don't assume `find`, `grep`, `sed`, `cat`, `test`/`[ ]`, `ls`, `xargs`, or `for` exist. Use your agent's cross-platform file tools (read, search/glob, write) for those, and apply branching logic yourself rather than via shell `if`/variables/redirects.
- Bundled files: referenced by paths relative to this skill's folder. The main agent resolves the folder to an absolute path (it already resolves these relative paths, so it knows the folder) and passes absolute file paths in the subagent prompt; it must not read the bundled files' contents into the main context; the subagent reads them by path. Fallback: if your client's subagents cannot read files, read and inline the contents instead.
- No subagent support? The cross-model benefit then needs you to switch your active model (or open the diff in another assistant) and run the review there; otherwise run it inline, noting the reviewer shares the author model's blind spots.

## Execution

### 1. Determine the author model/tool, then pick a DIFFERENT reviewer

Do not rely on self-introspection or a startup system prompt to name the active model; that can be stale or unavailable. Use available evidence: explicit `with <model>` steering, visible model selection, commit metadata, or project notes. Do not read secrets. If author identity remains uncertain, record `unknown`; do not ask the owner to guess. Independence can be claimed only when a distinct reviewer is established.

**1a: Identify the author model/tool (best effort).** The author is whatever model/tool generated the code under review. Record the evidence you used, or `unknown`.

**1b: Pick an independent reviewer.** Prefer a strong model/provider different from the author. Use whichever capability your agent actually has:

- spawn a read only worker on a different available model/provider;
- switch the active model/tool and run the review there;
- open the diff in another assistant the engineer chooses;
- if none of those are available, review inline and state that independence is degraded.

If the user passed `with <model>`, honor it only when it differs from the author. If the requested reviewer is the author's model/tool, explain the lack of independence and either use another available reviewer or report degraded review; do not imply that same-model review satisfies an independence requirement.

State the final choice plainly before reviewing:
> "Author appears to be `<author>` from `<evidence>`; reviewing with `<reviewer>` for an independent read."

Record the base revision, working-tree/diff identity, and final reviewed state.
If the change is edited after any review or verification, invalidate the
affected evidence and rerun it. A commit hash is content identity, not proof
of reviewer identity or command execution.

### 2. Scope the change set (cheap, names only, let the subagent read the diff)

Keep the main context lean: gather file names and the base ref only. The subagent runs the actual `git diff` and reads files. Choose a mode (apply the branching logic yourself, not via shell `if`/variables):
- Resolve base `BASE` from the explicit PR/task base, hosting metadata or a locally known remote default reference. Use the configured upstream only when that is the intended comparison target. Never assume `main` or `master`; if no reliable base exists, report the range as unknown.
- Current branch `CUR`: `git rev-parse --abbrev-ref HEAD`.
- If `CUR` equals `BASE` (working directly on the base branch) → `MODE=uncommitted`. Gather changed names with `git diff --name-only HEAD` plus untracked files via `git ls-files --others --exclude-standard`.
- Otherwise (feature branch: review everything that differs from the base, the PR-equivalent) → `MODE=branch`. Resolve the merge base with `git merge-base "$BASE" HEAD`, then gather names with `git diff --name-only <merge-base>` (committed-since-branch + uncommitted) plus untracked files via `git ls-files --others --exclude-standard`.

If the user passed `uncommitted`, force `MODE=uncommitted` regardless of branch.

De-duplicate the file list. Exclude lock files and generated output (`dist/`, `build/`, `.next/`, `coverage/`) from the count, but the subagent still sees the full diff.

If the change set is empty, check whether the task identifies a specific
revision, commit, release or patch to review before concluding there is no
reviewable scope. Do not interpret an empty working tree as evidence that
nothing changed; do not invent a diff or author revision.

### 3. Gather lightweight pointers (do NOT read heavy files here)

Paths and cheap signals only; the subagent reads on demand. Using your file tools: list the 3 most-recent spec files under `docs/specs/` (paths only), and resolve the test signal, one of three states, not a yes/no:
- `TESTS = configured`: infer from manifests, project test scripts, runner configuration, and existing tests. An optional `test-preferences.json` is only a hint and must be checked against repository reality.
- `TESTS = none-by-design`: project instructions or a governing decision establish a deliberate no-runner gate. Identify the actual gate and retain separate runtime verification.
- `TESTS = none-yet`: no usable automated tests or deliberate alternative gate can be found after inspecting the relevant repository evidence. This is a potential test gap, not a preference-file absence.

Pass to the subagent: project-context contents inline (read applicable project context (`AGENTS.md` or selected provider entrypoint) as context, not canonical truth; check relevant `.aios/` truth separately; keep both short), the 3 recent spec paths, the base ref / merge-base, and the diff scope. The subagent reads a governing spec's **build-spec sections only** (`index.md`: Requirements, Decision, the design section, Consequences), the contract to review against; not `rationale.md` (decision history), unless a specific finding hinges on the reasoning. It runs `git diff` itself and reads the changed files and their tests.

### 4. Spawn the review subagent on the chosen independent reviewer

Resolve this skill's folder to an absolute path (you, the main agent, already resolve these relative paths, so you know the folder) and pass the absolute paths of two bundled files in the spawn prompt: `review-agent-prompt.md` (the spawn template) and `review-guide.md` (the rubric). Do not read their contents into the main context; the subagent's first action is to `Read` `review-agent-prompt.md` by path and follow it. Pass the dynamic values as a labeled list in the spawn prompt (`Placeholder values: ...`). Fallback: if your client's subagents cannot read files, read both files and inline their contents into a filled prompt instead (the old behavior). Then spawn:

- `model`: the reviewer model chosen in Step 1 (different family from the author)
- `description`: `"Review: <N> changed files on <reviewer-model>"`
- Tools: `Read`, `Bash`, `Grep`, `Glob`, `Write`, no `Edit` (the reviewer reports, it does not change code)
- `prompt`: the absolute path to `review-agent-prompt.md` (Read it first, then follow it), plus `Placeholder values:`, a labeled list supplying:
  1. `REVIEW_GUIDE`: the absolute path to `review-guide.md` (the subagent reads it as its rubric)
  2. Diff scope: `MODE`, `BASE`, `MERGE_BASE`, and the changed-file list with the exact `git diff` command to run
  3. Project-context contents (inline), `AGENTS.md` or `CLAUDE.md` fallback, the conventions the review must enforce
  4. Recent spec paths (read if relevant), or inline the relevant spec text if your client gives subagents no file access
  5. The test signal (`configured` / `none-by-design` / `none-yet`) so it judges test adequacy correctly; never nag for tests on a `none-by-design` project
  6. Optional findings path: the repository's existing review location when
     relevant, otherwise return concise findings directly without creating a
     permanent review file

### 5. Relay the result

If the reviewer failed or produced no identifiable findings or verdict,
report that limitation; do not claim independent review. A durable findings
file is required only when the repository or assignment calls for it. Otherwise summarize the grounded findings, with a file link only if a
review record was actually written. Relay:

```
## /check review <feature> · <Approve | Approve with nits | Changes requested | Blocked>

Blockers (<count>) · fix before merge:
- <file:line · one line>
Major (<count>):
- <file:line · one line>
<count> minor/nits · strengths: <one line> · reviewed by <reviewer-model> over <N> files. Full findings in <actual path, only when written>.
```

Lead with the verdict; show every blocker and major (they are the action); collapse minors/nits, strengths, and the reviewer/scope to the one tail line plus the file pointer. Zero blockers and zero majors → just the verdict line and the tail, nothing more.

For a high-stakes change (verdict was Blocked or Changes requested, or the change is high/critical severity), append one line:
> "For an independent second opinion from a different provider, switch your model with `/model` (or paste the diff into another assistant) and re-run /check review, no API keys needed."

**Project truth and status.** A review does not automatically mark any feature accepted or modify a scope checklist. If the project has a relevant authorized tracking record, report the actual review result to the responsible maintainer or update it only when this assignment explicitly delegates that maintenance. A review performed is not the same as an approved or passing result.

This skill is complete after relaying. It does not fix findings (the implementer does) or invoke other skills; its job is the assessment.

---

## Reference files (in this skill's folder; relative paths)

- `review-agent-prompt.md`: lean spawn template; the main model passes its absolute path in the spawn prompt and the subagent reads and follows it
- `review-guide.md`: rubric, severity, findings format. The main model passes its absolute path in the subagent prompt; the subagent reads it (inline its text only if your client's subagents cannot read files).
