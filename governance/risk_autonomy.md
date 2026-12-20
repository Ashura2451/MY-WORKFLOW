# Risk, safeguards, and action authority

Risk determines the assurance a change needs. It does not, by itself, transfer ordinary engineering decisions from the Executor to the Business Owner or Planner. Authorization is determined by the requested action, the Outcome Brief, applicable project policy, and the authority boundaries in [authority.md](authority.md).

## Assess the actual exposure

Assess credible harm using impact, reach, uncertainty, reversibility, and exposure. Use the highest credible concern to set the assurance level. A score or label is a reasoning aid, not a substitute for describing the actual failure and its scope. A local schema change and a production data migration are not the same risk merely because both involve a schema.

## Assurance levels

| Level | Typical exposure | Minimum assurance |
|---|---|---|
| Low | Narrow, reversible, limited impact | Focused checks of changed behavior and relevant consumers. |
| Medium | User-visible behavior, several components, or moderate uncertainty | Explicit affected journeys and negative cases; check compatibility and recovery where relevant. |
| High | Sensitive data, authorization boundaries, important integrations, production data, or broad operational impact | Threat/data/contract analysis as applicable; test allowed and denied paths; verify rollback or roll-forward and monitoring; obtain an independent review when the risk warrants it. |
| Critical | Potential severe, widespread, irreversible, or safety-critical harm | Isolate the hazardous action; require the specific authorization reserved by policy; prove preconditions, recovery readiness, monitoring, and a safe stop condition before that action. |

The level calibrates depth and evidence. Do not automatically apply every control in a row when its underlying exposure is absent. Conversely, do not downgrade a real risk because the task is small or the change is easy to code.

## Authorization is action-specific

The Executor may independently investigate, research, design within approved constraints, implement reversible in-scope changes, test, document, and correct defects. A High or Critical rating does not require approval for each such step.

Stop or obtain the appropriate authorization only at the actual boundary, including when an action would:

- alter product intent, priorities, or a consequential owner decision;
- change approved architecture, a security/authorization boundary, or a protected invariant beyond the delegated scope;
- access, expose, rotate, or distribute secrets or sensitive data beyond existing authorization;
- mutate production data or state, perform a destructive or materially irreversible operation, or deploy/promote a release without the required authority;
- push, publish, change remote history, or otherwise act outside the approved local assignment.

Do not treat a risk label, missing local spec, absent preference file, or ordinary implementation choice as authorization to stop unrelated safe work. Continue reversible preparation and verification when possible, clearly isolating the blocked operation and its prerequisites.

A task-bound authorization must identify the action or bounded outcome, target environment/data, constraints, and required safeguards. It is not a blank check for unrelated work or later operations.

## Escalation and evidence

When a boundary is reached, report the concrete action, observed facts, plausible harm, safe work already completed, missing authority or control, and the evidence needed to proceed. Do not ask the Business Owner to choose a technical mitigation when professional judgment can recommend one.

The Completion Report records the assurance level, why it applies, safeguards actually used, checks and environments actually observed, unresolved risks, and any blocked action. `NOT VERIFIED` is not a pass. A tool or capability being unavailable does not justify fabricating evidence or silently weakening the required control.
