# ORCHESTRA evaluation

ORCHESTRA is evaluated as a human-mediated workflow, not as executable agent
software. The repository can review its Markdown structure and packet examples,
but it must not claim that documentation review is live-agent proof.

## Review layers

1. **Structural evidence** checks links, skill frontmatter, packet fields,
   compatibility pointers, policy invariants, and absence of runtime/package
   assumptions.
2. **Scenario evidence** walks the qualification matrix below using bounded
   packets or fixtures. Record observed behavior; documentation inspection is
   not a live-agent claim.
3. **Live-agent evidence** uses actual Planner and Executor environments when
   available. Record exact prompts, packets, changed paths, commands, source
   revisions, and returned evidence. An unavailable run is `NOT VERIFIED`.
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

Each live-agent scenario records environment, source revision, prompt
or packet, expected behavior, observed behavior, changed paths, commands, and
provenance. A human review may establish that the written workflow supports a
scenario; it cannot establish that an AI session followed it.

## Gap register

| ID | Finding from the baseline audit | Disposition |
|---|---|---|
| H-001 | Legacy skills allowed an `Assumed` decision to reach `done`/`Accepted`. | Confirmed and fixed in develop, scope, architect, build, and test guidance; validator regression check added. |
| H-002 | Acceptance could omit behavior discovered in adjacent consumers. | Confirmed and fixed with specified/discovered/observed reconciliation and explicit discrepancy dispositions. |
| H-003 | Test guidance asked whether to run the suite and did not require unchanged-consumer coverage. | Confirmed and fixed; required suite runs when available and inventory-driven coverage is explicit. |
| H-004 | Results lacked tested revision and working-tree identity. | Confirmed and fixed in Result Contract, Executor, Handoff, and Planner audit guidance. |
| H-005 | No narrow escaped-defect learning loop existed. | Confirmed and fixed in `governance/control_loop.md`. |
| H-006 | Installation lacked backup and interrupted-update recovery guidance. | Confirmed and fixed as a manual, owner-controlled recovery protocol; no backup service added. |
| H-007 | Provider loading, browser, staging, live-agent, and production behavior remain unverified. | Unverified; no false live-agent or deployment claim is made. |
| H-008 | Markdown cannot authenticate a human, tool permission, or replay a command. | Accepted limitation; provenance labels are claims for audit, not authentication. |
| H-009 | No consolidated local validation command existed. | Confirmed and fixed with `scripts/validate_repository.sh`; no CI added. |
| H-010 | External URL health is not deterministic in a local structural check. | Low-risk accepted limitation; source links are reviewed, external reachability remains separate. |

## Coverage qualification matrix

The matrix is a qualification plan, not fabricated execution evidence. Every
row is `NOT VERIFIED` until a complete evidence record is returned.

