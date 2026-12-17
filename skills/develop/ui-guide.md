# /develop: UI track guide

UI build track for `/develop`, read after the spec gate (`SKILL.md` Step 0) classifies a task as UI: components, screens, or full layouts, built to a professional bar with real design tokens and strict accessibility. Any UI platform (web, mobile, desktop): detect the platform and the UI, styling, theming, navigation, and accessibility systems the project already uses, and build with their native idioms. The bar and the phases below are the same on every platform; only the mechanics differ, and you build them the platform's way. The project's `DESIGN.md` holds the art direction (character, the build mandate, composition and component rules, and pointers to where the real tokens live); the token values themselves live in the project's own styling or theme system (CSS on web, the platform theme on mobile), never duplicated in `DESIGN.md`. Read the bar below before you build anything.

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

## Design source (route by what you were given)

1. **Figma connected (the spec says use it)** → pull the real design from Figma, build to the frames. Route: `ui/mcp.md`.
2. **Image provided (pasted in chat, not a repo file)** → replicate it pixel perfect. The image is both the look and the composition, so match it faithfully and do NOT embellish beyond it. Tokenize what you see (values into CSS, character into `DESIGN.md`) and derive the responsive and accessible behavior a single screenshot cannot show. Route: `ui/image.md`.
3. **A design system already exists** (`DESIGN.md` + tokens in CSS) → design the new page WITHIN that system, at the bar above: a full professional surface, consistent with what is already shipped. Route: `ui/existing.md`.
4. **No design source** → infer a product-fit direction from the product, users, content, existing interface, and focused research; record the resulting art direction and real tokens, then build to the bar above. Do not default to a stock template or visual recipe. Route: `ui/generate.md`.

Cases 3 and 4 follow the product's existing or researched direction; case 2 preserves the supplied composition; case 1 follows the connected design frames. Do not substitute a generic chat-app, dashboard, card-grid, or landing-page template for the actual product.

For a material redesign or a composition-heavy screen, establish an inspectable composition target before production implementation. It can be an approved screenshot or Figma frame, an annotated reference, a lightweight prototype, or a concise wireframe. It should show the defining hierarchy, major regions, image/text relationships, density, spacing, and key responsive changes. Abstract adjectives and a token palette alone do not define composition. Use one or a few representative targets, not a design ceremony for every route. A supplied asset by itself does not prove that its placement or composition is correct. Small corrections and isolated components do not need a separate visual prototype.

All paths converge on: component or screen → detect the platform and its systems → token sync → the implementation phases.

## How the UI build fits the project's approach

The UI build serves the project's build approach (read in `SKILL.md` Step 2), never dictates one. Shell first on placeholder data, wired later, is the Facade mode: one strategy, not the universal default. An end to end / tracer bullet slice lands the data layer in the same pass, so bind to the real source; a Journey completes the whole user path for the phase. The phases below apply under every approach; only when real data arrives differs. No recorded approach: build the UI as part of a coherent end to end slice.

---

## Portability (any OS, any agent)

Any Agent Skills client, macOS/Linux/Windows. Detection snippets (`find`, `cat | grep`, `cp`) are POSIX reference: use your agent's own cross platform file tools. Bundled files (`checklist.md`, `ui/*.md`) are paths relative to this skill's folder, read on demand: read this guide's phases as reached, not all up front. The UI build runs inline (it is interactive); heavy code exploration (finding existing components/tokens to match) goes to a read only subagent per `SKILL.md` Step 2.5. No interactive question picker: ask the prompts as plain text with the same options.

## Step 0: Where the design comes from (one decision, made once)

Check the governing spec first (`/develop` read it in Step 2). The design source is the engineer's choice, so follow what the spec recorded, never ask again, and never default to Figma just because an MCP is connected.

Route on what the spec recorded, using the *Design source* table above:
- Figma or another design MCP → `ui/mcp.md`.
- A screenshot or a pasted image → `ui/image.md`.
- An existing design system, or "extract from existing UI" → **Step 0.1**.
- A described direction, a brand or site URL, or nothing at all → `ui/generate.md` (B1 finds the direction, B2 derives and verifies the tokens into CSS and the character into `DESIGN.md`), then implement.

No spec governs this UI, or the spec is silent on the design system → inspect the current product and design sources, then use the best-supported existing or researched direction. Ask only when an unresolved brand or product preference would materially change the result and cannot be inferred safely. Do not ask the owner to choose a design tool or invent design vocabulary when expert judgment can settle the direction.

## Step 0.1: Check for existing DESIGN.md

File search for `DESIGN.md` within about 3 levels of the project root, ignoring `node_modules`, `.git`, `.claude`. Found: validate; a real one has a `character` and a `## Build mandate` (art direction) and points at the CSS for tokens. Empty, or only a stub: treat as not found and warn the user. (An older `DESIGN.md` that still carries inline `colors:` / `typography:` value blocks is still valid; treat the CSS as authoritative for values.)

