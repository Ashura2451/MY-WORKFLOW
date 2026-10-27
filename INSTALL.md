# Install and update ORCHESTRA

This is the single agent-readable installation procedure, not an installer
program. Complete every applicable part in one execution using ordinary
readable Markdown and, when available, the selected environment's normal file
and version-control capabilities. It installs no runtime, package, service,
database, or Planner context. Installing ORCHESTRA also initializes missing
consumer `.aios/` scaffolding; no second setup procedure is needed.

Canonical source:

```text
https://github.com/Ashura2451/MY-WORKFLOW.git
```

## Universal delivery

The universal fallback is manual delivery. Give the selected Planner
environment `PLANNER.md` and the selected Executor environment the packet plus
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
   Record any paths that the local-only policy below covers if they are
   already tracked by Git before changing files.
2. Obtain the source repository at the requested release, tag, or commit. If
   none is supplied, record the current `main` commit before copying.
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
     canonical URL, source commit or tag, installation date, selected
     profile, native skill directory, and copied paths. Preserve existing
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
   an existing equivalent rule that already covers its path and do not
   duplicate that entry. Any custom provider entrypoint, skill directory, or
   other AI file explicitly used as developer-local setup must also be covered
   by an exact, root-anchored path in this block.

   ```gitignore
   # BEGIN ORCHESTRA LOCAL-ONLY AI ARTIFACTS
   # Consumer project truth and generated Executor context.
   /.aios/
   /.orchestra/
   # Installed root-level Executor entrypoints.
   /AGENTS.md
   /CLAUDE.md
   /GEMINI.md
   # Installed Copilot entrypoint.
   /.github/copilot-instructions.md
   # Native Agent Skills destinations supported by this procedure.
   /.agents/skills/
   /.github/skills/
   /.claude/skills/
   /.gemini/skills/
   # END ORCHESTRA LOCAL-ONLY AI ARTIFACTS
   ```

   `.aios/` is consumer-owned local truth; `.orchestra/` contains installed
   Executor guidance, metadata, contracts, governance, and related working
   context. The entrypoint and skill-directory rules cover ORCHESTRA files
   installed for the selected profile, not every provider location whether
   used or not. These files are intentionally not distributed when another
   developer clones the application repository.

   This procedure does not install `.agent/`, `.cursor/`, `.cursorrules`,
   `.windsurf/`, `.windsurfrules`, `.codex/`, `.roo/`, `.clinerules/`,
   `.continue/`, `.opencode/`, `.aider.conf.yml`, `.github/instructions/`,
   or `.github/prompts/`. These are not ignored by default because this
   install does not create them and they may be project-owned shared
   configuration. A root `CLAUDE.md` or `GEMINI.md` is covered only when it
   is the selected entrypoint above. If a consumer explicitly uses another
   path as developer-local setup, add only that exact path; never ignore all
   of `.github/`, all Markdown, or generic configuration files.

8. Verify the complete result before reporting installation:

   - Confirm all three `.aios/` files exist and retain their uninitialized
     status unless the consumer has separately approved and populated them.
   - Confirm `.orchestra/EXECUTOR.md`, `.orchestra/HANDOFF.md`, the complete
     `contracts/` and `governance/` context, source metadata, the selected
     native entrypoint, and every canonical skill file/support file are
     present. Compare managed files with the selected source; report local
     differences rather than silently accepting or replacing them.
   - Run `git check-ignore -v --` for every installed local-only path,
     including `.aios/`, `.orchestra/`, the selected entrypoint, and the
     selected skill directory. Run `git ls-files --full-name --` for the
     covered paths to detect already-tracked files. An ignore rule does not
     protect tracked files. Report every exact tracked path as a conflict;
     do not remove it from the index, rewrite history, or discard work. The
     authorized repository owner must remediate tracked-path conflicts
     separately. If a covered entrypoint or directory is intentionally
     project-owned and meant to be shared, resolve that ownership before
     applying the local-only rule to it.
   - Review the final diff and confirm no product source or unrelated user
     content was changed. Report any unresolved context, skill, entrypoint,
     ignore, or tracked-path conflict explicitly.

The consumer's `.aios/` remains the only canonical project-truth directory.
It is actively maintained local truth: update only affected sections and
record actual results. `.orchestra/` contains operational Executor context,
not truth; synchronize it when source instructions, the selected profile,
installation, or generated context changes, not after every trivial code edit.
Under this policy, these local installations are intentionally not distributed
by cloning the application repository. The selected native skill directory is
the only automatically discoverable skill copy.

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
the ignore and tracked-path boundaries as part of the same operation. The
following steps add conflict-aware source synchronization; they are not a
separate project setup procedure.

1. Read `.orchestra/ORCHESTRA-SOURCE.md` and identify the installed commit,
   profile, and native skill directory.
2. Obtain the requested newer source commit and compare every managed file
   before replacement. Use `git diff --no-index` or the IDE's file comparison;
   do not copy over local changes blindly.
3. Classify each managed path:

   - unchanged locally: safe to update after review;
   - locally modified: stop and show the source/local diff for reconciliation;
   - missing locally: safe to add after review;
   - removed upstream: do not delete automatically; confirm whether the local
     file is user-authored or an obsolete managed file.

4. Apply only reviewed changes inside `.orchestra/`, the selected native skill
   directory, and the selected entrypoint. Update source metadata and retain
   old/new revision identifiers when practical.
5. Do not create a second provider skill directory or duplicate full policy in
   a compatibility file. A Copilot core is intentionally concise; a Claude
   entrypoint uses explicit imports.
6. Run the consumer project's own tests or checks required by its instructions
   and report the actual commands. A framework-instruction update does not
   justify changing application code.

If an update cannot be reconciled safely, leave local files intact and return a
Result Packet describing the conflict. ORCHESTRA intentionally has no
silent-overwrite synchronization command.
