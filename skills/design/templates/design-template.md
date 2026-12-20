# DESIGN.md

## Summary

Describe the product intent, product type, target users, platform, brand constraints, UX requirements, and overall design character.

## Design references

List the project evidence and external references used to establish direction. For each reference, record:

- Reference
- What was learned
- What was adopted
- What was rejected
- Why it fits the product

## Visual direction

Summarize the brand feel, tone, and product personality.

## Layout and grid

Describe page structure, grid behavior, alignment, composition, density, and navigation patterns.

## Color system

- Semantic roles: background, surface, primary, accent, success, warning, danger, text, muted text
- Guidance on light and dark modes if relevant
- Avoid dumping raw values into the narrative; keep tokens in the styling system

## Typography

- Font families and scale
- Heading, body, label, and caption guidance
- Accessibility expectations

## Layout and spacing

- Spacing scale and rhythm
- Alignment, grouping, and composition rules
- Density expectations by surface type

## Radius, borders, and elevation

Describe corner treatment, border usage, shadow/elevation rules, and surface layering.

## Components

Describe recurring patterns such as buttons, cards, forms, tables, modals, navigation, filters, search, command surfaces, empty states, loading states, and error states.

## Interaction and motion

Document hover, focus, pressed, disabled, loading, error, and motion behavior.

## Iconography and imagery

Describe icon style, image treatment, illustration/photo guidance, and asset constraints.

## Responsive behavior

Describe mobile-first and desktop rules, breakpoints, and adaptive layouts.

## Accessibility

Document contrast, focus visibility, keyboard support, screen-reader expectations, and motion sensitivity.

## Do and don't

List concrete design rules that implementation must follow.

## Implementation notes

- Authoritative token source path(s): identify the actual project styling/theme files
- This durable design contract does not replace task-specific approved compositions or Business Owner decisions
- Keep token values in the project styling system
- Use semantic tokens instead of hard-coded color decisions
- Review runtime UI against this document before declaring completion
- Use a browser, screenshot, simulator, preview, or runtime inspection when the environment supports it
