# Engineering Capability Catalog

This catalog is the capability-selection aid, not an executable router or a
second source of project truth. The Planner names the capabilities required by
the approved objective. The Executor verifies the brief against repository
reality, resolves only the relevant installed procedures, and reports a
material capability gap rather than silently omitting it or expanding scope.

## Selection protocol

For every non-trivial objective, classify the changed behavior, its boundaries,
and the consequence of being wrong. Select a capability only when it changes
the investigation, implementation, or acceptance evidence. For each selected
capability, the Outcome Brief and Completion Report record:

- **Selected** — why the objective requires it and the risk it addresses.
- **Resolved** — exact local path or manually supplied file, or `MISSING`.
- **Applied** — the decision or check it changed; reading a skill name is not
  application.
- **Evidence / limitation** — what was verified, and what could not be.

The Executor may add a capability when repository evidence exposes a material
need within the approved objective. It must report that selection and stop for
Planner/Business Owner direction if it changes product scope, architecture, or
authority. Missing optional expertise is a limitation; missing expertise that
prevents a required acceptance criterion is `BLOCKED` or `NOT VERIFIED`.

| Capability | Select when | Minimum output / evidence |
| --- | --- | --- |
| `audit` | Truth is absent, stale, partial, or a bounded repository map is needed. | Inspected paths, observed facts, unknowns; no acceptance decision. |
| `architect` | A load-bearing technical decision, modernization choice, or incompatible constraints are unresolved. | Alternatives, decision rationale, reversibility, and escalation if authority is absent. |
| `scope` | The objective needs a bounded outcome, exclusions, or acceptance framing. | Included/excluded behavior, dependencies, risk, and criterion seeds. |
| `develop` | Authorized implementation or repair is required. | Behavior inventory, bounded change, and applicable validation. |
| `rationalize` | The Business Owner explicitly authorizes substantial repository-wide architectural and physical remediation. | Findings, retained/retired decisions, safe cleanup, regeneration checks, behavior preservation, and residual risk. |
| `debug` | A failure, regression, or surprising behavior has an unclear cause. | Reproduction, causal hypothesis and experiment, root fix, regression protection. |
| `test` | Changed behavior needs automated protection. | Risk-based tests and executed-result evidence; unautomatable criteria stay explicit. |
| `check` | The changed outcome needs runtime verification or an independent challenge. | Criterion-level observed result and reviewer relationship/limitation. |
| `impact-analysis` | A shared component, public contract, navigation, token, or cross-cutting behavior changes. | Consumer inventory and targeted unchanged-consumer checks. |
| `design` | Material UI, interaction, accessibility, content, or visual-system work is in scope. | Focused design research, state/journey review, and rendered evidence when available. |
| `security` | Trust boundaries, permissions, identities, secrets, sensitive data, abuse, or dependency risk changes. | Threat/boundary analysis and authorization or abuse-case evidence. |
| `data-integrity` | Schema, persistence, migration, import/export, ledger, retention, or durable workflow changes. | Invariants, migration/recovery plan, and integrity evidence. |
| `integration-contracts` | API, webhook, queue, third-party service, event, protocol, or versioned internal boundary changes. | Contract and ownership map; timeout/retry/idempotency/ordering behavior; boundary evidence. |
| `reliability-operations` | Availability, incident recovery, observability, background processing, capacity, SLO, or operational degradation matters. | Failure model, signals/runbook or explicit absence, recovery/operability evidence. |
| `performance` | A latency, throughput, memory, capacity, or cost outcome is a requirement or credible risk. | Reproducible workload/baseline, bottleneck evidence, and limits. |
| `release` | Environment configuration, deployment, rollback, rollout, or post-release verification changes. | Artifact/environment identity, compatibility and recovery checks, promotion evidence. |
| `domain-research` | Domain rules are unfamiliar, regulated, safety-sensitive, or consequential. | Authoritative current sources, uncertainty, and decision-relevant findings. |
| `ai-systems` | The product invokes a model, retrieval, agent/tool loop, evaluation, or probabilistic automation. | Model boundary, safety/oversight, evaluation and degradation evidence, cost/latency limits. |
| `document` / `sync` | A completed change changes durable project knowledge, operational guidance, or local truth. | Authorized truth update or an explicit reason no update is needed. |

## Resolution boundaries

Skill frontmatter in `skills/` is the source for activation wording; detailed
procedures are progressively loaded from the selected skill directory. Generic
or inherited workflow instructions inside a skill never override the Outcome
Brief, `PLANNER.md`/`EXECUTOR.md`, canonical `.aios/` ownership, or the
human-mediated handoff model. In particular, a skill must not create an
unapproved planning system, substitute `docs/specs/` or a progress tracker for
`.aios/` truth, claim Planner authority, or require a provider-specific tool.

Detailed reusable behavior is copied, after review, into the consumer's
selected skill location, such as a native `.github/skills/`, `.claude/skills/`,
or `.agents/skills/` directory, an ordinary `skills/` directory, or supplied
manually. Supporting files are loaded only when their selected skill needs
them; a brief names capabilities and paths rather than carrying duplicate
skill bodies.

See [agent_skills_compatibility.md](agent_skills_compatibility.md) for the
packaging requirements.
