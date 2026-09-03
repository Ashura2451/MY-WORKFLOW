# MY-WORKFLOW

MY-WORKFLOW is a project-agnostic AI engineering workflow that combines AIOS governance, engineering capability routing, Agent Skills portability, and executor independence.

## Five minute path

Install MY-WORKFLOW, initialize the project, then open that project in your preferred coding agent and describe the change you want.

```bash
python3 -m pip install my-workflow
cd /path/to/your-project
my-workflow init
```

The initializer creates the AIOS truth and governance structure and installs the workflow skills. Your project keeps ownership of its source, tests, documentation, `DESIGN.md`, and canonical truth.

## What it solves

It gives an AI-assisted engineering loop a stable structure for turning an objective into a bounded task, deciding architecture only when needed, validating the result, documenting it, and synchronizing the repo without letting any one executor or skill become the authority over business truth.

## How it differs from JSMastery

JSMastery contributes useful workflow capabilities and the practical engineering phases: scope, audit, architect, develop, check, test, debug, document, and sync. MY-WORKFLOW keeps those ideas but adds AIOS governance, canonical truth enforcement, risk/autonomy gates, executor-neutral routing, and a clear separation between project context and authoritative architecture.

In short:

- JSMastery = engineering workflow capability reference
- MY-WORKFLOW = governance + control + engineering workflow
- Agent Skills = portable capability format
- Executor = runtime implementation environment

## Install and initialize a project

Install MY-WORKFLOW as a tool, then run the CLI from the consumer project root:

```bash
my-workflow init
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
- `skills/` with the portable workflow package

The init command is idempotent, preserves existing files, and does not silently make architectural decisions.

After initialization, describe the desired change in your coding agent. The agent chooses the needed capabilities from the installed `skills/` bundle. It may route through scope, audit, architecture, design, development, checks, tests, documentation, synchronization, and AIOS audit as the objective requires. The CLI is the governance and proof utility; it is not itself a coding agent, and command syntax varies by agent environment.

## Workflow

The workflow is adaptive but conceptually follows:

```text
BUSINESS OBJECTIVE
  -> AIOS GOVERNANCE
  -> TRUTH ESTABLISHMENT
  -> SCOPE
  -> AUDIT / CONTEXT
  -> ARCHITECT
  -> DESIGN (when UI is materially in scope)
  -> DEVELOP
  -> CHECK / VERIFY
  -> TEST
  -> CHECK / REVIEW
  -> DOCUMENT
  -> SYNC
  -> AIOS AUDIT
  -> PASS / REMEDIATE / ESCALATE
  -> NEXT OBJECTIVE
```

`DEBUG` is routable whenever a defect or implementation failure is discovered. UI-touched work requires a read of the existing `DESIGN.md` or a research-driven design direction before implementation.

## Skills

The portable skill directory in this repository is under `skills/` and contains real Agent Skills such as:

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

Each skill uses the Agent Skills format and progressive disclosure and is designed to be portable across supported executor environments. Discovery depends on the consuming Agent Skills client: some clients can read a project `skills/` directory directly, while others require installation or symlinking into their configured skills directory. `my-workflow init` installs the bundled workflow skills into the consuming repository without assuming that every client auto-discovers that location.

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

## Compatibility material

The root `Generate_*.md`, planner, repository-truth, and result-contract prompt files are compatibility entrypoints for older integrations. They point to the current AIOS truth and contract files; they are not additional canonical truth or a replacement for the installed workflow.
