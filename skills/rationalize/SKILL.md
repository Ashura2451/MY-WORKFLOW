---
name: rationalize
description: "Use only for an explicitly authorized substantial repository-wide rationalization. Investigate and remediate architectural drift, duplicate or obsolete functionality, unsafe artifacts, and physical repository debt while preserving behavior, data, compatibility, and historical evidence."
---

# Comprehensive repository rationalization

This is an optional, high-scope Executor capability. It is not a routine audit,
cleanup ceremony, recurring maintenance milestone, or substitute for ordinary
development stewardship. Load it only when the Business Owner has authorized a
substantial repository-wide rationalization outcome with a defined boundary.

## Entry gate and authority

Before mutating anything, confirm that the authorized brief explicitly covers
comprehensive repository remediation and states its protected behavior, data,
security, compatibility, and recovery boundaries. A Planner recommendation or
a broad phrase such as “clean up the repo” is not authorization for destructive
work. Without that authority, report the bounded finding and recommend a
separate outcome instead. This confirms existing authorization; it is not a
second approval request merely to activate this skill.

Record the starting revision, working-tree state, relevant local truth, and
environment. Read the project instructions, approved vision, intended
architecture, observed repository reality, and relevant runtime/deployment
configuration. Do not read or expose secrets. Use existing capabilities such
as `impact-analysis`, `security`, `data-integrity`, `integration-contracts`,
`reliability-operations`, `test`, and `check` only when the finding requires
them.

## Understand before changing

Investigate the retained product's intended behavior and actual obligations
across the relevant repository. Use source, dependency and configuration
references, runtime and packaging behavior, supported journeys, tests,
integration contracts, and applicable security or data obligations. Keep
working notes bounded; this does not require a ceremonial inventory document.

Classify material findings as `RETAIN`, `CONSOLIDATE`, `REFACTOR`, `RETIRE`,
`PRESERVE FOR COMPATIBILITY`, `ISOLATE EXPERIMENT`, `PROTECT DATA`, or
`INVESTIGATE`. Do not remove functionality merely because it is unfamiliar,
poorly documented, old, or absent from a preferred architecture. Identify
actual ownership and distinguish intended behavior from implementation
accidents.

Inspect the relevant dimensions rather than assuming the list is exhaustive:

- module boundaries, duplicate implementations, coupling, abstractions,
  naming/folder drift, and misplaced domain or orchestration logic;
- retired features, dead paths, obsolete interfaces, duplicate services or
  runners, unused commands, and superseded integrations;
- unused dependencies, redundant build systems, dead flags, obsolete config,
  and unnecessary generated files, scripts, assets, or directories;
- competing sources of truth, source/runtime-data mixing, obsolete schema or
  migration paths, and unexpected file generation.

## Remediate safely

Prefer selective consolidation and incremental refactoring over uncontrolled
rewriting. Remove confirmed obsolete functionality comprehensively when
authorized, including its internal interfaces, registrations, routes,
configuration, dependencies, tests, documentation, packaging, deployment
references, and obsolete supporting directories as applicable. Do not leave
dead behavior hidden behind flags, comments, or unreachable wrappers without a
supported reason.

Before removal, check static and non-static consumers: dynamic imports, plugin
discovery, reflection, serialized names, external API consumers, generated
references, and persisted identifiers. No obvious text reference is not proof
that deletion is safe. Preserve required compatibility mechanisms, and do not
retain compatibility code indefinitely without an identified supported
consumer or obligation.

Protect untracked and ignored files, databases, uploads, credentials, local
configuration, research datasets, scientific evidence, experiment outputs,
recovery files, external integration state, and user-created workspaces until
ownership and purpose are established. Never use `git reset --hard`, `git
clean`, broad checkout commands, or an unbounded recursive deletion to create a
clean tree. Remove only confirmed disposable materials created by this
assignment when safe, and preserve Git history and recovery paths.

## Correct the causes of recurring debt

If builds, tests, startup, packaging, generators, or runtime tooling recreate
retired artifacts, correct the generating mechanism and its output boundary.
Do not merely delete outputs or add ignore rules to conceal them. Verify that
normal relevant workflows no longer recreate the material. Keep legitimate
caches and generated outputs that have a clear operational purpose in their
appropriate locations.

When the intended architecture legitimately changes, update the appropriate
project records within existing authority. Update observed repository truth
from facts actually observed; do not silently rewrite business requirements,
historical evidence, scientific results, or old decisions to make the new
architecture appear original.

## Verify the retained product and the physical repository

Use the consumer project's real tools and risk-appropriate evidence. Verify
applicable complete journeys, integrations, persistence and migrations,
authorization, error/recovery behavior, CLI or public API compatibility,
packaging, startup/shutdown, performance-sensitive paths, and required
scientific or computational results. Strengthen relevant verification when
existing tests do not cover a material risk. A passing suite or clean Git
status is supporting evidence, not proof of a rationalized product.

After verification, inspect the relevant physical repository again. Confirm
that confirmed obsolete material is absent, duplicates are resolved, required
compatibility remains, source/data/runtime boundaries are coherent, normal
workflows do not regenerate retired artifacts, disposable assignment resources
are cleaned up, and user-owned data or historical evidence was not destroyed.

## Completion report and stop conditions

Report the evidence-backed findings, retained/consolidated/retired material,
compatibility decisions, generation-mechanism changes, behavior and data
verification, cleanup performed, residual debt, unverified criteria, and any
protected material left untouched. State the final repository state and the
next safe action using the existing Completion Report contract.

Stop and escalate a specific boundary when ownership, authorization, intended
behavior, rollback, compatibility, data protection, or a required verification
capability remains unknown. Do not convert uncertainty into deletion, a clean
architecture claim, or a false completion report.
