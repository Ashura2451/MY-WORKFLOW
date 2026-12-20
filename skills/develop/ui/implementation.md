# UI Implementation Phases

## Font installation

Identify fonts from `DESIGN.md` `typography.*.fontFamily`. System fonts (`system-ui`, `-apple-system`): no action. Proprietary fonts: check the project for font files (`*.ttf`, `*.otf`, `*.woff2`) first; none found → substitute and inform the user:

| Proprietary | Substitute |
|---|---|
| Futura / Futura ND | Jost |
| Circular | DM Sans |
| Helvetica Now | Inter |
| Söhne / Graphik | Inter |
| GT Walsheim | Nunito |
| Canela | Playfair Display |
| Tiempos | Libre Baskerville |
| SF Pro | Inter |

A proprietary font not in this table: substitute the closest free font of the same classification (geometric sans → Jost/Poppins, grotesque/neo grotesque → Inter/Manrope, humanist sans → Source Sans, transitional/old style serif → nearest free serif) and say what you swapped.

**Loading:** load the family through the platform's font mechanism (its font loader or bundler on web, its font registration/asset system elsewhere), then point the type token (e.g. `--font-sans`) at what loaded.

---

## Asset resolution (run before Phase 1 if the UI needs imagery)

Resolve where hero images, avatars, product/gallery photos, logos, illustrations, and background media come from before building markup, so you don't hardcode broken paths or invent files.

**Step 1: Does this build need image/media assets at all?** Pure form, table, or text layout: skip this section.

**Step 2: Look for matching project assets** (your file tools): search (ignoring `node_modules`, `.git`) for directories named `assets`, `images`, `img`, `media`, or `public`; scan them for filenames plausibly matching what the UI needs (hero, avatar, logo, product, …). Also check `DESIGN.md`/the design reference for named or pictured assets.

**Step 3: If no matching assets are found, ask** (as above; never silently invent paths, emoji, or blank boxes):
- **question**: "This UI needs <list what, e.g. a hero image + 3 product photos> but I found no matching assets in the project. How should I source them?"
- **header**: "Assets"
- **options**:
  1. `I'll add the assets`: "Stop and let me drop real files in. Tell me the exact paths/filenames to reference and I'll wire them when they're added." → list the precise paths you'll expect (e.g. `public/hero.jpg`, `public/products/{1,2,3}.jpg`), then pause for the engineer.
  2. `Use placeholder service`: "Wire dynamic placeholders from a stock/placeholder service so the layout is real now; swap later." → use a reputable service (below), correct dimensions, descriptive `alt`.
  3. `Local solid/gradient placeholders`: "No external requests, use CSS gradient/blocks at the right aspect ratios as stand-ins." → design tokens, never raw hex.

The tool appends "Other" automatically.

