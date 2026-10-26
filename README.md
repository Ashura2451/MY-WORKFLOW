# ORCHESTRA

ORCHESTRA is a Markdown-first operating system for AI-assisted software
engineering, supported by a small deterministic Python control layer. Install
its supporting command-line tools once per machine. For each project it
manages, `orchestra init` establishes project-truth scaffolding and a generated,
versioned Executor working context.

## Architecture model

- **Operating model — Markdown.** Roles, contracts, governance, protocols,
  capabilities, and generated consumer context define ORCHESTRA's canonical
  AI-facing behavior. Python tooling does not replace that authority.
- **Consumer-facing kernel — deterministic Python tools.** The installed CLI
  handles initialization, context generation and synchronization, repository
  observation, manifests, and filesystem safeguards that should not depend
  solely on an agent following instructions correctly.
- **Reference and proof implementation — Python.** Machine-readable contracts,
  capabilities, policy, audit, control-loop behavior, executor adapters, and
  proof tests exercise and verify parts of the governance model. They do not
  make a Python ORCHESTRA runtime a dependency of each consumer project.

Consumer projects primarily use their `.aios/` project truth and generated
`.orchestra/` execution context with a provider-neutral, replaceable Executor.
The project-root `AGENTS.md` is an entrypoint into that generated context, not
canonical truth.

The control layer routes by task characteristics when evidence supports it:
material UI, security, shared-surface, migration/data, release/operations,
specialized-domain, and performance work receive focused guidance. Material
work uses criterion-level acceptance evidence; trivial work stays lightweight.

## Normal workflow

Planner -> Execution Packet -> Executor -> Result Packet -> Planner / Auditor

The Planner is a chat-based reasoning role and has no direct consumer-repository
access. It does not use repository tools or directly modify repository files;
tool availability does not change that boundary. Repository inspection and
operations belong to the Executor. The human carries one Execution Packet to
the Executor and returns the ResultPacket and other requested EvidencePackets
to the Planner. A chat connector or mounted workspace does not change the
Planner's role.

The Planner's core job is to interpret the current project state and select the
next justified objective from the business intent, known evidence, and missing
facts. It decides what must happen next, not just what a human asks for next.
Give it business intent to start, or say `continue` after a result; do not
invent technical tasks on its behalf. It researches material domain gaps,
returns a focused decision request when Business Owner authority is required,
and produces a copy/paste-ready `EXECUTOR INPUT` block when the next objective
is ready.

## Install once

```bash
python3 -m venv ~/.orchestra/venv
~/.orchestra/venv/bin/python -m pip install /path/to/orchestra-0.1.0-py3-none-any.whl
mkdir -p ~/.local/bin
ln -sfn ~/.orchestra/venv/bin/orchestra ~/.local/bin/orchestra
orchestra --help
orchestra --version
orchestra context-revision
```

The CLI, adapters, tests, and release tooling remain in the central machine
installation. A consumer project does not need the ORCHESTRA Python package as
an application runtime or package dependency.

## Prepare a project

```bash
cd /path/to/your-project
orchestra init
```

This creates:

- `.aios/`: project truth, containing exactly `vision.md`, `architecture.md`,
  `repo_truth.md`, `decisions/`, and `evidence/`.
  Missing `vision.md` and `architecture.md` are created as clearly marked
  uninitialized templates; they become authoritative only after their
  placeholders are replaced with project-specific approved truth. Missing
  `repo_truth.md` records only an initialization-time commit and layout
  signature and remains marked as a partial observation until the Executor
  completes a repository inspection. Existing truth files are preserved.
- `.orchestra/`: a versioned generated snapshot of the full reusable Executor
  context, including skills and their support files, role guidance, protocols,
  and contract references.
- `AGENTS.md`: a provider-neutral Executor entrypoint. If it already exists,
  init adds a marked ORCHESTRA section while preserving all bytes outside that
  section; sync updates only the marked section. Unsafe files or malformed
  markers are reported without blocking `.orchestra/` materialization.

The project application remains separate. `DESIGN.md`, when present, describes
that product's design direction; `.orchestra/skills/design/` explains how to
perform design work without imposing ORCHESTRA's visual identity. The Executor
reads the relevant local capability material in `.orchestra/skills/`; global
or provider-native skill discovery is not required.

Refresh from the installed canonical source with:

```bash
orchestra sync
```

Sync updates unchanged generated files and adds missing files. It preserves
locally modified generated files and reports conflicts rather than overwriting
them. It does not edit `.aios/vision.md` or any other project truth.

The `templates/` shipped by ORCHESTRA are generic consumer-project scaffolding,
not ORCHESTRA's own mission or architecture. The ORCHESTRA framework checkout
does not maintain a consumer-style `.aios/`; `orchestra init` creates that
directory only in the consuming project.

## Use the workflow

1. Give the Planner `.aios/vision.md`, `.aios/architecture.md`,
   `.aios/repo_truth.md`, and the objective. Treat initialization markers as
   unknown or partial truth, not established facts. When repository facts are
   needed, transport the Planner's bounded Evidence Request to the Executor,
   then return the Executor's EvidencePacket to the Planner.
2. The Planner selects capabilities by name and produces one Execution Packet.
3. Give the packet to the Executor. Its full capability instructions are
   available in the project's `.orchestra/skills/` tree.
4. The Executor works in the repository and returns one Result Packet.
5. The Planner / Auditor reviews the result and decides pass, remediate, replan,
   or escalate.

The detailed operating guidance is in [ORCHESTRA-GUIDE.md](ORCHESTRA-GUIDE.md),
[PLANNER.md](PLANNER.md), [EXECUTOR.md](EXECUTOR.md), and [HANDOFF.md](HANDOFF.md).
