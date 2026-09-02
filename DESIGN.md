# DESIGN.md

## Summary

This repository is a portable AI engineering governance system that stays executor-neutral while providing a real engineering workflow. The design language is deliberately pragmatic and implementation-ready, emphasizing clarity, semantic structure, and maintainability over decorative treatment.

## Design references

- AIOS governance and repo truth authority
- real workflow capability packaging under `skills/`
- executor-neutral task routing and validation

## Visual direction

The product character is clear, technical, high-trust, and professional. It favors structured composition, readable typography, restrained accent use, and strong information hierarchy rather than visual noise or trend-driven decoration.

## Color system

Semantic roles should be expressed through the project styling system rather than hard-coded values. Use roles such as:

- background
- surface
- primary
- accent
- success
- warning
- danger
- text
- muted text
- border

The design system should remain legible in both light and dark contexts when relevant.

## Typography

Use a clear system stack with strong hierarchy:

- headings: bold, high contrast, tightly structured
- body: readable, neutral, low-noise typography
- labels: compact and semantically aligned
- captions: muted and secondary

The font system should remain accessible and consistent across surfaces.

## Layout and spacing

- favor clean spacing systems over arbitrary gaps
- maintain compositional rhythm through repeated spacing tokens
- prefer semantic alignment and stable grids for UI surfaces
- keep density balanced and readable for technical workflows

## Components

Core patterns include:

- cards or panels for grouped information
- tables for structured output
- forms for operator or user input
- nav or workflow rails for structured flows
- status surfaces for audits, evidence, and validation output
- empty states and error states that explain the next action

## Interaction and motion

- keep interactions clear and lightweight
- use focus states and visible state transitions
- avoid unnecessary motion
- prefer readable and direct feedback over decorative animation

## Responsive behavior

The product should remain usable across desktop and smaller screens, with content prioritization that preserves workflow clarity and information hierarchy.

## Accessibility

- maintain semantic structure and clear contrast
- ensure focus visibility
- prefer keyboard-accessible patterns
- keep state messaging readable and explicit
- support motion-sensitive or reduced-motion contexts when they apply

## Do and don't

Do:

- use semantic tokens and reusable patterns
- preserve clarity, trust, and readability
- align UI to the AIOS governance workflow and technical mission

Don't:

- invent arbitrary visual flair for the sake of decoration
- hard-code colors or spacing where tokens exist
- make the UI feel generic or ungrounded in the product purpose

## Implementation notes

- Keep token values in the styling system.
- Keep DESIGN.md as the design contract and rationale.
- Review actual runtime UI against this document before declaring completion.
