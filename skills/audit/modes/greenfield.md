# Audit mode: greenfield context

Trigger: the project is new or has been scaffolded, and the owner requests repository context or an audit.

1. Inspect the actual manifest, lockfile, scaffold, available scripts, framework conventions, and approved product/architecture context.
2. Infer the ordinary stack and engineering conventions from the repository and current professional practice. Do not ask the owner to select architecture style, module layout, type strictness, linter, formatter, test framework, pre-commit hooks, Git cadence, or CI unless a genuinely consequential owner preference or policy is not inferable.
3. Recommend a coherent starting setup in plain language. Ask only for a decision the owner owns and that changes product intent, operational policy, commercial constraints, or material risk.
4. Do not install packages, create CI, initialize Git, or change configuration without the authorization required for that side effect.
5. Write AGENTS.md only when the owner requests it or a concise context file will preserve durable facts not already clear from manifests, scripts, or truth files. Keep it short and link to the actual sources.
6. Report what was inspected, what was inferred, recommendations, unresolved decisions, and any capability that could not be verified.

If the scaffold does not exist yet, do not invent its stack or commands. Ask only for the product/stack decision that is genuinely needed to proceed.
