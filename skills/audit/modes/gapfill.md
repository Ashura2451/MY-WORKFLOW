# Audit mode: context gap review

Trigger: the owner requests a review of existing project context, or the
repository has a root AGENTS.md and a relevant change makes its facts suspect.

This mode checks context, not every aspect of code quality. It is not a
mandatory phase for each task, and a missing AGENTS.md is not a defect.

1. Read the current root/nested AGENTS.md and selected provider entrypoints,
   if present, as operating context, not canonical truth.
2. Read relevant .aios truth, manifests, executable scripts, source evidence,
   and project docs that own the facts being checked.
3. Compare statements in context with actual repository reality. Separate
   confirmed stale instructions, harmless differences, ambiguous ownership,
   and facts that need live runtime verification.
4. Correct only clear factual errors in framework-managed context where the
   task authorizes it. Preserve curated user-owned prose; propose a diff for
   changes that alter meaning or authority.
5. Do not create nested files merely because a path has no local instructions.
   Recommend one only for durable, non-obvious area knowledge that will
   materially prevent repeated discovery or mistakes.
6. If no context write is justified, report that explicitly. Do not invent
   gaps or start a repository-wide cleanup, spec rewrite, or policy migration.

Report exact files/sections reviewed, evidence for each material discrepancy,
changes or proposed changes, and what remains uncertain. Mark runtime facts
NOT VERIFIED when not actually observed.
