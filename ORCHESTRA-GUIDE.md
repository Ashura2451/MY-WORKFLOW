# ORCHESTRA Guide

ORCHESTRA is the operating system for AI-assisted software engineering. It
connects a Business Owner, a Planner / Expert model, and a repository-capable
Coding Agent while keeping project truth, governance, validation, and handoff
clear.

The intended operating pattern is:

```text
Human provides business intent / decisions
        ↓
Planner understands current state
        ↓
Planner researches missing domain knowledge when necessary
        ↓
Planner determines what must happen next
        ↓
Planner selects the highest-value justified objective
        ↓
Planner produces an Executor-ready packet
        ↓
Executor implements
        ↓
Executor validates
        ↓
Executor performs scoped codebase hygiene
        ↓
Executor validates again as needed
        ↓
Executor commits
        ↓
Executor pushes (only with explicit authorization)
        ↓
Executor verifies remote
        ↓
Result returns
        ↓
Planner reassesses and chooses the next objective
```

```text
BUSINESS OWNER
  -> PLANNER / EXPERT MODEL
  -> ORCHESTRA
  -> CODING AGENT
  -> PROJECT REPOSITORY
  -> RESULT PACKET
  -> PLANNER / AUDITOR
```

You choose the AI products; no provider is required. The Planner is always a
chat-based reasoning role with no direct consumer-repository access. The
repository-capable Executor alone inspects and operates on the repository. A
chat platform's repository connector, shell, IDE integration, or mounted
workspace does not change this boundary. The human transports project truth and
requested repository evidence to the Planner.

## 1. INSTALL ONCE, VERIFY, AND OPEN THE GUIDE

Install ORCHESTRA once on your machine, verify that the command is available,
and find the installed human-facing documentation:

```bash
python3 -m venv ~/.orchestra/venv
~/.orchestra/venv/bin/python -m pip install /path/to/orchestra-0.1.0-py3-none-any.whl
mkdir -p ~/.local/bin
ln -sfn ~/.orchestra/venv/bin/orchestra ~/.local/bin/orchestra
orchestra --help
orchestra --version
orchestra context-revision
orchestra docs-path
```

Open `ORCHESTRA-GUIDE.md` from the folder printed by `orchestra docs-path`.
That folder also contains `PLANNER.md`, `EXECUTOR.md`, and `HANDOFF.md`.

ORCHESTRA is distributed as a machine-local wheel or artifact. Obtain it from
the approved release source. If the shell says `command not found`, check that
`~/.local/bin` is on your user `PATH`, then open a new terminal.

## 2. INITIALIZE YOUR PROJECT

This command initializes a project:

```bash
cd /path/to/your-project
orchestra init
```

Initialization creates `.aios/` project-truth scaffolding and `.orchestra/`, a
versioned snapshot of the complete reusable Executor working context. Missing
`vision.md` and `architecture.md` start as clearly marked uninitialized
templates; replace their placeholders with approved project truth before
treating them as authoritative. Missing `repo_truth.md` starts as a partial
observation containing only the inspected commit and layout signature; the
Executor must complete repository inspection before it is treated as
established truth. Existing truth files are preserved. The snapshot
contains skills and support files, role guidance, protocols, and contracts, but
not project-truth templates, runtime source, tests, release tooling, or
maintainer files.
Init creates a provider-neutral root `AGENTS.md` entrypoint. If one already
exists, it preserves the user-authored content and adds a clearly marked
ORCHESTRA section; `orchestra sync` updates only that section. If the file or
markers cannot be handled safely, init reports the exact recovery section
while still materializing `.orchestra/`. Install ORCHESTRA once and use the same
central runtime with multiple projects. Refresh generated context with
`orchestra sync`; other locally modified generated files are preserved and
reported as conflicts.

When deterministic repository-truth metadata is missing or stale, an operator
can run `orchestra sync-repo-truth` to refresh only the observed Git commit and
layout signature in `.aios/repo_truth.md`. If that file is missing, the
command creates a partial scaffold; it does not establish project facts or
architecture conformance. It never edits `.aios/vision.md` or
`.aios/architecture.md`. Any evidence that implementation conflicts with
intended architecture remains an `ARCHITECTURE DECISION REQUIRED` and must be
resolved through the authorized Planner/Business Owner process.

