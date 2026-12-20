# Design review guide

Use this guide after material UI implementation and during `check review` when the change affects screens, layout, components, interaction states, or visual system behavior.

## Goal

Verify the implemented interface against the approved task-specific design
and applicable project guidance, including `DESIGN.md` when present, and
observe actual product behavior at runtime.

## Review sequence

1. Resolve the consuming project root/context.
2. Read the Design Evidence Packet, approved Design Proposal revision, and
   Business Owner decision when applicable. Read `DESIGN.md` when present,
   assess its fit against current product truth, and preserve non-conflicting
   durable rules. A newer owner-approved proposal governs the task-specific
   composition where it explicitly supersedes stale guidance; do not silently
   allow an outdated file to override it. If required research or approval is
   missing for a consequential new direction, keep that criterion unaccepted.
3. Identify the changed screens, components, routes, and styling/theme files.
4. Inspect the project styling/theme system named by `DESIGN.md`; token values live there, not in the design narrative.
5. Run or preview the UI when the executor environment supports it. Use a browser, screenshot, simulator, component preview, or runtime inspection.
6. For material UI outcomes, capture and inspect the actual running interface
   at comparable affected roles, routes, states, and viewports. Compare against
   the initial baseline and the approved Design Proposal/composition, not only
   `DESIGN.md`. Inspect hierarchy, region placement, scale, image crop,
   text/image proportions, whitespace, density, alignment, responsive
   transformation, and the user journey. Reusing reference assets or matching
   tokens does not establish composition fidelity.
7. Review visible copy on the affected surfaces and relevant interaction
   states for clarity, natural phrasing, consistent terminology, appropriate
   actions, and useful feedback. For an application-wide polish or content
   remediation objective, inventory and review the full frontend surface rather
   than only changed files.
8. Record findings with file and line references when the defect is in source,
   and with route/screen plus observed behavior when the defect is visual,
   runtime, or content-related.

## What to inspect

- Composition fidelity: defining relationships in the approved target are preserved; the result is not merely a reuse of its assets or color palette.
- Visual hierarchy: primary actions, headings, grouping, and scan path are clear.
- Typography: scale, weights, line lengths, and labels match the contract.
- Spacing and alignment: rhythm, grid, gutters, and edge alignment are intentional.
- Density: information weight fits the product type and surface.
- Responsive behavior: mobile, tablet, and desktop layouts preserve priority and usability.
- Temporal fidelity: where motion is material, compare actual triggers,
  timing, continuity, interrupted/repeated actions, and reduced-motion
  behavior with the approved prototype or annotated sequence. A screenshot
  cannot verify this.
- States: hover, focus, pressed, disabled, loading, empty, error, success, and selected states are present where relevant.
- Content: navigation, headings, actions, forms, instructions, status and
  feedback messages are coherent, intentional, natural, accessible, and
  appropriate to the product and its users.
- Accessibility: contrast, focus visibility, keyboard access, names, roles, labels, reduced motion, and touch targets are adequate.
- Component consistency: reused patterns match existing components and do not introduce one-off styling.
- `DESIGN.md` compliance: implementation follows the design do/don't rules and uses the documented token source.
- Runtime appearance: rendered UI is not blank, broken, overlapped, clipped, unstyled, or visibly inconsistent.

## Evidence

When review finds a UI issue, capture:

- Route, screen, component, or file
- Relevant `DESIGN.md` rule
- Observed behavior
- Expected behavior
- Suggested fix

For material changes, return the final implementation evidence package (a
coherent directory or archive as appropriate) with comparable viewport/state
captures, route/state inventory, source revision, environment, and data-safety
notes when the runtime can be rendered. Identify deviations from the approved
proposal and the baseline. Correct material deviations before acceptance or
identify the explicit owner decision that accepts a bounded deviation without
compromising behavior or protected invariants. State whether the review was
directly observed, Planner self-review, independently reviewed, reported by
the Executor, or unavailable. A screenshot that was captured but not
inspected is not visual acceptance.

## Guardrails

- Do not treat passing tests as sufficient for substantial UI work.
- Do not require the design capability for backend-only work. Tiny UI edits
  still require a focused research pass, without full design ceremony.
- Do not clone another product's branding during review corrections.
- Do not force first-person voice; follow the product's evidence-based content
  direction and preserve precise domain terminology.
- Do not remove legitimate system states or expert-facing technical details;
  correct accidental leakage while retaining useful diagnostics on appropriate
  technical surfaces.
- Do not move token values into `DESIGN.md`; keep them in the project styling/theme system.
