# Develop: build flow (Steps 1-4, after the Step 0 decision/context gate passes)

The Outcome Brief, canonical project truth, and applicable project-local
decision record define the boundary. A local spec is useful for load-bearing
decisions but is not required for every clear task and never turns the
Executor's internal build steps into separate Planner assignments.

Read this once the Step 0 gate in `SKILL.md` clears (a decision is not owed, or the engineer chose to build anyway). Tracks are additive: a feature can be UI, Logical, or both (and may also carry a tooling sub task); classify in Step 1 and run each part.

Guide paths below (`ui-guide.md`, `logical-guide.md`, `checklist.md`) are relative to the develop skill folder (the parent of this `flow/` directory).

### Step 1: Classify the track

| Signals | Track |
|---|---|
| "page", "component", "screen", "layout", "ui"; a screenshot is attached; visual work against `DESIGN.md` | **UI** → `ui-guide.md` |
| "api", "endpoint", "service", "functionality", "logic", "data", "job", "webhook", "integration" | **Logical** → `logical-guide.md` |
| Both present (e.g. "auth": pages + session logic) | **Both**: run each track for its part |

When the outcome spans both, verify the entire behavior across UI and logic.
If track labels are unclear, inspect affected repository paths and infer the
needed surfaces; ask only if the distinction changes the authorized outcome.

### Step 2: Load the decision and conventions (both tracks)

Read the Outcome Brief first. In the legacy wording below, `packet` means the
Outcome Brief; it does not create a separate lifecycle or require Planner or
architect approval for ordinary implementation.

If no applicable local spec exists, skip the spec-specific reading and
completeness gates below. Use the Outcome Brief, canonical truth, nearest
`AGENTS.md`, existing design guidance, and repository evidence. A spec is
required only when the authorized outcome or project governance identifies a
consequential load-bearing decision that cannot be resolved within Executor
authority. Ordinary technical choices are researched, selected, implemented,
and documented by the Executor.

Read:
1. **The governing spec** (feature's `spec` pointer, or Step 0), build spec sections only: `## Requirements` (user stories + IDed acceptance criteria `AC-1…`; the contract, and the source of the Step 4 verify steps), `## Decision`, the design/spec section (`## Feature design` / `## Proposed stack` / spec table), `## Build plan` (ordered tasks tagged "satisfies AC-N"; the data model migration sized to the feature), `## Consequences` (constraints). Skip `## Context`, `## Options considered`, `## Rationale` (decision history, not build input) unless a constraint needs the reasoning. Umbrella `index.md` → read the index (decision + child list; `## Structure` maps every child; the index holds any cross child contract), then only the child spec(s) this sub task touches (usually one; a second only if it truly spans two, never all), build spec sections only. Never read the spec's `rationale.md` for a build. **Check the `Status`** (single file, or umbrella `index.md`; children carry none): `Proposed` → normal for a feature spec `/architect` designed and linked (it means agreed, not yet built; `Accepted` is reserved for shipped), so build it and advance to `In Progress` (Step 3) with no warning. Pause to confirm only for a clearly unconfirmed draft (no scope link) or an unratified standalone decision spec. `Superseded` → use the superseding spec; `Assumed` → build only the bounded reversible portion if the packet explicitly authorizes it, keep the feature `in-progress`, and escalate the unresolved decision before acceptance; never treat the assumption as ratified or allow it to reach `done`/`Accepted`.
2. **The nearest `AGENTS.md`** to the target code area. Some clients load it automatically; read it explicitly to be sure. It carries decisions synced from earlier features: don't ask again what's settled.
3. **Design authority** (UI track only): use the approved task-specific Design Proposal for the composition it covers; `DESIGN.md` governs durable, non-conflicting project direction. Resolve any conflict according to the Business Owner's explicit decision, not by assuming a file is current.
4. **The build approach**, precedence: the feature's scope row `Approach` override if declared, else the project default in root `AGENTS.md`, else the scope file's header. Strategies: vertical end to end slice, thinnest usable whole, UI shell first prototype wired later, full user journey per phase. Governs *how you assemble* the slice in Step 3, not *what* it contains (the spec fixes that). None recorded → default to a coherent end to end slice, every layer the feature spans (data → logic → interface → UI). Reason from the strategy's principle, not a fixed per approach recipe.
5. **Tool skills**: the spec's `## Decision` **Implementation skills** field names them (e.g. an ORM, an auth library); `AGENTS.md`'s `## Agent skills` section lists what's installed, one bullet per skill with its location. Open the `SKILL.md` (the path from that bullet or the spec field is real and readable) of each one materially governing the code you're about to write and follow its conventions. On demand only: just the skills this sub task touches, not all. On Claude Code a skill may activate on its own; read it explicitly anyway. Unreadable → build from the spec plus knowledge, note it.

**Monorepo: work inside the target workspace.** Workspaces config or `apps/*`/`packages/*` manifests → identify the feature's workspace (code pointer, or task path) and operate there: its nested `AGENTS.md` and `DESIGN.md`, its `package.json`/stack, write into its tree, run its commands (`dev`/`build`/`test`, scoped to that workspace, e.g. `<pkgmgr> --filter <workspace> …` or the monorepo task runner's filtered command). The checks before you start apply to that workspace; its scope is `docs/scope/<workspace>/`.

