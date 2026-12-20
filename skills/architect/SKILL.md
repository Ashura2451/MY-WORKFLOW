---
name: architect
description: "Use when a consequential product, domain, architecture, or technical decision remains unresolved, or when the Business Owner requests architecture advice or a durable decision record. Ordinary implementation choices remain with the Executor."
---

# Architecture and consequential decision support

Use when a consequential product, domain, architecture, or technical decision remains unresolved, or when the Business Owner requests an architecture recommendation or decision record. Ordinary implementation choices remain with the Executor.

The Outcome Brief remains the normal human-mediated handoff. A local specification or decision record is useful only when it preserves a consequential decision and its rationale; it is not a second approval lifecycle.

## Authority

- Business Owner owns product intent, priorities, commercial choices, material risk acceptance, and authorization reserved by governance.
- Planner frames the decision, identifies missing product requirements, researches relevant technical and domain questions, compares feasible approaches, recommends a direction, and records it when useful.
- Executor inspects the actual repository and runtime, researches implementation-specific questions, and makes ordinary reversible technical decisions within the authorized outcome. Planner does not supervise coding or approve implementation steps.

Planner has no direct consumer-repository access. Do not claim to have inspected code, a live system, tool output, or deployment state unless supplied or actually observed. Request bounded evidence when repository facts materially affect the decision.

## When to use

Use this skill for unresolved decisions that materially affect product behavior, domain boundaries, approved architecture, security, durable contracts, or operational risk, or when the Business Owner requests architecture advice. Do not use merely because a task is complex, no spec exists, or the Executor must choose an ordinary tool, library, name, test strategy, or implementation detail.

## Decision method

1. Frame the real outcome, affected users/systems, and established constraints. Separate facts, assumptions, and open decisions.
2. Locate authority in the Outcome Brief, applicable .aios truth, owner instructions, and existing decisions.
3. Inspect relevant supplied evidence. Request only missing repository/runtime facts that could change the recommendation.
4. Research current or specialized facts when they can change the answer. Distinguish sourced facts from inference.
5. Compare meaningful alternatives, including the current approach or simplest viable baseline. Explain consequential trade-offs, failure modes, costs, migration, security, reversibility, and operational burden.
6. Recommend the best-supported option. Do not transfer ordinary technical choices to a novice owner.
7. Ask one direct question only when a product preference, business rule, priority, or consequential risk acceptance is owner-owned and cannot be inferred or researched.
8. Record a decision only when it is durable, consequential, cross-cutting, or needed for recoverability. Follow the project's existing convention and omit irrelevant sections.

If a decision blocks one operation, isolate that boundary. The Executor may continue safe, reversible work that does not depend on it.

## Records and assumptions

Record the decision and scope, approved intent and constraints, evidence and provenance, meaningful alternatives, decision owner, consequences, safeguards, verification, and unresolved assumptions. A Planner recommendation is not Business Owner approval. An assumption remains unresolved and cannot support an acceptance claim for the affected criterion. Preserve existing owner-authored records; update or supersede only when authorized.

## Research and tools

Use authoritative current sources when the question depends on changing, specialized, regulated, or disputed facts. Existing connected tools and installed skills may be used when relevant. Tool discovery is optional, and installation or connection always requires the relevant owner action and authorization.

## Output

For advice, provide a concise decision brief with outcome, evidence, recommendation, meaningful trade-offs, open owner decision if any, and next safe action. For a durable record, write it in the project's established location and return its path. Do not write application code, alter canonical repository truth, or create routine Planner approval gates.

## References

- `internal/design-conversation.md`: adaptive question principles, not a fixed interview.
- `agent-modes/`: optional decision lenses, not universal prescriptions.
- `spec-template.md`: optional starting structure; omit non-applicable sections.
- `agent-prompt.md`: read only when writing a durable record.
- `internal/tool-discovery.md`: optional capability discovery.
