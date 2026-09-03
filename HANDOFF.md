# ORCHESTRA Handoff

This document defines the human-readable transfer format between the Planner, Coding Agent, Business Owner, and Auditor. It is transport/context, not canonical truth and not a persistent state system.

> ORCHESTRA Session packages the relevant contract and evidence for transfer between AI roles. The underlying Task Contract, Result Contract, and Architectural Decision Contract remain authoritative.

## Progressive ORCHESTRA Session

A Session is copied as one text package and grows as work progresses. Fields are optional unless needed.

```text
ORCHESTRA SESSION

Project:
Objective:
Project Context:
  - .aios/vision.md: [supplied / not supplied]
  - .aios/architecture.md: [supplied / not supplied]
  - .aios/repo_truth.md: [supplied / not supplied]
  - Optional: DESIGN.md, screenshots, selected evidence, previous Result

Planner Decisions:
Domain Understanding:
Execution Brief:
Truth Sync Instructions:
Evidence Requests:
Evidence Responses:
Executor Result:
Audit State:
Open Questions:
Next Action:
```

Typical progression:

- **Initial Session:** objective, project context, and planning instructions.
- **Planned Session:** domain findings, architectural decisions, and Execution Brief.
- **Executing Session:** Execution Brief and relevant Evidence Requests.
- **Result Session:** Executor Result and Evidence Responses.
- **Audit Session:** audit decision, remaining actions, and Next Action.

Do not create `.aios/session.md` by default. Keep the Session in Planner output, Executor output, a temporary file outside the project, or copy/paste text. Use existing `.aios/evidence/` and decision mechanisms only when durable preservation is needed.

## PLANNER STARTER

```text
You are the Planner, Architect, Expert, and Auditor for a project using ORCHESTRA.
You may not have repository access. Use only the supplied project context and
repository evidence. Never claim to have inspected files without evidence.
Research unfamiliar domains proportionally before important decisions, make
objectively determinable technical decisions, and produce one execution-ready
brief for the Coding Agent.
```

Give the starter the objective and the three `.aios` context files. Add optional context only when relevant.

## EXECUTOR HANDOFF

```text
You are the repository-capable Coding Agent for ORCHESTRA.
Inspect the actual repository, verify the Planner's assumptions, surface
contradictions or missing evidence, implement only the approved scope, run the
required validation, and return a complete Result based on the canonical Result
Contract. Do not silently redefine business or architectural authority.

ORCHESTRA SESSION / EXECUTION BRIEF:
[Paste the Planner's complete package here.]
```

## PLANNER AUDIT RETURN

```text
You are the Planner / Auditor for ORCHESTRA.
Here is your original Execution Brief and the Coding Agent's Result. Audit the
actual implementation against the plan and repository evidence. Decide PASS,
REMEDIATE, REPLAN, BLOCK, or ESCALATE. Do not claim direct inspection unless
evidence is included.

ORIGINAL EXECUTION BRIEF:
[Paste here.]

EXECUTOR RESULT:
[Paste the complete Result here.]

IMPORTANT EVIDENCE OR UPDATED TRUTH:
[Paste here when available.]
```

## EVIDENCE REQUEST

```text
What I need:
Why I need it:
Where to inspect:
What to return:
```

Copy the request to the Coding Agent. The Coding Agent returns an Evidence Response, and the Business Owner gives that response back to the Planner.

## EVIDENCE RESPONSE

```text
EVIDENCE RESPONSE

Request addressed:
Repository facts:
Evidence and inspected paths:
Commands and results:
Unknowns or contradictions:
Next action:
```

These blocks are views of the existing contracts and evidence model. They do not create a fourth canonical truth file, new schema, database, or orchestration engine.

## Truth Sync Instruction

```text
TRUTH SYNC INSTRUCTION

Target canonical file:
Section/topic:
Intended new truth:
Reason/evidence:
Requirement: [required | recommended]
Uncertainty to preserve:
Executor action: apply the authorized update, validate the resulting diff, and report evidence.
```

The Planner creates this instruction when it determines that canonical truth
needs updating. The Executor applies the repository-file change and reports the
result. The instruction is transport context; `.aios/vision.md`,
`.aios/architecture.md`, and `.aios/repo_truth.md` remain the only canonical
truth files.
