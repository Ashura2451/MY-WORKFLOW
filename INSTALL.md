# Install and update ORCHESTRA

This is the single agent-readable installation procedure, not an installer
program. Complete every applicable part in one execution using ordinary
readable Markdown and, when available, the selected environment's normal file
and version-control capabilities. It installs no runtime, package, service,
database, or Planner context. Installing ORCHESTRA also initializes missing
consumer `.aios/` scaffolding; no second setup procedure is needed.

## Truth backup and interrupted installation recovery

Before a migration or update, the consumer owner should make a secure,
owner-controlled backup of `.aios/` and any relevant `.orchestra/` metadata.
Do not upload that backup to the framework repository or treat it as a source
of truth. Preserve the original bytes and record the source revision.

If installation is interrupted, leave current files in place. Record which
paths completed, the source revision, conflicts, and the stopping point, then
rerun the conflict-aware procedure rather than overwriting blindly. Restore
from backup only after reviewing the conflict and the intended change. Before
declaring recovery complete, verify `.aios/vision.md`, `.aios/architecture.md`,
`.aios/repo_truth.md`, and every reported conflict. This is a manual recovery
protocol; it creates no backup service or runtime dependency.

Canonical source:

```text
https://github.com/Ashura2451/MY-WORKFLOW.git
```

## Universal delivery

The universal fallback is manual delivery. Give the selected Planner
environment `PLANNER.md` and the selected Executor environment the Outcome Brief plus
the relevant `EXECUTOR.md`, `HANDOFF.md`, `SKILL.md` files, and referenced
support files. No proprietary discovery mechanism, subscription, operating
system, or host application is required.

When the Executor can inspect the repository, it can read the same Markdown
from ordinary paths such as `.orchestra/` and a selected skill directory. When
the environment supports native instruction or Agent Skills discovery, the
profiles below are optional conveniences. They are examples of delivery
locations, not a whitelist or definition of supported models, vendors, IDEs,
or agents.

If the environment cannot edit files, run commands, access the repository,
research externally, or inspect rendered output, preserve the corresponding
quality requirement and report the limitation as `BLOCKED` or `NOT VERIFIED`.
Use a bounded Evidence Request, supplied files, or an authorized human/tool
operator where appropriate.

## Git capability and migration

Git is an existing host capability, not an installation-managed service. Before
copying or updating context, inspect the approved workspace read-only: detect
whether Git is usable and whether an existing repository is present. Do not
create a repository, branch, worktree, clone, or commit as part of installation
merely because Git is available.

For an existing consumer:

- Preserve an explicit `## Git` block and every owner setting byte-for-byte.
  `integration: off` is an explicit prohibition on local Git writes and must
  remain effective. A legacy `integration: on` marker may remain, but it is
  not required to enable ordinary local Git behavior.
- If the block or `integration` field is absent, do not add one and do not
  treat the absence as `off`. An approved Executor assignment may use the
  existing repository for ordinary local inspection and checkpoints under the
  normal owner/project authorization rules.
- Do not infer authorization from prior commits or metadata, and do not infer
  prohibition from their absence. If an applicable instruction is malformed or
  contradictory, report the specific conflict and classify only the affected
  consequential operation as `unresolved`; do not disable unrelated local
  work.

For a new consumer, do not generate a Git activation field. Leave optional Git
preferences absent unless the owner wants to record them, and record an
explicit `integration: off` only when the owner intentionally prohibits local
Git writes. Installation and update still preserve existing user work and do
not perform remote or destructive Git operations.

## Optional native Executor profiles

Install the common context plus one native skill location only when the
selected environment benefits from it. Do not create every profile “just in
case.”

| Executor profile | Always-loaded entrypoint | Agent Skills directory |
|---|---|---|
| OpenAI Codex CLI / IDE | `AGENTS.md` | `.agents/skills/` |
| GitHub Copilot in VS Code | `.github/copilot-instructions.md` | `.github/skills/` |
| Claude Code | `CLAUDE.md` with explicit `@` imports | `.claude/skills/` |
| Gemini CLI | `GEMINI.md` with explicit `@` imports | `.agents/skills/` or `.gemini/skills/` |
| Other Agent Skills client | its documented entrypoint | its documented project directory |