**Placeholder assets** (option 2), pick per need, correct dimensions, swappable behind one token/constant: use placeholder sources appropriate to the platform (on web, a reputable placeholder or stock photo/avatar service; elsewhere, bundled placeholder assets or the platform's asset catalog). For logos/illustrations use a neutral local placeholder, never a random remote logo.

Placeholder rules: real `width`/`height` (or aspect-ratio box) to avoid layout shift; meaningful `alt` describing the intended content, not "placeholder"; centralise URLs/paths in one constant or token so the swap to real assets is one edit. Note placeholders and where to replace them in the report.

---

## Placeholder data (Facade / UI shell first builds)

Applies only when the UI stands up before its data source exists: the Facade mode (build the shell, wire it later), or any slice genuinely built ahead of its backend. Under end to end / tracer bullet the data layer lands in the same slice: bind to the real source, skip this. With no real data source yet, bind the page to a clearly marked local mock module so it renders fully; don't block on the backend and don't invent a real data layer here:

- Mock data in one obvious place, e.g. `lib/<feature>.placeholder.ts` (or `mocks/`), exporting typed objects shaped like the real data the spec specifies, so the swap to the real source is a single import change.
- Cover the real states (populated list, empty list, loading, error) so those UI states are built now.
- Mark it unmistakably (a `// PLACEHOLDER: replaced by <feature>'s data-integration sub-task` header) and note it in the report.

When the real source lands (the feature's data integration task, or the Facade wiring pass), swap the mock for the real query/action. Same principle as placeholder assets: real UI now, real data later.

---

## Implementation phases

### Phase 0: Settle the in-scope composition

For a material screen build or redesign, define the complete composition of the
affected screen before integrating production markup. For a small correction
or reusable component, design only the affected surface and its surrounding
states. Do not repeat whole-page design work for an isolated change.

Record the screen's purpose, user and primary task; its major content regions
and hierarchy; the main action and return path; relevant data and interaction
states; responsive changes; and any reference or prototype the implementation
must preserve. For material UI work, use the approved Design Proposal revision
and compare it with the baseline evidence in HANDOFF.md. The approved proposal
governs task-specific composition where it explicitly supersedes stale
DESIGN.md guidance; preserve non-conflicting durable rules and product behavior.
Keep the specification concise and specific to this product.

A complete screen contains what its users need for the approved task, not a
fixed list of sections:
- **Identity and context**: preserve the established brand and explain the
  screen's purpose. Do not invent a logo, wordmark, trust claim, testimonial,
  statistic, or marketing message to occupy space.
- **Content and hierarchy**: use real product terminology and the content
  needed to make decisions or complete the task. Use honest, actionable copy;
  do not add filler.
- **Composition**: place the primary task, supporting information, imagery,
  navigation, and secondary actions according to their actual importance.
  Use intentional negative space; do not add repeated cards or decorative
  blocks to make the screen appear fuller.
- **Relevant states and recovery**: include loading, empty, validation, error,
  success, disabled, cancellation, or recovery states where the screen's
  behavior requires them.
- **Functional core**: make the principal form, table, workflow, or control
  usable, with the semantic and accessibility requirements in later phases.

Examples are prompts for judgment, not templates: an authentication screen
may need a clear sign-in purpose, branded context, form, and recovery links;
a dashboard may need an app shell, actionable summary, and a meaningful empty
state; a data list may need search/filter and no-results behavior; a landing
page may need a hero and only those supporting sections that substantiate its
message. Social proof, pagination, footers, and secondary CTAs are included
only when the product and task warrant them.

If a material visual target is supplied or established during design research,
implement its defining visual relationships, not just its image assets or
individual components. When none is needed, use the current system and
evidence-backed product direction. Surface any unavoidable invented content
or unresolved visual assumption in the Completion Report.

### Phase 1: Semantic structure

Build from the platform's semantic, accessible primitives: for each piece of content use the element or component that most precisely describes it, because that meaning is what assistive tech relies on, not a generic container styled to look right.

- **Landmarks and hierarchy**: one primary content region and one primary title per screen; a correct heading/section order that never skips levels; structure comes from semantics, visual size from styling.
- **Action vs navigation**: use the platform's real action primitive for anything that acts (submit, toggle, open) and its real navigation primitive for anything that navigates; never fake one with a styled tap target.
- **Content primitives**: use the platform's list, table, media, time/date, and disclosure (accordion, modal) primitives for those content types rather than repeated generic containers.

(On web this is semantic HTML: one `<main>` and one `<h1>`, `<button>` vs `<a href>`, `<ul>`/`<ol>`, `<table>` with headers and scope, `<figure>`, `<time>`, `<details>`/`<dialog>`, `<progress>`/`<meter>`; other platforms have their equivalents.)

**Component build type application:** *Component*: props contract first, exported the codebase's way, no layout wrapper, no navigation imports. *Screen*: include the primary content region, integrate with the platform's navigation system, and implement loading / error / empty states at top level only when the affected workflow can enter them.

---

### Phase 2: Token application

Every visual value (colour, font, size, spacing, radius, shadow, duration, easing) comes from a token in the project's styling/theme system. No raw literal that duplicates a token.

Before calling the phase complete, search the changed files for hardcoded values (raw colours, raw sizes) that duplicate a token. Any match that isn't a genuine one off constant is a violation: replace it with the matching token reference. Cross check against `DESIGN.md ## Do's and Don'ts`. Fix every violation before moving on.

---

### Phase 3: Responsive layout

Adapt the layout to the container/screen size using the platform's layout system.

- Start from the smallest size and layer up. Use the breakpoints/size classes in `DESIGN.md ## Responsive Behavior` if specified.
- Path A images at multiple widths: use the layout changes extracted in A0.
- Minimum touch target for any interactive element: about 44 by 44 (points/px); reach it with padding without changing the visual size.
- Keep body text readable (about 16px equivalent) at every size.
- Prefer the platform's layout primitives (grid, stack, flex) over manual margins; constrain the content container's width and center it.
- Constrain long form text line length (about 60 to 75 characters); never let it stretch full width on large screens.

---

### Phase 4: States and motion

Define visible and accessible states for the behavior a control or surface can
actually enter. Do not invent unsupported states or force loading, error, or
empty-state UI onto a static component that cannot reach them.

- **Default**: the normal state, styled with project tokens.
- **Hover** (where a pointer exists): provide a clear affordance without
  relying on hover as the only way to reveal essential information.
- **Focus visible**: show a clear keyboard/assistive focus indicator.
- **Active / pressed**: distinguish activation where the platform supports it.
- **Disabled**: show and expose the state when an action is unavailable.
- **Loading**: show progress for an asynchronous action or data operation,
  and announce it through the platform's status mechanism when appropriate.
- **Error**: show actionable feedback when validation or an operation fails;
  associate field errors with their controls through the accessibility API.
- **Empty**: provide an informative empty or no-results state for a
  data-bearing collection or query surface when it has no content.

Motion uses the project's tokens and platform conventions. Respect reduced
motion preferences and minimise or remove non-essential motion when enabled.

### Phase 5: Accessibility (platform native)

Not an end of build checklist; it is built into every decision in Phases 1 to 4. Review and enforce here, checking every theme the product supports, including light and dark where available.

**This section and `checklist.md` do different jobs.** This is the reference for HOW to build it; `checklist.md` is the pass/fail gate you work through before reporting, and it owns the thresholds (contrast ratios, touch target sizes, focus indicator). Read them there rather than restating them here.

Build accessibility with the platform's own semantic primitives and accessibility API. The requirements are the same on every platform; the mechanics are the platform's (on web that is ARIA over semantic HTML; mobile toolkits expose the same ideas through their own accessibility properties):

- **Operable without a pointer.** Every interactive element is reachable and operable by keyboard (web/desktop) or the platform's assistive navigation (mobile), in reading order. Composite widgets (tabs, menus, dialogs, accordions, listboxes) follow the platform's accessibility guidance for that pattern. Opening an overlay moves focus into it and returns focus to the trigger on close; offer a skip to content affordance where the platform has one.
- **Name, role, state.** Prefer native accessible primitives; supplement with the accessibility API only to fill gaps: an accessible name for a control with no visible label (an icon only button), a description for hint/error text, the expanded/selected/checked/disabled state of a control, and live announcements for dynamic updates at the right urgency (alert for errors, status for non urgent). Hide decorative elements from assistive tech.
- **Images and media.** A meaningful image carries a description of its content and purpose; a decorative one is hidden from assistive tech; a complex visual gets a longer description nearby.
- **Content hidden but announced.** Expose content to assistive tech that is not shown visually using the platform's visually hidden mechanism, never one that also hides it from assistive tech.
- **Screen metadata and direction.** Set the platform's per screen metadata (language, a unique descriptive title/label), and support right to left layouts using the platform's direction aware layout, not hardcoded left/right.

---

### Phase 6: Audit your own work before you report (the enforcement)

The build is not done until you have checked it. This step catches a build that quietly fell back to bare minimum.

- **Audit against the product-fit bar** and the affected `DESIGN.md` rules: the screen or component serves its intended task, hierarchy and actions are clear, applicable states are handled, the result is accessible and responsive, and material visual targets are respected. A focused form or component, intentional negative space, and deliberate low-chrome styling are valid when they serve the product. Fix actual usability, consistency, accessibility, and rendering defects rather than adding page furniture.
- **Look at it, if you can.** Render it and actually look, on whatever the platform gives you (a browser or screenshot on web, a simulator/preview on mobile), at a couple of representative sizes. Fix any visual defect you see: a stray unstyled bar, broken spacing, a blank half screen, a collapsed element. This is the only reliable catch for a render defect the code did not reveal.
- **Report the audit.** State what you checked, and if you rendered it, what you saw and fixed.

---

## Report

Return the Completion Report using the shared structure in `HANDOFF.md`. State the actual UI surfaces and behavior delivered, relevant source paths, checks that were actually run, what was rendered and inspected, and any remaining limitation. For material UI outcomes, identify the baseline evidence and approved Design Proposal revision, reference the final implementation evidence package, compare the observed result against the approved composition, and report material deviations or unverified routes/states/viewports. Keep functional acceptance, visual acceptance, and Business Owner approval distinct. Mention invented content/assets or unresolved assumptions that need owner review. Do not assume a repository-level `docs/conventions.md`, slash command, or test workflow exists; use only the project's actual instructions and capabilities.

---
