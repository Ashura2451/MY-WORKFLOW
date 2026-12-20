# UI Source: image

Use this route when an image is explicitly supplied as a desired visual
reference or approved composition. A screenshot captured to document the
current product baseline is evidence of existing behavior, not automatically
a design instruction. Resolve the image's purpose and authority from the
Outcome Brief and Design Proposal; ask only if that distinction materially
changes the result and cannot be inferred.

## Interpret the reference

- Preserve defining visible composition relationships when the image depicts
  the approved interface target: hierarchy, regions, alignment, typography
  character, image/copy proportions, density, whitespace, primary actions, and
  visible component treatments.
- A standalone image asset, mood board, crop, or palette is a visual input,
  not an interface composition target. It does not by itself establish where
  content belongs, the page hierarchy, primary action, or responsive layout.
  Use it within an approved/annotated composition that supplies those missing
  relationships; do not promote an asset to page-level design authority.
- Do not assume a single image reveals responsive behavior, hidden states,
  interactions, exact spacing values, font metadata, or inaccessible content.
  Mark these as unknown or derive them from product/platform evidence.
- For multiple images, determine whether they show responsive widths,
  different interface states, themes, alternatives, or unrelated surfaces.
  Do not assume images belong to one design system without evidence.
- Distinguish content and data that are part of the design from sensitive or
  real customer information. Use synthetic content in implementation and
  redact sensitive values from any evidence transported to another role.

## Use the project's real design system

Use the actual platform styling/theme system and preserve its existing token
names, mappings, spacing conventions, breakpoints, and supported themes.
A screenshot cannot establish exact token values; estimate only where needed,
then validate against the rendered product and record uncertainty.

Do not impose a universal accent instead of an established primary, a fixed
4px spacing baseline, a fixed typography size, exact hex extraction, automatic
dark mode, or any other universal recipe. Reuse existing conventions when
appropriate. Add or adjust tokens only when the approved design requires a
durable role and the evidence supports the choice.

## Design contract and implementation

Do not create or overwrite DESIGN.md automatically because an image was
supplied. Update the project design contract only when the approved change
establishes durable shared product direction. A task-specific approved
composition belongs to its Design Proposal and remains authoritative for the
surfaces it covers. Preserve non-conflicting rules from an existing contract.

If the image conflicts with existing tokens, approved brand constraints, product
behavior, accessibility, or a newer owner-approved direction, record the
specific conflict and resolve it according to authority. Do not stop for a
routine token naming difference; do not silently override a consequential
owner decision.

Before reporting, compare the actual rendered result with the approved image
and inspect the applicable responsive and interaction states when tools allow.
State exactly what was observed and what was inferred or unavailable.