The ORCHESTRA framework checkout does not maintain a consumer-style `.aios/`.
Central `templates/` provide generic consumer-project scaffolding;
`orchestra init` creates the consuming project's `.aios/`, while `.orchestra/`
is generated Executor guidance, not another project-truth store.

Give your Planner:

- `.aios/vision.md`
- `.aios/architecture.md`
- `.aios/repo_truth.md`
- `USER OBJECTIVE`: what you want to achieve

Files marked `UNINITIALIZED TEMPLATE` or `PARTIAL OBSERVATION` are scaffolding
or limited metadata, not established project facts. The Planner must account
for those markers and request transported repository evidence when needed.

For a UI task, add `DESIGN.md`. The Planner includes content quality in
relevant UI requirements and acceptance criteria, so you do not need to request
a separate copy review. For overall polish, design refinement, launch
readiness, content remediation, or UX cleanup, the Planner scopes a
whole-frontend audit. Add screenshots, specific repository evidence, or a
previous Result only when relevant.

For material UI work, the Planner should select the canonical `design`
capability. The Execution Packet names the capability; the Executor reads its
relevant full local guidance in `.orchestra/skills/design/`; global or provider-native skill discovery is not required. The consumer's `DESIGN.md` remains the
product-specific design direction.

From supplied project truth and transported repository evidence, the Planner
may identify that one of the three canonical project-truth files appears stale
or needs a change. The Planner does not inspect or edit repository files; it
returns a Truth Sync Instruction for the Executor to apply and report.

### PLANNER STARTER

Copy this short prompt with the three `.aios` files and your objective:

```text
You are the Planner, Architect, Expert, and Auditor for a project using ORCHESTRA.
You have no direct access to the consumer repository. Do not use repository,
shell, Git, package-manager, build, test, runtime, filesystem, IDE, or
coding-agent tools to inspect or operate on it, even if this chat platform
exposes them. Do not directly modify repository files or `.aios` truth. Reason
only from supplied project truth and repository evidence. When repository facts
are missing, create a bounded Evidence Request for the human to transport to
the repository-capable Executor; reason from the returned EvidencePacket.
Research external domain knowledge proportionally, make objectively
determinable technical decisions, determine what must happen next, and select
the highest-value justified next objective before producing one execution-ready
Execution Packet for the Executor.
```

The Planner does the research and thinking. You do not need to understand AIOS,
skills, contracts, risk classifications, or the product domain before starting.
The human remains the Business Owner/governor for consequential decisions;
the Planner chooses the next justified objective from current truth, missing
facts, and required domain research. See [PLANNER.md](PLANNER.md) for the
complete Planner operating model.

You can start with plain business intent, for example:

```text
I want to build a scheduling platform for small clinics.
```

You do not need to name the technical roadmap. If the project already has
context and you want the Planner to continue, say `continue`. The Planner
reassesses the available truth and results, researches only what is needed,
and selects the next objective. It asks you only when a business decision,
authority, or missing fact cannot be responsibly resolved another way.

Planner responses end as `EXECUTE`, `RESEARCH`, `DECISION REQUIRED`,
`BLOCKED`, or `COMPLETE`. For `EXECUTE`, the human explanation is separated
from the isolated Executor payload below.

The human-facing layer is headed `PLANNER DECISION` and briefly states the
selected objective, why it is next, material uncertainty, and any Business
Owner decision. The machine-facing layer is headed `EXECUTOR INPUT` and is
copied without the surrounding deliberation.

### EXECUTOR INPUT

When the next objective is ready, render a clearly isolated copy/paste block:

```text
EXECUTOR INPUT

TASK ID: ...
OBJECTIVE: ...
CONTEXT: ...
AUTHORITATIVE TRUTH:
...
CAPABILITIES:
...
SCOPE:
...
OUT OF SCOPE:
...
REQUIREMENTS:
...
CONSTRAINTS / APPROVALS:
...
ACCEPTANCE CRITERIA:
...
VALIDATION:
...
ESCALATION / STOP CONDITIONS:
...
EXPECTED RESULT:
...
TRUTH SYNC:
...

END EXECUTOR INPUT
```

