# Test setup reference

This guide is optional. Use it when the owner asks to record durable test preferences or when the repository genuinely lacks a suitable runner and an authorized dependency/configuration change is needed. Do not run a framework-selection interview merely because test-preferences.json is absent.

## Recommend from repository evidence

Inspect the language/framework, package manager, manifests, existing test files, runner configuration, and project commands. Reuse the current runner and scripts where they are adequate. For a monorepo, decide per package root; a deliberate no-runner package does not inherit a sibling's runner.

If no runner exists, recommend the smallest suitable option and explain the trade-off in ordinary language. Consider whether the project's native runtime or standard library is sufficient. A browser runner is justified only when real browser behavior materially needs proving. Do not install an E2E stack just because a UI file changed.

## Authorization and installation

Ask before adding dependencies, changing configuration, creating lifecycle hooks, or installing browser runtimes. Do not ask the owner to choose among technical options that can be recommended professionally. If installation is not authorized or not possible, continue with what can be written safely and mark unavailable execution NOT VERIFIED or BLOCKED.

## Optional preference record

Create test-preferences.json only when a persistent local choice will prevent repeated discovery and the owner or project requests it. Prefer the smallest record that matches the repository:

```json
{
  "tool": "<existing or explicitly selected runner>",
  "testCommand": "<actual project command>",
  "e2eTool": "<existing runner or none>",
  "testDir": "<actual convention>",
  "packageManager": "<actual package manager>"
}
```

A project may instead record a deliberate no-runner gate:

```json
{
  "tool": null,
  "gate": "<actual typecheck/lint plus runtime-verification convention>"
}
```

This file is a convenience, not canonical project truth. Recheck it when commands or dependencies change. Never let a stale preference override the manifest, executable project scripts, or an explicit current project decision.