GitHub Copilot's repository-wide file must contain the short Executor core;
the IDE does not promise to follow a Markdown pointer as an automatic import.
Claude's `@.orchestra/EXECUTOR.md` imports are explicit Claude Code behavior.
Codex discovers `AGENTS.md` from the applicable repository directories, while
Gemini supports `GEMINI.md` imports and `.agents/skills/` as a workspace skill
location. If a different IDE has its own supported entrypoint, use that
documented profile and keep one native skill directory.

These choices follow the [GitHub Copilot customization
matrix](https://docs.github.com/en/copilot/reference/customization-cheat-sheet),
the [VS Code repository-instructions
guidance](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions-in-your-ide/add-repository-instructions-in-your-ide),
[Codex repository guidance](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-5.3-codex),
[OpenAI repository-local skills guidance](https://developers.openai.com/blog/skills-agents-sdk),
[Claude Code memory imports](https://docs.anthropic.com/en/docs/claude-code/memory),
[Gemini CLI skills](https://geminicli.com/docs/cli/skills/),
[Gemini CLI memory files](https://geminicli.com/docs/cli/gemini-md/),
and the [Agent Skills specification](https://agentskills.io/specification).

## Single installation procedure

In the consumer repository:

1. Inspect the working tree and preserve unrelated user changes. Do not
   overwrite existing instructions, skills, execution context, or truth files.
   Identify the selected native profile and inspect `.gitignore`,
   `.aios/`, `.orchestra/`, the native skill directory, and the entrypoint.
   Inspect Git capability and the applicable owner/project policy using the
   migration section above. No activation setting is required for an existing
   repository.
   Record any paths that the local-only policy below covers if they are
   already tracked by Git before changing files.
2. Obtain the source repository at the requested release, tag, or commit.
   Resolve the requested ref to a full immutable commit SHA before copying. If
   none is supplied, identify the repository's actual default branch from
   hosting metadata or a locally verified default-branch reference, then
   resolve it to a full commit SHA. Do not assume `main` or `master`. Record
   both the requested ref and resolved SHA; if no ref can be verified, stop and
   obtain an explicit source revision rather than recording a floating branch.
3. Review these canonical source files from that checkout:

   ```text
   EXECUTOR.md
   HANDOFF.md
   contracts/
   governance/
   skills/
   templates/vision.md
   templates/architecture.md
   templates/repo_truth.md
   compatibility/AGENTS.md
   compatibility/.github/copilot-instructions.md
   compatibility/CLAUDE.md
   compatibility/GEMINI.md
   ```

4. Initialize or complete the consumer's `.aios/` during this same procedure:

   - If `.aios/` does not exist, create it and copy the three canonical
     templates to `.aios/vision.md`, `.aios/architecture.md`, and
     `.aios/repo_truth.md`.
   - If `.aios/` already exists, preserve every existing file byte-for-byte
     and add only any of those required files that are missing. Do not replace
     an existing file, even if it resembles a template.
   - Keep all three files explicitly marked `UNINITIALIZED TEMPLATE`. Do not
     fill them with inferred intent, architecture, repository facts, or
     approval. Leave repository-truth metadata placeholders intact unless the
     consumer commit and layout are actually inspected; never substitute the
     ORCHESTRA source revision for the consumer revision. Repository semantics
     remain unknown until inspected and reviewed by the consumer.
   - Leave unrelated `.aios/` content untouched. An existing partial
     initialization is completed by adding missing required files, not by
     rebuilding the directory.

5. Install the required Executor context and skills. Add missing paths only:
   preserve existing files; if an existing managed file differs from the
   selected source, leave it unchanged and report the exact conflict for
   review rather than overwriting it.

   - Add `EXECUTOR.md`, `HANDOFF.md`, `contracts/`, and `governance/` from the
     canonical source to `.orchestra/`. Keep the complete required context.
     Do not copy `PLANNER.md`, Python files, packaging files, or `templates/`
     into `.orchestra/`.
   - Copy the complete `skills/` tree, including each skill's supporting
     files, into the one native skill directory for the chosen profile. Do
     not create duplicate provider skill directories.
   - Create `.orchestra/ORCHESTRA-SOURCE.md` if absent, recording the
     canonical URL, requested ref (tag, branch, or commit), resolved full
     source commit SHA, installation date, selected profile, native skill
     directory, and copied paths. Preserve existing
     metadata; reconcile it explicitly when it describes another install.
     This is installation metadata, not project truth.

6. Install the selected native entrypoint if absent:

   - Copilot: use `compatibility/.github/copilot-instructions.md` at
     `.github/copilot-instructions.md`;
   - Claude: use `compatibility/CLAUDE.md` at root `CLAUDE.md`;
   - Codex: use `compatibility/AGENTS.md` at root `AGENTS.md`;
   - Gemini CLI: use `compatibility/GEMINI.md` at root `GEMINI.md`;
   - another generic agent: use the compatible entrypoint documented by that
     agent, starting from `compatibility/AGENTS.md` when it supports
     `AGENTS.md`.

   If the target already exists, preserve it and merge only the smallest
   reviewed addition needed to discover the installed context. Never replace
   user-owned instructions. If that integration cannot be done without
   changing their meaning, leave it intact and report the entrypoint conflict.

7. Install the local-only AI-artifact policy in `.gitignore` as part of this
   same procedure. Preserve all existing content and unrelated ignore rules.
   If the labelled block below already exists, update it rather than
   appending another. Preserve custom exact rules in the block for local-only
   paths still in use; remove one only after confirming that path is no longer
   used. If the block does not exist, add it. Before adding a rule, recognize
   an existing equivalent rule anywhere in `.gitignore` that already covers
   its path and do not duplicate that entry. This policy applies to known
   AI-specific setup whether ORCHESTRA or another provider created it. The
   block covers the established locations below so consumers do not need to
   append provider rules manually.

   ```gitignore
   # BEGIN ORCHESTRA LOCAL-ONLY AI ARTIFACTS
   # Consumer project truth and installed ORCHESTRA execution context.
   /.aios/
   /.orchestra/
   # Root-level AI agent instructions, including personal Claude instructions.
   /AGENTS.md
   /CLAUDE.md
   /CLAUDE.local.md
   /GEMINI.md
   /QWEN.md
   # Agent clients, local context, rules, skills, prompts, and configuration.
   /.agent/
   /.agents/
   /.claude/
   /.cursor/
   /.codex/
   /.windsurf/
   /.roo/
   /.clinerules/
   /.cline/rules/
   /.continue/
   /.opencode/
   /.gemini/
   # Qwen's explicit per-project local instruction file; shared settings stay visible.
   /.qwen/QWEN.local.md
   # Kiro project steering instructions; other .kiro/ project data is preserved.
   /.kiro/steering/
   # AI-specific root configuration files.
   /.cursorrules
   /.windsurfrules
   /.aider.conf.yml
   /.aiderignore
   /.roomodes
   # GitHub Copilot instructions, prompts, agents, and skills.
   /.github/copilot-instructions.md
   /.github/instructions/
   /.github/prompts/
   /.github/agents/
   /.github/skills/
   # END ORCHESTRA LOCAL-ONLY AI ARTIFACTS
   ```

   The policy covers `.aios/` local project truth; `.orchestra/` installed
   Executor guidance and metadata; recognized root agent instructions; and
   known provider-specific rules, prompts, skills, steering, and local
   configuration. It applies even when those paths were created by a
   different AI tool or are not the active Executor profile. Kiro steering
   and Cline rule locations are included because they are persistent
   workspace instructions ([Kiro steering](https://kiro.dev/docs/steering/),
   [Cline rules](https://docs.cline.bot/customization/cline-rules/)).
   These local AI instructions and setup are intentionally not distributed
   when another developer clones the application repository.

   Rules are anchored at the consumer repository root and limited to
   identifiable AI-specific paths. Do not ignore all of `.github/`, every
   hidden directory, Markdown files, or generic project configuration.
   Qwen's `.qwen/QWEN.local.md` is explicitly personal; the broader
   `.qwen/` directory is not ignored because provider settings there may be
   shared project configuration ([Qwen memory files](https://github.com/QwenLM/qwen-code/blob/main/docs/users/features/memory.md)).
   `.github/workflows/`, issue and pull-request templates, `CODEOWNERS`,
   application source, tests, dependencies, migrations, deployment files,
   `README.md`, and ordinary project documentation remain trackable unless a
   separate project rule says otherwise. Do not add a generic project file
   such as `CONVENTIONS.md` to the AI block merely because an agent reads it.
   When a consumer deliberately shares an AI instruction with teammates,
   decide whether it is genuinely project source before overriding this
   local-only policy; `.gitignore` does not prevent an explicit force-add.

8. Verify the complete result before reporting installation:

   - Confirm all three `.aios/` files exist and retain their uninitialized
     status unless the consumer has separately approved and populated them.
   - Confirm `.orchestra/EXECUTOR.md`, `.orchestra/HANDOFF.md`, the complete
     `contracts/` and `governance/` context, source metadata, the selected
     native entrypoint, and every canonical skill file/support file are
     present. Compare managed files with the selected source; report local
     differences rather than silently accepting or replacing them.
   - Run `git check-ignore -v --` against representative files from every
     policy rule and `git ls-files --full-name --` for all covered paths to
     detect already-tracked files, including AI setup not installed by
     ORCHESTRA. An ignore rule does not protect tracked files. Report every
     exact tracked path as a conflict; do not remove it from the index, rewrite
     history, or discard work. The authorized repository owner must remediate
     tracked-path conflicts separately. The policy does not erase existing
     commit history, and users can deliberately override an ignore rule.
   - Review the final diff and confirm no product source or unrelated user
     content was changed. Report any unresolved context, skill, entrypoint,
     ignore, tracked-path, or Git policy conflict explicitly. Report Git
     capability, repository presence, and any explicit prohibition separately.

The consumer's `.aios/` remains the only canonical project-truth directory.
It is actively maintained local truth: update only affected sections and
record actual results. `.orchestra/` contains operational Executor context,
not truth; synchronize it when source instructions, the selected profile,
installation, or generated context changes, not after every trivial code edit.
Under this policy, these local installations are intentionally not distributed
by cloning the application repository. The consumer `.gitignore` policy in
step 7 also excludes the known AI-specific setup locations used by other
providers. The selected native skill directory is the only automatically
discoverable ORCHESTRA skill copy.

## Verify loading in the selected agent

Use the provider's own context or memory inspection after installation; a
filesystem copy alone proves layout, not live agent loading. For Codex, start a
repository session and confirm that the root `AGENTS.md` affects the session,
then request a selected skill by its name. For Copilot, inspect the response's
References/context when available and confirm the short core is present. For
Claude, use its memory view to confirm the root `CLAUDE.md` and its `@` imports.
For Gemini, use `/memory show` and `/skills list` (or the provider's current
equivalents) to confirm `GEMINI.md` and the selected skill directory. Record
any provider session that cannot be run as `NOT VERIFIED`; do not infer live
loading from file presence alone.

## Update an existing installation

For every consumer, including an existing installation, complete the single
installation procedure above. It checks or initializes `.aios/` and verifies
the comprehensive AI-artifact ignore and tracked-path boundaries as part of
the same operation. The
following steps add conflict-aware source synchronization; they are not a
separate project setup procedure.

1. Before changing an existing installation, create an owner-controlled,
   readable backup of the affected AI instruction/configuration assets. Record
   its location and the installed revision; keep it outside tracked application
   paths or in an ignored owner-only location. A backup is recoverability
   evidence, not project truth.
2. Read `.orchestra/ORCHESTRA-SOURCE.md` and identify the installed commit,
   profile, native skill directory, and prior managed paths. Inventory the
   effective local instruction set before copying: root and applicable nested
   `AGENTS.md`/`AGENTS.override.md`, the selected provider entrypoint, any
   alternative provider instruction or skill directories that can be
   discovered, and the paths each active entrypoint references. Existing files
   are neither automatically active nor automatically harmless; classify them
   as active, dormant, superseded, or uncertain from the selected host's
   documented discovery behavior.
   Reinspect Git capability and applicable policy using the migration section
   above. Preserve an explicit prohibition or legacy marker; an absent setting
   remains absent and does not disable ordinary local Git behavior or require a
   new owner activation choice.
3. Resolve the requested update ref (tag, branch, or commit) to a full
   immutable source commit SHA before comparing or copying. Record both the
   requested ref and resolved SHA. Do not follow a floating branch during the
   update. Use this exact commit for a three-way comparison of prior source,
   local installation, and target source for every managed file before
   replacement. Use `git diff --no-index` or the IDE's file comparison; do
   not copy over local changes blindly. When prior source is unavailable, use
   installed metadata and path/reference evidence, preserve unknown provenance,
   and report the limitation. Advance `.orchestra/ORCHESTRA-SOURCE.md` to the
   new requested ref and resolved SHA only after the complete update is
   reconciled and validated; preserve the previous metadata if conflicts remain.
4. Classify each managed path:

   - unchanged locally: safe to update after review;
   - locally modified: stop and show the source/local diff for reconciliation;
   - missing locally: safe to add after review;
   - removed upstream: do not delete automatically; confirm whether the local
     file is user-authored or an obsolete managed file.

5. Reconcile the selected entrypoint, not only its file bytes. Preserve
   project-specific constraints, but replace or retire only confirmed
   framework-owned legacy blocks, obsolete imports, duplicate entrypoint
   sections, or references to missing managed context. A Markdown link does
   not itself load instructions. If ownership or a conflict is uncertain, leave
   the content intact and report it rather than silently treating preservation
   as a complete migration.
6. Compare discoverable skill directories by skill `name`, not file count
   alone. Confirm the selected directory contains every target skill and
   support file, identify duplicate names and stale alternate copies, and
   classify upstream-removed/renamed skills before retirement. Do not delete
   independently authored or unknown-provenance skills; isolate a confirmed
   obsolete framework-owned copy only when it would otherwise remain active.
7. Apply only reviewed changes inside `.orchestra/`, the selected native skill
   directory, and the selected entrypoint. Update source metadata and retain
   old/new revision identifiers when practical. Verify every active entrypoint
   reference resolves, every required support file exists, no known active legacy conflict remains, the backup is still readable, and source metadata describes the resulting installation.
8. Do not create a second provider skill directory or duplicate full policy in
   a compatibility file. A Copilot core is intentionally concise; a Claude
   entrypoint uses explicit imports.
9. Run the consumer project's own tests or checks required by its instructions
   and report the actual commands. A framework-instruction update does not
   justify changing application code.

If an update cannot be reconciled safely, leave local files intact and return a
Completion Report describing the conflict. ORCHESTRA intentionally has no
silent-overwrite synchronization command.

## Migrate the legacy Planner-supervised workflow

Older installations may describe the handoff as an `Execution Packet` and
`Result Packet`, require the Planner to audit every result, or split one user
outcome into separate implementation assignments. These are legacy names and
procedures, not a second supported architecture.

During an update:

1. Preserve owner-authored instructions, local truth, and unrelated files.
2. Map the old packet fields into the Outcome Brief in `HANDOFF.md`; retain
   requirements, decisions, exclusions, authorization, and source identity.
3. Map the old result fields into a Completion Report; retain actual commands,
   evidence, failures, risks, and unverified criteria.
4. Remove or reconcile only confirmed framework-owned instructions that force
   routine Planner approval, component-level milestones, duplicated evidence
   archives, or unnecessary worktrees. If ownership is uncertain, leave the
   content in place and report the conflict.
5. Treat Planner review as optional/product-fitness review for consequential
   boundaries. The Executor owns ordinary in-scope implementation and
   remediation after the outcome is authorized.

No migration step changes the local-only policy for `.aios/`, `.orchestra/`,
or provider-specific AI setup. A migration is complete only when the active
entrypoint points to the updated context, owner modifications remain intact,
and any unresolved legacy conflict is explicitly reported.
