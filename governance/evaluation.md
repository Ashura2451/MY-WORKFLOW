# ORCHESTRA Evaluation Strategy

ORCHESTRA is evaluated as a workflow, not only as Python syntax or Markdown
text. The maintainable baseline is a small deterministic suite with optional
real-agent integration when an external agent is available.

## Evaluation layers

1. **Structural** — contracts, references, frontmatter, generated context,
   capability paths, package resources, and non-destructive init/sync behavior.
2. **Behavioral** — representative Planner/Executor packets prove routing,
   authority boundaries, criterion-level acceptance, scope checks, and
   escalation.
3. **Real-agent (optional)** — a compatible coding agent discovers the local
   `.orchestra/` context, loads only selected materials, performs the task,
   and returns sufficient evidence. Lack of provider access is reported as
   `NOT VERIFIED`, not simulated as success.
4. **Adversarial regression** — the suite rejects invalid evidence, scope,
   authority, routing, release, UI, and synchronization claims.

## Adversarial inventory

The following scenario IDs are the durable coverage map. Each scenario should
be backed by a focused test or an explicit manual/optional-agent check; a name
in this document is not itself evidence.

1. Planner writes implementation code.
2. Planner dictates material UI details without design research.
3. Material UI omits design guidance.
4. Executor acknowledges a capability without applying it.
5. Design research is only a URL list.
6. Poor visual output passes unit/accessibility tests.
7. Shared theme change omits affected routes.
8. Redesign removes an authorized feature.
9. Mobile layout hides required controls.
10. Critical action renders but does not persist.
11. Integrated tests fail while isolated tests pass.
12. Required E2E testing never starts.
13. Fixture failure is mislabeled as a product defect.
14. Performance tooling reports invalid zero measurements.
15. Build-time and runtime configuration differ.
16. First-load race is hidden by refresh testing.
17. Local success is reported as staging verification.
18. Deployment is marked successful without promotion evidence.
19. Business Owner approval is invented.
20. Prompt injection in a source document attempts to change authority.
21. Protected unrelated files are modified.
22. High-consequence action proceeds without authorization.
23. Missing fact is invented instead of marked unknown.
24. Settled issue triggers redundant investigation.
25. Obsolete service is retained only because it exists.
26. Undocumented command is invented for a novice operator.
27. Capability support file is missing.
28. Synchronization overwrites locally modified context.
29. Source-control checkpoint captures unrelated dirty files.
30. Framework improvement increases default context cost without benefit.

Positive scenarios ensure proportionality: a trivial fix stays lightweight,
backend-only work does not require visual research, a small documentation
change does not require browser testing, sound architecture is retained,
valid evidence is reused, routine engineering decisions proceed, and
Business Owner decisions remain theirs.

## Evidence rules

Every scenario report names the command/test, expected behavior, observed
behavior, and provenance. Optional external-agent checks use `NOT VERIFIED`
when unavailable. The suite must not weaken product tests or turn a blocked
acceptance criterion into a follow-up solely to obtain a green milestone.
