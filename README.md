# ORCHESTRA

ORCHESTRA is the operating system for AI-assisted software engineering. It is
a model-agnostic system that coordinates a Business Owner, Planner / Expert,
and repository-capable Coding Agent through shared project truth, governance,
workflow, validation, and handoff.

## Start here

ORCHESTRA helps a person work with two AI roles:

1. A Planner / Expert model for research, product reasoning, architecture, and planning.
2. A Coding Agent for repository inspection, implementation, validation, and reporting.

The Planner and Coding Agent can be different products. ChatGPT, Claude,
DeepSeek, and Gemini are examples of Planner models. Copilot, Claude Code,
Codex, Cursor, and Gemini are examples of Coding Agents. They are examples,
not requirements.

The Planner may not have repository access. The Coding Agent does. You remain
the business decision-maker, and you do not need to understand every skill or
already be a domain expert.

```text
Install
  -> Initialize project
  -> Give project context + goal to Planner
  -> Receive Execution Brief
  -> Give Execution Brief to Coding Agent
  -> Receive Result
  -> Give Result back to Planner
  -> Planner audits
```

For the complete novice guide, see [ORCHESTRA-GUIDE.md](ORCHESTRA-GUIDE.md).
Advanced role guidance is available in [PLANNER.md](PLANNER.md),
[EXECUTOR.md](EXECUTOR.md), and [HANDOFF.md](HANDOFF.md).

## Five minute path

Install ORCHESTRA and initialize the project, then follow the Planner to
Coding Agent handoff above.

```bash
python3 -m pip install orchestra
cd /path/to/your-project
orchestra init
```

The initializer creates the project-owned AIOS truth and governance structure.
ORCHESTRA's proprietary skills remain in the private installation. Your project
keeps ownership of its source, tests, documentation, `DESIGN.md`, and canonical
truth.

## Operating model

ORCHESTRA does not replace the expert planner or the coding agent. It gives
them a shared system for truth, planning, governance, execution, validation, and
handoff:

1. The Business Owner defines the goal, priorities, product direction, and final approval.
2. The Planner / Architect / Expert model reasons about the problem, researches the domain when needed, makes technical decisions, and creates the bounded execution contract. The Planner may be ChatGPT, Claude, DeepSeek, Gemini, or another capable reasoning model.
3. ORCHESTRA provides canonical truth, governance, workflow, skills, contracts, risk/autonomy policy, validation, handoff, and convergence.
4. The Executor / Coding Agent inspects the actual repository, implements the approved direction, runs validation, and reports evidence. The Executor may be GitHub Copilot, Claude Code, Codex, Cursor, or another compatible agent.
5. The Planner / Auditor reviews the Result Contract and decides whether the work passes, needs remediation, requires replanning, or must escalate.

The Business Owner gives the Planner the project context files and objective.
The Planner investigates unfamiliar domains and makes technical choices that
can be determined from evidence, then returns a copyable Execution Brief. The
Business Owner gives that brief to the Coding Agent and gives the resulting
copyable Result back to the Planner for audit. Advanced users can explicitly
control workflow stages when useful, but ordinary users can follow this same
handoff without learning the internal skill names.

## What it solves

It gives an AI-assisted engineering loop a stable structure for turning an objective into a bounded task, deciding architecture only when needed, validating the result, documenting it, and synchronizing the repo without letting any one executor or skill become the authority over business truth.

## How it differs from JSMastery

JSMastery contributes useful workflow capabilities and the practical engineering phases: scope, audit, architect, develop, check, test, debug, document, and sync. ORCHESTRA keeps those ideas but adds AIOS governance, canonical truth enforcement, risk/autonomy gates, executor-neutral routing, and a clear separation between project context and authoritative architecture.

In short:

- JSMastery = engineering workflow capability reference
- ORCHESTRA = governance + control + engineering workflow
- Agent Skills = portable capability format
- Executor = runtime implementation environment

## Install and initialize a project

Install ORCHESTRA as a tool, then run the CLI from the consumer project root:

```bash
orchestra init
```

The equivalent module entrypoint remains available:

```bash
python3 -m aios_control init
```

This creates the minimum consumer structure:

