---
name: design
description: "Research and establish appropriate visual and temporal design direction, inspectable compositions, interaction behavior, accessibility and product-fit acceptance. Maintain DESIGN.md only when durable shared guidance is justified."
---

# Design skill

This file is the canonical `design` capability. The Outcome Brief may name the
capability and point the Executor to the full project-local material under
`.orchestra/`. This skill is progressive-disclosure guidance, not a second
capability definition or a code-routed implementation.

This skill establishes or verifies the applicable design authority for
material UI work, including task-specific compositions and consequential
motion behavior. It is portable and does not assume one framework, brand,
service, AI executor, or mandatory `DESIGN.md` artifact.

## What this skill does

- Inspect the consuming project before choosing a direction.
- Determine whether a valid project-root `DESIGN.md` already exists.
- Inspect existing UI, styling, theme tokens, components, routes, and representative screens for brownfield projects.
- Identify product type, users, platform, brand constraints, and UX requirements.
- Identify whether timing, gestures, transitions, animations, spatial effects,
  and interaction feedback materially define the product experience. If they
  do, establish inspectable **temporal** direction as well as static layouts.
- Establish the appropriate content voice and terminology from product
  evidence before substantial UI copy changes; do not impose a universal voice.
- Research before implementing every material interface or design change; an
  existing `DESIGN.md` is a baseline to investigate, not a waiver.
- Research relevant external references for material redesigns or new
  directions when sources are accessible.
- State the decision the research must support and compare materially different
  approaches when the choice is consequential; a list of URLs is not design
  evidence.
- Compare references and synthesize a product-specific direction.
- Prepare or refine a task-specific, inspectable design proposal for material new visual direction; the Planner owns this creative proposal unless the Business Owner has explicitly delegated it.
- Create or update the consuming project's `DESIGN.md` only when the approved direction establishes durable shared product guidance; it is not a substitute for a task-specific composition or approval record.
- Ensure implementation reads the approved proposal and any applicable `DESIGN.md` before building.
- Verify runtime UI and material interaction behavior against the approved
  task-specific direction and applicable durable design rules, not merely
  against `DESIGN.md`, source code, or tests.
- Preserve before/after rendered evidence for material changes when browser or
  preview access exists, and record what could not be inspected.

## Decision rules

1. If a valid project `DESIGN.md` exists, inspect its fit for the affected
   product, users, workflow, and current interface; inherit it when evidence
   supports it, but do not treat it as a substitute for research.
2. Backend-only work does not require the design capability. Small UI
   corrections avoid full design ceremony but still require a focused research
   pass under the Executor's general research obligation.
3. If the task materially involves UI, layout, screens, or interactions,
   research the decision and require a design check before implementation.
4. If no `DESIGN.md` exists but UI exists, inspect and extract the current
   design system from tokens/components/screens and research the affected
   workflow before deciding whether to create or update `DESIGN.md`.
5. If no design direction exists, research credible references and develop a
   task-specific Design Proposal with inspectable compositions for material
   work. Obtain Business Owner approval for a consequential new direction
   before substantial implementation, unless that decision was explicitly
   delegated. Update `DESIGN.md` only when the direction is durable and shared.
6. If no `DESIGN.md` exists and the work is greenfield UI, research and establish a product-fit direction. Create `DESIGN.md` when the work establishes reusable direction or a durable product-level contract; for an isolated component or one-off surface, keep the direction in task context and proceed without a project-wide document.
7. If an existing `DESIGN.md` is invalid or stale, update it from project evidence and record why.
8. Never overwrite an existing `DESIGN.md` blindly; preserve user-owned direction and edit only when the task requires it.
9. For substantial copy changes, inspect existing product/brand guidance and
   interface language. Infer a suitable voice when guidance is absent; ask the
   Business Owner only for a consequential decision that evidence cannot
   resolve. Do not force first-person phrasing or imitate another product.

## Required output

For material new visual direction, the task-specific Design Proposal must
identify its evidence and sources, findings applied, original inspectable
compositions, major hierarchy and content/image relationships, responsive
transformations, relevant states, accessibility intent, behavior to preserve,
open assumptions, and proposal revision. The Business Owner's decision must
identify that revision and approved scope when approval is required. Visual
artifacts are attached only when actually created; otherwise provide an
annotated layout or wireframe and state the tooling limitation.

A persistent `DESIGN.md` is a separate, optional shared contract. When justified,
it should provide the following structure in the consuming project's file:

- Product character, target users, product type, platform, and UX requirements
- Visual direction and reference evidence
- Layout, grid, spacing, and density rules
- Typography guidance
- Semantic color roles, with raw values kept in the project styling/theme system where appropriate
- Radius, borders, elevation, and motion
- Interaction states
- Components, navigation, forms, tables, and data display patterns
- Applicable empty, loading, and error states and recovery patterns
- Any established content voice, terminology, or user-facing language
  conventions, when the project has them
- Responsive behavior
- Accessibility requirements
- Iconography and imagery guidance
- Design do/don't rules
- Implementation guidance that tells builders where to read tokens and how to verify the UI

## Research workflow

1. Resolve the consuming project root/context.
2. Inspect repository structure, package manifests, UI framework, styling/theme
   files, routes, representative components/screens, and current behavior.
3. Check for project-root `DESIGN.md` and assess whether it fits the affected
   users, product, platform, and workflow.
4. Identify product type, users, platform, brand constraints, content model, and UX requirements.
5. For every material UI task, research the design decision before
   implementation. For a small correction, focus on the current screen,
   relevant components and rules, and interaction/accessibility patterns.
6. For a material redesign or new interface direction, research multiple
   relevant external references when accessible, such as product references
   and design-system examples. Sources may include:
   `https://styles.refero.design/`, `https://designmd.me/`,
   `https://open-design.ai/`, `https://www.designmd.supply/`,
   `https://getdesign.md/`, `https://www.aura.build/`, `https://neuform.ai/`,
   `https://design-md.hyperbrowser.ai/`, and `https://www.typeui.sh/`.
7. Do not claim a source was used unless it was actually accessible. Treat
   these as reference sources, not mandatory dependencies. Planner
   unavailability alone does not transfer creative authority to the Executor;
   require explicit Business Owner delegation or report the consequential
   design-direction blocker.
8. Compare relevant references and alternatives; record what was learned,
   adopted, or rejected and why it fits the product.
9. Synthesize a product-specific direction without cloning another product's branding.
10. Create or update `DESIGN.md` only when evidence and authorized scope
    justify a durable shared contract; it does not replace an approved
    task-specific composition. Keep token values in the real project
    styling/theme system where appropriate.
11. For a consequential new direction, confirm the Business Owner's approval
    of the proposal revision or explicit delegation before substantial
    implementation. Develop from that approved proposal and applicable design
    contract; do not let stale design guidance silently override it.

For consequential redesigns, compare at least two materially different
directions. For a small adjustment, prefer the established product direction
and avoid manufactured alternatives. Distinguish automated accessibility or
visual-diff checks from human-level visual judgment.

## Design gate

- Every material UI/design task -> research before implementation and explain
  how findings informed the chosen design.
- Existing valid `DESIGN.md` -> investigate and inherit when suitable; it never
  waives the research pass.
- No `DESIGN.md` + existing UI -> inspect the current system and workflow,
  research the decision, and create/update the contract only when justified.
- No `DESIGN.md` + greenfield UI -> research and establish direction; create a
  project-level `DESIGN.md` only when the scope establishes reusable or durable
  product direction.
- Backend-only work -> no design research requirement.
- Small UI correction -> focused research, not full design ceremony.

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
