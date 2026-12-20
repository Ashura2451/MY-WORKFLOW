# Audit mode: area inspection

Trigger: a specific repository path or area was supplied.

1. Check that the path exists. If not, report the exact missing path and stop.
2. Read the nearest project context, relevant .aios truth, applicable specs, the area's key source files, tests, local configuration, and relevant consumers.
3. Report the area's responsibility, commands, conventions, integrations, risks, and material gaps. Compare these with root context where present.
4. Do not create a root AGENTS.md merely because it is absent. Do not create a nested AGENTS.md unless distinct, durable area knowledge would materially help future work.
5. Preserve curated files. For a new file, write only when requested or authorized. For an existing curated file, propose changes rather than overwriting it.
6. If a fact belongs in root context, provide the exact suggested line and rationale. Do not ask the owner to decide ordinary technical conventions.

Report observed evidence, assumptions, changes/proposals, and what could not be inspected.
