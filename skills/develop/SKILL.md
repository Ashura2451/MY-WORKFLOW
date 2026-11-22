---
name: develop
description: "Use to build an approved outcome, UI or backend slice from its Outcome Brief and project context. Make ordinary technical decisions autonomously, and stop only for unresolved consequential authority or protected-invariant boundaries."
---



## What this skill does

The builder turns an authorized Outcome Brief plus project conventions into a
complete working outcome. The Executor may research, choose, implement, and
document ordinary technical details within approved constraints. It stops only
when product intent, consequential architecture, security/authorization,
destructive data, or a protected invariant requires authority it does not have.

The Outcome Brief and canonical `.aios/` truth remain the governing boundary.
Project-local `docs/scope/` and `docs/specs/` are optional work-state and
decision records, not ORCHESTRA truth or a competing handoff lifecycle. A
clear low-risk task may have no spec. A material outcome may use one spec for a
load-bearing decision while the Executor still completes all layers in one
assignment; component checkboxes are internal progress, not separate Planner
milestones.

## Asks vs acts

Acts, then escalates only when needed: read the Outcome Brief, project truth,
and any applicable local decision record. Infer and recommend ordinary local
implementation choices from repository evidence. Ask the Business Owner or an
authorized architecture/security authority only for product intent,
consequential architecture, security/authorization, or protected-invariant
decisions that cannot be safely resolved within the brief.

## Artifact ownership

