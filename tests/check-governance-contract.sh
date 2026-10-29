#!/bin/sh
set -eu

root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)

require_text() {
    if ! grep -Fq "$2" "$1"; then
        printf 'Missing required governance contract text in %s: %s\n' "$1" "$2" >&2
        exit 1
    fi
}

reject_text() {
    if grep -Fq "$2" "$1"; then
        printf 'Contradictory governance contract text in %s: %s\n' "$1" "$2" >&2
        exit 1
    fi
}

planner="$root/PLANNER.md"
executor="$root/EXECUTOR.md"
handoff="$root/HANDOFF.md"
design="$root/skills/design/SKILL.md"
ui_guide="$root/skills/develop/ui-guide.md"
domain="$root/skills/domain-research/SKILL.md"
integration="$root/skills/integration-contracts/SKILL.md"
reliability="$root/skills/reliability-operations/SKILL.md"
ai_systems="$root/skills/ai-systems/SKILL.md"
acceptance="$root/contracts/acceptance_contract.md"
result="$root/contracts/result_contract.md"
authority="$root/governance/authority.md"
evaluation="$root/governance/evaluation.md"

require_text "$planner" 'Every planning task begins with a bounded research pass'
require_text "$planner" 'Research is decision support, not necessarily a web'
require_text "$planner" 'do not repeat research with no decision'
require_text "$planner" 'mentioning research or listing sources is not application.'
require_text "$planner" 'For a trivial task, a minimal review'
require_text "$planner" "The Planner's research uses only supplied project truth"
require_text "$planner" 'must not inspect the consumer repository'
require_text "$planner" 'Reject or'
require_text "$planner" 'keep the affected criteria incomplete.'
require_text "$planner" '## Requirements completeness and coverage challenge'
require_text "$planner" 'Reconcile `SPECIFIED` behavior'
require_text "$planner" 'Compare the verification source state'
require_text "$planner" 'Ordinary conversation is not a formal planning outcome.'
require_text "$planner" 'Do not automatically create an Execution Packet, Evidence'
require_text "$planner" 'Use the following states only for formal planning or audit interaction'
require_text "$planner" 'Label a conventional but unverified location as'
require_text "$planner" '## Installation freshness and effective instruction reconciliation'
require_text "$planner" 'proof of live model loading'
require_text "$planner" 'The normal continuation commands are business intent or `continue`.'
require_text "$planner" 'Treat an established installation as the working baseline'
require_text "$planner" 'current, unfamiliar, specialized,'
reject_text "$planner" 'researches missing domain knowledge when necessary'

require_text "$executor" '## Mandatory independent research'
require_text "$executor" "The Planner's findings are useful input, never a substitute"
require_text "$executor" 'the research pass itself is never skipped'
require_text "$executor" 'Use findings to justify implementation and design choices'
require_text "$executor" 'Treat an existing valid `DESIGN.md` as a baseline'
require_text "$executor" 'For a material redesign or new direction'
require_text "$executor" 'accessible external product references'
require_text "$executor" 'through the relevant end-to-end boundary'
require_text "$executor" 'The Planner retains authority over objective'
require_text "$executor" '## Behavior inventory before implementation'
require_text "$executor" '## Verification source integrity'
require_text "$executor" 'specified/discovered/observed reconciliation'

require_text "$design" 'it never'
require_text "$design" 'waives the research pass.'
require_text "$design" 'Small UI correction -> focused research, not full design ceremony.'
require_text "$design" 'Compare relevant references and alternatives'
reject_text "$design" 'Backend-only work or trivial UI edits -> no design research requirement.'
require_text "$ui_guide" 'the mandatory research pass or review'
reject_text "$ui_guide" 'skip Steps 1 onward.'
require_text "$root/skills/design/guides/research.md" 'a research waiver.'
require_text "$root/skills/design/guides/review.md" 'focused research pass'
reject_text "$root/skills/design/guides/review.md" \
    'Do not require design research for backend-only work or tiny UI edits.'

require_text "$domain" 'The Executor has a separate, mandatory research'
require_text "$domain" 'Planner research does not substitute for it.'
reject_text "$domain" 'Domain research is a Planner responsibility. This material helps an Executor'

for capability in "$integration" "$reliability" "$ai_systems"; do
    test -f "$capability" || {
        printf 'Missing required specialist capability: %s\n' "$capability" >&2
        exit 1
    }
    require_text "$capability" '## Procedure'
    require_text "$capability" '## Stop conditions'
