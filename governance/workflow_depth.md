# Workflow Depth and Delivery Strategy

> Routing guidance, not canonical truth.

Workflow depth scales implementation and assurance effort. It is subordinate
to ORCHESTRA risk and action-authority policy and never creates extra Planner
approvals. Risk determines safeguards and evidence; the action being taken
determines whether separate authorization is required.

## Depths

- **Prototype:** implementation plus focused self-check for experiments,
  spikes, and disposable work.
- **Alpha:** implementation plus relevant runtime verification for limited
  internal use.
- **Beta:** implementation, relevant runtime verification, and tests for normal
  product work.
- **GA:** outcome acceptance plus release and operational readiness. Add
  independent review, security assessment, migration rehearsal, or formal
  sign-off where actual risk, regulation, project policy, or owner authority
  requires it. GA does not imply every control for every change.

## Delivery strategies

- **Tracer Bullet:** build a narrow end-to-end path first, then deepen it.
- **Skateboard:** build the smallest usable whole, then expand.
- **Facade:** build the visible shell first, often with placeholder data, then
  wire behavior later.
- **Journey:** complete one full user path before moving to the next.

These are internal Executor delivery strategies. The externally assigned unit
is the complete outcome, not a component, page, endpoint, test, or document.

## AIOS mapping

- Depth helps select relevant capabilities and acceptance evidence.
- Delivery strategy helps order implementation work.
- Risk calibrates safeguards and verification depth.
- Action authority determines whether a specific operation needs authorization.
- Skipped stages must be recorded honestly in the Completion Report.

Acceptance depth is separate from test count. Select the minimum applicable
dimensions from the acceptance contract and record each mandatory criterion;
`PASS`, `FAIL`, `BLOCKED`, `SKIPPED`, and `NOT VERIFIED` remain distinct.