- Writes app code (plus CSS/tokens for UI).
- Scope (`docs/scope/`): update only the relevant project work-state when authorized. Internal milestones are optional progress aids, not external assignments or approval gates. A load-bearing assumption remains visibly unresolved and cannot support a false full-acceptance claim; resolving it uses the appropriate authorized decision boundary, not an automatic `/architect` round. Never create scope files for routine implementation.
- Do not create a specification merely to document ordinary implementation choices. When a local spec exists, preserve its authority for the decision it actually governs; do not let it override the Outcome Brief or expand scope. Record ordinary technical choices in the Completion Report or project context when useful. Never restructure root `AGENTS.md` (that's `/audit`); new area conventions go via `/sync` afterwards.
- If a project uses spec status lines, update them only according to that project's conventions and evidence. A `Proposed`, `Assumed`, or similar status is not approval, and moving a status must never conceal an unresolved load-bearing decision or manufacture acceptance.
- Artifact base: `docs/` by default, `.workflow/` if `docs/` is a published docs site. Read from whichever exists (paths here assume `docs/`).
- Shared scope: read it again right before ticking, edit only the specific checkbox, status, or pointer line (never rewrite the file); feature not as expected (already `done`, reworked) → flag, don't overwrite.

---

## Portability (any OS, any agent)

Any Agent Skills client, macOS/Linux/Windows. Detection snippets are POSIX reference; use your agent's own cross platform file tools. Builds inline on the main thread (Step 3); the only subagents are a read only `scout` that explores code (Step 2.5) and a read only `researcher` for a doc check (Step 2.6), both on the cheapest model. If web capability is unavailable, the optional external doc check is skipped only after the mandatory repository and technical research is performed and the limitation is recorded. Bundled guides (`ui-guide.md`, `logical-guide.md`, `checklist.md`) and the build flow after the gate (`flow/build.md`) are paths relative to this skill's folder; the main thread reads them. No interactive question picker → ask the prompts as plain text with the same options.

## Execution

### Before you build: the project must already exist (except the scaffold task)

Exception: if this IS the scaffold sub task of the Stack and architecture foundation feature (prompt says `scaffold`, or the step initializes the project from the stack spec), creating the project IS the job. Read the ARCHITECTURE spec's `## Proposed stack`; run the framework's own project initializer for the stack the spec names; install base dependencies (framework, core runtime, only what the first slice needs); lay out directories; confirm a dev server or build runs. **Keep the repo the initializer creates (never discard it when relocating the project); if it made none and Git integration was explicitly enabled by the owner, initialize Git. Any initial commit is a separate offer; inspect the final diff, stage only intended scaffold files, and use the repository owner's existing identity.** Scaffold steps derive from the stack decision (a decision spec has no build plan). Install just in time: NOT every library the spec names (email, monitoring, and so on); each later feature installs its own when built; only cross cutting tooling (lint, format, type strictness) comes early, via `/audit` + the tooling task. Then proceed.

Otherwise `/develop` builds into an existing project. No skeleton (no `package.json`/`pyproject.toml`/`go.mod`/manifest, no source tree) and not the scaffold task → stop:

> No project found to build into. Run the scaffold step first (the Stack and architecture feature's scaffold sub task, per your architecture spec), then run `/develop` again.

A project exists (even a bare scaffold) → proceed.

### Before you build: freshness & collaboration (don't build on stale state or over a teammate)

Before mutating anything (skip silently if solo, offline, or not using git): `git fetch` quietly; base = `main`, else `master`; behind count (`git rev-list --count HEAD..origin/<base>`); uncommitted work (`git status --short`).

- Behind (count > 0) → stop and warn: "You're N commits behind `origin/$BASE`. A teammate may have already changed or shipped this. Pull first, then run again."
- Uncommitted work in the area you'll touch → warn: "You have uncommitted changes here. Commit or stash first so this build doesn't tangle with them." Let them proceed if they insist.
- Feature `in-progress` in the scope AND its code area (pointer line's path) has recent commits by another author (`git log --format='%an' -- <area>`) → warn: "*<feature>* looks like it's partway through the build by someone else. Coordinate before continuing it." Confirm before proceeding.

Warnings, not hard blocks, but surface them.

**Git integration:** if the nearest `AGENTS.md` `## Git` says `integration: on`, read `flow/git.md` and follow it (branch before building, commit as milestones land); absent or `off` → do no active git.

### Step 0: The authority and decision gate (always first)

Is a consequential decision owed and unrecorded? Do not use a local-spec
presence test as a substitute for judgment. Use the Outcome Brief, canonical
truth, repository evidence, and a positive **input coverage** test:

> **Enumerate every value this build must produce, compute, or display (from the acceptance criteria and the spec's design). For each, does the spec name where it comes from (an input, a DB column, a derivation from a named value, a prior decision)? Any required value with no named source is an owed decision.**

If an ordinary source or implementation detail is missing, investigate and
choose it within the approved authority, then report the choice. Stop and
escalate only when the missing source changes product intent, approved
architecture, security/authorization, a consequential external contract,
destructive data, or a protected invariant. A decision is consequential when
you would have to invent:

- **A provider, library, integration, data model, or cross-cutting pattern** when its choice changes approved architecture, a security boundary, a durable contract, or material operational risk.
- **A whole UI page or screen** when the approved outcome leaves a consequential product/design direction unresolved. Use the existing design system or make an ordinary reversible choice and report it; load the design capability for material UI.
- **A feature's behavior** when the Outcome Brief does not define the intended user result and repository evidence cannot resolve it. Ask the Business Owner for product intent, not automatically for an architecture spec.

**Ordinary technical judgment** includes selecting among compatible libraries,
patterns, data representations, helpers, sequencing, and implementation
details when the choice is reversible, within the brief, and does not change
product intent, approved architecture, security/authorization, or a protected
invariant. A choice that changes an acceptance-constrained value's source is
load-bearing when it crosses one of those consequential boundaries.

Do not hardcode to page names or examples. Apply the coverage test to the
actual outcome. Read only the relevant scope, truth, brief, local decision
record, and nearest project context; a missing spec is not itself a blocker.

When a consequential decision is genuinely unresolved, report the specific
boundary and ask for the appropriate authorization. Offer a local decision
record or assumption only when it improves recoverability and the project
actually uses such records; never make it a mandatory `/architect` round for
ordinary work. A recorded assumption remains visibly unresolved and cannot be
used to claim that the consequential decision was accepted.

**Check, in order:**
1. Read the Outcome Brief/direct objective and acceptance criteria.
2. Inspect the nearest applicable `.aios/` truth, `AGENTS.md`, design guidance,
   and any local spec or decision record that actually governs the outcome.
3. Compare the brief with repository reality. Resolve ordinary technical gaps
   through research and judgment; escalate only consequential conflicts.

If a local decision record is useful and authorized, write it before building
only when the project already uses that form. Do not create a specification
solely to satisfy this skill. The record must state the assumption, authority
boundary, affected outcome, and verification needed; it does not ratify the
decision or block ordinary implementation unnecessarily.

If the boundary cannot be resolved safely within the Outcome Brief, stop the
affected operation and return a concise escalation naming the decision, why it
matters, evidence gathered, and the authorized person or role needed. Do not
invent acceptance, silently proceed, or create a mandatory workflow round.

No decision owed (pure implementation) → skip the question, proceed.

### Build flow (Steps 1-4)

Once the gate clears (no decision owed, or the engineer chose `No, not needed` / `Build now, record it as an assumed spec`), read `flow/build.md` and follow its Steps 1-4: classify the track, load the decision and conventions, explore, optional doc check, build, then update the scope and report. Do not read `flow/build.md` when the gate ends the run (`Architect it first`, no build).

---

## Reference files

- Build flow after the gate (Steps 1-4): `flow/build.md`
- UI build track: `ui-guide.md`
- Logical build track: `logical-guide.md`
- Accessibility checklist (UI track, Phase 5): `checklist.md`
- Project design system (UI track): `./DESIGN.md`
