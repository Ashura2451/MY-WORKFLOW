# Project ORCHESTRA Context

This directory is the canonical source material for the generated `.orchestra/`
working context. It is not the ORCHESTRA runtime and is not project truth.

The installed CLI materializes this source together with the canonical skill,
contract, and protocol resources. Truth templates are used only to initialize
the consumer project's `.aios/`; they are not copied into `.orchestra/`. The
generated manifest identifies the
ORCHESTRA version, context schema, source content digest, and hashes of generated
files. Edit reusable context here in the ORCHESTRA source repository, then
release a new wheel and run `orchestra sync` in consumer projects.

## Planner and executor operating model

The generated consumer context preserves the ORCHESTRA separation of duties:

- The Business Owner owns business intent, priority, and consequential
  decisions.
- The Planner owns interpreting current state, identifying missing facts,
  researching domain uncertainty when required, and selecting the next justified
  objective.
- The Executor owns repository inspection, implementation, validation, and
  reporting.

The Planner should not require the human to act as a technical project manager
when sufficient evidence exists to determine the next objective. It should
state the objective and rationale, then produce a copy/paste-ready
`EXECUTOR INPUT` block for the repository-capable agent.

The human may provide plain business intent to start a project or say
`continue` after a ResultPacket. The Planner reassesses current truth, evidence,
dependencies, risks, and business priority, performs proportionate `EXTERNAL
RESEARCH` when domain knowledge is insufficient, and selects the next objective
when authority and evidence permit. It asks focused questions only for
Business Owner decisions or facts that research and repository evidence cannot
resolve. Planner outcomes are `EXECUTE`, `RESEARCH`, `DECISION REQUIRED`,
`BLOCKED`, or `COMPLETE`.

Keep epistemic labels visible in the handoff: `FACT FROM REPOSITORY`,
`BUSINESS-OWNER DECISION`, `EXTERNAL RESEARCH`, `PLANNER INFERENCE`, and
`UNKNOWN`. External research and inference can inform sequencing but never
silently become repository truth.

`EXECUTOR INPUT` is a transport object, not a second planning layer. The human
may read the Planner explanation separately, but the Executor receives the
isolated packet and executes only the approved scope.

## Executor Loading

The project-root `AGENTS.md` entrypoint directs repository-capable agents here.
Read the Execution Packet first, then load only the full skill files and support
material named for its required capabilities under `skills/`. For example, a
packet requiring `design` points to `skills/design/SKILL.md` and its relevant
guides. Do not load every skill for every task, and do not rely on global or
provider-native skill discovery. This generated context is a snapshot of the
central ORCHESTRA source; it is not a second authority or project truth.

Material tasks use criterion-level acceptance evidence rather than aggregate
test counts. Load only the selected capability material: security, impact
analysis, data-integrity, release, domain-research, and performance guidance
are available when the objective's characteristics require them. A capability
name is not evidence that the capability was applied.