- `.aios/vision.md`
- `.aios/architecture.md`
- `.aios/repo_truth.md`
- `.aios/decisions/`
- `.aios/evidence/`
- No ORCHESTRA `skills/` directory

The init command is idempotent, preserves existing files, and does not silently make architectural decisions.

After initialization, provide `.aios/vision.md`, `.aios/architecture.md`,
`.aios/repo_truth.md`, and your objective to the Planner. For UI work, also
provide `DESIGN.md` when relevant. The Planner selects the needed capabilities
from the private installed capability library, creates the Task Contract and Execution
Brief, and the Coding Agent carries out the approved work. The workflow may
route through scope, audit, architecture, design, development, checks, tests,
documentation, synchronization, and AIOS audit as the objective requires. The
CLI is the governance and proof utility; it is not itself a Planner or coding
agent, and command syntax varies by agent environment.

When the Planner needs repository information it cannot access, it creates a
focused Evidence Request. Give that request to the Coding Agent, then return
the Coding Agent's Evidence Response to the Planner. Do not copy the whole
repository unless a specific workflow requires it.

## Workflow

The workflow is adaptive but conceptually follows:

```text
BUSINESS OWNER OBJECTIVE
  -> PLANNER / ARCHITECT / EXPERT
  -> ORCHESTRA: TRUTH / GOVERNANCE / CONTRACTS / ROUTING
  -> EXECUTOR / CODING AGENT
  -> REPOSITORY
  -> RESULT CONTRACT
  -> PLANNER / AUDITOR
  -> PASS / REMEDIATE / ESCALATE
  -> NEXT OBJECTIVE
```

The selected capabilities may include scope, audit, architect, design, develop,
check, test, debug, document, sync, and AIOS audit as the objective requires.

`DEBUG` is routable whenever a defect or implementation failure is discovered. UI-touched work requires a read of the existing `DESIGN.md` or a research-driven design direction before implementation.

## Skills

The private ORCHESTRA installation contains portable Agent Skills such as:

- `scope`
- `audit`
- `architect`
- `design`
- `develop`
- `check`
- `test`
- `debug`
- `document`
- `sync`
- `aios-governance`
- `aios-audit`
- `aios-convergence`
- `aios-handoff`
- `aios-remediation`

Each skill uses the Agent Skills format and progressive disclosure. Discovery
depends on the consuming Agent Skills client: clients differ in whether they
support user-level skill directories, project-local directories, or runtime
resource injection. `orchestra skills-path` prints ORCHESTRA's private installed
skill directory for clients that support user/global discovery. ORCHESTRA does
not copy proprietary skills into consumer projects; clients without a suitable
global mechanism require an explicit provider adapter or runtime integration.

## Design workflow

For substantial UI work, the workflow requires a design check before implementation. If a valid `DESIGN.md` already exists, the executor inherits it. If not, the executor researches suitable references, creates a design direction, records it in `DESIGN.md`, and only then implements the UI. Visual completion remains a design review, not just a passing test suite.

## Validation

Release validation has separate layers: repository structure, contracts and policy, skill integrity, unit and control-loop tests, workflow policy scenarios, package installation, and an external consumer smoke test.

## Executor independence

The workflow boundary stays provider-neutral. The control plane routes objective work through contracts, risk policy, and capability selection without hardcoding Copilot, Codex, Claude Code, Cursor, or Gemini. Adapters remain thin and optional.

## Project context

Useful repository context like `AGENTS.md`, build notes, coding standards, and work-state files are supported, but they are subordinate to the canonical truth artifacts. They help execution without becoming a second source of architecture or business truth.

## Maintenance

The canonical truth remains exactly:

- `.aios/vision.md`
- `.aios/architecture.md`
- `.aios/repo_truth.md`

Everything else is state, contracts, evidence, governance, executor metadata, or skill packaging.

## Maintainer materials

The repository root contains maintainer-facing packaging, validation, and
source skill materials. These are not copied into consumer projects. The
machine-facing contracts remain under `.aios/contracts/`, and the novice
starting point is [ORCHESTRA-GUIDE.md](ORCHESTRA-GUIDE.md).
