# /develop: UI track guide

UI build track for `/develop`, read after the spec gate (`SKILL.md` Step 0) classifies a task as UI: components, screens, or full layouts. Detect the platform and use its existing UI, styling, theming, navigation, and accessibility systems. The bar and phases apply across web, mobile, and desktop; implementation mechanics remain platform-native. A project `DESIGN.md` is a durable design contract when one exists, not a required schema: assess its actual product context, visual direction, composition/usage guidance, and pointer to the real token source. Older owner-authored formats remain valid when their substance is clear. Keep token values in the project's own styling or theme system; do not duplicate or rename them merely to fit this guide. A task-specific approved Design Proposal can govern a material composition without requiring a new project-wide `DESIGN.md`. Read the product-fit bar below before building.

## The bar: professional and product-fit

A UI deliverable must be complete for its assigned responsibility. A reusable
component is judged as a component; a screen is judged as a complete experience
for the user task it serves; a redesign is judged across the affected surfaces
that the approved outcome includes. Professional quality is not measured by
page length, visual effects, the number of cards, or how much supporting
content can be added.

**Design first, then integrate.** For a material screen or redesign, settle the
composition and user path before production implementation, then integrate it
with the real platform, design tokens, semantics, accessibility, and
responsive behavior. A small correction or isolated component gets a focused
design pass, not a new whole-page exercise.

**Disqualifiers, when relevant to the assigned surface:**
- The screen omits the context, hierarchy, primary action, navigation, or
  feedback needed to complete its intended task.
- A data-driven flow lacks a relevant loading, empty, error, success, disabled,
  or recovery state.
- Styling falls back to generic defaults that conflict with the product's
  design direction, or uses visual effects and repeated patterns without a
  product or content reason. System fonts, restrained layouts, and low
  elevation are valid when they are intentional.
- The rendered result is broken, clipped, inconsistent, inaccessible, or
  materially different from its approved visual direction or reference.
- A component invents page-level structure, or a screen is delivered as a
  bare widget when the approved outcome requires a complete user experience.

Intentional negative space and a deliberately focused form are not defects.
Do not add sections, cards, gradients, imagery, marketing claims, social proof,
or a footer merely to fill a page. Every element must serve the user, product,
or visual composition.

**Prove it before you report.** Render and inspect material UI at relevant
viewports and states when the environment supports it. Compare against the
approved design source or composition target, correct material deviations,
and state any visual review that was unavailable.

## Design inputs and implementation routes

A design input is not automatically a design authority. Determine whether it is
an existing-product baseline, an approved visual target, a connected design
source explicitly authorized by the Outcome Brief, an applicable approved
project design contract, or research material. The task-specific Design
Proposal and any Business Owner decision establish consequential new visual
direction; the presence of an image, design MCP, URL, or `DESIGN.md` does not
silently create or replace that authority.

- An authorized and available design MCP source → `ui/mcp.md`.
- An explicitly approved image or composition target → `ui/image.md`.
- An existing applicable design contract/current UI within an approved
  direction → `ui/existing.md`.
- A new direction that has been explicitly delegated to the Executor, or a
  previously approved proposal that must be translated into the project's
  conventions → `ui/generate.md` for implementation guidance.

For material new creative direction, the Planner prepares the proposal through
`HANDOFF.md`; substantial implementation waits for the consequential owner
decision. Do not convert baseline screenshots into design instructions, assume
a connected tool is available, or invent approval because one route cannot be
used. Do not substitute a generic chat-app, dashboard, card-grid, or
landing-page template for the actual product.

For meaningful greenfield UI and material redevelopment, follow the human-mediated design pathway and optional Design Evidence Packet / Design Proposal / Business Owner decision blocks in `HANDOFF.md`. For existing interfaces, the Executor supplies factual baseline evidence; for greenfield work, no before-build screenshots are required. The Planner develops original inspectable compositions for material new directions. Substantial implementation of a consequential new direction waits for approval of the identified proposal revision or explicit owner delegation. Existing applicable approvals, routine corrections, and isolated components remain proportionate. A task-specific composition target may be an approved frame depicting the intended interface, annotated layout, lightweight prototype, or wireframe. It must show the defining hierarchy, major regions, image/text relationships, density, spacing, primary action, and key responsive changes. A standalone asset photo or illustration, mood board, palette, or `DESIGN.md` alone is not an inspectable composition target; use it as a visual input and show how it belongs in the actual interface composition.