**Precedence on conflict:** the authorized Outcome Brief and applicable
Business Owner decisions govern product intent and consequential scope.
Canonical `.aios/` project truth and actual repository evidence are reconciled
with provenance; an applicable local spec supplies more-specific *technical*
guidance only within its valid authority and does not silently supersede a
newer approved decision. `AGENTS.md` is repository context, not an override
of the governing outcome. Flag material contradictions for bounded correction
or escalation; proceed with unaffected authorized work.

**Spec completeness check (when an applicable spec exists, before any code).**
For ordinary work without a spec, use the Outcome Brief's acceptance criteria
and the same outcome/authority reasoning without creating a new document. Two
passes:

1. **Decision fitness:** check only the spec information the outcome actually
   needs, such as state transitions, data ownership, contracts, security
   invariants, screens or interactions. A missing template heading is not a
   blocker when repository evidence and the brief establish the fact. A
   consequential unresolved requirement is a bounded escalation, not a
   mandatory specification interview.
2. **Input coverage (catches the silent decision):** enumerate every value each code path must produce or display for the ACs; for each, confirm the spec names its source (input, DB column, derivation, prior decision, the spec's **Value sourcing** table). A required value with **no named source** is a load bearing gap, the case the builder is tempted to fill as "local wiring": it decides the source of an AC constrained value, so treat it as a missing load bearing section and ask; never invent the source.

A consequential gap → escalate the specific authorization boundary. Options
depend on whether it is **load bearing** (data model, API surface, security
model, provider, feature behavior, or an unnamed source for a required value)
or an **ordinary technical detail** the Executor can resolve from evidence:

- **question**: "The spec for this is missing `<section>`. How do you want to proceed?"
- **header**: "spec gap"
- **Consequential** → `Request the appropriate authorization` (recommended) or `Record a bounded unresolved decision and stop the affected operation`.
- **Ordinary detail** → `Use evidence-backed Executor judgment` and record the choice in the Completion Report; no Planner or architect round is required.

**Record consequential decisions before relying on them** when authority is
available. A local spec is one possible record, not a mandatory lifecycle; an
approved Outcome Brief or project decision record may be sufficient. If the
decision remains unresolved, keep the affected acceptance incomplete and
escalate rather than treating an assumption as approval.

### Step 2.5: Explore before building (isolate the reading)

Locating files to touch and patterns/interfaces to match and reuse means reading code (every opened file stays in the main context all session). Isolate it in a read only subagent that returns a compact map (~1 to 2k tokens).

- **Skip it** when the change is tiny and you know the file, or on a fresh session where context is light.
- **Run it** when the reading would bloat the main context: a large or monorepo repo, many files, an unfamiliar area.

Spawn a read-only exploration helper when available, using an efficient supported model without inheriting the session model. Grant repository read/search capabilities only, not editing or writing. If no helper is available, inspect inline. Brief: target workspace, exact sub task, the spec's key interfaces; return only a compact map, files to create/edit (paths), patterns/conventions to match (`file:line`), symbols/types/helpers to reuse, and gotchas, no file contents or dumps.

Build from the map (Step 3): the reading is offloaded, the deciding and writing stay on the main thread.

**Large repos & monorepos:** hold the Step 0 read scope, one sub task per run, build inline.

### Step 2.6: Doc check (only when needed): offload current usage lookups to a web subagent

Only when you genuinely need the current usage/API of a tool the spec already decided (fast moving or newly released) and you're unsure your knowledge is current. Most builds don't need it: on a stable stack, build from knowledge and let the typecheck/build/lint loop catch a stale API. Never to choose or reconsider a tool (`/architect`'s job): look up *how to use* the decided tool, not *whether*; if docs reveal it can't work, that's the "spec is wrong" path (Step 3), not a silent swap. Not a second fetch of the spec's reference links (human facing, verified at design time).

**How (capability first):** use an available current-docs tool or a bounded,
read-only research helper when helpful. Choose model, context isolation, and
source depth based on actual capabilities and cost; do not assume a named
provider, subagent type, or cheaper model exists. Check version applicability
and record the relevant source and limitation. Without external browsing, use
repository evidence and available knowledge, and disclose any decision-relevant
freshness gap rather than inventing verification.

### Step 3: Resume check, then build

**Task source.** An applicable local spec may provide an internal checklist;
otherwise use the Outcome Brief, acceptance criteria, repository behavior, and
your own bounded decomposition. Scope checkboxes are optional work-state, not
the task authority. Do not create fixed milestone counts or separate external
assignments for internal steps.

As you decompose the build, organize permanent files around their durable
responsibilities and existing boundaries, not the Outcome Brief, milestone, or
task identifier. Reuse or extend a coherent component before creating a new
one; keep temporary runners and research artifacts isolated and preserve their
identities only when reproducibility requires it.

For ordinary builds, remediate relevant superseded code and related references
within the affected area, but do not broaden the build into repository-wide
rationalization. An explicitly authorized rationalization outcome loads the
`rationalize` skill and verifies the physical repository after behavior checks.

**Build the coherent slice the approach calls for; don't silently skip surface.** Assemble as a senior build engineer per the Step 2 approach, and let the approach visibly shape the slice, not the same build relabeled (each strategy per Step 2). Reason from the principle, not a recipe; none recorded → the Step 2 end to end default. Cross check the task list against `## Requirements` (`AC-1…`) and the spec's API/UI surface before building: required but uncovered → flag it and add the task. Every `AC-N` is satisfied by a task you build, or explicitly deferred with the engineer's agreement.

**Resume first; never rebuild what's done.** Reconcile any checkpoint, local
work-state, and current repository reality with the Outcome Brief. A local
status or unchecked box is a progress hint, not an approval gate. Preserve
unresolved consequential assumptions and report them; do not route ordinary
continuation to `/architect`. No scope or spec → just build the authorized
outcome.

**Gather remaining authority and product answers** before building only when they cannot be resolved from repository evidence or current approval. For a consequential new visual direction, use the Design Proposal and Business Owner decision in `HANDOFF.md`; do not replace that approval with an incidental design-tool or preference question. Ordinary UI details within an approved or delegated direction remain Executor decisions.

**With the Step 2.5 map in hand, the build is a write step done inline on the main thread.** Do not spawn a subagent to write code, even for a very large or multi file build; sequence it sensibly.

Tracks:

- **UI** → follow `ui-guide.md` inline. For meaningful greenfield UI or material redevelopment, complete the applicable Design Evidence Packet → Planner Design Proposal → Business Owner decision pathway before substantial production implementation of a consequential new direction. Then detect the platform, resolve assets/tokens/fonts, implement the approved composition, and verify the actual experience. Routine corrections and existing approved directions stay proportionate.
- **Logical: normal build** → inline per `logical-guide.md` (ground in the spec → data layer → core logic → interface → integration → correctness pass).
- **Logical: very large single build** → work through bounded, coherent
  segments with project-appropriate checks and a concise factual continuation
  checkpoint when context limits matter. Use host-supported context management
  only when necessary; never assume a command or that all state lives in files.
- **Logical: big rollout of an already decided pattern** (e.g. "swap inline inputs across 17 files") → still inline, sequenced to stay safe:
  1. **Primitive first**: build the shared thing (helper/module/schema) and confirm it typechecks before touching call sites.
  2. **Apply site by site**: work through the files in turn, applying `<primitive>` per the pattern the spec fixes, preserving exact behavior; tick each as it lands.
  3. **Gate once at the end**: package wide typecheck/lint and `/check verify` after all sites are migrated, not after each. Remove the superseded code only on this green sweep (ALL sites migrated AND typecheck/lint passing): sites not migrated still reference it, deleting early breaks the build.
  4. **Partial progress; don't migrate only halfway**: if you stop before every site is done, keep the old code, leave the feature `in-progress`, report migrated versus pending sites explicitly (which files landed, which remain), and say running `/develop` again resumes the pending sites (it detects and skips migrated ones; idempotent and resumable). The old code comes out on the run where the last site lands green.
- **Both** → track order follows the build approach, not a fixed rule. Default (and for an end to end / tracer bullet slice): logical interface first so the UI binds to something real, then UI. Facade (UI shell first): UI on placeholder data first, wire the logical layer after.

**Decision record wrong partway through the build → preserve evidence and
reconcile the boundary.** If an applicable record proves wrong or incomplete,
stop only the deviation that changes a consequential decision. Route it to the
appropriate authorized architecture/security/Business Owner process; for an
ordinary implementation detail, correct it within the Outcome Brief and report
the change. Never silently conceal a material divergence.

**A data migration is not complete merely because the file exists.**
Distinguish locally generated, locally applied, staging-applied, and
production-applied state by recorded environment and permitted evidence.
Apply only to explicitly authorized environments; never infer permission to
mutate staging or production from a general development task. If deployment
is a separate authorized outcome, report the migration as prepared/local-only
and leave hosted application and schema acceptance `NOT VERIFIED` or pending.
A read-only history/status check is not a migration execution.

**Retire superseded code when safe.** A build that replaces an existing pattern or implementation normally includes removal of confirmed dead implementations, after checking compatible consumers and rollout needs: remove dead functions, unreachable branches, orphaned files, unused imports; verify nothing still references them (search for callers/imports; typecheck/build/lint clean with the old code gone). Old and new may coexist temporarily only where an explicitly justified compatibility, migration, or recovery window requires it. Record the exit condition and owner. Timing: single site → delete the moment the new code is in and typecheck is green; multi site rollout → per rollout points 3 and 4 above.

**Follow the spec's verify protocol.** If the spec specifies how to verify (common with no test runner, e.g. "`<pkgmgr> -F <pkg> typecheck` must pass after every sub task", or "diff API responses before/after"), run exactly that after each sub task/batch; a sub task isn't done until it passes. Don't assume a test suite exists.

### Step 4: Update the scope and report

Verification steps and `verify.md` are optional durable artifacts. Create them
when the outcome, project conventions, or risk makes reuse valuable; otherwise
include concise steps in the Completion Report. Do not create a manual save
approval round for every routine execution.

- **Only mark what actually landed.** Confirm code, affected behavior,
  and permitted environment-specific state from evidence. A migration prepared
  or locally tested is not applied to staging or production unless independently
  observed there. Interrupted or incomplete work stays `in-progress` with the
  exact remaining criterion. Do not claim complete acceptance from a build
  or typecheck alone.
- **Update optional work-state only when useful**: record verified progress in
  the applicable local scope/spec or Completion Report. Do not create or tick
  internal checklists solely to satisfy this skill. If no local work-state
  applies, report the delivered outcome and evidence directly.
- **Completion is evidence-based.** Report what landed and self-checked
  (typecheck/build, rendered UI, migration/schema, and applicable journey
  evidence). If a consequential decision remains unresolved, keep the affected
  acceptance incomplete and escalate to its proper authority; do not call an
  assumption accepted or route every ordinary task to `/architect`.
- **Reconcile accepted state only from adequate evidence.** If the project
  uses feature/spec status mirroring, update the smallest relevant status only
  when the full applicable acceptance boundary has been verified and no
  unresolved load-bearing decision remains. Local implementation `done`, a
  passing typecheck, or a completed migration file alone never authorizes
  `Accepted`, hosted deployment acceptance, or Business Owner approval.
- **Emit verify steps when they add value.** Derive concise steps from the
  acceptance criteria and affected behavior, tied to criterion IDs when they
  exist. Save `verify.md` only when the project or outcome benefits from a
  durable checklist; otherwise include the steps in the Completion Report. Do
  not create a manual save approval round for every routine execution.
  If a durable checklist is selected, use the project's existing verification
  format and location. Do not promote a single-file spec, create a new spec
  directory, or append a verification archive merely to save routine steps.
- Relay the track's report (the `## /develop complete` block from `ui-guide.md` and/or `logical-guide.md`).
- **Suggest the next step from the scope; make clear it is optional.** Phrase it as an offer the engineer can take or skip, e.g. "Suggested next: `/check verify <feature>`, or mark it done and move to the next thing, your call." The suggestion is this feature's **first unticked box**; all boxes ticked → point to the next feature. A feature with no `Verify it`/`Test it` box has none to suggest, just move on. Never present a stage as required, and never suggest a stage whose box is not on the feature.
  - **If a consequential assumption remains**, suggest the appropriate
    authorized decision owner or review process; do not automatically suggest
    `/architect`, and never treat the assumption as accepted.
  - **No scope at all** (a one off `/develop`) → there are no boxes to read, so infer the tail from the effective tier (feature tier tag, else project `**Workflow:**` default, else the risk of the change): stop after the build for a throwaway change, else point to `/check verify`, and to `/test` and a fresh model `/check review` as the risk rises.
  - `/sync` at merge promotes new area conventions into `AGENTS.md`.

  Suggest a fresh session or context compression only if it materially helps
  continuation, and supply a compact checkpoint of evidence and open decisions.
  Use only commands supported by the current host; never assert that chat-only
  evidence is preserved in repository files.

The Executor owns the complete authorized outcome, including applicable tests, runtime verification, and affected truth maintenance. The named `/test`, `/check`, and `/sync` skills are optional focused guidance, not separate obligatory Business Owner assignments. Do not claim those checks were executed when they were only recommended; an unresolved consequential architecture decision uses the correct authority boundary.
