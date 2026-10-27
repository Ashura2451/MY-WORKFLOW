# Install and update ORCHESTRA Executor instructions

This is an agent-readable procedure, not an installer program. It uses only
ordinary readable Markdown and, when available, the selected environment's
normal file and version-control capabilities. It installs no runtime, package,
service, database, or Planner context.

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

## Fresh installation

In the consumer repository:

1. Inspect the working tree and preserve unrelated user changes. Do not
   install into a dirty path without showing the owner the affected diff.
2. Obtain the source repository at the requested release, tag, or commit. If
   none is supplied, record the current `main` commit before copying.
3. Review these canonical source files from that checkout:

   ```text
   EXECUTOR.md
   HANDOFF.md
   contracts/
   governance/
   skills/
   compatibility/AGENTS.md
   compatibility/.github/copilot-instructions.md
   compatibility/CLAUDE.md
   compatibility/GEMINI.md
   ```

4. Create `.orchestra/` only if it does not exist. Copy `EXECUTOR.md`,
   `HANDOFF.md`, `contracts/`, and `governance/` into it. Do not copy
   `PLANNER.md`, Python files, tests, packaging files, or `templates/`.
5. Copy the complete `skills/` tree into the one native skill directory for
   the chosen profile. Keep each `SKILL.md` with its supporting files.
6. Create `.orchestra/ORCHESTRA-SOURCE.md` containing the canonical URL,
   source commit or tag, installation date, selected profile, native skill
   directory, and copied paths. This is installation metadata, not project
   truth.
7. Install the selected entrypoint only when absent:

   - Copilot: use `compatibility/.github/copilot-instructions.md` at
     `.github/copilot-instructions.md`;
   - Claude: use `compatibility/CLAUDE.md` at root `CLAUDE.md`;
   - Codex: use `compatibility/AGENTS.md` at root `AGENTS.md`;
   - Gemini CLI: use `compatibility/GEMINI.md` at root `GEMINI.md`;
   - another generic agent: use the compatible entrypoint documented by that
     agent, starting from `compatibility/AGENTS.md` when it supports
     `AGENTS.md`.

   If the target file already exists, preserve it and merge the smallest
   reviewed addition. Never overwrite user-owned instructions.
8. Inspect the final diff. The installation must not modify product source,
   `.aios/vision.md`, `.aios/architecture.md`, or `.aios/repo_truth.md`.

9. Enforce the consumer commit boundary before considering installation
   complete:

   - Preserve the existing `.gitignore` content. If it is missing, create it;
     otherwise append only the missing equivalent rules for `.aios/` and
     `.orchestra/` (also recognize equivalent anchored or `/**` forms). Do not
     duplicate equivalent rules or overwrite unrelated rules.
   - Run `git check-ignore -v -- .aios/ .orchestra/` (or the host's equivalent
     Git inspection) and confirm both directories are ignored. Run
     `git ls-files --full-name -- .aios/ .orchestra/` to detect tracked paths.
     An ignore rule does not protect an already tracked path: report any
     conflict for the authorized repository-maintenance process.
     Do not remove paths from the index or rewrite history as part of install.
   - If the ignore file cannot be updated safely, or a tracked-path conflict is
     present, stop before commit and report the exact path and blocker.

The consumer's `.aios/` remains the only canonical project-truth directory.
It is actively maintained local truth: update only the affected sections and
record actual results. `.orchestra/` contains generated operational Executor
context, not truth; synchronize it when source instructions, the selected
profile, installation, or generated context changes, not after every trivial
code edit. Under this policy, neither directory may be committed. The selected
native skill directory is the only automatically discoverable skill copy.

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

## Greenfield truth scaffolding

For a new project, copy the generic files under `templates/` into the
consumer's `.aios/` directory only after checking that no project-specific
truth exists. Replace every placeholder with approved project information.
Do not copy templates into `.orchestra/` and do not give the Planner invented
repository facts.
