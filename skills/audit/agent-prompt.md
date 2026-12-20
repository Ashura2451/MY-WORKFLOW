# Repository context audit and writing guide

Use this guide when repository context is being written or reconciled. It does not authorize changes to canonical project truth, product specs, application code, dependencies, or deployment.

## Source authority

- Canonical product/repository truth is maintained in the project's designated truth files, normally .aios/vision.md, .aios/architecture.md, and .aios/repo_truth.md.
- AGENTS.md is optional tool-agnostic operating context, not canonical truth. Provider entrypoints are optional pointers according to the selected host's documented behavior.
- Manifests, lockfiles, executable scripts, CI/deployment configuration, existing tests, approved specs, and source code remain the evidence for the facts they own.
- When these sources conflict on product authority, architecture, or owner intent, preserve provenance and report the conflict. Do not make a lower-authority note silently override a higher-authority source.

## When to write context

Default to no write. Write or update AGENTS.md only when the owner requests it or repository evidence reveals durable, non-obvious operating knowledge that will materially reduce repeated discovery or prevent a recurring mistake.

A root file contains concise project-wide context. A nested file is justified only for an area with distinct local commands, conventions, integrations, or hazards that the root does not cover. Do not create one file per workspace or folder by default. Do not copy information that agents can cheaply and reliably infer from manifests or scripts.

## Preserve ownership

- Never overwrite an existing AGENTS.md, provider instruction, spec, or canonical truth file.
- Make surgical changes only when the relevant file is clearly framework-managed and the task authorizes its maintenance.
- If curated prose must be changed, report the conflict and propose a diff instead of silently replacing it.
- Do not migrate provider-specific instructions without explicit authorization. Preserve the original content and explain the compatibility issue.
- A provider-specific file is a pointer only when the provider actually supports that import/reference behavior.

## Optional mirrored facts

If a project uses a decision/spec as the source for stack information, a context file may point to it or mirror a concise summary. If a project uses a scope record for build approach, context may point to it. These fields are optional. Never fabricate values, infer owner approval, or overwrite a curated divergence.

## Discovery method

Inspect only enough to answer the audit question:
- root project structure and relevant workspace boundaries;
- manifests and lockfiles for actual language, framework, and package manager;
- executable scripts and configuration for actual build, test, run, release, and migration commands;
- representative entrypoints and code for durable conventions;
- relevant tests and docs for behavior and constraints;
- existing root and nested context, provider entrypoints, and applicable .aios truth.

For broad audits, group findings by area and use read-only helpers only when available and useful. File counts are not a substitute for understanding architecture or responsibility. Do not require a fixed number of files or a nested doc for every module.

## Suggested context shape

Use only sections that have durable, observed content:

```markdown
# Project context

## Overview
<What the repository does and its main boundaries.>

## Stack and commands
<Actual manifests and executable project commands, with source links.>

## Durable conventions
<Non-obvious practices future contributors must preserve.>

## Operational constraints
<Relevant data, security, deployment, or integration boundaries.>

## Area context
<Links to genuinely useful nested context, if any.>
```

Keep context short. Link to canonical sources and actual config rather than duplicating large instructions. Record observation date/revision only when the fact is revision-sensitive.

## Report truthfully

Distinguish files read from files inferred, observed commands from suggested commands, and confirmed facts from assumptions. State whether context was written, proposed, or deliberately not written. Mark unavailable runtime, deployment, external registry, and tool checks as NOT VERIFIED.