All paths converge on: component or screen → detect the platform and its systems → token sync → the implementation phases.

## How the UI build fits the project's approach

The UI build serves the project's build approach (read in `SKILL.md` Step 2), never dictates one. Shell first on placeholder data, wired later, is the Facade mode: one strategy, not the universal default. An end to end / tracer bullet slice lands the data layer in the same pass, so bind to the real source; a Journey completes the whole user path for the phase. The phases below apply under every approach; only when real data arrives differs. No recorded approach: build the UI as part of a coherent end to end slice.

---

## Portability (any OS, any agent)

Any Agent Skills client, macOS/Linux/Windows. Detection snippets (`find`, `cat | grep`, `cp`) are POSIX reference: use your agent's own cross platform file tools. Bundled files (`checklist.md`, `ui/*.md`) are paths relative to this skill's folder, read on demand: read this guide's phases as reached, not all up front. The UI build runs inline (it is interactive); heavy code exploration (finding existing components/tokens to match) goes to a read only subagent per `SKILL.md` Step 2.5. No interactive question picker: ask the prompts as plain text with the same options.

## Step 0: Where the design comes from (one decision, made once)

Check the governing Outcome Brief and human-transported Design Proposal first. The approved proposal or current approved project direction establishes design authority; the Executor chooses the most suitable implementation route within that authority. A connected MCP is an optional capability, not an instruction or a reason to choose a design source.

Route on what the spec recorded, using the *Design source* table above:
- Figma or another design MCP → `ui/mcp.md`.
- A screenshot or a pasted image → `ui/image.md`.
- An existing design system, or "extract from existing UI" → **Step 0.1**.
- A described direction, a brand or site URL, or nothing at all → `ui/generate.md` (B1 finds the direction, B2 derives and verifies tokens in the platform styling/theme system, and records durable art direction in `DESIGN.md` when justified), then implement.

No spec governs this UI, or the spec is silent on the design system → inspect the current product and design sources and inherit the best-supported existing approved direction. For a consequential new visual direction, the Planner develops the task-specific proposal through `HANDOFF.md` and the Business Owner decision is obtained before substantial production implementation, unless the owner has already approved or explicitly delegated that decision. The Executor resolves ordinary reversible details within the approved direction. Ask the owner only for a consequential product preference or decision that research and existing authority cannot resolve. Do not ask the owner to choose a design tool or invent design vocabulary when expert judgment can settle the direction.

## Step 0.1: Check for existing DESIGN.md

File search for `DESIGN.md` within about 3 levels of the project root, ignoring `node_modules`, `.git`, `.claude`. Judge whether it is substantive and applicable: it should identify the product/users or context, communicate a coherent visual direction and relevant composition/usage rules, and identify the platform styling/theme source for token values when that source exists. Do not require literal headings such as `character` or `## Build mandate`; the repository's `skills/design/templates/design-template.md` and older owner-authored structures use other headings. Empty files and placeholder-only stubs are not usable design authority. Older inline `colors:` / `typography:` blocks remain compatibility context; actual current styling/theme tokens are authoritative for runtime values.

Found and valid → use as the design baseline and assess its fit for the
affected workflow. This skips only design-contract creation/extraction, not
the mandatory research pass or review of current screens and interactions.
Not found → **Step 0.2 (brownfield check)**.

---

## Step 0.2: Brownfield check (no DESIGN.md, but is there existing UI?)

Before inventing a new visual language, inspect the existing styling/theme
system, reusable components, and representative screens. Infer the current
visual language and determine whether it is coherent enough to reuse. Use
repository evidence first; ask the owner only when a missing brand or product
preference materially changes the direction and cannot be inferred safely.

If the system is coherent, use it as the baseline. Route to Step 0.3 only
when recording or updating a durable `DESIGN.md` would materially help the
approved work or future implementation.

If the existing UI is materially inconsistent, identify the dominant patterns
and the specific conflict with repository evidence. For a new material visual
direction, include those findings in the Design Evidence Packet for the Planner
to develop a proposal; do not unilaterally replace the approved product
direction merely because no `DESIGN.md` exists. The Executor may correct
ordinary in-scope inconsistencies within the already-approved direction.

