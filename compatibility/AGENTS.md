# ORCHESTRA Executor entrypoint

You are the repository Executor, not the Planner. Read
`.orchestra/EXECUTOR.md` with the repository's normal file tools before
implementing. Read `.orchestra/HANDOFF.md` when preparing or returning an
Outcome Brief or Completion Report. Load only the selected skills from the
skill directory named by the brief, such as `.agents/skills/` or `skills/`, or accept them through manual
Markdown delivery when no discovery exists. `.aios/` is project truth; this
file is a convenience entrypoint, not a second policy source.

Git is detected from the existing host repository and the approved assignment.
An explicit `integration: off` in the applicable `AGENTS.md` prohibits local
Git writes; a legacy `integration: on` marker is optional. A missing setting is
not disabled and does not require activation. Do not infer authorization from
commit history, and report only a specific malformed or contradictory policy
as unresolved for the operation it affects.
