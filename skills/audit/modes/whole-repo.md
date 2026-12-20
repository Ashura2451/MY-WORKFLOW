# Audit mode: whole-repository inspection

Trigger: an established repository needs a whole-repository context map or gap analysis.

1. Inspect the root and workspace structure, relevant manifests, executable scripts, CI/deployment configuration, entrypoints, representative code areas, tests, and existing instructions.
2. Follow repository boundaries. In a monorepo, identify workspaces and shared packages, but do not create a stub document for every workspace.
3. Summarize actual stack, commands, major components, data/integration/security boundaries, and non-obvious conventions. Separate observed facts from inference.
4. Compare the summary with .aios truth, existing specs, AGENTS.md and provider instructions. Report contradictions with source paths and evidence.
5. Recommend AGENTS.md only when durable, non-obvious context would otherwise be repeatedly rediscovered or a recurring failure prevented. Create or update only when requested or authorized; absence alone is not a gap.
6. Add nested context only for distinct areas with important local knowledge. Prefer source links over copied inventories, and never one file per folder.
7. Do not turn this scan into a repository-wide refactor, tool-install sweep, dependency audit, or cleanup unless separately authorized.

Read agent-prompt.md when writing context. Report scanned areas, unavailable areas, context files changed/proposed, and remaining uncertainty. Do not imply that a static scan verified live runtime behavior.