No existing UI (greenfield) → Step 0.5.

### Step 0.3: Capture the design direction from existing code

The project's styling or theme system holds token values; do not copy raw
values into `DESIGN.md`. After approval of the task-specific Design Proposal,
where a durable design contract is justified, inspect representative
components/screens and record the approved direction's character, composition
patterns, relevant usage rules, and pointer to the authoritative token source.
Do not use contract extraction to create a new visual direction or bypass the
Planner/Business Owner stage. For a focused correction, inspect only the
affected components and infer existing conventions without creating a new
design document. Note material inconsistencies and assumptions that could
change the outcome. Summarize findings in the Completion Report and proceed
within the approved scope. Pause only for a consequential owner decision
that cannot be inferred.

## Step 0.5: Component or screen?

Determines prop API design, routing integration, file placement.

| Prompt contains | Build type |
|---|---|
| "screen", "page", "layout", "route", "dashboard", "view" | **Screen** |
| "component", "button", "card", "input", "modal", "badge", "dropdown", "toggle", "chip" | **Component** |
| Ambiguous | Infer from the intended responsibility and repository conventions; ask only when an unresolved product boundary materially changes the outcome. |

Do not ask a component-versus-screen classification question merely because
the prompt lacks those words. Infer responsibility from the user task and
existing architecture; ask for the intended experience only when the choice
would change product behavior or accepted scope.

**Component rules** (apply throughout all phases): define its props/inputs contract before any markup; export it from its own file the way this codebase does; no navigation imports and no screen level data fetching inside the component; if the project uses a component workbench (stories, previews), add its file alongside; file naming matches the convention of existing components.

**Screen rules** (apply throughout all phases): integrate with the platform's navigation system (its router or navigator); include applicable loading, error, and empty states at screen level when the screen's data or interaction behavior can enter them; wrap with the existing layout/shell component if the project has one.

---

## Detect the platform and what it is built with

Before building, read what the project already uses, from its manifest, config, and existing UI code, then build in that idiom. Never impose a specific tool or framework; use what is installed, the way it is meant to be used. Detect:

- **Platform and UI framework**: web, native mobile, cross platform mobile, or desktop, and the UI toolkit in use. It drives navigation integration, layout primitives, and image and font handling.
- **Styling and theming system**: how this project expresses styles and design tokens (a CSS framework, CSS modules with custom properties, or CSS in JS on web; the platform's stylesheet or theme system on mobile and desktop). Build styles its way, and put token values there, not in `DESIGN.md`.
- **Navigation system**: integrate a screen with the project's router or navigator.
- **Light and dark theme mechanism**: the project's way of switching themes (a class or media query on web; the platform appearance API elsewhere). Preserve and verify every theme the product supports. Do not add a new theme solely because a screen is being built; introduce one only when the product requirements or approved outcome call for it.
- **Icon set**: use whatever icon system is installed; never emoji or placeholder art. Size icons from a spacing token. Hide decorative icons from assistive tech; give a standalone interactive icon an accessible label.

Nothing installed yet for one of these: pick the platform's conventional, current best fit, note the choice in the report, and do not freeze a product name here.

---

## Step 1: Load the selected UI path

Based on the checks above, read the applicable source guidance; these are implementation routes, not competing design authorities:

- `ui/mcp.md` only when an authorized, relevant design MCP source is available.
- `ui/image.md` when an image is explicitly a desired visual reference or approved composition, not merely a screenshot of the current baseline.
- `ui/existing.md` when an applicable existing `DESIGN.md` or current UI establishes the approved direction.
- `ui/generate.md` when direction must be established within explicit owner delegation or an approved proposal.

If a material new direction requires Planner creative work or Business Owner approval, use the handoff pathway before production implementation; do not substitute one of these implementation routes for that approval.

After the selected source has resolved tokens, assets, and design direction, read `ui/implementation.md` and follow it through the implementation phases and report. Do not read the other source files unless the source changes.

## Reference files

- Accessibility checklist: `checklist.md`
- Project design contract: `./DESIGN.md` when applicable (format varies; preserve its product direction and use its actual platform styling/theme token references)
- UI source routes: `ui/mcp.md`, `ui/image.md`, `ui/existing.md`, `ui/generate.md`
- UI implementation phases and report: `ui/implementation.md`
