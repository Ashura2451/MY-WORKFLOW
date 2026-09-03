# ORCHESTRA Guide

ORCHESTRA is the operating system for AI-assisted software engineering. It
connects your goal to a Planner / Expert model and a repository-capable Coding
Agent while keeping project truth, validation, and handoff clear.

```text
BUSINESS OWNER
  -> PLANNER / EXPERT MODEL
  -> ORCHESTRA
  -> CODING AGENT
  -> PROJECT REPOSITORY
  -> RESULT
  -> PLANNER / AUDITOR
```

You choose the AI products. ChatGPT, Claude, DeepSeek, and Gemini are examples
of Planners. Copilot, Claude Code, Codex, Cursor, and Gemini are examples of
Coding Agents. None is required. The Planner may not have repository access;
the Coding Agent does.

## 1. INSTALL ONCE, VERIFY, AND OPEN THE GUIDE

Install ORCHESTRA once on your machine, verify that the command is available,
and find the installed human-facing documentation:

```bash
python3 -m venv ~/.orchestra/venv
~/.orchestra/venv/bin/python -m pip install /path/to/orchestra-0.1.0-py3-none-any.whl
mkdir -p ~/.local/bin
ln -sfn ~/.orchestra/venv/bin/orchestra ~/.local/bin/orchestra
ln -sfn ~/.orchestra/venv/bin/my-workflow ~/.local/bin/my-workflow
orchestra --help
orchestra --version
orchestra docs-path
```

Open `ORCHESTRA-GUIDE.md` from the folder printed by `orchestra docs-path`.
That folder also contains `PLANNER.md`, `EXECUTOR.md`, and `HANDOFF.md`.

ORCHESTRA is currently distributed as a private wheel/artifact, not a public
package registry or an automatic download command. Obtain the approved wheel
from the ORCHESTRA release owner or your organization's private artifact store.
If the shell says `command not found`, check that `~/.local/bin` is on your
user `PATH`, then open a new terminal. Do not activate `~/.orchestra/venv` for
normal use.

## 2. INITIALIZE YOUR PROJECT

This command initializes a project:

```bash
cd /path/to/your-project
orchestra init
```

Initialization creates the project's `.aios/` context, decisions, and evidence
directories. It does not copy ORCHESTRA source, skills, or documentation into
the project. Install ORCHESTRA once and use the same installation with multiple
projects:

```bash
cd /path/to/project-a
orchestra init
cd /path/to/project-b
orchestra init
```

To upgrade ORCHESTRA, install the newer approved private wheel into
`~/.orchestra/venv`. To roll back, reinstall the previous approved wheel. If
the environment is corrupted, recreate `~/.orchestra/venv` and the two stable
symlinks. Project source and project truth are not modified.

Give your Planner:

- `.aios/vision.md`
- `.aios/architecture.md`
- `.aios/repo_truth.md`
- `USER OBJECTIVE`: what you want to achieve

For a UI task, add `DESIGN.md`. Add screenshots, specific repository evidence,
or a previous Result only when relevant.

The Planner may identify that one of the three canonical project-truth files is
stale or needs a change, but it does not edit or commit repository files. It
returns a Truth Sync Instruction for the Coding Agent to apply and report.

### PLANNER STARTER

Copy this short prompt with the three `.aios` files and your objective:

```text
You are the Planner, Architect, Expert, and Auditor for a project using ORCHESTRA.
You may not have direct repository access. Use the supplied project context and
any supplied repository evidence. Never claim to have inspected files without
evidence. Research an unfamiliar product domain proportionally before important
decisions, make objectively determinable technical decisions, and produce one
execution-ready brief for the Coding Agent.
```

The Planner does the research and thinking. You do not need to understand AIOS,
skills, contracts, risk classifications, or the product domain before starting.
See [PLANNER.md](PLANNER.md) for the complete Planner operating model.

## 3. GIVE THE SESSION TO YOUR CODING AGENT

Copy the Planner's complete ORCHESTRA Session or Execution Brief and give it to
your Coding Agent. Do not reconstruct it manually.

### EXECUTOR HANDOFF

```text
You are the repository-capable Coding Agent for ORCHESTRA.
Inspect the actual repository and verify the Planner's assumptions. Surface
contradictions or missing evidence. Implement only the approved scope, run the
required validation, and return a complete Result. Do not silently redefine
business or architectural authority.

ORCHESTRA SESSION / EXECUTION BRIEF:
[Paste the Planner's complete package here.]
```

The Coding Agent checks the real project, makes the approved change, validates
it, and reports what actually happened. See [EXECUTOR.md](EXECUTOR.md) for its
complete operating guidance.

If the package contains a `TRUTH SYNC INSTRUCTION`, the Coding Agent applies the
authorized update to the named canonical file, validates the resulting diff,
and reports the evidence in the Result.

## 4. RETURN THE RESULT

When the Coding Agent finishes, copy its complete Result and give it back to
your Planner. The Result is based on ORCHESTRA's canonical Result Contract; you
do not need to transform it.

### PLANNER AUDIT RETURN

```text
Here is your original Execution Brief and the Coding Agent's Result. Audit the
actual implementation against the plan and repository evidence. Decide whether
the work passes, needs remediation, requires replanning, or must be escalated.
Do not claim direct inspection unless evidence is included.

ORIGINAL EXECUTION BRIEF:
[Paste here.]

EXECUTOR RESULT:
[Paste the complete Result here.]

IMPORTANT EVIDENCE OR TRUTH SYNC RESULT:
[Paste here when available.]
```

## 5. IF THE PLANNER NEEDS REPOSITORY INFORMATION

The Planner cannot obtain repository facts by itself when it has no repository
access. Copy its request to the Coding Agent, then return the response.

### EVIDENCE REQUEST

```text
What I need:
Why I need it:
Where to inspect:
What to return:
```

The Coding Agent inspects the bounded area and returns an Evidence Response:

```text
EVIDENCE RESPONSE

Request addressed:
Repository facts:
Evidence and inspected paths:
Commands and results:
Unknowns or contradictions:
```

This is an ordinary copy/paste exchange. Durable evidence, when needed, uses
ORCHESTRA's existing `.aios/evidence/` mechanism.

## 6. IF YOU KNOW NOTHING ABOUT THE DOMAIN

Tell the Planner plainly:

> I want to build a clinic management system, but I know very little about healthcare.

Give it the three `.aios` files and your goal. The Planner researches the domain,
learns terminology, identifies actors, workflows, rules, data, edge cases,
regulatory and privacy requirements, risks, and assumptions, then creates the
Execution Brief. The Coding Agent checks the actual repository and implements.
The Result goes back to the Planner for audit. Research depth scales with the
uncertainty and consequence; trivial tasks stay small.

For an existing application, you can say:

> I want to add a payment workflow to my existing application.

The Planner receives the context and goal, requests specific repository evidence
when needed, finalizes the Execution Brief, and audits the Coding Agent's Result.

## Advanced users

Experts can use the same underlying `scope`, `audit`, `architect`, `design`,
`develop`, `test`, `check`, `debug`, `document`, and `sync` capabilities directly.
They can also read [HANDOFF.md](HANDOFF.md) for the progressive ORCHESTRA
Session format. Ordinary users do not need to manually invoke these capabilities.

ORCHESTRA framework resources remain outside consumer projects. The current
project receives project-owned `.aios/` context, not a proprietary `skills/`
tree. `orchestra skills-path` shows the ORCHESTRA-controlled Agent Skills
location for clients with native user/global discovery. Any capability exposed
to an Executor may be inspectable by that Executor.
