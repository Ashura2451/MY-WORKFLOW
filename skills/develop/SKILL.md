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

Implementation organization follows the Executor's durable application
architecture rule: inspect existing boundaries and conventions, reuse or
extend a coherent responsibility when possible, and choose durable names for
what the code does. Do not make an Outcome ID, milestone, continuation, or task
identifier the primary identity of permanent application code or tests, or
create one permanent runner per outcome by default. Keep isolated research and
temporary orchestration separate from reusable production functionality.

For reported defects, the original failing surface does not by itself delimit the remedy. Determine the violated invariant and actual shared cause, inspect plausible affected consumers and adjacent workflows, then repair the confirmed defect class within the authorized objective. Avoid both superficial single-screen patches and speculative whole-repository rewrites. Use `/debug` guidance when cause is uncertain; do not turn it into a separate approval milestone. Verify representative affected and unchanged behavior, especially permissions, data boundaries, state transitions and recovery. Escalate consequential scope or policy changes rather than silently expanding the authorization.

Ordinary development also includes proportional stewardship in the affected
area: remove code directly superseded by the change, keep related consumers and
documentation consistent, avoid unnecessary dependencies or generated output,
and report substantial unrelated debt. Do not expand this into a repository-wide
cleanup. If the authorized outcome is explicitly comprehensive, load the
`rationalize` skill and follow its stronger authority, safety, and physical-
repository verification requirements.

## Artifact ownership

- Writes app code (plus CSS/tokens for UI).
- Scope (`docs/scope/`): update only the relevant project work-state when authorized. Internal milestones are optional progress aids, not external assignments or approval gates. A load-bearing assumption remains visibly unresolved and cannot support a false full-acceptance claim; resolving it uses the appropriate authorized decision boundary, not an automatic `/architect` round. Never create scope files for routine implementation.
- Do not create a specification merely to document ordinary implementation choices. When a local spec exists, preserve its authority for the decision it actually governs; do not let it override the Outcome Brief or expand scope. Record ordinary technical choices in the Completion Report or project context when useful. Never restructure root `AGENTS.md` (that's `/audit`). Durable new-area context may be considered through `/sync` only when it adds non-obvious value; a new folder alone does not justify a context file.
- If a project uses spec status lines, update them only according to that project's conventions and evidence. A `Proposed`, `Assumed`, or similar status is not approval, and moving a status must never conceal an unresolved load-bearing decision or manufacture acceptance.
- Artifact base: `docs/` by default, `.workflow/` if `docs/` is a published docs site. Read from whichever exists (paths here assume `docs/`).
- Shared scope: read it again right before ticking, edit only the specific checkbox, status, or pointer line (never rewrite the file); feature not as expected (already `done`, reworked) → flag, don't overwrite.

---

## Portability (any OS, any agent)

Any Agent Skills client, macOS/Linux/Windows. Detection snippets are POSIX reference; use your agent's own cross platform file tools. The Executor owns the result and may use bounded read-only helpers or
  delegated implementation when the host supports it and integration
  responsibility remains clear; do not mandate a particular subagent type,
  number, or model tier. If web capability is unavailable, the optional external doc check is skipped only after the mandatory repository and technical research is performed and the limitation is recorded. Bundled guides (`ui-guide.md`, `logical-guide.md`, `checklist.md`) and the build flow after the gate (`flow/build.md`) are paths relative to this skill's folder; the main thread reads them. No interactive question picker → ask the prompts as plain text with the same options.

## Execution

### Before you build: inspect the approved directory

Inspect the Outcome Brief, canonical truth, existing files, manifests, and
local instructions before writing. If the repository is empty and the brief
authorizes a complete greenfield application outcome, initialize the project as
an internal implementation step. Research the stack as needed, reuse any
approved choice, and escalate only a consequential unresolved architecture or
security decision.

Initialize safely in the existing approved directory: preserve any existing
files, install only dependencies necessary for the approved outcome, request
authorization before dependency installation or consequential configuration,
and use the repository's existing Git policy. Do not create a separate
scaffold assignment, workspace, or approval round merely because the directory
started empty. If the scaffold makes no repository, initialize Git only when
the scaffold assignment explicitly authorizes repository creation and the
intended initial scope; Git availability or a missing preference is not
authorization. Confirm the initialized application runs, then continue through
the complete outcome.

If the outcome does not authorize greenfield initialization and no project
exists, stop with a specific evidence request or authorization boundary. Do
not invent a product, stack, or destructive initialization.

### Before you build: freshness & collaboration (don't build on stale state or over a teammate)

Before mutating anything when Git is usable and the approved workspace is an
existing repository, inspect local state: the current branch, `git status
--short`, the relevant history, and the local diff. Do not run `git fetch` or
`git pull` merely as a freshness check; those contact a remote and require the
assignment or applicable project policy to authorize remote synchronization.
When such authorization exists, record the fetch result and use the actual
repository default/base branch identified from project or hosting metadata, a
locally known remote default-branch reference, or the current branch's configured
upstream as appropriate to the task. Do not assume `main` or `master`. If no
reliable base can be established, report the comparison limitation rather than
silently choosing a branch. If remote freshness was not authorized or cannot be
checked, report that limitation.

- Behind (count > 0) → report the actual upstream and divergence. Inspect
  incoming changed paths and their relationship to the authorized work. Do not
  pull automatically. Pause only when overlap or changed assumptions make the
  current work unsafe; otherwise continue on disjoint, reversible work and
  report that the branch remains behind.
- Uncommitted work in the area you'll touch → warn: "You have uncommitted changes here. Commit or stash first so this build doesn't tangle with them." Let them proceed if they insist.
- Feature `in-progress` in the scope AND its code area (pointer line's path) has recent commits by another author (`git log --format='%an' -- <area>`) → warn: "*<feature>* looks like it's partway through the build by someone else. Coordinate before continuing it." Confirm before proceeding.

Warnings, not hard blocks, but surface them.

**Git capability:** when `git` is usable and the approved workspace is an
existing repository, read `flow/git.md` and use it for ordinary local
operations covered by the assignment. `integration: off` in the applicable
owner/project policy explicitly prohibits local Git writes. A missing block or
missing `integration` field is automatic capability detection, not `off` and
not a reason to request activation; `integration: on` is a supported legacy
compatibility marker. A malformed or contradictory policy is unresolved only
for the affected operation. If no repository exists, report it and do not
initialize one without the separate authorization described above.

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
- **A consequential new visual direction** for a meaningful greenfield interface or material redevelopment. Use the material UI pathway in `HANDOFF.md`: the Planner prepares an inspectable proposal and the Business Owner approves its identified revision before substantial implementation, unless the direction is already approved or explicitly delegated. The Executor may choose ordinary reversible details within that approved direction; it must not silently invent consequential product/brand direction.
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
