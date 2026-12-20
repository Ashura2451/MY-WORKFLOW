# UI Source: existing

## DESIGN.md path: existing design system

Case 3: the project already has a design system. `DESIGN.md` holds art
direction and usage rules; the platform's styling/theme system holds token
values. Read both. Reuse existing values and patterns where they fit the
approved work. Do not create a second token system or invent a new visual
language without evidence.

**Token naming note:** `colors.primary` and `colors.accent` may be synonyms for the brand accent. Older systems may use `primary`; newer systems may use `accent`. Reuse the name and mapping already established by the project.

A task-specific Design Proposal and explicit Business Owner decision, when
required, are the current authority for the new visual direction. An existing
`DESIGN.md` governs durable, non-conflicting product rules. Where a newer
owner-approved proposal explicitly supersedes stale composition guidance,
follow the approved proposal and update `DESIGN.md` only when the resulting
direction is durable and shared. Preserve established behavior, accessibility,
brand constraints, and any rules not superseded.

**Build the in-scope surface within the existing system.** A screen should
be complete for its actual user task, and a component for its assigned
responsibility. Include only the content, hierarchy, actions, and states
needed for that purpose. A focused form, data table, confirmation view, or
isolated component can be the complete intended outcome. Preserve intentional
negative space. Do not add a generic hero, card grid, supporting sections,
social proof, footer, or other page furniture merely to make the surface look
fuller. Do not invent brand assets or product claims to occupy blank space.

### DS1: Read the direction and the tokens

Read `DESIGN.md` when it exists and applies to the affected product area.
Inspect the real token values from the styling/theme system it identifies for the themes the product actually supports, including light and dark where available.
The styling/theme system is authoritative for values; `DESIGN.md` is the
source of truth for durable, shared project direction except where a newer
Business Owner-approved Design Proposal explicitly governs the task-specific
composition. Preserve non-conflicting `DESIGN.md` rules. If an older
`DESIGN.md` also carries inline token values, treat the styling/theme system as
authoritative where they disagree and note the discrepancy. If the file is
missing or stale, infer repository facts from existing tokens/components and
apply the approved proposal; create or update the project contract only when
the material work justifies a durable shared agreement.

### DS2: Confirm token coverage

Detect the platform and its styling/theme system. Add a token only when a
durable reusable role is missing and the approved work needs it. Derive it
from the existing system. Do not silently overwrite a token or create a
one-off design-system expansion for an isolated value; surface a genuine
conflict in the report.

### DS3: Implement proportionately

Run the implementation phases in `ui/implementation.md` proportionately.
Phase 0 settles only the affected composition; later phases integrate and
audit the relevant behavior and states. `DESIGN.md` governs direction where
present; the platform styling/theme system governs token values.
