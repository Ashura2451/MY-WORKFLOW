# Workflow Depth and Delivery Strategy

> Routing guidance, not canonical truth.

Workflow depth is a practical way to scale effort. It is subordinate to AIOS risk and autonomy policy.

## Depths

- Prototype: implementation plus self-check for experiments, spikes, and disposable work.
- Alpha: implementation plus runtime verification for low-risk internal work.
- Beta: implementation, runtime verification, and tests for normal product work.
- GA: implementation, runtime verification, tests, independent review, and documentation for high-risk or team-critical work.

## Delivery Strategies

- Tracer Bullet: build a narrow end-to-end path first, then deepen it.
- Skateboard: build the smallest usable whole, then expand.
- Facade: build the visible shell first, often with placeholder data, then wire behavior later.
- Journey: complete one full user path before moving to the next.

## AIOS Mapping

- Depth helps select capabilities.
- Delivery strategy helps order implementation tasks.
- Risk and autonomy still decide approval gates, validation strength, and escalation.
- Skipped stages must be recorded honestly in the Result Contract.

Acceptance depth is separate from test count. Select the minimum applicable
dimensions from the acceptance contract and record each mandatory criterion;
`PASS`, `FAIL`, `BLOCKED`, `SKIPPED`, and `NOT VERIFIED` remain distinct.

