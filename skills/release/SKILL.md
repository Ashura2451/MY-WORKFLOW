---
name: release
description: Govern deployment and operational changes with exact release identity, environment boundaries, health checks, recovery readiness, and honest promotion evidence.
---

# Release safety capability

Code completion is not release readiness. Use the existing project deployment
procedure; never invent a provider-specific command or rollback path.

## Procedure

1. Identify the target environment, exact artifact/commit and configuration,
   current state, authorization, dependencies, data/schema compatibility,
   rollout order, safe stopping condition, and responsible recovery owner.
   Distinguish migration files included in an artifact, actual migration
   history in the target database, and the schema required by each deployed
   application version. A manifest or successful image pull is not evidence
   that migrations executed, and a command being issued is not proof that
   promotion occurred.
2. Check that the artifact is identifiable and was built from the reviewed
   source; configuration/secrets are supplied through approved paths; old and
   new versions can coexist for the planned window; and the deployment does
   not strand a schema, queue, consumer, or client on an incompatible contract.
3. Choose a proportionate release control: staged/canary rollout, feature
   flag, ordered migration, maintenance window, or direct promotion. State the
   observation window, abort signals, rollback versus roll-forward decision,
   and what data or external effects make reversal unsafe. Do not invent a
   provider-specific rollback command or claim rollback when only redeploy is
   known.
4. Run the smallest appropriate health, security, integration, and product
   checks after promotion, including the highest-risk user or system operation
   where safe. Verify monitoring/alerts or their deliberate absence for the
   change. Distinguish local, staging, and production evidence; local success
   is not staging or production verification.
5. Record `PASS`, `FAIL`, `BLOCKED`, `SKIPPED`, and `NOT VERIFIED` per required
   operational criterion, with artifact/environment identity, method, observed
   result, provenance, and post-release follow-up owner. Stop and report the
   blocker when credentials, provider state, artifact identity, compatibility,
   or recovery procedure is unavailable.
