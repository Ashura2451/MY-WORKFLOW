# Design review guide

Use this guide after material UI implementation and during `check review` when the change affects screens, layout, components, interaction states, or visual system behavior.

## Goal

Verify that the implemented UI follows the consuming project's `DESIGN.md` and works as a polished product surface at runtime.

## Review sequence

1. Resolve the consuming project root/context.
2. Read the project `DESIGN.md`; if it is missing for substantial UI work, send the task back through design research before approving the UI.
3. Identify the changed screens, components, routes, and styling/theme files.
4. Inspect the project styling/theme system named by `DESIGN.md`; token values live there, not in the design narrative.
5. Run or preview the UI when the executor environment supports it. Use a browser, screenshot, simulator, component preview, or runtime inspection.
6. Compare the implementation against `DESIGN.md`.
7. Record findings with file and line references when the defect is in source, and with route/screen plus observed behavior when the defect is visual/runtime.

## What to inspect

- Visual hierarchy: primary actions, headings, grouping, and scan path are clear.
- Typography: scale, weights, line lengths, and labels match the contract.
- Spacing and alignment: rhythm, grid, gutters, and edge alignment are intentional.
- Density: information weight fits the product type and surface.
- Responsive behavior: mobile, tablet, and desktop layouts preserve priority and usability.
- States: hover, focus, pressed, disabled, loading, empty, error, success, and selected states are present where relevant.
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

## Guardrails

- Do not treat passing tests as sufficient for substantial UI work.
- Do not require design research for backend-only work or tiny UI edits.
- Do not clone another product's branding during review corrections.
- Do not move token values into `DESIGN.md`; keep them in the project styling/theme system.
