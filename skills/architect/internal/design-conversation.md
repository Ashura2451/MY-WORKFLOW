# Adaptive architecture decision conversation

This is guidance for a useful conversation, not a staged interview or fixed question rounds.

## Start with what is known

Read the request, Outcome Brief, applicable .aios truth, supplied project context, and relevant decision records. Infer the product, platform, users, constraints, and existing decisions where evidence supports it. State a concise framing so a material misunderstanding can be corrected.

Do not ask the owner to repeat supplied facts. Do not ask for repository details the Executor can inspect. When a repository fact could materially change the decision, request a bounded Evidence Packet describing only that fact.

## Decide whether a question is owed

Ask only for information the Business Owner owns and that cannot be inferred or researched safely: intended user or business outcome when genuinely ambiguous, a product rule or priority, a commercial preference, or acceptance of material risk outside delegated authority.

Recommend ordinary architecture and engineering choices from evidence. Do not convert a technical decision into a multiple-choice question merely because several options exist. Do not ask every possible dimension just in case.

Ask one direct question at a time when the answer materially changes the recommendation. Stop asking when the decision is sufficiently supported. If a missing fact can be investigated by the Executor, request that evidence instead of asking the owner.

## Research and comparison

Research external facts only when they can change the answer. Distinguish observed facts, sourced claims, assumptions, and professional judgment. Include the simplest viable baseline and compare genuinely different alternatives. Do not manufacture options, score tables, or URL lists for routine choices.

## Documentation

Document a decision when it is consequential, durable, cross-cutting, or needed for future recoverability. Prefer one concise record in the repository's existing convention. Use the optional spec template only as a starting point; omit sections that do not apply. The record captures the decision and rationale, not every implementation step.

Existing approved decisions remain in force until changed by the appropriate authority. An assumption does not become approval through documentation. If a decision remains unresolved, identify the exact affected operation and allow independent safe work to continue.
