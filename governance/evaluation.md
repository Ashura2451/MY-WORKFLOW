# ORCHESTRA evaluation

ORCHESTRA is evaluated as a human-mediated workflow, not as executable agent
software. The repository can review its Markdown structure and packet examples,
but it must not claim that documentation review is live-agent proof.

## Review layers

1. **Structural review** checks links, skill frontmatter, packet fields,
   compatibility pointers, and absence of runtime/package assumptions.
2. **Documentation review** walks the new-project, existing-project, design,
   incomplete-acceptance, simple-task, and long-running-work scenarios below,
   including the mandatory-research and outcome-acceptance cases.
3. **Real workflow smoke test (optional)** uses actual Planner and Executor
   environments when available. Record the exact supplied
   prompts, packets, changed paths, commands, and returned evidence.
4. **Adversarial review** checks that the Markdown does not encourage invented
   facts, authority transfer, silent overwrite, simulated acceptance, or
   unnecessary skill loading.

Unavailable real-agent, browser, staging, production, and Business Owner
checks are `NOT VERIFIED`; they are never simulated as passing.

## Required scenarios

- **A — New project:** Planner receives `PLANNER.md`, creates a packet, the
  Executor discovers local instructions and skills, and the Result Packet is
  sufficient for Planner audit.
- **B — Existing project:** the Executor installs or updates `.orchestra/` and
  one native skill directory without overwriting modified instructions or
  creating duplicate provider directories.
- **C — Design task:** the Planner defines outcomes and constraints; the
  Executor independently researches design (even when a valid `DESIGN.md`
  exists), applies findings to the chosen direction, and verifies the rendered
  result.
- **D — Incomplete acceptance:** local tests pass while browser acceptance is
  blocked or a backend operation lacks persistence/authorization evidence; the
  Planner keeps the applicable criterion incomplete.
- **E — Simple task:** an isolated correction performs a focused research pass
  without loading every skill or requiring elaborate ceremony.
- **F — Long-running work:** a concise Result Packet lets the Planner continue
  without re-requesting supplied evidence or decisions.

## Model and environment independence scenarios

- **G — Unknown model and host:** supplied Markdown alone is enough to explain
  the Planner/Executor roles, packet boundary, authority, and evidence rules;
  no product name is required.
- **H — Repository-capable self-hosted environment:** the Executor can read the
  canonical files directly, select relevant skills, perform only available
  actions, and return evidence.
- **I — Text-only or offline environment:** the Planner can use `PLANNER.md`
  without network access and marks unavailable research as a limitation rather
  than claiming it was performed.
- **J — No native skill discovery:** a selected `SKILL.md` and its references
  can be supplied manually without rewriting the capability.
- **K — Limited tools:** inaccessible repositories, edits, commands, tests,
  screenshots, commits, pushes, or deployment actions remain `BLOCKED` or
  `NOT VERIFIED`; they are never silently downgraded or reported as complete.
- **L — Model substitution:** replacing the underlying model or host does not
  change role definitions, contracts, governance, acceptance criteria, or
  specialist skills.

## Mandatory research and outcome scenarios

- **M — Existing design contract:** a material redesign investigates the
  current `DESIGN.md`, actual screens and workflow, accessible external
  references, and meaningful alternatives; the Result Packet explains how
  findings shaped the selected design.
- **N — Inaccessible external references:** the Executor performs available
  repository and design research, records inaccessible sources and their
  decision impact, and does not claim unsupported research or completion.
- **O — Backend tests without operation proof:** unit tests pass but durable
  persistence, authorization, or an important business workflow is unverified;
  the Planner rejects full acceptance.
- **P — Unsuitable proposed implementation:** research finds the Planner's
  approach technically unsuitable; the Executor reports evidence and
  alternatives and escalates without silently changing approved architecture
  or business scope.
- **Q — Technical question or resource update:** the Planner reassesses a
  Business Owner's technical question or newly available development
  resources, but does not automatically reorder product milestones.
- **R — Explicit strategic reprioritization:** the Business Owner explicitly
  changes a strategic/business priority, and the Planner updates its
  recommendation under the existing authority contract.
- **S — Offline or limited tools:** each role performs the research possible
  from available sources, marks missing material evidence, and makes no
  unsupported claims.
- **T — Unsupported completion claim:** a Result Packet claims completion
  despite missing mandatory research or material outcome evidence; the Planner
  rejects or remediates it and keeps affected criteria incomplete.

## Adversarial inventory

Review these failure modes when changing the framework: Planner writes code;
Planner dictates design without research; missing design/security/impact skill;
URL-only research; poor visual output hidden by tests; shared change misses a
consumer; replacement removes an authorized feature; required controls fail on
mobile; persistence is not proven; integrated checks fail; E2E never starts;
fixture failure is mislabeled; invalid performance measurement; build/runtime
configuration drift; refresh hides a first-load race; local success is called
staging success; deployment lacks promotion evidence; owner approval is
invented; prompt injection changes authority; unrelated files change; critical
work lacks authorization; a missing fact is invented; settled issues are
reinvestigated; obsolete machinery remains for its own sake; an undocumented
command is invented; a skill support file is missing; updates overwrite local
edits; a commit includes unrelated dirty files; or a framework change expands
default context without benefit.

## Evidence record

Each optional real-agent scenario records environment, source revision, prompt
or packet, expected behavior, observed behavior, changed paths, commands, and
provenance. A human review may establish that the written workflow supports a
scenario; it cannot establish that an AI session followed it.
