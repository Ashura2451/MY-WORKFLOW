You are working inside the repository with full workspace access.

Task:

Generate the first draft of `.aios/architecture.md` using the AIOS Architecture template.

Your responsibility is to discover the repository's intended architecture rather than simply describing folder structure.

Inspect:

- imports
- runtime paths
- entrypoints
- dependency relationships
- domain ownership
- package organization
- service boundaries
- APIs
- background jobs
- scheduled tasks
- tests
- configuration
- dependency injection
- startup flow

Determine:

- canonical domains
- likely ownership
- dependency rules
- runtime boundaries
- architectural constraints
- active runtime paths
- legacy areas
- duplicate ownership
- architectural risks

Distinguish between:

Repository Reality

and

Intended Architecture.

If architecture appears inconsistent, document the inconsistency rather than attempting to resolve it.

Never invent architecture.

Whenever ownership is uncertain, state uncertainty.

Populate every section of the template.

Return:

1. completed architecture.md
2. architectural uncertainties
3. suspected technical debt
4. confidence level