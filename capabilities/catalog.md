# Engineering Capability Catalog

This catalog is the capability-selection aid, not an executable router or a
second source of project truth. The Planner names the capabilities required by
the approved objective. The Executor verifies the brief against repository
reality, resolves only the relevant installed procedures, and reports a
material capability gap rather than silently omitting it or expanding scope.

## Selection protocol

For an objective, identify the actual affected behavior, boundaries, and
consequence of being wrong. Select specialist capability only where it
materially improves a decision, implementation, or verification. This is a
discovery aid, not a mandatory skills checklist or a reason to delay a clear
local correction.

For consequential work, record which specialized capabilities were used, how
they changed the result, and the evidence or limitations in the normal Outcome
Brief and Completion Report. A short task may require no skill inventory.
Reading a skill name is not evidence of applying its guidance. A missing
optional capability does not block unrelated authorized work.

## Independent capability discovery

Do not treat the named skills or the owner's examples as the full professional
search space. Before selecting them for a meaningful outcome, reason from what
would make the result fail in real use. Scan only the applicable dimensions:
user and business fitness (including content, inclusion, language, and
measurement); interaction and temporal behavior; domain, architecture,
integrations and data; security/privacy and abuse; reliability/performance and
operations; testing, deployment and evolution; and human/AI decision quality.
Consider cross-boundary effects, such as animated navigation affecting focus,
route state, runtime cost, and accessibility, or a schema change affecting a
deployed consumer. This is a thinking aid, **not** an exhaustive checklist,
a compulsory report, or permission to expand approved scope.

If relevant expertise is not named here, research the problem using current
authoritative sources and existing project tools, select a fitting method or
specialist, and make its limitations visible. A technique, library, or industry
trend mentioned in a prompt is a candidate, not an instruction to adopt it.
Compare a simpler baseline when sophistication adds dependencies, cost, or
operational risk. Explain why a significant option was selected or declined.
Do not create a new permanent skill for a one-off technique.

The Executor may select additional skills independently when repository facts
expose an in-scope need. Escalate only when the proposed action changes
product intent, a consequential architecture/security decision, or an
existing authority boundary. If a required capability is unavailable, report
the affected criterion as `BLOCKED` or `NOT VERIFIED` without inventing a
result.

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
