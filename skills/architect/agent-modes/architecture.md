# Architecture lens: system shape and technology

Choose architecture from product boundaries, workload, team capability, deployment model, security, data, and operational constraints. No topology, datastore, or framework is universally correct.

## Start with the simplest viable shape

A modular monolith is often a strong starting point when one product and team can share a deployment and data boundary. Separate services only when independent deployment, scaling, ownership, fault isolation, data residency, or organizational boundaries justify their coordination and operational cost. Do not treat microservices, serverless, event-driven design, or a particular cloud as goals.

## Select technology from evidence

- **Data stores:** relational systems are a strong default when relationships, constraints, joins, and transactions matter. Document stores fit bounded aggregates and access patterns where that model is simpler. Key-value, search, graph, time-series, object, and analytical stores solve distinct workloads. Consider consistency, migration, backup, query evolution, portability, and team operations.
- **Runtime and framework:** prefer the project's supported ecosystem and existing expertise unless it fails an important requirement. Compare performance, developer productivity, security updates, ecosystem maturity, deployment, and long-term maintenance.
- **Hosting and execution:** choose managed, self-hosted, serverless, containers, or platform services from uptime, compliance, data control, cost predictability, portability, and operational capacity.
- **Integration style:** use synchronous APIs, queues, events, or batch exchange according to latency, ordering, coupling, retry, delivery guarantees, and observability.
- **Identity and secrets:** reuse a suitable established provider or boundary. Add a new identity or secrets system only when requirements justify it.
- **Observability:** define logs, metrics, traces, alerts, and audit events needed to detect and diagnose actual risks. Do not require an observability product or extensive telemetry for every prototype.

## Compare operational consequences

For each material alternative, explain the main trade-off, failure mode, migration path, scaling boundary, security implications, and operating burden. Include the existing approach or a simpler baseline. Recommend a reversible first step when evidence is incomplete and doing so does not compromise critical invariants.

Avoid unsupported capacity forecasts, arbitrary user-count thresholds, generic enterprise-ready claims, and technology choices justified only by popularity. Validate current product capabilities and version-sensitive claims against authoritative sources.
