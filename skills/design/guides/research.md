# Design research guide

Use this guide before implementing material UI work when no design direction is present.

## Goal

Establish a suitable design direction from evidence, not guesswork.

## Research sequence

1. Check for an existing DESIGN.md or product UI.
2. If a valid design source exists, inherit it.
3. If not, evaluate relevant sources such as product references, design systems, or similar interfaces.
4. Compare layout, typography, color, spacing, density, navigation, components, interaction, motion, responsiveness, and accessibility.
5. Synthesize a product-fit direction that is practical for the repo.
6. Record the decision in DESIGN.md and implement against it.

## Output requirements

The design research must produce:

- source of truth or references used
- product character and overall visual direction
- semantic color roles
- typography scale and guidance
- spacing and density rules
- component and interaction expectations
- responsive and accessibility constraints

## Guardrails

- Do not invent arbitrary branding or token values.
- Do not treat a screenshot as the only truth; convert it into system guidance.
- Do not force design ceremony onto non-UI work.
- Keep DESIGN.md implementation-ready, not decorative.
