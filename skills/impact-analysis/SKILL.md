---
name: impact-analysis
description: Inventory consumers and regression surfaces before changing shared components, contracts, navigation, themes, tokens, or cross-cutting behavior.
---

# Impact analysis capability

Use this capability for blast-radius discovery, not as permission to redesign
unrelated parts of the repository.

## Procedure

1. Identify the changed symbol, contract, route, token, or component and
   search for all direct and indirect consumers in the approved repository
   area.
2. Group affected surfaces by user role, route, integration, runtime state,
   and authorization context. Record inaccessible or generated consumers as
   unknown rather than assuming they are unaffected.
3. Preserve an inventory of existing behavior that must survive. For a
   replacement or redesign, verify availability, discoverability, permission,
   persistence, and failure behavior for each material consumer.
4. Use the inventory to select focused regression and runtime checks. A few
   screenshots or one passing unit test do not prove a shared change is safe.
   When the change owns document-level styling, global theme state, the shared
   shell, or routing, include direct loading and a representative in-app
   navigation/return journey so an isolated render cannot hide a broken
   cross-route experience.
5. Report inspected paths, search method, affected surfaces, unverified
   consumers, and criterion-level evidence.

## Guardrails

Keep the analysis proportional. A local private helper does not require an
application-wide campaign. Do not delete legacy consumers or change public
contracts merely because they are inconvenient to inspect.
