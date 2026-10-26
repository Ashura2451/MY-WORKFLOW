# Install and update ORCHESTRA Executor instructions

This is an agent-readable procedure, not an installer program. It requires
only the IDE agent's normal Git and filesystem capabilities. It installs no
runtime, package, service, database, or Planner context.

Canonical source:

```text
https://github.com/Ashura2451/MY-WORKFLOW.git
```

## Choose one Executor profile

Install the common context plus the native skill location for the IDE agent
you actually use. Do not create every profile “just in case.”

| Executor profile | Always-loaded entrypoint | Agent Skills directory |
|---|---|---|
| GitHub Copilot in VS Code | `.github/copilot-instructions.md` | `.github/skills/` |
| Claude Code | `CLAUDE.md` with explicit `@` imports | `.claude/skills/` |
| Gemini-compatible agent | `GEMINI.md` | `.agents/skills/` or its documented project directory |
| Generic Agent Skills client | `AGENTS.md` | `.agents/skills/` or the client's documented project directory |

GitHub Copilot's repository-wide file must contain the short Executor core;
the IDE does not promise to follow a Markdown pointer as an automatic import.
Claude's `@.orchestra/EXECUTOR.md` imports are explicit Claude Code behavior.
If a different IDE has its own supported entrypoint, use that documented
profile and keep one native skill directory.

These choices follow the [GitHub Copilot customization
matrix](https://docs.github.com/en/copilot/reference/customization-cheat-sheet),
the [VS Code repository-instructions
guidance](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions-in-your-ide/add-repository-instructions-in-your-ide),
[Claude Code memory imports](https://docs.anthropic.com/en/docs/claude-code/memory),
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
   - Gemini-compatible agent: use `compatibility/GEMINI.md` at root `GEMINI.md`;
   - generic: use `compatibility/AGENTS.md` at root `AGENTS.md`.

   If the target file already exists, preserve it and merge the smallest
   reviewed addition. Never overwrite user-owned instructions.
8. Inspect the final diff. The installation must not modify product source,
   `.aios/vision.md`, `.aios/architecture.md`, or `.aios/repo_truth.md`.

The consumer's `.aios/` remains the only canonical project-truth directory.
`.orchestra/` contains common Executor context. The selected native skill
directory is the only automatically discoverable skill copy.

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
