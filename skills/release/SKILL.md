---
name: release
description: Govern deployment and operational changes with exact release identity, environment boundaries, health checks, recovery readiness, and honest promotion evidence.
---

# Release safety capability

Code completion is not release readiness. Use the existing project deployment
procedure; never invent a provider-specific command or rollback path.

## Procedure

1. Identify the target environment, exact artifact or commit, current state,
   authorization, configuration boundary, and safe stopping condition.
2. Check that the artifact was built and identified, the target is correct,
   and rollback or recovery is known and available. A command being issued is
   not proof that promotion occurred.
3. Run the smallest appropriate health and product checks after promotion.
   Distinguish local, staging, and production evidence; do not report local
   success as staging or production verification.
4. Record PASS, FAIL, BLOCKED, SKIPPED, and NOT VERIFIED per required
   operational criterion, with environment, observed result, and provenance.
5. Stop and report the blocker when credentials, provider, deployment state,
   artifact identity, or recovery procedure is unavailable.
