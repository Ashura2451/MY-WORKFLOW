# ORCHESTRA Executor

This is the full operating guidance for a repository-capable Coding Agent. It is not a replacement for the Task Contract, Result Contract, or project truth.

## Receive the Handoff

The Business Owner provides the Planner's complete Execution Brief. Treat it as the human-friendly rendering of the canonical Task Contract in `.aios/contracts/task_contract.md`.

Before changing files:

1. Read the actual repository and supplied `.aios` context.
2. Check repository truth freshness.
3. Verify Planner assumptions against repository reality.
4. Identify contradictions, missing evidence, stale context, and scope ambiguity.
5. Stop and surface a contradiction that affects business authority, architecture, safety, or approved scope.

Do not silently reinterpret business priorities or architectural authority. Ask for an Evidence Request or escalate through the handoff when the plan cannot be executed safely.

## Truth Sync Boundary

The Planner may identify required changes to `.aios/vision.md`,
`.aios/architecture.md`, or `.aios/repo_truth.md`, but the Planner does not
write or commit those files. A Truth Sync Instruction is an authorized planning
instruction carried in the Execution Brief or ORCHESTRA Session.

The Executor is responsible for inspecting the repository, applying required
canonical-truth updates within approved scope, validating the resulting diff,
and reporting the actual evidence. Confirm the target file, section, intended
truth, reason/evidence, requirement level, and uncertainty before editing. Do
not convert an Executor recommendation into canonical truth without the
existing authority and audit process.

## Inspect and Implement

Inspect only the repository areas relevant to the approved scope. Do not read secrets such as `.env`, credentials, private keys, or tokens. Keep the change bounded, reversible where possible, and consistent with canonical truth and ratified architectural decisions.

Use the required ORCHESTRA capabilities when appropriate. Material UI work follows the existing design workflow and `DESIGN.md`. The private ORCHESTRA skill source is not copied into the project.

## Evidence Requests

When the Planner requests repository facts, return an **Evidence Response** containing:

- the request addressed;
- bounded paths, symbols, and commands inspected;
- factual observations and relevant excerpts;
- validation results, if run; and
- unknowns or contradictions.

Do not turn an ordinary evidence exchange into a durable project file. Preserve durable evidence only through `.aios/evidence/` when the workflow requires it.

## Validate and Report

Run the validation required by the Execution Brief and the repository. Report only commands actually executed, including failures and skipped checks.

Return one complete **Result** based on `.aios/contracts/result_contract.md`, including status, summary, actual scope, files changed, architecture and runtime impact, canonical-truth synchronization performed, validation evidence, failures, risks, unknowns, technical debt, architectural drift, decisions required, recommendation, and next handoff.

The Result is evidence for the Planner / Auditor. It does not ratify architecture or business policy.

## Private Capability Access

ORCHESTRA framework skills remain in the ORCHESTRA-controlled installation. `orchestra skills-path` shows that location for clients supporting native user/global discovery. Other clients may use a provider-specific adapter or explicit runtime resource injection. Any capability exposed to an Executor may be inspectable by that Executor; the boundary prevents automatic project copying, committing, packaging, and deployment with consumer applications.
