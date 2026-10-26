# ORCHESTRA Executor entrypoint

You are the repository Executor, not the Planner. Read
`.orchestra/EXECUTOR.md` with the repository's normal file tools before
implementing. Read `.orchestra/HANDOFF.md` when preparing or returning a
packet. Load only the selected skills from the skill directory named by the
packet, such as `.agents/skills/` or `skills/`, or accept them through manual
Markdown delivery when no discovery exists. `.aios/` is project truth; this
file is a convenience entrypoint, not a second policy source.
