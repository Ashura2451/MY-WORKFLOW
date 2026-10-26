# Install and update ORCHESTRA Executor instructions

This is an agent-readable procedure, not an installer program. It requires
only the IDE agent's normal Git and filesystem capabilities. It installs no
runtime, package, service, database, or Planner context.

Canonical source:

```text
https://github.com/Ashura2451/MY-WORKFLOW.git
```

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
   ```

4. Create `.orchestra/` only if it does not exist. Copy `EXECUTOR.md`,
   `HANDOFF.md`, `contracts/`, `governance/`, and `skills/` into it. Do not
   copy `PLANNER.md`, Python files, tests, packaging files, `templates/`, or
   the framework repository's project-maintainer files.
5. Create a local `.orchestra/ORCHESTRA-SOURCE.md` containing the canonical
   URL, source commit or tag, installation date, and the list of copied paths.
   This is installation metadata, not project truth.
6. If the consumer has no root `AGENTS.md`, copy the thin compatibility
   pointer from `compatibility/AGENTS.md`. If it has one, preserve it and add
   the equivalent pointer only after reviewing the surrounding instructions.
7. Create `.github/copilot-instructions.md` or `CLAUDE.md` only when that
   environment is used and the file is absent. Never overwrite an existing
   provider instruction file; merge a one-line pointer manually after review.
8. Inspect the final diff. The installation must not modify product source,
   `.aios/vision.md`, `.aios/architecture.md`, or `.aios/repo_truth.md`.

The consumer's `.aios/` remains the only canonical project-truth directory.
`.orchestra/` contains reusable Executor guidance and can be committed with
the project when the owner wants versioned instructions.

## Update an existing installation

1. Read `.orchestra/ORCHESTRA-SOURCE.md` and identify the installed commit.
2. Obtain the requested newer source commit and compare every managed file
   before replacement. For example, use `git diff --no-index` or the IDE's
   file comparison; do not copy over local changes blindly.
3. Classify each managed path:

   - unchanged locally: safe to update after review;
   - locally modified: stop and show the source/local diff for reconciliation;
   - missing locally: safe to add after review;
   - removed upstream: do not delete automatically; confirm whether the local
     file is user-authored or an obsolete managed file.

4. Apply only the reviewed changes inside `.orchestra/` and update the source
   metadata. Keep the old and new commit identifiers in the update note when
   practical.
5. Review compatibility pointers separately. Their job is only to point to
   canonical local Markdown; they must not become a second copy of Executor
   policy.
6. Run the consumer project's own tests or checks required by its instructions
   and report the actual commands. A framework-instruction update does not
   justify changing application code.

If an update cannot be reconciled safely, leave the local files intact and
return a Result Packet describing the conflict. ORCHESTRA intentionally has no
silent-overwrite synchronization command.

## Greenfield truth scaffolding

For a new project, copy the generic files under `templates/` into the
consumer's `.aios/` directory only after checking that no project-specific
truth exists. Replace every placeholder with approved project information.
Do not copy templates into `.orchestra/` and do not give the Planner invented
repository facts.
