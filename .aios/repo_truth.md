# Repository Truth

> Canonical truth artifact: observed repository reality.

## Snapshot Metadata

- Repository: MY-WORKFLOW
- Current HEAD: inspect with `git rev-parse HEAD` (live).
- Observed HEAD: `83a336d54b9f76176be4d5906591c8eaf0e16a38`
- Recorded baseline: `83a336d54b9f76176be4d5906591c8eaf0e16a38`
- Commit: `83a336d54b9f76176be4d5906591c8eaf0e16a38`
- Layout signature: `700178dc755ac192`
- Inspection Date: 2026-09-02
- Inspector: Executor (repository inspector role)
- Inspection Scope: top-level files, `.aios/`, `aios_control/`, `tests/`, `scripts/`, templates, git state/history, validation tooling.
- Confidence Summary: High. This snapshot explicitly separates the observed HEAD from the recorded baseline. Live freshness is determined by `python3 -m aios_control inspect-truth --live`; a later implementation commit makes this snapshot stale until truth is synchronized.

## Truth Freshness

- Snapshot status: Fresh at the observed HEAD above.
- Live status: run `python3 -m aios_control inspect-truth --live`.

## Repository Shape

- Languages: Markdown, POSIX shell, Python 3 (standard library only).
- Frameworks: none found.
- Primary Applications: none found. The executable artifact is the AIOS control plane, not a product runtime.
- Libraries: `aios_control/` (control plane package).
- Infrastructure: none found.
- Build Systems: Python packaging through `pyproject.toml`, `setup.py`, and `MANIFEST.in`; wheels are built with standard PEP 517 tooling.
- Package Managers: Python `pip`; no JavaScript package manifest or lockfile found.
- Repository Layout: `.aios/` holds canonical truth, contracts, governance, state, evidence, decisions, executor adapter policy, and capability catalog. `aios_control/` executes the control loop. `tests/` holds the proof harness. Root prompts remain compatibility entrypoints. `SYSTEM_CHANGELOG.md` is operational evidence.

## Active Operator Entry Points

| Entry Command                                            | Purpose                                                                        | Observed Status | Evidence                    |
| -------------------------------------------------------- | ------------------------------------------------------------------------------ | --------------- | --------------------------- |
| `scripts/validate_aios_v2.sh`                            | Validate structure, three-truth invariant, adapter contract, and proof harness | Active          | Script inspection           |
| `python3 -m unittest tests.test_proof_harness -v`        | Deterministic control-loop proof                                               | Active          | tests/test_proof_harness.py |
| `python3 -m aios_control prove`                          | Same proof harness via CLI                                                     | Active          | aios_control/**main**.py    |
| `python3 -m aios_control inspect-truth --live`           | Classify repository truth freshness (outputs `Fresh`/`Stale`/etc.)             | Active          | aios_control/repo.py        |
| `python3 -m aios_control inspect-truth --live --verbose` | Full JSON truth diagnostic snapshot                                            | Active          | aios_control/**main**.py    |
| `python3 -m aios_control demo`                           | Local low-risk reference loop                                                  | Active          | aios_control/**main**.py    |

## Runtime Truth

- Canonical Runtime: not a product application runtime. Executable control plane: `aios_control.loop.run_control_loop`.
- Runtime Entry: `python3 -m aios_control`.
- Lifecycle: objective intake, truth establishment, classification, risk, autonomy, task contract, executor adapter, result contract, audit, remediation or escalation, synchronization.
- Major Boundaries: truth, work state, evidence, governance, contracts, capabilities, executor adapters, control plane.
- Evidence: repository file inspection and proof-harness execution.
- Confidence: High.

## Domain Ownership

| Domain                   | Canonical Owner                                                            | Evidence Level | Confidence |
| ------------------------ | -------------------------------------------------------------------------- | -------------- | ---------- |
| Business Vision          | Business Owner via `.aios/vision.md`                                       | Proven         | High       |
| Architecture             | Architect + Auditor via `.aios/architecture.md` and decisions              | Proven         | High       |
| Repository Reality       | Executor via `.aios/repo_truth.md` inspection updates                      | Proven         | High       |
| Implementation           | Executor through Task Contract execution                                   | Proven         | High       |
| Audit                    | Architect + Auditor through Result Contract evidence                       | Proven         | High       |
| Governance               | AIOS governance files under `.aios/governance/`                            | Proven         | High       |
| Optional Project Context | `.aios/governance/project_context.md`; future `AGENTS.md` or context files | Proven         | High       |
| Capability Packaging     | `.aios/capabilities/agent_skills_compatibility.md`                         | Proven         | High       |
| Control Plane Execution  | `aios_control/` as operational mechanism                                   | Proven         | High       |

## Duplicate Surfaces

- v1 root prompts overlap with v2 contracts and governance. They remain compatibility entrypoints.
- `implementation_report_schema.md` points at `.aios/contracts/result_contract.md` and must not be treated as a second Result Contract.
- Executable dataclasses in `aios_control/contracts.py` instantiate the Markdown contracts; they are not a competing protocol.
- No vendor-specific core branches found.

## Validation Truth

- Available Validation: `scripts/validate_aios_v2.sh`, `python3 scripts/validate_skill_references.py`, `python3 -m unittest discover -v`, wheel installation proof, and `git diff --check`.
- Executed Validation: `.aios/evidence/control_loop_execution_proof.md`; `.aios/evidence/control_loop_execution_proof_cp2.md`.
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
- After this reconciliation commit is pushed to `aios/main`, the repository truth will be synchronized with the public remote.

## Unknowns

- Whether future users want Agent Skills directories or the catalog plus control-plane routing as the primary capability representation.
- Whether a consuming product repository will prefer inline Task Contract JSON or Markdown prompt rendering as the primary executor interface.
