# Decision: Existing Git capability is automatic and policy-bounded

- **Status:** Adopted as a compatibility correction
- **Date:** 2026-12-07
- **Scope:** ORCHESTRA consumer installation, update, and Executor Git behavior

## Evidence

The explicit Git activation gate was introduced in commit `8ae6bed` on
2026-09-02. Before that change, the older executable workflow did not require
an explicit consumer `## Git` block. The current Markdown source and the later
source revision `0a51a433` retained the `integration: on` gate, so the
2026-11-28 source update did not introduce the gate itself.

TradingBot has prior local checkpoint commits but its current root `AGENTS.md`
has no Git block. The previous ignored instruction bytes are not recoverable
from Git history, so no old preference can be reconstructed without inventing
it. That absence is evidence of no recorded preference, not evidence of a
prohibition. The existing installation procedure preserved the absence but the
Executor and development skill treated it as `off`, which blocked the old
low-friction local checkpoint behavior.

## Decision

Git behavior separates capability, authorization, and preference:

1. A usable Git tool plus an existing repository is capability availability.
2. An approved development assignment authorizes ordinary local inspection,
   staging of intended changes, and meaningful local checkpoints unless an
   owner or project policy explicitly prohibits Git writes.
3. `integration: off` remains a supported explicit prohibition. A legacy
   `integration: on` marker is accepted but optional; a missing block or field
   means no preference or prohibition and must not disable local behavior.
4. `branch prefix` and `commit` are optional preferences. `manual` leaves
   commits to the engineer; otherwise meaningful local checkpoints are the
   default. A malformed or contradictory policy is `unresolved` only for the
   operation it genuinely affects, not a blanket Git disablement.

No installation or update step adds activation settings. The Executor must not
infer authorization from prior commits, create a repository or branch merely
because Git is available, or use local capability to authorize remote pushes,
remote synchronization, protected-branch changes, history rewrites,
destructive cleanup, or overwriting unrelated work.

## Consequences

This restores the prior low-friction behavior for existing repositories without
reconstructing lost preferences or changing consumer files. Existing explicit
prohibitions remain effective. Consumers with no Git block do not need a
one-time activation migration; only a genuine policy conflict needs owner
resolution. Local checkpoints remain separate from consequential external or
history-changing operations.
