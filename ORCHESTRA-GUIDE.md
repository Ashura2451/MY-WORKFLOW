# ORCHESTRA Guide

This guide describes the real operating model: a Business Owner manually
transfers Markdown packets between a Planner environment and an Executor
environment. Product names and host types are optional examples, not workflow
requirements.

## 1. Give the Planner its source

Copy [PLANNER.md](PLANNER.md) into any suitable conversational model or host.
The Planner can work from supplied project truth and transported repository
evidence; it must not require access to the Executor's filesystem, shell, Git,
or `.orchestra` files.

For a new project, first follow [INSTALL.md](INSTALL.md) in the consumer
repository. That single procedure creates the required `.aios/` templates
alongside the Executor installation; they remain uninitialized until the
project's facts and decisions are actually reviewed. Mark unknowns honestly.

## 2. Install Executor instructions

In the consumer repository, give the selected Executor environment
[INSTALL.md](INSTALL.md), or follow it yourself once. That single procedure
initializes missing `.aios/` templates, installs common Executor guidance
into `.orchestra/`, copies skills into one selected skill directory when
useful, installs the comprehensive local-only `.gitignore` policy for
ORCHESTRA and other known AI-specific setup, records the source commit, and
stops for review when a managed file has local edits. It does not install
Python, run an application, modify product code, or copy Planner instructions.

The consumer policy keeps `.aios/` as actively maintained local project truth
and `.orchestra/` as generated operational context. The comprehensive,
root-anchored local-only policy in [INSTALL.md](INSTALL.md) covers known
provider instructions, prompts, skills, and local configuration regardless of
which tool created them. These files are intentionally not distributed by
cloning the application repository; an ignore rule does not protect an
already-tracked path. ORCHESTRA's own skills, templates, compatibility files,
and installation sources remain distributable framework assets.

If the environment cannot read repository files, manually supply the relevant
`EXECUTOR.md`, `HANDOFF.md`, selected `SKILL.md` files and references, plus the
packet. If it cannot edit or run commands, it may still inspect supplied files,
prepare a bounded change or instruction set for an authorized operator, and
return `BLOCKED` or `NOT VERIFIED` for actions it could not perform.

Use a native entrypoint when the selected environment supports one. Existing
examples include a concise Copilot core, explicit Claude imports, `AGENTS.md`,
and Gemini imports with their documented skill locations. Otherwise read the
same canonical files directly or receive them through manual Markdown
delivery. Do not assume a Markdown link automatically imports another file.

## 3. Send an Execution Packet

The Planner should return one isolated block that the Business Owner can copy
without preprocessing:

```text
EXECUTOR INPUT
TASK ID: project-123
OBJECTIVE: ...
BUSINESS OUTCOME: ...
AUTHORITATIVE TRUTH SUPPLIED: ...
REPOSITORY EVIDENCE SUPPLIED: ...
DECISIONS AND ASSUMPTIONS: ...
REQUIRED CAPABILITIES: design | security | ...
IN SCOPE: ...
OUT OF SCOPE: ...
PLANNER RESEARCH / SOURCES / LIMITATIONS: ...
EXECUTOR INDEPENDENT RESEARCH QUESTIONS: ...
AFFECTED USERS / SCREENS / WORKFLOWS / OPERATIONS: ...
ACCEPTANCE CRITERIA AND REQUIRED OUTCOME EVIDENCE: ...
VALIDATION: ...
STOP CONDITIONS: ...
EXPECTED RESULT PACKET: ...
END EXECUTOR INPUT
```

The Executor reads the actual repository when it can, checks the packet against
reality, selects only applicable skills, implements the approved scope when it
has the required capabilities, and does not silently invent missing product or
architecture decisions. It performs its own research before selecting an
implementation approach and continues when new evidence exposes uncertainty.

## 4. Return a Result Packet

The Executor returns one ordinary Markdown block using [HANDOFF.md](HANDOFF.md).
It reports the research actually performed, sources and limitations, findings
applied to decisions, material alternatives, actual scope, changed files,
commands actually run, observed outcomes, failures, risks, unknowns, and
criterion-level acceptance evidence. A passing unit test or HTTP status does
not prove a user journey, business operation, persistence, visual quality,
staging deployment, production readiness, or Business Owner approval.

Copy the complete Result Packet back to the Planner. The Planner audits it
against the original packet and chooses accepted, remediation, replan, block,
escalation, or the next objective. The Planner is the final technical auditor;
the Business Owner retains final business approval.

## 5. Skill selection

Skills are Agent Skills under `skills/<name>/SKILL.md`. Their frontmatter says
when to activate them. The Executor uses repository evidence and the packet to
select skills; there is no deterministic router and no need to load every
skill. Use at least:

- `design` for material interface changes, independent research, and visual
  review;
- `security` for trust boundaries, authorization, privacy, secrets, or abuse;
- `impact-analysis` for shared components and cross-cutting changes;
- `data-integrity` for schemas, migrations, persistence, and durable workflows;
- `release` for deployment, environment, rollback, or operational changes;
- `domain-research` for unfamiliar or regulated domains;
- `performance` when meaningful performance outcomes must be measured.

The ordinary workflow remains adaptive:

```text
idea → scope → audit → architect → design → develop → check/verify
     → test → check/review → document → sync
```

## 6. Incomplete evidence

Keep these states separate:

`IMPLEMENTED`, `LOCALLY TESTED`, `FUNCTIONALLY ACCEPTED`, `VISUALLY ACCEPTED`,
`BUSINESS OWNER APPROVED`, `RELEASE CANDIDATE READY`, `STAGING DEPLOYED`,
`STAGING VERIFIED`, `PRODUCTION READY`, `PRODUCTION DEPLOYED`.

The Planner must reject a result that claims completion or a later state
without mandatory research evidence and the corresponding outcome evidence.
Mark unavailable browser, staging, production, or owner evidence as `BLOCKED`
or `NOT VERIFIED`; do not simulate it.

## 7. Simple versus consequential work

A small source correction still needs a focused research pass on the affected
component, surrounding use, and relevant terminology or behavior, followed by
a concise Result Packet. A shared, security-sensitive, data, UI, release,
domain, or performance task requires relevant skill guidance and proportionate
criterion-level outcome evidence. Governance guides judgment; it does not
pretend that Markdown can technically enforce an AI's behavior.
