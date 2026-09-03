# ORCHESTRA Guide

## 1. What is ORCHESTRA?

ORCHESTRA helps one person work with two AI roles:

1. A **Planner / Expert model** for understanding the goal, researching unfamiliar domains, making product and technical decisions, and preparing a plan.
2. A **Coding Agent** for inspecting the real repository, implementing the approved work, validating it, and reporting what actually happened.

The Planner and Coding Agent can be different products. For example, the Planner could be ChatGPT, Claude, DeepSeek, or Gemini, while the Coding Agent could be Copilot, Claude Code, Codex, Cursor, or Gemini. These are examples, not requirements.

ORCHESTRA provides both roles a shared system for project truth, planning, execution, validation, and handoff. You remain the business decision-maker.

```text
BUSINESS OWNER
      |
      v
PLANNER / EXPERT MODEL
      |
      v
EXECUTION BRIEF
      |
      v
CODING AGENT
      |
      v
RESULT
      |
      v
PLANNER / AUDITOR
```

## 2. What do I need?

You need:

- A project repository.
- ORCHESTRA installed once as a command-line tool.
- A Planner / Expert model.
- A repository-capable Coding Agent.

From the project root, initialize the project:

```bash
python3 -m pip install orchestra
orchestra init
```

Initialization creates the minimum project-owned `.aios/` context, evidence,
and decision directories. It does not copy ORCHESTRA's proprietary skills or
this guide into the consumer repository. Use `orchestra skills-path` when a
Coding Agent supports a private user/global skill directory.

## 3. What does the Planner do?

You tell the Planner what you want to achieve. The Planner:

- understands the goal and product scope;
- researches an unfamiliar domain when needed;
- separates facts, inferences, assumptions, business decisions, technical decisions, and open questions;
- decides objectively determinable technical matters;
- identifies architecture changes and risks;
- chooses the workflow and validation needed; and
- prepares an executor-ready Task Contract and its copyable **Execution Brief**.

You do not need to understand AIOS terminology or already be a domain expert. State what you want in ordinary language. The Planner should identify questions that need your business decision or qualified domain review.

## 4. What does the Coding Agent do?

The Coding Agent works inside the actual repository. It reads repository reality, compares it with the Planner's context, identifies contradictions or missing information, implements only the approved scope, runs validation, and reports actual results.

The Planner may not have repository access. Do not tell the Planner to open or inspect the repository unless that specific Planner environment genuinely has access. The Coding Agent is the role that can inspect the repository.

## 5. What do I give the Planner?

Give the Planner the project context files and your objective. For a newly initialized project, the minimum durable context is:

- `.aios/vision.md`
- `.aios/architecture.md`
- `.aios/repo_truth.md`
- your objective, in ordinary language

For a UI task, also provide `DESIGN.md` when it exists. Add selected repository evidence, screenshots, or a prior Executor Result when relevant. You do not need to copy the whole repository.

### PLANNER START

Copy this prompt and the project context files, then give them to the Planner:

```text
PLANNER START

You are the Planner, Architect, Expert, and Auditor for a project using
ORCHESTRA.

You may not have direct repository access.

Use the project context files supplied to you. Do not claim to have inspected
the repository unless repository evidence has actually been provided.

If the product domain is unfamiliar, research it before finalizing important
product or architecture decisions. Make technical decisions that can be
objectively determined from evidence. Produce an execution-ready brief for the
Coding Agent.

Business Owner objective:
[Describe the outcome you want and any business priorities or constraints.]

Project context:
[Paste .aios/vision.md]
[Paste .aios/architecture.md]
[Paste .aios/repo_truth.md]

Additional context, when relevant:
[Paste DESIGN.md, selected repository evidence, screenshots, or a prior result.]
```

The Planner may request focused repository evidence when this context is not enough.

For example, for an existing web application and a new payment workflow, give
the Planner the three `.aios` context files and the payment objective. The
Planner creates the Execution Brief; you give that brief to the Coding Agent;
then you return the Coding Agent's Result to the Planner.

## 6. What does the Planner give me?

The Planner gives you a copyable **Execution Brief**. It is a concise natural-language rendering of the canonical Task Contract. It should include the objective, expected outcome, approved and excluded scope, decisions, assumptions, acceptance criteria, risk, required capabilities, validation requirements, escalation conditions, and Task ID.

### EXECUTOR HANDOFF

Copy the entire Planner's Execution Brief and give it to the Coding Agent. Do not manually reconstruct a Task Contract from separate files.

