# UI Source: generated

## Path B: No source, establish a product-fit direction, then build

Use this path when there is no supplied design source and no suitable existing
project design contract. Derive a direction from the product and evidence, not
from a stock layout or aesthetic recipe. The goal is a distinctive, usable
interface appropriate to its users, content, platform, and brand.

## B1: Establish a direction from evidence

Inspect product purpose, target users, existing routes/components, content
model, brand constraints, platform, accessibility needs, and any existing
visual language before choosing a direction.

- A screenshot or Figma frame is a composition source. Route to `ui/image.md`
  or `ui/mcp.md` and preserve its defining visual relationships.
- A site or brand URL is research evidence. Inspect its rendered pages and
  available styles, then adopt only what fits this product. Do not clone its
  identity or assume its contrast and accessibility are adequate.
- An existing `DESIGN.md` is a candidate contract. Validate it against the
  current product and real token source before adopting it.
- A described mood or style is steering, not a layout or composition brief.
- With no direction supplied, research relevant references, compare materially
  different approaches, and recommend a product-fit direction. Ask the owner
  only when a consequential brand or product preference cannot be inferred.

For meaningful greenfield UI or material redesign, follow the design pathway
in `HANDOFF.md`. The Planner develops the task-specific creative proposal unless
the Business Owner explicitly delegates that decision. A consequential new
visual direction requires approval of its identified proposal revision before
substantial production implementation, unless already approved or delegated.
For a material redesign or composition-heavy screen, the inspectable target
may be an approved frame depicting the intended interface, annotated layout,
lightweight prototype, or wireframe. It should show the defining hierarchy,
major regions, image/copy relationships, density, spacing, primary action,
and responsive changes. A standalone image asset, mood board, or palette is a
visual reference, not a composition target; use it within an inspectable
interface composition. Abstract adjectives or a generic `DESIGN.md` alone do
not define composition. Small corrections and isolated components do not need
a separate prototype.

## B2: Derive a coherent system, not a stock recipe

Derive the visual language from product evidence and the chosen direction.
Distinctiveness should come from meaningful composition and visual choices,
not decoration added to make a template look different.

**Composition and identity.** Decide the page grid, hierarchy, density, image
and typography relationships, visual anchors, and rhythm from the content
and user task. Preserve established identity and intentional negative space.

**Colour and contrast.** Derive semantic color roles from the brand, product
context, and references. Choose as many accents and neutral steps as the UI
actually needs. Calculate WCAG contrast for meaningful text and controls in
every supported theme: at least 4.5:1 for normal text, 3:1 for large text,
and 3:1 for control boundaries or focus indicators when needed to identify
a control. Fix failing pairs before implementation.

**Typography.** Choose typefaces, sizes, weights, and line lengths for the
product's character, language, platform, and reading conditions. A system
font can be the deliberate choice. Keep a coherent hierarchy without
imposing an arbitrary font count or modular ratio.

**Spacing and layout.** Use consistent spacing and grid conventions, but
derive steps, breakpoints, and density from content and platform. Do not force
every layout onto a fixed 4px/8px rhythm or generic centered container.
Data-heavy screens should retain the density their users need.

**Shape, elevation, and motion.** Use radii, borders, shadows, and motion
only where they support hierarchy, affordance, and direction. Flat, sharp,
or low-motion interfaces can be intentional. Respect platform conventions
and reduced-motion preferences. Do not impose a fixed number of token steps.

**Verify.** Check semantic token coverage, contrast, responsive behavior, and
consistency against the composition target. Put reusable values in the real
styling/theme system, not scattered literals or a duplicate token list.

## B3: Record durable design direction when justified

Create or update the consuming project's `DESIGN.md` only when the direction
will govern reusable components, multiple screens, a material redesign, or
another durable product-level decision within the approved scope. For an
isolated component or one-off screen that does not establish a reusable system,
do not create a project-wide document merely to complete this workflow. Record
its product-fit direction in the task context and use the existing styling/
theme system for token values.

When a durable contract is justified, write `DESIGN.md` as art direction, not
a dump of raw token values. Describe product character, users and context,
reference evidence, composition patterns, component/usage rules, responsive
and accessibility direction, and point to the authoritative styling/theme
files for actual token values. Do not overwrite an existing design direction
blindly; change only what evidence and the approved task require.

## B4: Implement and inspect

Build to the selected product-fit direction and scoped UI implementation
phases. Keep each component or screen complete for its responsibility. Do not
invent a logo, claims, testimonials, social proof, content sections, cards,
or a footer simply to fill space. Relevant states are required; irrelevant
page furniture is not. Render and inspect material UI at relevant viewports
and states where the environment supports it. Record any unavailable visual
review instead of claiming it passed.
