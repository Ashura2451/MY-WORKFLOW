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
start(execution_packet) -> ExecutionHandle
status(handle) -> status
result(handle) -> ResultContract
cancel(handle)
```

The control plane must not contain vendor branches such as `if copilot` or `if codex`. Provider-specific entrypoint projections, when required, belong only in a dedicated adapter and derive from the same Executor role source.

## Reference Adapter

`ReferenceExecutor` is the in-process reference adapter. It is used by the proof harness and local demos. It is not a vendor identity.

Additional vendor adapters should be added only when a target executor is in actual use.

## Named Compatible Executors

Compatible executors may include Codex, GitHub Copilot, Claude Code, Cursor, Gemini, or another repository agent. Compatibility is descriptive. None of these names are core architecture.

## Adapter Responsibilities

- Consume the Execution Packet and return an ExecutionHandle with explicit acknowledgements for each delivered capability.
- Read complete local capability material from `.orchestra/skills/` and project-local protocols/roles before acting.
- Preserve authority boundaries.
- Preserve scope and validation requirements.
- Return an `ExecutionHandle` with explicit capability acknowledgements, then a Result Contract.
- Report executor limitations honestly.
- Do not claim capability delivery when no acknowledgement was returned.
- Do not depend on global skill discovery or provider resource injection for required capabilities.

## Adapter Non-Responsibilities

- Defining business truth.
- Owning architecture.
- Duplicating governance.
- Duplicating contracts.
- Creating executor-specific workflow logic when AIOS-native logic already exists.

## Prompt Rendering Rule

Natural-language instructions are rendered into the Execution Packet from
canonical capability definitions. Provider-specific formatting may change in
an adapter, but the packet and its delivery receipt remain provider-neutral.
