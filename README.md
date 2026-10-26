# ORCHESTRA

ORCHESTRA is a vendor-neutral, Markdown-first operating framework for a
human-mediated workflow between two independent AI environments:

```text
Business Owner → web Planner → Execution Packet → IDE Executor
       ↑                                      ↓
       └──────────── Result Packet ──────────┘
```

It is not an orchestration service, agent runtime, scheduler, CLI, or shared
memory system. No Python package, database, background process, or framework
dependency is required for normal use.

## The two environments

The Planner receives [PLANNER.md](PLANNER.md) manually in ChatGPT, Gemini,
Claude, or another conversational AI. It reasons from business intent,
project truth, and evidence supplied by the Business Owner. It chooses the
next objective, researches when useful, creates a copyable Execution Packet,
and audits the returned Result Packet. It does not inspect the consumer
repository or run coding-agent tools.

The Executor is a repository-capable coding agent in an IDE. It reads the
consumer project's `AGENTS.md` (or a compatible thin entrypoint),
`EXECUTOR.md`, the relevant handoff contract, and only the skills selected by
task evidence. It inspects, implements, tests, verifies, and returns a Result
Packet. It does not automatically communicate with the Planner.

The Business Owner manually transfers packets between environments and keeps
final authority over product intent, consequential choices, and approval.

## Start a project

1. Give [PLANNER.md](PLANNER.md) to a conversational AI.
2. Give it the project's `.aios/vision.md`, `.aios/architecture.md`, and
   `.aios/repo_truth.md` when those files exist. For a new project, use the
   generic templates in [templates/](templates/) as scaffolding, then replace
   placeholders with project-specific truth.
3. Ask the Planner for an Execution Packet.
4. Install the Executor instructions and skills in the repository using
   [INSTALL.md](INSTALL.md), or ask the IDE Executor to follow that procedure.
5. Copy the packet into the IDE coding agent.
6. Copy the complete Result Packet back to the Planner for acceptance or the
   next objective.

## Framework source layout

- [PLANNER.md](PLANNER.md): self-sufficient Planner, Architect, Expert, and
  Auditor instructions for the web AI.
- [EXECUTOR.md](EXECUTOR.md): repository-agent operating instructions.
- [HANDOFF.md](HANDOFF.md): copy-and-paste Execution Packet and Result Packet
  format.
- [contracts/](contracts/): human-readable packet, acceptance, and decision
  contracts.
- [governance/](governance/): authority, risk, project-context, workflow, and
  evaluation guidance.
- [skills/](skills/): progressive-disclosure Agent Skills. The Executor
  selects them through reasoning and repository evidence; there is no code
  router.
- [templates/](templates/): generic `.aios/` truth scaffolding only.
- [compatibility/](compatibility/): profile-specific `AGENTS.md`, Copilot,
  Claude, and Gemini entrypoints that keep always-loaded instructions small.
  Codex CLI/IDE uses `AGENTS.md` with `.agents/skills/` as the portable
  default; Copilot and Claude use their documented native skill directories.

The framework repository does not maintain a consumer `.aios/` directory.
Project truth belongs to each consumer project. Installed ORCHESTRA files are
working instructions, never a replacement for project truth.

## Proportional governance

Every task does not need every skill. The Executor selects focused guidance
when the objective involves material UI, security or privacy, shared
components, data integrity, release operations, specialized domains, or
performance. Design tasks require independent design research and visual
verification. Consequential tasks require criterion-level evidence with clear
distinctions between observed, reported, simulated, blocked, and unverified
results. Small corrections remain small.

See [ORCHESTRA-GUIDE.md](ORCHESTRA-GUIDE.md) for reusable packet examples and
[SYSTEM_CHANGELOG.md](SYSTEM_CHANGELOG.md) for project history.
