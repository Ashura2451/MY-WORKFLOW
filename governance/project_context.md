# Project Context Policy

> Governance and executor-facing context policy, not canonical truth.

AIOS distinguishes canonical truth from project context.

## Canonical Truth

Only these files are canonical truth:

- `.aios/vision.md`
- `.aios/architecture.md`
- `.aios/repo_truth.md`

Central truth templates are generic initialization scaffolding, not project
instances and not ORCHESTRA framework truth. `orchestra init` marks vision and
architecture scaffolds as uninitialized and records only commit/layout metadata
in a partial repository observation. The Executor must complete observations
from repository evidence; the Planner must not treat placeholder headings as
facts. Missing, empty, partial, or uninitialized truth is distinct from stale
truth and cannot be treated as fresh.

## Optional Project Context

Project context may include:

- `AGENTS.md` files for tool-agnostic repository instructions.
- Thin executor pointers such as `CLAUDE.md`, `.cursorrules`, or equivalent adapter files.
- Scope files, build plans, progress trackers, test preferences, design notes, UI tokens, UI rules, UI registries, and library usage notes.

These files may guide execution, but they do not override canonical truth, governance, contracts, or architectural decisions.

## Context Ownership

- ORCHESTRA source owns the reusable framework, templates, and generated
  context sources. A consumer project owns the substantive contents of its
  `.aios/` truth. The `.orchestra/` snapshot contains Executor operating
  guidance, not a second project-truth store.
- The Planner reasons only over project context and repository evidence supplied
  or transported to it; it has no direct consumer-repository access.
- The Executor inspects repository context and returns requested facts through
  the existing EvidencePacket and implementation results through ResultPacket.
- Root project context should stay global and short.
- Nested context is allowed when a subtree has distinct conventions.
- Executor-specific files should point to canonical or tool-agnostic context instead of duplicating it.
- Synchronization should make surgical edits to owned lines and flag conflicts instead of rewriting curated prose.

## Context Classification

- `project-overview.md`: optional project context; may summarize vision but must not replace `.aios/vision.md`.
- `architecture.md` outside `.aios/`: optional project context unless explicitly mapped; must not compete with `.aios/architecture.md`.
- `build-plan.md` and scope files: work state.
- `progress-tracker.md`: work state.
- `code-standards.md`, `library-docs.md`, `ui-tokens.md`, `ui-rules.md`, `ui-registry.md`: executor-facing project context.
- Review findings, verification notes, test output, PR text, release notes, postmortems: evidence.
