# Decision: Keep a small deterministic kernel and strengthen evidence governance

- **Status:** Ratified by framework implementation
- **Objective:** Make ORCHESTRA more reliable and more useful without adding a
  second orchestration service or making consumer projects depend on Python.
- **Evidence:** The normal workflow is human-mediated Markdown
  (Planner → Execution Packet → Executor → Result Packet → Planner). Existing
  tests exercise the Python control plane, while init/sync and repository
  observation provide deterministic value at the consumer boundary.

## Responsibility classification

| Responsibility | Decision | Reason |
|---|---|---|
| Project initialization, generated context, manifests, safe sync | KEEP | Filesystem safety and non-destructive updates are deterministic and hard to enforce reliably through prose alone. |
| Repository observation and truth metadata | KEEP | Commit/layout observation is objective; semantic truth remains Executor/Planner work. |
| Typed contracts and reference executor adapter | KEEP / OPTIONAL | They provide portable integration and proof without becoming a consumer runtime. |
| Policy, routing, risk gates, and bounded loop | SIMPLIFY / KEEP AS REFERENCE | They validate the Markdown contracts and provide deterministic proof; they do not define a competing authority. Routing now selects focused guidance from task characteristics. |
| Python audit and synchronization helpers | CONSOLIDATE | Acceptance and provenance checks are shared by the typed audit and the Markdown acceptance contract; truth synchronization remains an explicit authorized boundary. |
| Provider-specific orchestration | REMOVE FROM CORE | Adapters remain thin and optional; core logic contains no provider branches. |
| Specialized security, impact, data, release, domain, and performance procedure | KEEP AS ON-DEMAND SKILLS | These are distinct failure surfaces and are loaded only when task characteristics require them. |

## Result

Markdown remains the operating authority. Python remains a small optional
control/proof layer plus the safe installation and synchronization kernel. The
new acceptance contract is the single vocabulary for criterion evidence; the
runtime checks it and does not invent a parallel workflow. Generated consumer
context remains a snapshot of reusable Executor guidance, while `.aios/` stays
consumer-owned canonical truth.

The upgrade adds no service, queue, provider SDK, or consumer application
dependency. The reference control loop remains bounded to three remediation
attempts and is not required for ordinary human-mediated operation.
