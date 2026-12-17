# Design research guide

Use this guide before implementing material UI work whether or not a project
`DESIGN.md` exists. A valid design contract is a baseline to investigate, not
a research waiver.

## Goal

Establish or verify a suitable design direction from project evidence and,
for material redesigns or new directions, relevant external references when
accessible.

Research must reduce a named design decision. Do not attach a ceremonial list
of links to a solution chosen in advance.

## Composition target

For a material redesign, brand-defining screen, or outcome with an unusually
high visual bar, establish a concrete composition target before production
implementation. Prefer an approved reference or design frame. When none
exists, use research and product evidence to create a proportionate annotated
layout, lightweight prototype, or wireframe. Do not require Figma or another
particular tool, and do not create a full design package for a routine fix.

The target should make hierarchy, major regions, alignment/grid, content
density, image/copy proportions, typography, whitespace, primary action, and
responsive changes inspectable. An image file or palette alone is not a
composition target. Preserve defining relationships when implementing;
reusing the same assets does not prove fidelity.

## Research sequence

1. Resolve the consuming project root/context.
2. Inspect repository structure, package manifests, UI framework, styling/theme system, routes, and representative components/screens.
3. Check whether `DESIGN.md` exists in the project root/context.
4. If a valid `DESIGN.md` exists, assess its suitability for this objective
   and workflow; inherit it when supported by evidence and ensure
   implementation reads it.
5. If no `DESIGN.md` exists but the project has UI, inspect existing tokens, components, pages, density, states, and navigation. Extract the dominant direction before looking outward.
6. Identify product type, users, platform, brand constraints, content model, and UX requirements.
7. For a material redesign or new direction, research multiple relevant
   accessible references such as product references and design-system examples,
   including `https://styles.refero.design/`, `https://designmd.me/`,
   `https://open-design.ai/`, `https://www.designmd.supply/`,
   `https://getdesign.md/`, `https://www.aura.build/`, `https://neuform.ai/`,
   `https://design-md.hyperbrowser.ai/`, and `https://www.typeui.sh/`.
8. Do not claim a source was used unless it was actually accessible. Treat these sites as optional references, not required dependencies.
9. Compare layout, typography, color semantics, spacing, density, navigation, forms, tables, components, interaction, motion, responsive behavior, accessibility, iconography, and imagery. For a consequential redesign, compare materially different approaches and record the criteria, tradeoffs, adopted direction, rejected direction, and remaining uncertainty.
10. Synthesize a product-fit direction that is practical for the repo.
11. Create or update `DESIGN.md` with the result, keeping raw token values in the project's styling/theme system where appropriate.
12. After implementation, verify the runtime UI against `DESIGN.md`; use browser/screenshot/runtime inspection when available.

## Output requirements

The design research must produce:

- source of truth or references used
- for each researched reference: what was learned, adopted, rejected, and why it fits
- the composition target for material visual work, or why one was unnecessary/unavailable
- product character and overall visual direction
- product type, users, platform, brand constraints, and UX requirements
- semantic color roles
- typography scale and guidance
- spacing and density rules
- layout, grid, radius, border, elevation, component, navigation, form, table, state, iconography, imagery, motion, and interaction expectations
- responsive and accessibility constraints
- implementation guidance that tells developers where tokens live and how to review the UI

## Guardrails

- Do not invent arbitrary branding or token values.
- Do not clone another product's branding.
- Do not treat a screenshot as the only truth; convert it into system guidance.
- Record actual rendered or interaction evidence where available; automated
  checks do not establish visual quality by themselves.
- Do not force design ceremony onto backend-only work. Small UI corrections
  still require a focused research pass, without full design ceremony.
- Keep DESIGN.md implementation-ready, not decorative.
