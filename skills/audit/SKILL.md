---
name: audit
description: "Inspect a repository or project area, identify material context gaps and contradictions, and maintain concise optional agent context only when it adds durable value. Never confuse AGENTS.md context with canonical project truth."
---

# Repository inspection and context audit

Use when the Business Owner or Executor needs a repository map, project-context gap analysis, greenfield context setup, area inspection, or reconciliation of existing guidance. Do not run a whole-repository audit as a mandatory precondition to ordinary development.

## Authority and truth

The consumer project's canonical truth is its designated truth system, normally:
- `.aios/vision.md`: approved product intent;
- `.aios/architecture.md`: intended architecture and ratified decisions;
- `.aios/repo_truth.md`: observed repository reality and validation.

`AGENTS.md` is optional, concise project operating context. It is not canonical truth, does not replace manifests, executable scripts, specifications, or the files that own product decisions, and is not required in every repository. Provider-specific entrypoints may point to it when the selected host supports that behavior; do not duplicate context across files.

## What this skill does

- Inspects the requested repository or area and reports observed structure, commands, dependencies, conventions, and material unknowns.
- Compares existing project context with the actual codebase and relevant canonical truth.
- Identifies durable, non-obvious knowledge that future agents would otherwise repeatedly miss.
- Creates or updates concise AGENTS.md context only when requested or when the evidence shows clear ongoing value.
- Preserves curated instructions and reports contradictions rather than silently resolving ownership disputes.

It does not own feature specs, product scope, canonical .aios truth, implementation, testing, deployment, or comprehensive cleanup. Use the appropriate existing skill for those responsibilities.

## Proportionality rules

- Do not create AGENTS.md merely because it is absent. A repository with clear manifests, scripts, documentation, and conventional structure may need no additional context file.
- Do not create one nested context file per workspace, module, or folder. Add one only where the area has meaningful local conventions, commands, integrations, hazards, or constraints that are not already discoverable.
- Do not ask a greenfield owner to select architecture patterns, folder structures, linters, formatters, test frameworks, Git conventions, or CI before work can begin. Infer from the stack and established practice, then recommend defaults. Ask only for an owner-owned preference or policy that cannot be inferred and materially affects the project.
- Agent Skills and MCP discovery is optional. Do not run broad registry searches or offer a mandatory discovery panel. Use connected tools when relevant; request the required owner action before installing or connecting anything.
- Prefer a short evidence summary over a new document. If a context file is justified, capture only durable facts and links to their actual sources. Avoid copying entire policies or volatile implementation details.

## Phases

- **Greenfield:** inspect approved product context and actual manifests/scaffold. Infer the stack and ordinary conventions. Report recommended defaults and genuine owner decisions; create concise context only when requested or when it prevents repeated costly discovery.
- **Established repository without root context:** map the relevant repository structure, entrypoints, manifests, test/deploy commands, and existing instructions. Recommend a root context file only if material non-obvious facts deserve a durable home.
- **Area audit:** inspect the requested area, nearby consumers/tests/configuration, and applicable truth/context. Create or propose nested context only for genuinely distinct local knowledge.
- **Gap-fill:** compare current context with repository reality. Fix only clear factual inaccuracies where authority allows; preserve curated prose and present contradictions for human resolution.

Resolve ambiguity with one direct question only when it materially changes the audit scope. Otherwise make a reasonable assumption and state it.

## Writing and preservation

Never overwrite existing AGENTS.md, provider instructions, .aios truth, or owner-authored specifications. Add only approved, evidence-backed facts. If a correction requires rewriting curated prose, show the exact conflict and let the responsible owner decide. Do not silently migrate provider instructions; preserve original content and request authorization where a move is necessary.

When context is written, keep the root short and global. Nested context belongs alongside code only when its local knowledge is genuinely distinct. Link to real project sources for commands, token systems, deployment, and policies rather than duplicating them.

## Report

State the scope inspected, repository facts actually observed, important context gaps or contradictions, files changed (if any), and unverified areas. Do not claim a full scan or live tool capability that was not exercised.

## References

- `agent-prompt.md`: concise context-writing and reconciliation rules.
- `modes/greenfield.md`, `modes/whole-repo.md`, `modes/area.md`, `modes/gapfill.md`: optional phase guidance.
- `modes/tool-skills.md`: optional targeted discovery when it materially helps.
