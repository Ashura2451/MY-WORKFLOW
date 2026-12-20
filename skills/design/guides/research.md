# Design research and composition guide

Use this guide for material UI work. The human-mediated design pathway in
`HANDOFF.md` defines role authority and evidence transport. The Planner owns
product-level creative research and the task-specific proposal unless the
Business Owner explicitly delegates that decision. The Executor verifies
repository facts, design-system compatibility, implementation feasibility,
and technical references that could change the safe implementation. It must
not silently replace an owner-approved creative direction.

## Goal and proportionality

Research must resolve a real product or design decision. For a material
greenfield interface or redesign, the Planner examines the supplied product
context and, for existing software, the Executor's Design Evidence Packet.
For a small correction, use focused inspection of the affected screen,
component, tokens, and interaction/accessibility patterns. Backend-only work
does not need this capability.

An existing `DESIGN.md` is evidence of an established design contract, not
automatic proof that it is current or suitable. Inspect its substance and
compare it with the current approved product direction and actual interface.

## Composition target

For a material redesign, new business website, brand-defining surface, or
composition-heavy screen, establish an original, inspectable composition
before substantial production implementation. The Planner's Design Proposal
should provide a usable image/frame of the intended interface composition when
available, otherwise an annotated layout, wireframe, or equivalent
specification. It must communicate hierarchy, major regions, alignment/grid,
content density, image/copy proportions, typography, whitespace, primary
action, navigation, responsive transformation, and relevant interaction
states.

An image file or palette alone is not a composition target. A standalone image
asset, mood board, crop, inspiration image, or color swatch may inform visual
direction, but does not by itself establish the intended interface's hierarchy,
major regions, content/image relationships, density, primary action, or
responsive behavior. A screenshot or frame qualifies as the composition
target only when it depicts the intended interface at the scope being designed
and makes those relationships inspectable; identify it as the target in the
Design Proposal. A separate image asset must be positioned and given context
by that composition, not substituted for it. Owner approval of a consequential
new direction remains a separate decision from the existence of the visual
artifact.

A mood board, adjective list, reference URL list, palette, asset collection,
or generic `DESIGN.md` alone is not a composition. Use only as many targets
as needed to make material design decisions reviewable; do not mock every
route or state when representative compositions and a coverage inventory
suffice. A small correction or isolated component needs no separate full-page
design package.

## Motion and advanced interaction decision

When timing, transitions, gestures, interactive data, or spatial effects
materially affect the product, evaluate their purpose independently: task
comprehension, spatial continuity, responsive feedback, storytelling, or
brand expression. Compare with a restrained or static baseline. Advanced
GSAP/WebGL/3D/physics techniques are possibilities, not defaults or signals
of quality. Examine device support, loading and rendering cost, content and
input accessibility, interruption, lifecycle cleanup, and maintainability.

For consequential motion, propose an inspectable temporal artifact when
possible: a short working prototype, animation/video, state storyboard, or
annotated sequence specifying trigger, timing, sequencing, final state,
interruption behavior, and reduced-motion or no-animation outcome. A still
image cannot establish the timing of an effect. Label storyboards as
illustrative, and never present them as observed implementation behavior.
An existing approved static composition does not silently authorize a new
material motion strategy.

## Research sequence

1. Resolve the consuming project root and relevant scope.
2. Inspect the repository's product context, actual routes/screens,
   components, styling/theme system, content, and current behavior.
3. Read the Design Evidence Packet when supplied; check its source revision,
   environment, screenshot/route/state mapping, data safety, and limitations.
4. Read and assess any existing `DESIGN.md`, including older or owner-authored
   variants. Judge validity from meaningful product context, visual direction,
   composition/usage guidance, and token-source information, not from one
   mandatory heading or schema.
5. Read the approved Design Proposal and Business Owner decision when the
   material direction is not already approved or explicitly delegated.
6. Use Planner-supplied references and rationale as the product-level creative
   basis. Verify specific technical claims, compatibility, platform behavior,
   or token conflicts that could change implementation. Do not repeat research
   merely to create a second URL list.
7. Only when the Business Owner explicitly delegates creative direction to
   the Executor may the Executor prepare a new creative proposal. In that case,
   research relevant professional products and design systems when accessible;
   record each source actually inspected, what it teaches, what is adopted or
   rejected, and why it fits. Compare materially different approaches when
   consequential. Planner unavailability alone is not delegation or
   approval; without an existing approval or explicit delegation, report the
   blocker and do not begin substantial production implementation.
8. Treat connected design tools as optional capabilities. Use a design MCP
   only when it is available and relevant to the authorized source; never
   require a particular tool or claim inaccessible content was inspected.
9. Check the proposal against product users, domain content, existing behavior,
   platform conventions, responsive needs, accessibility, security/privacy,
   and project truth. Escalate a genuine consequential conflict instead of
   silently changing the approved design.
10. Implement using existing project tokens and platform-native mechanisms.
    The approved task-specific composition governs the surfaces and visual
    relationships it covers. An older `DESIGN.md` continues to govern
    non-conflicting durable rules; update it only if the approved direction
    creates a durable shared contract.
11. After implementation, inspect the actual runtime UI when available and
    compare it with the baseline and approved composition. Record unavailable
    captures or unobserved states instead of claiming visual acceptance.

## Output

For material creative direction, the Planner proposal records the product
outcome, affected users/surfaces, evidence reviewed, professional references
actually inspected, findings adopted/rejected, selected direction, material
alternatives and tradeoffs, original composition targets, responsive and
state intent, behavior to preserve, proposal revision, and unresolved
assumptions.

For implementation, the Executor records technical compatibility findings,
actual source/token references, any design conflicts, actual rendered evidence,
comparison results, and unverified criteria. A lasting project
`DESIGN.md` is created or updated only when the result establishes reusable
or durable shared direction.

## Guardrails

- Do not invent branding, product claims, or token values.
- Use professional products as references for relevant design principles;
  do not clone their brand identity or copy protected work.
- Do not infer exact color, typography, spacing, or hidden states from a
  screenshot beyond what is observable. Use the project's actual token system.
- Preserve current `primary` or `accent` naming and mapping; never impose a
  universal token namespace, spacing base, breakpoint, or theme.
- Do not let stale `DESIGN.md` guidance silently defeat a newer owner-approved
  proposal. Preserve non-conflicting durable constraints and record material
  conflicts.
- Do not treat a screenshot as proof of functionality or a reference image as
  proof of the actual rendered result.
- Record what was actually researched, created, opened, and visually inspected.
- Do not force design ceremony on backend-only work or routine corrections.
