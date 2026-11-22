# Scope Mode: replan

## Replan (the living rhythm, run after a feature or phase ships)

The default cadence, not rare: run each time a feature or phase lands, keeping the scope matching reality and queueing the next slice. Reconciles in place, never spawns a new file; coarse and surgical (reconcile cells, append rows, don't rewrite the file).

1. Read the whole scope again (single file, or `index.md` + epics; the workspace's in a monorepo) and the code/specs for what just shipped.
2. Reconcile what shipped: mark completed features `done` only from evidence;
   tick nothing unconfirmed; leave rows `/develop`/`/sync` already advanced.
   An unresolved consequential assumption remains visible as decision debt until
   the appropriate authority resolves it; do not require `/architect` by name.
2a. Surface assumed decisions in the readout and report: for each feature with
an `Assumed` record, list it as unresolved decision debt, identify the affected
acceptance or risk, and name the appropriate authorized decision owner. Do not
automatically route it to `/architect`; do not reconcile it to full acceptance
until the consequential decision is resolved or explicitly accepted by the
proper authority.
3. Enroll needs surfaced during the build: read shipped features' local
   decision/context records when present; a follow-up (e.g. "add rate
   limiting") not yet a scope row becomes a new `planned` outcome with intent,
   tier, and a decision-record flag only when consequential.
4. Reprioritize / reorder: sequence `Order` again, adjust `Phasing` for work not yet built; foundations stay first; work dropped from scope → `dropped`. If the project's risk profile has clearly shifted (e.g. payments or auth were added), recommend the `**Workflow:**` default again via the plan Step 5b panel; otherwise leave it.
5. Queue the next outcome: which feature(s) are next (lowest `Order` planned
rows), and whether each can go directly to `/develop` or needs a consequential
decision record first.
6. Report via the completion block (mode: replan): marked done, enrolled from spec follow-up items, reordered/dropped, next step.
