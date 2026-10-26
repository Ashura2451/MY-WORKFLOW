---
name: design
description: "Research design direction, create or update DESIGN.md, validate UI against the design system, and decide when a task materially needs visual system evidence before implementation."
---

# Design skill

The canonical `design` capability and its required Executor instructions live
in `aios_control.capabilities`. The Execution Packet names the capability and
points the Executor to the full project-local material under `.orchestra/`.
This skill is progressive-disclosure detail for compatible clients; it is not a second capability definition.

This skill establishes or verifies the project design contract for material UI work. It is intentionally portable: it resolves the consuming project's root/context first, writes or reads that project's `DESIGN.md`, and does not assume one framework, one brand, one service, or one AI executor.

## What this skill does

- Inspect the consuming project before choosing a direction.
- Determine whether a valid project-root `DESIGN.md` already exists.
- Inspect existing UI, styling, theme tokens, components, routes, and representative screens for brownfield projects.
- Identify product type, users, platform, brand constraints, and UX requirements.
- Establish the appropriate content voice and terminology from product
  evidence before substantial UI copy changes; do not impose a universal voice.
- Research multiple relevant external references when a new direction is required.
- State the decision the research must support and compare materially different
  approaches when the choice is consequential; a list of URLs is not design
  evidence.
- Compare references and synthesize a product-specific direction.
- Create or update the consuming project's `DESIGN.md` as an implementation-ready contract.
- Ensure implementation reads `DESIGN.md` before building.
- Verify runtime UI against `DESIGN.md`, not only against source code or tests.
- Preserve before/after rendered evidence for material changes when browser or
  preview access exists, and record what could not be inspected.

## Decision rules

1. If a valid project `DESIGN.md` exists, inherit it and do not invent another direction.
2. If the task is backend-only or a trivial patch, skip design ceremony.
3. If the task materially involves UI, layout, screens, or interactions, require a design check before implementation.
4. If no `DESIGN.md` exists but UI exists, inspect and extract the dominant existing system before considering external direction.
5. If no design direction exists, research credible references, choose a direction, and record it in `DESIGN.md` before major implementation begins.
6. If no `DESIGN.md` exists and the work is greenfield UI, research, establish direction, create `DESIGN.md`, then develop.
7. If an existing `DESIGN.md` is invalid or stale, update it from project evidence and record why.
8. Never overwrite an existing `DESIGN.md` blindly; preserve user-owned direction and edit only when the task requires it.
9. For substantial copy changes, inspect existing product/brand guidance and
   interface language. Infer a suitable voice when guidance is absent; ask the
   Business Owner only for a consequential decision that evidence cannot
   resolve. Do not force first-person phrasing or imitate another product.

## Required output

The design system should provide the following structure in the consuming project's `DESIGN.md`:

- Product character, target users, product type, platform, and UX requirements
- Visual direction and reference evidence
- Layout, grid, spacing, and density rules
- Typography guidance
- Semantic color roles, with raw values kept in the project styling/theme system where appropriate
- Radius, borders, elevation, and motion
- Interaction states
- Components, navigation, forms, tables, and data display patterns
- Empty, loading, and error states
- Any established content voice, terminology, or user-facing language
  conventions, when the project has them
- Responsive behavior
- Accessibility requirements
- Iconography and imagery guidance
- Design do/don't rules
- Implementation guidance that tells builders where to read tokens and how to verify the UI

## Research workflow

1. Resolve the consuming project root/context.
2. Inspect repository structure, package manifests, UI framework, styling/theme files, and representative components/screens.
3. Check for project-root `DESIGN.md`.
4. If `DESIGN.md` exists and is valid, inherit it and make implementation read it.
5. If there is existing UI but no valid `DESIGN.md`, extract the current design system from tokens/components/screens, then create or update `DESIGN.md`.
6. If a new direction is required, identify product type, users, platform, brand constraints, and UX needs before looking outward.
7. Research multiple accessible references. Suitable sources can include product references, design-system examples, and sources such as `https://styles.refero.design/`, `https://designmd.me/`, `https://open-design.ai/`, `https://www.designmd.supply/`, `https://getdesign.md/`, `https://www.aura.build/`, `https://neuform.ai/`, `https://design-md.hyperbrowser.ai/`, and `https://www.typeui.sh/`.
8. Record only sources that were actually accessible. Treat these as research/reference sources, not mandatory dependencies.
9. Compare references and record for each: reference, what was learned, what was adopted, what was rejected, and why it fits the product.
10. Synthesize a product-specific direction without cloning another product's branding.
11. Create or update `DESIGN.md`; keep token values in the real project styling/theme system when appropriate.
12. Develop only after the implementation path has read the final `DESIGN.md`.

For consequential redesigns, compare at least two materially different
directions. For a small adjustment, prefer the established product direction
and avoid manufactured alternatives. Distinguish automated accessibility or
visual-diff checks from human-level visual judgment.

## Design gate

- Existing valid `DESIGN.md` -> inherit.
- No `DESIGN.md` + existing UI -> inspect/extract existing system, or research only when extraction is insufficient.
- No `DESIGN.md` + greenfield UI -> research, establish direction, create `DESIGN.md`, then develop.
- Backend-only work or trivial UI edits -> no design research requirement.

## Review workflow

Before declaring a UI task complete, read `guides/review.md` and review:

- visual hierarchy
- typography
- spacing
- alignment
- density
- responsive behavior
- states and interactions
- accessibility
- component consistency
- content clarity, voice, terminology, and the usefulness of user-facing
  instructions and feedback
- compliance with project `DESIGN.md`
- runtime rendering quality, not just source code

Use an actual browser, screenshot, simulator, preview, or runtime inspection when the executor environment supports it.

## Design contract rule

A design contract is not a screenshot dump, a moodboard, or a random collection of hex values. It is a durable, agent-readable guide for how the UI should behave and feel, with semantic guidance that implementation can follow. A skill may refer to bundled guidance relatively, but the project design contract is always discovered from the consuming repository's root/context as `DESIGN.md`.