```text
EXECUTOR HANDOFF

[Paste the Planner's complete Execution Brief here.]

Use the repository's canonical contracts and return an EXECUTOR RESULT with actual files, commands, failures, risks, unknowns, and handoff information.
```

## 7. What do I give the Coding Agent?

Give the Coding Agent the **EXECUTOR HANDOFF**. Run it from the project
repository so it can inspect the real files. When its environment supports
private user/global skills, configure it with the path printed by
`orchestra skills-path`. Otherwise use the environment's supported ORCHESTRA
adapter or runtime resource injection. The Coding Agent should use the
canonical `.aios/` contracts as needed and must not silently redefine authority.

## 8. What does the Coding Agent give me?

The Coding Agent gives you a copyable **Result** based on the canonical Result Contract. It reports what was implemented, files changed, architecture and runtime impact, validation commands and evidence, failures, risks, unknowns, debt, drift, decisions required, and its recommended next handoff.

### EXECUTOR RESULT

Copy the entire Coding Agent's result, including its status and validation evidence:

```text
EXECUTOR RESULT

[Paste the Coding Agent's complete Result here.]
```

Do not report intended outcomes as completed work. A command counts as validation only when the Coding Agent actually ran it.

## 9. What do I give back to the Planner?

Give the Planner the original Execution Brief and the complete Executor Result. Include any repository evidence or updated project truth that the Coding Agent returned.

### AUDIT INPUT

```text
AUDIT INPUT

Original Execution Brief:
[Paste the Planner's Execution Brief.]

Executor Result:
[Paste the complete EXECUTOR RESULT.]

Additional repository evidence or updated truth:
[Paste relevant evidence, if available.]
```

The Planner compares the plan, actual repository, and implementation result. It decides **PASS**, **REMEDIATE**, **REPLAN**, **BLOCK**, or **ESCALATE**. The Planner must not claim to have inspected files or validated behavior unless that evidence was provided.

## 10. What happens when more repository evidence is needed?

If the Planner needs information it cannot see, it should produce a small request rather than ask you broad technical questions.

### EVIDENCE REQUEST

The Planner should state:

- **Needed:** what information is required;
- **Why:** which planning or audit decision depends on it;
- **Location:** the bounded repository area, files, symbols, or commands to inspect; and
- **Return:** the compact facts, excerpts, commands, or findings the Coding Agent should provide.

Give the request to the Coding Agent. The Coding Agent inspects the repository and returns a compact response. For evidence that must be preserved for later work, the Coding Agent may record it under `.aios/evidence/`.

### EVIDENCE RESPONSE

```text
EVIDENCE RESPONSE

Request addressed:
[Quote or summarize the request.]

Repository facts:
[Report only what was inspected and observed.]

Evidence:
[Include bounded file paths, symbols, excerpts, commands, and results.]

Unknowns or contradictions:
[State anything not verified.]
```

Give the complete Evidence Response back to the Planner. This is a conversational handoff, not a new database or protocol.

For example, if the Planner needs to know how authentication is currently
implemented, it creates an Evidence Request for the relevant authentication
paths and symbols. The Coding Agent inspects those files and returns an
Evidence Response. You give that response back to the Planner before it
finalizes or audits the work.

## 11. What if I know little about the product domain?

Describe the problem, who it is for, the outcome you want, and any constraints you already know. The Planner researches unfamiliar domains and explains important choices in ordinary language. It should mark assumptions, identify regulations or safety concerns, and tell you when qualified human review is needed. You remain responsible for business priorities and final approval.

For example, if you want to build a clinic management product but know little about healthcare, give the Planner that goal and the project context files. The Planner researches the domain, identifies questions and risks, creates the Execution Brief, and then you give that brief to the Coding Agent.

## 12. What if I am an advanced user?

You can work directly with the private individual skills, contracts, governance
files, and control-loop utilities. You can request or create bounded Task
Contracts, refresh repository truth, run specific workflow stages, preserve
evidence under `.aios/evidence/`, and audit Result Contracts directly.

These advanced paths use the same canonical system. They do not create a second planner, control plane, truth source, or handoff protocol.

## Underlying system

The human-facing blocks above are views of the existing AIOS system:

- Task Contract: `.aios/contracts/task_contract.md`
- Result Contract: `.aios/contracts/result_contract.md`
- Architectural decisions: `.aios/contracts/architectural_decision_contract.md`
- Authority: `.aios/governance/authority.md`
- Executor adapters: `.aios/executors/adapters.md`
- Handoff skill: available through the private ORCHESTRA installation

The canonical project truth remains exactly `.aios/vision.md`, `.aios/architecture.md`, and `.aios/repo_truth.md`.
