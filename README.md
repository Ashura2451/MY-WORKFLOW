# ORCHESTRA

ORCHESTRA is the operating system for AI-assisted software engineering. It is
a model-agnostic system that coordinates a Business Owner, a Planner / Expert,
and a repository-capable Coding Agent through shared project truth, governance,
workflow, validation, and handoff.

## Normal workflow

The normal user path is:

Planner -> Execution Packet -> Executor -> Result Packet -> Planner / Auditor

This is a provider-neutral workflow. The planner and executor are roles, not
vendor-specific products.

## Install once

```bash
python3 -m venv ~/.orchestra/venv
~/.orchestra/venv/bin/python -m pip install /path/to/orchestra-0.1.0-py3-none-any.whl
mkdir -p ~/.local/bin
ln -sfn ~/.orchestra/venv/bin/orchestra ~/.local/bin/orchestra
```

Then verify:

```bash
orchestra --help
orchestra --version
orchestra docs-path
```

## Initialize a project

```bash
cd /path/to/your-project
orchestra init
```

This creates the project-owned `.aios/` context. It does not copy ORCHESTRA
framework internals or skill trees into the project.

## Use the workflow

1. Give the Planner the project objective and the canonical `.aios` files.
2. The Planner produces one Execution Packet.
3. Copy that packet to the repository-capable Executor.
4. The Executor returns one Result Packet after implementation and validation.
5. The Planner / Auditor reviews the result and decides pass, remediate,
   replan, or escalate.

The detailed human guidance lives in [ORCHESTRA-GUIDE.md](ORCHESTRA-GUIDE.md),
[PLANNER.md](PLANNER.md), [EXECUTOR.md](EXECUTOR.md), and [HANDOFF.md](HANDOFF.md).

## Project context

The canonical truth remains exactly:

- `.aios/vision.md`
- `.aios/architecture.md`
- `.aios/repo_truth.md`

Everything else is state, contracts, evidence, governance, executor metadata,
or skill packaging.

## Design workflow

For substantial UI work, an explicit design pass is required before the main
implementation. If a valid `DESIGN.md` already exists, the executor uses it. If
not, the executor researches suitable references, records the chosen direction,
and then implements.

## Validation

Validation is layered: repository structure, contracts and policy, unit tests,
control-loop tests, and consumer workflow checks. The project keeps explicit
checks instead of allowing silent assumptions.

## Executor independence

The workflow boundary remains provider-neutral. The control plane routes work
through contracts, risk policy, and capability selection without hardcoding a
single agent vendor. Adapters remain thin and optional.

# ORCHESTRA

ORCHESTRA is the operating system for AI-assisted software engineering. It is
a model-agnostic system that coordinates a Business Owner, Planner / Expert,

~/.orchestra/venv/bin/python -m pip install /path/to/orchestra-0.1.0-py3-none-any.whl 2. The Planner / Architect / Expert model reasons about the problem, researches the domain when needed, makes technical decisions, and creates the bounded execution contract. The Planner may be ChatGPT, Claude, DeepSeek, Gemini, or another capable reasoning model.

# ORCHESTRA

ORCHESTRA is the operating system for AI-assisted software engineering. It
gives a Planner / Expert model and a repository-capable Executor a shared and
governed workflow without turning either one into the sole authority for the
project.

## Normal workflow

The normal user path is:

Planner -> Execution Packet -> Executor -> Result Packet -> Planner / Auditor

The internal Task Contract and Result Contract remain typed protocol objects.
The user-facing boundary is the packet.

## Install once

```bash
python3 -m venv ~/.orchestra/venv
~/.orchestra/venv/bin/python -m pip install /path/to/orchestra-0.1.0-py3-none-any.whl
mkdir -p ~/.local/bin
ln -sfn ~/.orchestra/venv/bin/orchestra ~/.local/bin/orchestra
```

Then verify:

```bash
orchestra --help
orchestra --version
orchestra docs-path
```

## Initialize a project

```bash
cd /path/to/your-project
orchestra init
```

This creates the consumer project's `.aios/` context. It does not copy the
ORCHESTRA skills tree or framework internals into the project.

## Use the workflow

1. Provide the Planner with the project objective and the canonical `.aios`
   files.
2. The Planner produces a single Execution Packet.
3. Copy that packet to the repository-capable Executor.
4. The Executor returns one Result Packet after implementation and validation.
5. The Planner / Auditor reviews the result and decides pass, remediate,
   replan, or escalate.

The detailed human guidance lives in [ORCHESTRA-GUIDE.md](ORCHESTRA-GUIDE.md),
[PLANNER.md](PLANNER.md), [EXECUTOR.md](EXECUTOR.md), and [HANDOFF.md](HANDOFF.md).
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