done
require_text "$integration" 'idempotency'
require_text "$integration" 'out-of-order'
require_text "$reliability" 'recovery'
require_text "$reliability" 'observability'
require_text "$ai_systems" 'prompt-injection'
require_text "$ai_systems" 'evaluation'
require_text "$root/capabilities/catalog.md" 'Selected'
require_text "$root/capabilities/catalog.md" 'Resolved'
require_text "$root/capabilities/catalog.md" 'Applied'
require_text "$root/capabilities/catalog.md" 'integration-contracts'
require_text "$root/capabilities/catalog.md" 'reliability-operations'
require_text "$root/capabilities/catalog.md" 'ai-systems'
require_text "$planner" 'API, webhook, queue, event, protocol'
require_text "$executor" 'API/event/queue or'
require_text "$handoff" 'Capability resolution requirements'
require_text "$handoff" 'Capability resolution and application evidence'
require_text "$root/contracts/result_contract.md" 'Capability Resolution and Application'

for field in \
    'Planner research (findings, sources/provenance, limitations, unresolved questions):' \
    'Executor independent research (specific repository, technical, domain, and' \
    'Affected users / screens / workflows / backend operations (as applicable):' \
    'Research performed (sources/paths, observations, versions or context, limitations):' \
    'Findings applied to design/implementation decisions:' \
    'Unresolved research questions / source limitations:'; do
    require_text "$handoff" "$field"
done

require_text "$acceptance" 'A successful HTTP status, mock, build, unit-test count, or test'
require_text "$acceptance" 'For material frontend work, criteria name affected roles, routes/screens'
require_text "$acceptance" 'For backend work, derive criteria from the operation'
require_text "$acceptance" '## Coverage reconciliation'
require_text "$acceptance" 'No evidence` is not the same'
require_text "$result" 'independent investigation'
require_text "$result" 'findings affected the selected'
require_text "$result" 'keep the affected criterion'
require_text "$result" 'blocked or not verified.'
require_text "$handoff" 'Each mandatory criterion carries `PASS`, `FAIL`, `BLOCKED`, `SKIPPED`,'
require_text "$handoff" 'Provenance labels aid audit'
require_text "$acceptance" 'provenance'
require_text "$result" 'record names a stable criterion, state (`PASS`, `FAIL`, `BLOCKED`, `SKIPPED`,'
require_text "$result" 'or `NOT VERIFIED`), method'
require_text "$result" 'observed_by'
require_text "$result" 'Verification Source State'
require_text "$result" 'same-model self-review'
require_text "$handoff" 'Coverage reconciliation requirements:'
require_text "$handoff" 'Capability path status (KNOWN / EXPECTED / UNRESOLVED'
require_text "$root/contracts/task_contract.md" 'labels paths `EXPECTED` or'
require_text "$handoff" 'Verification source state (start / tested / final / working tree / environment):'
require_text "$root/governance/control_loop.md" '## Escaped-defect learning'
require_text "$root/INSTALL.md" '## Truth backup and interrupted installation recovery'

require_text "$planner" 'A technical question from the Business Owner is information to analyze'
require_text "$planner" 'Available developers, models, tools, budget, or time'
require_text "$planner" 'automatically reprioritize product milestones.'
require_text "$authority" 'The Business Owner retains'
require_text "$authority" 'strategic or business priorities.'
require_text "$evaluation" '**M — Existing design contract:**'
require_text "$evaluation" '**N — Inaccessible external references:**'
require_text "$evaluation" '**O — Backend tests without operation proof:**'
require_text "$evaluation" '**P — Unsuitable proposed implementation:**'
require_text "$evaluation" '**Q — Technical question or resource update:**'
require_text "$evaluation" '**R — Explicit strategic reprioritization:**'
require_text "$evaluation" '**S — Offline or limited tools:**'
require_text "$evaluation" '**T — Unsupported completion claim:**'
require_text "$evaluation" '## Gap register'
require_text "$evaluation" '## Coverage qualification matrix'
require_text "$evaluation" 'Q-30'

require_text "$root/README.md" 'Every task requires research, but not every task needs every skill.'
require_text "$root/README.md" 'Markdown-first operating framework'
require_text "$root/README.md" 'No Python package, database, background process'
require_text "$root/AGENTS.md" 'task requires a proportionate research pass.'
require_text "$root/INSTALL.md" '## Single installation procedure'
require_text "$root/INSTALL.md" '# BEGIN ORCHESTRA LOCAL-ONLY AI ARTIFACTS'
require_text "$root/compatibility/.github/copilot-instructions.md" 'For the detailed procedure'
require_text "$root/compatibility/.github/copilot-instructions.md" '`.orchestra/EXECUTOR.md`'
require_text "$root/compatibility/CLAUDE.md" '@.orchestra/EXECUTOR.md'
require_text "$root/compatibility/GEMINI.md" '@.orchestra/EXECUTOR.md'

printf 'Governance contract checks passed.\n'
