# Repository Truth

> Canonical truth artifact: observed repository reality.

## Snapshot Metadata

- Repository: ORCHESTRA
- Current HEAD: `042c32f8c50ff8486def187913f1a71b17037505`
- Observed HEAD: `042c32f8c50ff8486def187913f1a71b17037505`
- Recorded baseline: `042c32f8c50ff8486def187913f1a71b17037505`
- Commit: `042c32f8c50ff8486def187913f1a71b17037505`
- Layout signature: `42ecfba3e103f3c5`
- Inspection Date: 2026-10-04
- Inspector: Executor (repository inspector role)
- Inspection Scope: top-level files, `.aios/`, `aios_control/`, `context/`, `skills/`, `tests/`, `scripts/`, templates, package resources, git state/history, and validation tooling.
- Confidence Summary: High. The project-context reset is committed and the observed layout signature matches. This truth-only synchronization records that checkpoint as the baseline.

## Truth Freshness

- Snapshot status: Fresh at the committed implementation checkpoint `042c32f8c50ff8486def187913f1a71b17037505`, layout signature `42ecfba3e103f3c5`. The subsequent synchronization commit changes only `.aios/repo_truth.md`, an authorized truth artifact.
- Live status: `python3 -m aios_control inspect-truth --live`.

## Repository Shape

- Languages: Markdown, POSIX shell, Python 3 (standard library only).
- Frameworks: none found.
- Primary Applications: none found. The executable artifact is the AIOS control plane, not a product runtime.
- Libraries: `aios_control/` (control plane package).
- Infrastructure: none found.
- Build Systems: Python packaging through `pyproject.toml`, `setup.py`, and `MANIFEST.in`; wheels are built with standard PEP 517 tooling. Setuptools build output is directed to `.setuptools-build/` so generated `build/` content cannot shadow the Python build frontend.
- Package Managers: Python `pip`; no JavaScript package manifest or lockfile found.
- Repository Layout: `.aios/` holds canonical truth, contracts, governance, state, evidence, decisions, executor adapter policy, and capability guidance. `aios_control/` owns the central runtime registry and control loop. `skills/` and `context/` are canonical reusable Executor sources. Consumer `orchestra init` materializes a versioned `.orchestra/` context and a thin root `AGENTS.md` pointer. `tests/` holds unit, packet-boundary, and proof-harness coverage. `SYSTEM_CHANGELOG.md` is operational evidence.
- Capability source: `aios_control/capabilities.py` owns `CANONICAL_CAPABILITIES`, routing metadata, and packet types. Each capability names canonical project-local paths; full skills remain centrally sourced under `skills/` and are generated into `.orchestra/skills/`.
- Provider neutrality: generic skill instructions under `skills/` are expected to execute from project-local `.orchestra` context without hidden provider, IDE, model-family, or agent-mode defaults. Provider-specific metadata remains isolated under explicit adapter/projection files such as `skills/*/agents/openai.yaml`.
- Packet boundary: the control loop passes an `ExecutionPacket` containing task-specific scope and selected capability names/paths to the adapter. Full skill contents are not repeated in the packet. Per-capability status advances from AVAILABLE to DELIVERED to ACKNOWLEDGED only on adapter receipt; missing receipts cancel and escalate. The loop consumes a typed `ResultContract` for audit and exposes a `ResultPacket` as the human-facing transport projection, preserving audit-critical fields for Planner review. Completed results require substantive actual scope, validation evidence, handoff, risks, unknowns, debt, drift, and recommendation fields; implementation and documentation work also requires changed files unless task semantics explicitly allow no repository changes. `EvidencePacket` bounds facts and records inspected paths, commands, and unknowns.
- Module ownership: capability and packet definitions live only in `aios_control/capabilities.py` and are exported from the package root. Redundant wrapper modules introduced during this reset were removed because no existing consumer API depended on them.
- Migration decisions: TaskContract and ResultContract remain internal typed protocol objects; Execution Brief and ORCHESTRA Session are deleted; HANDOFF is consolidated around packets; Evidence Responses render as EvidencePacket; full canonical skills are generated locally as reusable context; routing uses typed objective fields and canonical capability lookup.
- Design delivery: typed `Objective.material_ui` work explicitly selects the canonical `design` capability without keyword matching. The Execution Packet points to its full local skill and support files under `.orchestra/skills/design/`; project `DESIGN.md` remains product truth. No global or provider-native skill discovery is required.
- Capability delivery: Agent Skills package guidance for compatible clients; `.aios/capabilities/catalog.md` documents the boundary and does not define a second routing registry.

## Active Operator Entry Points

