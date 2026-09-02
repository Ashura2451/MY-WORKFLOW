---
name: design
description: "Research design direction, create or update DESIGN.md, validate UI against the design system, and decide when a task materially needs visual system evidence before implementation."
---

# Design skill

This skill establishes a research-driven design direction for UI work and keeps the design system in an implementation-ready contract. It is intentionally portable: it does not assume one framework, one brand, or one AI executor.

## What this skill does

- Check whether the project already has a valid DESIGN.md or visual system.
- Research suitable reference sources when no design direction exists.
- Create or update DESIGN.md in a way that is implementation-ready, not a moodboard.
- Convert design intent into semantic tokens and component guidance.
- Gate substantial UI work behind an explicit design review.
- Verify that the runtime UI aligns with the design contract and not only with passing tests.

## Decision rules

1. If a valid DESIGN.md exists, inherit it and do not invent another direction.
2. If the task is backend-only or a trivial patch, skip design ceremony.
3. If the task materially involves UI, layout, screens, or interactions, require a design check before implementation.
4. If no design direction exists, research credible references, choose a direction, and record it in DESIGN.md before major implementation begins.
5. If a UI change lands after implementation, review runtime appearance against the contract and update DESIGN.md only when the project direction genuinely changes.

## Required output

The design system should provide the following structure, either in a project DESIGN.md or in the skill's generated artifact:

- Summary and product intent
- Design sources or references
- Visual direction and product character
- Semantic color roles
- Typography and scale
- Spacing, density, and layout system
- Components and interaction states
- Responsive rules
- Accessibility requirements
- Implementation guidance and do/don't rules

## Research workflow

- Prefer real references that are accessible and suitable to the product context.
- Use the existing UI or design system if present.
- If no current direction exists, gather evidence from multiple reputable references and synthesize a workable direction.
- Keep the design contract implementation-ready: values belong in the styling system, while the design narrative and decisions belong in DESIGN.md.

## Review workflow

Before declaring a UI task complete, review:

- visual hierarchy
- typography and spacing
- alignment and density
- state transitions and interactions
- responsiveness
- accessibility
- consistency against DESIGN.md
- runtime rendering quality, not just source code

## Design contract rule

A design contract is not a screenshot dump or a moodboard. It is a durable, agent-readable guide for how the UI should behave and feel, with semantic guidance that implementation can follow.