The human-facing Planner explanation stays separate. The Executor block is the
transport object for the coding agent and should be copied directly without
additional interpretation.

## 3. GIVE THE PACKET TO YOUR CODING AGENT

Copy the Planner's complete ORCHESTRA Execution Packet and give it to your
Coding Agent. Do not reconstruct it manually.

### EXECUTOR HANDOFF

```text
You are the repository-capable Coding Agent for ORCHESTRA.
Inspect the actual repository and verify the Planner's assumptions against
repository evidence. Surface contradictions or missing evidence. Implement only
the approved scope, run the required validation, perform scoped cleanup of task-
created stale or obsolete artifacts, and return a complete Result Packet. Do not
silently redefine business or architectural authority.

Execution Packet:
[Paste the Planner's complete packet here.]
```

The Coding Agent checks the real project, makes the approved change, validates
it, performs scoped codebase hygiene before final completion, and reports what
actually happened. See [EXECUTOR.md](EXECUTOR.md) for its complete operating
guidance.

If the package contains a `Truth Sync Instruction`, the Coding Agent applies the
authorized update to the named canonical file, validates the resulting diff,
and reports the evidence in the Result Packet.

## 4. RETURN THE RESULT PACKET

When the Coding Agent finishes, copy its complete Result Packet and give it
back to your Planner. The Result Packet is the human-facing projection of the
internal Result Contract and must include enough evidence for audit without
hidden conversation context.

### PLANNER AUDIT RETURN

```text
Here is your original Execution Packet and the Coding Agent's Result Packet. Audit the
actual implementation against the plan and repository evidence. Decide whether
the work passes, needs remediation, requires replanning, or must be escalated.

ORIGINAL EXECUTION PACKET:
[Paste here.]

EXECUTOR RESULT PACKET:
[Paste the complete Result Packet here.]

IMPORTANT EVIDENCE OR UPDATED TRUTH:
[Paste here when available.]
```

## 5. IF THE PLANNER NEEDS REPOSITORY INFORMATION

The Planner never accesses the consumer repository directly. Copy its bounded
Evidence Request to the Executor, who inspects the requested area and returns an
EvidencePacket. Return that packet to the Planner; it reasons only from supplied
project truth and transported evidence.

### EVIDENCE REQUEST

```text
What I need:
Why I need it:
Where to inspect:
What to return:
```

The Coding Agent inspects the bounded area and returns an Evidence Packet:

```text
Evidence Packet
Scope:
Inspected paths:
Commands:
Facts:
Unknowns:
```

This is an ordinary copy/paste exchange. Durable evidence, when needed, uses
the consumer project's existing `.aios/evidence/` mechanism.

## 6. IF YOU KNOW NOTHING ABOUT THE DOMAIN

Tell the Planner plainly:

> I want to build a clinic management system, but I know very little about healthcare.

Give it the three `.aios` files and your goal. The Planner researches the
domain, learns terminology, identifies actors, workflows, rules, data, edge
cases, regulatory and privacy requirements, risks, and assumptions, then
creates the Execution Packet. The Coding Agent checks the actual repository and
implements. The Result Packet goes back to the Planner for audit.

For an existing application, you can say:

> I want to add a payment workflow to my existing application.

The Planner receives the context and goal, requests specific repository evidence
when needed, finalizes the Execution Packet, and audits the Coding Agent's
Result Packet.

## Advanced users

Experts can use the same underlying `scope`, `audit`, `architect`, `design`,
`develop`, `test`, `check`, `debug`, `document`, and `sync` capabilities
directly. They can also read [HANDOFF.md](HANDOFF.md) for the packet format.
Ordinary users do not need to manually invoke these capabilities.

The runtime remains in the machine-local ORCHESTRA installation. Each consumer
project carries its generated `.orchestra/` working context beside its separate
project-owned `.aios/` truth.

## Truth Sync Instruction

```text
Truth Sync Instruction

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
result. The instruction is a transport context; `.aios/vision.md`,
`.aios/architecture.md`, and `.aios/repo_truth.md` remain the only canonical
truth files.