| Entry Command                                            | Purpose                                                                        | Observed Status | Evidence                    |
| -------------------------------------------------------- | ------------------------------------------------------------------------------ | --------------- | --------------------------- |
| `scripts/validate_aios_v2.sh`                            | Validate structure, three-truth invariant, adapter contract, and proof harness | Active          | Script inspection           |
| `python3 -m unittest tests.test_proof_harness -v`        | Deterministic control-loop proof                                               | Active          | tests/test_proof_harness.py |
| `python3 -m aios_control prove`                          | Same proof harness via CLI                                                     | Active          | aios_control/**main**.py    |
| `python3 -m aios_control init`                           | Create `.aios/` and generated `.orchestra/` project context                    | Active          | aios_control/init.py        |
| `python3 -m aios_control sync`                           | Safely refresh generated context and the marked root entrypoint                | Active          | aios_control/context.py     |
| `python3 -m aios_control inspect-truth --live`           | Classify repository truth freshness (outputs `Fresh`/`Stale`/etc.)             | Active          | aios_control/repo.py        |
| `python3 -m aios_control inspect-truth --live --verbose` | Full JSON truth diagnostic snapshot                                            | Active          | aios_control/**main**.py    |
| `python3 -m aios_control demo`                           | Local low-risk reference loop                                                  | Active          | aios_control/**main**.py    |

## Runtime Truth

- Canonical Runtime: not a product application runtime. Executable control plane: `aios_control.loop.run_control_loop`.
- Runtime Entry: `python3 -m aios_control`.
- Lifecycle: objective intake, truth establishment, classification, risk, autonomy, canonical capability selection, internal Task Contract, Execution Packet adapter input, Result Contract, Result Packet, audit, remediation or escalation, synchronization.
- Major Boundaries: truth, work state, evidence, governance, contracts, capabilities, executor adapters, control plane.
- Evidence: repository file inspection and proof-harness execution.
- Confidence: High.

## Domain Ownership

| Domain                   | Canonical Owner                                                            | Evidence Level | Confidence |
| ------------------------ | -------------------------------------------------------------------------- | -------------- | ---------- |
| Business Vision          | Business Owner via `.aios/vision.md`                                       | Proven         | High       |
| Architecture             | Architect + Auditor via `.aios/architecture.md` and decisions              | Proven         | High       |
| Repository Reality       | Executor via `.aios/repo_truth.md` inspection updates                      | Proven         | High       |
| Implementation           | Executor through the Execution Packet adapter boundary                     | Proven         | High       |
| Audit                    | Architect + Auditor through Result Contract evidence                       | Proven         | High       |
| Governance               | AIOS governance files under `.aios/governance/`                            | Proven         | High       |
| Optional Project Context | `.aios/governance/project_context.md`; future `AGENTS.md` or context files | Proven         | High       |
| Capability Packaging     | `.aios/capabilities/agent_skills_compatibility.md`                         | Proven         | High       |
| Capability Definitions   | `aios_control.capabilities.CANONICAL_CAPABILITIES`                         | Proven         | High       |
| Control Plane Execution  | `aios_control/` as operational mechanism                                   | Proven         | High       |

## Duplicate Surfaces

- Obsolete root prompts were removed after their useful content was consolidated into the current guide and `.aios` contracts.
- `.aios/contracts/result_contract.md` is the Result Contract authority.
- Executable dataclasses in `aios_control/contracts.py` instantiate the Markdown contracts; they are not a competing protocol.
- `aios_control/capabilities.py` is the sole owner of capability definitions and packet classes; no duplicate compatibility modules remain.
- The Planner-to-Executor human boundary is `ExecutionPacket`; the Executor-to-Planner return boundary is `ResultPacket`. Session and Execution Brief are not current workflow artifacts.
- The runtime capability registry is authoritative for routing. Skills package capability guidance, and `.aios/capabilities/catalog.md` is descriptive documentation rather than a second registry.
- No vendor-specific core branches found.

## Validation Truth

- Available Validation: `scripts/validate_aios_v2.sh`, `python3 scripts/validate_skill_references.py`, `python3 -m unittest discover -v`, wheel installation proof, and `git diff --check`.
- Executed Validation: `python -m unittest discover -v` (83 tests); `bash scripts/validate_aios_v2.sh` (39 proof tests and skill-reference validation); Python compileall; `git diff --check`; wheel build SHA-256 `70ede1fbb9f67b13f3ea567a90ca8eeea51afabde062af1b8b273e227e448d3c`; `.aios/evidence/control_loop_execution_proof.md`; `.aios/evidence/control_loop_execution_proof_cp2.md`.
- Missing Validation: no package-managed lint or typecheck suite exists.

## Architectural Risks

- Risk: Reference adapter proves control-plane behaviour, not live coding-agent compliance.
  - Affected Domains: executor adapters, audit confidence.
  - Business Impact: a vendor agent can still ignore contracts unless adapters and reviews remain in force.
  - Confidence: High.

- Risk: Future optional context files could drift into competing truth if authority is not explicit.
  - Affected Domains: canonical truth, project context, synchronization.
  - Business Impact: agents may follow stale context instead of authoritative AIOS truth.
  - Confidence: High.

## Highest-Leverage Opportunities

- Exercise the control plane on a real consuming-repository objective before adding skills or vendor adapters.
- Local branch `main` is expected to be two commits ahead of configured remote `aios/main`; no push was performed in this task.

## Unknowns

- Which provider-specific adapter formats consuming repositories need; the canonical Execution Packet remains provider-neutral.