Found and valid → use as the design baseline and assess its fit for the
affected workflow. This skips only design-contract creation/extraction, not
the mandatory research pass or review of current screens and interactions.
Not found → **Step 0.2 (brownfield check)**.

---

## Step 0.2: Brownfield check (no DESIGN.md, but is there existing UI?)

Before generating a fresh design system, check for an existing visual language to match; a new one over an existing app clashes with what's shipped. Search the project (ignoring dependency dirs) for:
- Styling, token, or theme files: wherever this platform keeps them (a CSS/token/theme file on web, the theme or style module on mobile or desktop).
- Component directories: the existing component or screen tree.

Found (brownfield): ask before proceeding, via the agent's native option picker when available or plain text options with the same choices:
- **question**: "There's no `DESIGN.md`, but this project already has UI. How should I get the design system?"
- **header**: "Design system"
- **options**:
  1. `Extract from existing code`: "Recommended, capture the design direction from the current tokens/components into `DESIGN.md`, pointing at the existing CSS tokens, so new UI matches what's shipped." → **Step 0.3**.
  2. `Use a reference`: "I'll give a screenshot, a `DESIGN.md` URL, or a site to work from." → **Step 1**.
  3. `Match a specific file`: "Build to mirror an existing component/page I name; I'll point you at it." → read that file's styles, treat them as the local source of truth.

No existing UI (greenfield) → **Step 0.5**.

### Step 0.3: Capture the design direction from existing code

The project's styling or theme system already holds the token values (the source of truth); do not copy them into `DESIGN.md`. Read the token/theme files and 3 to 5 representative components/screens to read the *system*, then write `DESIGN.md` as art direction (per `ui/generate.md` B2's schema): `source: extracted-from-code`, the character you observe, the composition and component patterns the app already uses, the build mandate, and a pointer to where the tokens live. Inconsistent codebase: note the dominant patterns and the variance. Show a short summary, confirm before building, then implement to the direction with that styling/theme system as the token source of truth.

---

## Step 0.5: Component or screen?

Determines prop API design, routing integration, file placement.

| Prompt contains | Build type |
|---|---|
| "screen", "page", "layout", "route", "dashboard", "view" | **Screen** |
| "component", "button", "card", "input", "modal", "badge", "dropdown", "toggle", "chip" | **Component** |
| Ambiguous | Ask |

If ambiguous, ask (as above):
```
"Is this a reusable component or a full page?"
  - Reusable component: isolated, takes props, no routing
  - Full page / screen: owns layout, integrates with router
```

**Component rules** (apply throughout all phases): define its props/inputs contract before any markup; export it from its own file the way this codebase does; no navigation imports and no screen level data fetching inside the component; if the project uses a component workbench (stories, previews), add its file alongside; file naming matches the convention of existing components.

**Screen rules** (apply throughout all phases): integrate with the platform's navigation system (its router or navigator); include loading, error, and empty states at screen level; wrap with the existing layout/shell component if the project has one.

---

## Detect the platform and what it is built with

Before building, read what the project already uses, from its manifest, config, and existing UI code, then build in that idiom. Never impose a specific tool or framework; use what is installed, the way it is meant to be used. Detect:

- **Platform and UI framework**: web, native mobile, cross platform mobile, or desktop, and the UI toolkit in use. It drives navigation integration, layout primitives, and image and font handling.
- **Styling and theming system**: how this project expresses styles and design tokens (a CSS framework, CSS modules with custom properties, or CSS in JS on web; the platform's stylesheet or theme system on mobile and desktop). Build styles its way, and put token values there, not in `DESIGN.md`.
- **Navigation system**: integrate a screen with the project's router or navigator.
- **Light and dark theme mechanism**: the project's way of switching themes (a class or media query on web; the platform appearance API elsewhere). Support both themes as a first class state, never an afterthought.
- **Icon set**: use whatever icon system is installed; never emoji or placeholder art. Size icons from a spacing token. Hide decorative icons from assistive tech; give a standalone interactive icon an accessible label.

Nothing installed yet for one of these: pick the platform's conventional, current best fit, note the choice in the report, and do not freeze a product name here.

---

## Step 1: Load the selected UI path

Based on the checks above, read exactly one source file:

- `ui/mcp.md` when Figma or another design MCP is the source.
- `ui/image.md` when a screenshot or image is the source.
- `ui/existing.md` when an existing `DESIGN.md` or current UI is the source.
- `ui/generate.md` when there is no source: it finds a direction, then derives and verifies the system.

After the selected source has resolved tokens, assets, and design direction, read `ui/implementation.md` and follow it through the implementation phases and report. Do not read the other source files unless the source changes.

## Reference files

- Accessibility checklist: `checklist.md`
- Project design system: `./DESIGN.md` (art direction and the build mandate; token values live in the platform styling/theme system)
- UI source routes: `ui/mcp.md`, `ui/image.md`, `ui/existing.md`, `ui/generate.md`
- UI implementation phases and report: `ui/implementation.md`
