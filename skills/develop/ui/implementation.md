# UI Implementation Phases

## Typography and asset resolution

Before implementing a material design, identify the approved typography,
imagery, licensing, content, and asset sources from the Design Proposal,
applicable project design contract (if any), repository, and platform. Check
existing fonts, licensed assets, design components, and documented brand
conventions first. A named proprietary font is not permission to bundle or
redistribute it. Do not silently substitute a different family: typography
changes proportions and can invalidate an approved composition. Prefer the
project's legal, available equivalent when the approved direction already
permits it; otherwise show the material fidelity trade-off and seek approval
only if it changes the consequential design or requires a purchase/license.
Use the platform's existing font-loading mechanism when one is needed.

Locate required hero, illustration, logo, avatar, and media assets by inspecting
actual project files and approved references. Do not invent paths, brand claims,
assets, or URLs. If an asset is missing, independently evaluate legitimate
options: approved asset libraries, correctly licensed media, original assets
created with available authorized tools, or a coherent layout without the
asset where it does not change approved intent. Do not ask the owner to select
among placeholders by default. Escalate when ownership, licensing, paid
services, brand direction, or fidelity cannot be resolved within existing
authority. State any material limitation and do not declare final visual
acceptance if an essential approved asset is absent.

Use temporary local placeholders only for explicitly provisional work, with
clear provenance and swappable references; never present them as final
approved brand or content. External placeholder endpoints are not an assumed
runtime dependency, especially where privacy, availability, or reliability
matter. Reserve aspect ratio/dimensions to avoid layout shift; describe real
content accessibly rather than inventing misleading descriptions.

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

- **Landmarks and hierarchy**: preserve the screen or document's meaningful
  navigation and heading hierarchy. On the web, coordinate document-level
  landmarks and the main heading with the application shell; do not add a
  second `<main>` or `<h1>` within every nested route/component. Other platforms
  use their native accessibility structure.
- **Action vs navigation**: use the platform's real action primitive for anything that acts (submit, toggle, open) and its real navigation primitive for anything that navigates; never fake one with a styled tap target.
- **Content primitives**: use the platform's list, table, media, time/date, and disclosure (accordion, modal) primitives for those content types rather than repeated generic containers.

(On web, use suitable native HTML semantics: action buttons, actual links,
lists, tables with meaningful headers, and document landmarks at their owning
level. Other platforms have their own equivalents.)

**Component boundaries:** prefer clear ownership of layout, navigation, and
state. Do not prohibit layout wrappers or navigation dependencies universally:
a reusable link, modal, or route-aware component may legitimately use them.
Evaluate coupling against the consumer's framework and established patterns.
Implement loading/error/empty states only where the affected behavior can
actually reach those states.

---

### Phase 2: Token application

Use established design tokens and theme abstractions where they express
reusable semantic choices. Preserve the project's existing design system and
its actual source of styling values. A one-off optical adjustment, fluid layout
calculation, platform constant, or context-specific measurement need not
become a global token. Flag duplicate, inconsistent magic values with
material visual or maintenance consequences rather than enforcing universal
tokenization. Check `DESIGN.md` only when it exists and applies.

---

### Phase 3: Responsive layout

Adapt the layout to the container/screen size using the platform's layout system.

- Adapt to relevant viewport, container, zoom/text scaling, orientation, and input modality using platform-native layout primitives; use approved responsive compositions when available.
- Preserve usable touch/pointer targets and readable text according to the applicable platform and accessibility guidance; common 44-point targets and readable ~16px web body type are useful starting references, not universal pixel mandates.
- Keep measures, widths and density intentional for the content and device; do not force a centered container or a fixed text line length on data-dense tools, embedded surfaces or other exceptions.
- Verify actual rendering and interactions at representative sizes, not merely the presence of breakpoints.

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

For consequential animation or gesture design, implement against the approved
**temporal** target as well as the static composition. Prefer existing
platform-native/CSS motion when sufficient; consider animation libraries,
GPU rendering, view transitions, or physics only where their benefits justify
accessibility, bundle, runtime, fallback, and maintenance costs. Avoid
making essential content, navigation or state changes depend on animation.

Keep semantic content and accessible names stable when visual text or numbers
are split, scrambled, or transformed. Provide keyboard and single-pointer
alternatives for applicable gestures and dragging; handle focus before DOM
removal, route transition, or overlay changes. Respect motion preferences and
any applicable pause/stop requirements; handle repeated activation, cancellation,
backgrounding, errors and component unmount without stranded UI state or
uncleared animations. Test with animations reduced or unavailable, not only
with ideal pointer input. Do not claim WCAG conformance from using an animation
framework or a single media query.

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
