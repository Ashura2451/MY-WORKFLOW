# Executor Adapters

Executor adapters are thin translation layers.

```text
AIOS Control Plane
        ↓
Executor Adapter
        ↓
Actual Executor
```

## Generic Adapter Contract

Implemented by `aios_control.executor.ExecutorAdapter`:

```text
start(task)
status(task)
result(task)
cancel(task)
```

The control plane must not contain vendor branches such as `if copilot` or `if codex`. Provider-specific rendering belongs only in a dedicated adapter.

## Reference Adapter

`ReferenceExecutor` is the in-process reference adapter. It is used by the proof harness and local demos. It is not a vendor identity.

Additional vendor adapters should be added only when a target executor is in actual use.

## Named Compatible Executors

Compatible executors may include Codex, GitHub Copilot, Claude Code, Cursor, Gemini, or another repository agent. Compatibility is descriptive. None of these names are core architecture.

## Adapter Responsibilities

- Render a Task Contract into executor-appropriate instructions.
- Preserve authority boundaries.
- Preserve scope and validation requirements.
- Return a Result Contract.
- Report executor limitations honestly.

## Adapter Non-Responsibilities

- Defining business truth.
- Owning architecture.
- Duplicating governance.
- Duplicating contracts.
- Creating executor-specific workflow logic when AIOS-native logic already exists.

## Prompt Rendering Rule

Natural-language prompts are views of the Task Contract. They are not the protocol itself.

