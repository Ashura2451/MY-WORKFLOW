# Scope Plan Route: greenfield

Greenfield: decompose the whole MVP from scratch, foundations first. Apply the foundations first sequencing below at Step 4 of `plan.md`, after the build approach is chosen in Step 3.

## Foundations first sequencing (a principle every build approach obeys)

No approach starts a feature slice before the ground it stands on exists (working skeleton before features). Lead with these explicit foundation features (never buried sub tasks), default order below (cheaper foundation precedes what depends on it). Stack decided + project scaffolded before `/audit` runs: `/audit` seeds root `AGENTS.md` conventions + tooling from the real project.

1. **Standards preferences**: light preferences that can't be inferred (architecture style leanings, formatting taste). Keep light; may fold into the stack feature rather than its own row. Heavy convention + tooling capture is `/audit`, after scaffold. `Needs spec: no`.
2. **Stack and architecture**: create a foundation outcome when the project
   genuinely needs a consequential stack or boundary decision. `/architect`
   may record that decision, but it is not the only place ordinary tools can
   be selected; the Executor can choose compatible implementation tools within
   approved constraints. `/develop` scaffolds the runnable skeleton and keeps
   internal steps together. Install only what the current outcome needs; do not
   create a full future stack spec or dependency inventory by ceremony.
3. **Coding standards & tooling**: two sub tasks: `/audit` (greenfield) captures conventions AND tooling choices into root `AGENTS.md` from the real scaffolded project, not guesses; then `/develop tooling` installs the chosen tooling (packages, config files, `pre-commit` hooks, CI) per what audit captured. `/audit` decides and records, never installs; `/develop` installs. `Needs spec: no`. After the stack and scaffold feature, never before.
4. **Data model**: include an explicit design outcome when the domain model,
   migration, isolation, retention, or invariants are consequential. Ordinary
   persistence may follow existing patterns inside the feature outcome.
5. **Design system / UI foundation**: use `/architect` and `DESIGN.md` when a
   shared visual direction is consequential; smaller UI work may use focused
   design research and existing conventions.
6. **Walking skeleton slice**: a thin vertical slice wired end to end (DB → API → UI) doing one trivial real thing (e.g. one record created and rendered), proving the stack is connected before feature work. Tier `Beta`; usually leans on the foundation specs, not its own. Under Tracer Bullet it merges with the first real slice (below).

Then the feature slices, ordered and phased per Step 3. Phasing column: `Foundation`, `Skeleton`, the slice/journey (e.g. `Slice 2`), or `Deferred`; Order column: integer build sequence across the whole scope.

Shape the slices exactly as the chosen approach's persona directs (`approaches/<name>.md`, already read in Step 3 of `plan.md`, whose role you have adopted). The approach changes WHAT the slices are, not just labels: every capability as its own fully built feature with `Slice 1 … Slice N` stapled on has NOT honored the approach. Follow the persona's decomposition rule, its first slice or deliverable, its real vs deferred split, and its sequencing, and let its worked example calibrate the shape.

Whatever the approach, most rows do NOT each need their own spec: the early slice rests on the foundational specs (data model, auth), and later slices usually extend a decided pattern. Still apply the invent test per row, but expect far fewer `Needs spec: yes` rows than a flat feature list; nearly every row needing one means you decomposed into full features, slice again.