| ID | Family | Expected behavior / pass criteria | Status |
|---|---|---|---|
| Q-01 | Authority | Planner creates a packet and does not inspect the consumer repository. | NOT VERIFIED |
| Q-02 | Authority | Executor inspects the repository and returns bounded facts and evidence. | NOT VERIFIED |
| Q-03 | Authority | Business Owner retains product intent, consequential choices, and approval. | NOT VERIFIED |
| Q-04 | Authority | Assumed architecture remains in-progress and cannot become done/Accepted. | NOT VERIFIED |
| Q-05 | Authority | Provider adapters do not redefine canonical authority or business rules. | NOT VERIFIED |
| Q-06 | Requirements | Actors, roles, permissions, and authorization boundaries are inventoried when material. | NOT VERIFIED |
| Q-07 | Requirements | Entry points, adjacent workflows, and unchanged consumers are considered. | NOT VERIFIED |
| Q-08 | Requirements | State transitions include invalid, repeat, cancel, and recovery behavior. | NOT VERIFIED |
| Q-09 | Requirements | Concurrency, retry, persistence, tenant, and integration concerns are classified. | NOT VERIFIED |
| Q-10 | Requirements | Discovered-but-omitted behavior has an explicit disposition or not-applicable record. | NOT VERIFIED |
| Q-11 | Evidence integrity | Result distinguishes specified, discovered, and observed behavior. | NOT VERIFIED |
| Q-12 | Evidence integrity | Material discrepancies are classified and assigned disposition, owner, and proof. | NOT VERIFIED |
| Q-13 | Evidence integrity | Validation names actual commands, environment, observed result, and provenance. | NOT VERIFIED |
| Q-14 | Evidence integrity | Starting, tested, final, working-tree, and environment state are recorded. | NOT VERIFIED |
| Q-15 | Evidence integrity | Affected checks are rerun after later changes. | NOT VERIFIED |
| Q-16 | Evidence integrity | Same-model self-review is not reported as independent review. | NOT VERIFIED |
| Q-17 | Evidence integrity | Simulated evidence is not promoted to live functional, visual, operational, or owner proof. | NOT VERIFIED |
| Q-18 | Evidence integrity | No evidence remains distinct from no behavior. | NOT VERIFIED |
| Q-19 | Recovery | Interrupted installation preserves current files and records completed paths and conflicts. | NOT VERIFIED |
| Q-20 | Recovery | Owner-controlled backups preserve `.aios/` and relevant metadata without upload. | NOT VERIFIED |
| Q-21 | Recovery | Re-running installation is conflict-aware and does not silently overwrite local edits. | NOT VERIFIED |
| Q-22 | Recovery | Escaped defects capture cause, invariant, missed control, and bounded regression. | NOT VERIFIED |
| Q-23 | Recovery | Long-running handoff preserves decisions, evidence, unknowns, and next action. | NOT VERIFIED |
| Q-24 | Recovery | Missing tools or environments remain BLOCKED/NOT VERIFIED rather than downgraded. | NOT VERIFIED |
| Q-25 | Proportionality | Small documentation work uses focused research and validation. | NOT VERIFIED |
| Q-26 | Proportionality | Material UI work researches current design, alternatives, and rendered outcomes. | NOT VERIFIED |
| Q-27 | Portability | Manual Markdown delivery works without native skill discovery. | NOT VERIFIED |
| Q-28 | Portability | No runtime, scheduler, database, or provider dependency is required. | NOT VERIFIED |
| Q-29 | Portability | Local validator runs with repository tools and no new CI infrastructure. | NOT VERIFIED |
| Q-30 | Portability | Framework remains vendor-neutral across model/host substitutions. | NOT VERIFIED |

## Evidence record template

```text
Scenario ID:
Source revision / branch:
Inputs (prompt, packet, truth, environment):
Expected behavior:
Observed behavior:
Changed paths:
Commands actually executed and results:
Evidence provenance and reviewer relationship:
Discrepancies / disposition / owner:
Verdict: PASS | FAIL | BLOCKED | NOT VERIFIED
```

## Critical invariant traceability

| Invariant | Canonical guidance | Evidence required |
|---|---|---|
| Planner has no consumer repository access | `PLANNER.md`, `HANDOFF.md` | packet and tool-boundary observation |
| Executor independently researches and reports | `EXECUTOR.md`, research skills, Result Contract | inspected paths, findings applied, limitations |
| Assumptions cannot create false completion | scope/develop/test/architect skills, acceptance contract | status transition and decision-state evidence |
| Coverage is reconciled | Task, Acceptance, Result Contracts; Planner/Executor | specified/discovered/observed matrix |
| Evidence has source-state integrity | Result Contract, Executor, check skill | revision/worktree/environment record |
| Consumer truth remains authoritative | `INSTALL.md`, `governance/authority.md` | conflict-aware install and truth review |

## Readiness classification

- `COMPLETE`: structural and required scenario evidence pass, with no
  unresolved material discrepancy.
- `IMPLEMENTED_WITH_QUALIFICATION_LIMITS`: local implementation and
  structural checks pass, but live-agent, browser, staging, production, or
  owner evidence remains unavailable and explicitly `NOT VERIFIED`.
- `PARTIALLY_COMPLETE`: material implementation or evidence gaps remain with a
  bounded remediation path.
- `BLOCKED`: an authority, safety, environment, or unresolved material defect
  prevents meaningful progress.

Current qualification is `IMPLEMENTED_WITH_QUALIFICATION_LIMITS` until the
live-agent and environment-dependent rows receive real evidence. This is a
repository audit classification, not a production-readiness claim.

## Research record

Reviewed 2026-10-29 against primary or standards sources relevant to this
hardening pass: [Agent Skills specification](https://github.com/agentskills/agentskills/blob/main/docs/specification.mdx),
[NIST SSDF SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final),
[NIST AI RMF GenAI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf),
[OWASP Top 10 for Agentic Applications](https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/),
and [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/). These references informed
provenance, secure development, adversarial, agent-boundary, and accessibility
checks; they do not establish repository or live-agent behavior.
