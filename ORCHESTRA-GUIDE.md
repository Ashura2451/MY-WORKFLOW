# ORCHESTRA Guide

ORCHESTRA is a human-mediated Markdown workflow. Product names, model names,
host types, and testing tools are optional examples, not requirements.

## 1. Give the Planner its source

Copy [PLANNER.md](PLANNER.md) into a conversational environment and provide
the Business Owner's intent plus the relevant approved `.aios/` truth or
transported evidence. The Planner cannot inspect the Executor filesystem,
shell, Git, or local truth directly.

For an unfamiliar or consequential domain, the Planner researches terminology,
roles, workflows, risks, and relevant standards before choosing an outcome. It
also asks what would make the proposed product fail even if the requested
features worked. Optional features remain recommendations unless the owner
approves them.

## 2. Install Executor context

Follow [INSTALL.md](INSTALL.md) once in the consumer repository. The procedure
initializes missing `.aios/` templates, installs `.orchestra/` Executor context
and one selected skill directory, preserves owner modifications, and applies
the local-only policy for consumer truth and known AI setup. It does not copy
Planner instructions, install a runtime, or modify product code.

The local-only policy applies regardless of which provider created the files;
an ignore rule does not protect an already-tracked path.

If the environment cannot read or modify the repository, supply the relevant
Markdown manually and report unavailable actions as `BLOCKED` or `NOT VERIFIED`.
Do not assume a Markdown link automatically loads another file.

## 3. Send an Outcome Brief

For a meaningful outcome, copy one brief from [HANDOFF.md](HANDOFF.md):

```text
OUTCOME BRIEF
Outcome ID: checkout-journey
Intended capability: An authorized customer can complete a purchase, receive
confirmation, and find an accurate purchase record.
Context and current evidence: ...
Essential implied requirements: persistence, duplicate-submit handling,
authorization, failure recovery, and confirmation accuracy.
Critical journeys and product-gap findings: ...
Success criteria and required outcome evidence: ...
Approved constraints and exclusions: ...
Decisions, alternatives, and assumptions: ...
Capabilities / Executor research questions: ...
Authorization and stop conditions: ...
END OUTCOME BRIEF
```

The Executor reads the actual repository, resolves ordinary technical
dependencies, chooses its internal implementation sequence, and challenges
stale assumptions. The brief defines the outcome and boundary; it does not
turn the Planner into a coding supervisor.

The Outcome ID is traceability metadata, not a production module or test name.
Permanent code follows durable responsibilities and existing architecture;
isolated research may retain identifiers needed for reproducibility.

For a clear, trivial, low-risk correction, the owner may send a direct
objective with a success check and stop condition. No full brief is required.

## 4. Implement and verify the complete outcome

The Executor owns investigation, implementation across affected layers,
debugging, relevant documentation, local truth maintenance, tests, and
verification. It should verify the complete relevant user journey or system
operation, not only isolated components. Use available browser/mobile,
accessibility, API/integration, visual, data-integrity, security, performance,
reliability, or AI-product tools when applicable. No specific vendor or
framework is required.

Ordinary outcomes include proportional architectural stewardship in the
affected area. A repository-wide rationalization is separate: it requires
explicit Business Owner authorization and the optional rationalization skill.

Prefer deterministic checks and compact results, then targeted agentic
exploration where uncertainty or escaped defects are likely. If a capability
is unavailable, report the affected criterion as `BLOCKED` or `NOT VERIFIED`.
Never claim an unexecuted journey passed.

## 5. Return a Completion Report

The Executor returns one report using [HANDOFF.md](HANDOFF.md). It records the
delivered capability, actual scope, decisions, research findings applied,
files, commands actually run, observed behavior, failures, risks, unverified
requirements, truth changes, source-state identity, and next action. Material
work uses criterion-level evidence with `PASS`, `FAIL`, `BLOCKED`, `SKIPPED`,
or `NOT VERIFIED` plus method, environment, observed result, and provenance.

Routine technical work is complete when the Executor has performed its
authorized lifecycle and reported accurately. The Planner does not audit every
report or approve each fix. The Business Owner may request a product-fitness
review for a consequential outcome; that review should focus on intent, gaps,
and risk rather than recreating implementation supervision.

## 6. Select only relevant skills

Skills are progressive-disclosure procedures under `skills/<name>/SKILL.md`.
Use repository evidence and the brief to select only applicable guidance:

- `design` for material UI or interaction work and visual verification;
- `security` for trust boundaries, authorization, privacy, secrets, or abuse;
- `impact-analysis` for shared components and cross-cutting changes;
- `data-integrity` for persistence, schema, migration, or durable workflows;
- `integration-contracts` for API, webhook, queue, event, or service boundaries;
- `reliability-operations` for recovery, observability, capacity, or degradation;
- `domain-research` for unfamiliar, regulated, or consequential domains;
- `rationalize` only for an explicitly authorized substantial repository-wide
  remediation;
- `performance`, `ai-systems`, or `release` when their outcomes are material.

Skills extend the contracts; they cannot create a competing planning lifecycle,
require routine Planner approval, impose a vendor tool, or replace canonical
truth. Missing specialist capability is reported as a limitation.

## 7. Maintain truth and resources safely

`.aios/vision.md` is business intent, `.aios/architecture.md` is intended
architecture, and `.aios/repo_truth.md` is observed reality. The Executor
updates only affected sections from evidence and preserves contradictions.
`.orchestra/` is operational context. These consumer-local paths are not
committed or uploaded. Reuse the approved workspace by default; create a
worktree or duplicate environment only for justified isolation. Do not create
routine evidence archives, delete unrelated files, push, deploy, or perform
destructive operations without authorization.

Historical installations may use `Execution Packet` and `Result Packet`. They
map to Outcome Brief and Completion Report; they are not separate workflows.
