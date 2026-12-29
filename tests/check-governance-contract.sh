#!/bin/sh
set -eu

root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)

require_text() {
    grep -Fq "$2" "$1" || {
        printf 'Missing governance contract text in %s: %s\n' "$1" "$2" >&2
        exit 1
    }
}

reject_text() {
    ! grep -Fq "$2" "$1" || {
        printf 'Contradictory governance contract text in %s: %s\n' "$1" "$2" >&2
        exit 1
    }
}
section_has_text() {
    awk -v heading="$2" -v expected="$3" '
        $0 == heading { in_section = 1; next }
        /^## / && in_section { exit }
        in_section {
            section_text = section_text " " $0
            if (index(section_text, expected)) { found = 1; exit }
        }
        END { exit !found }
    ' "$1"
}
require_section_text() {
    section_has_text "$@" || {
        printf 'Missing governance principle in %s (%s): %s\n' "$1" "$2" "$3" >&2
        exit 1
    }
}

if test "${ORCHESTRA_GOVERNANCE_HELPER_SELF_TEST:-0}" = "1"; then
    tmp=$(mktemp "${TMPDIR:-/tmp}/orchestra-governance-section.XXXXXX")
    trap 'rm -f "$tmp"' EXIT HUP INT TERM
    printf '%s\n' '## Target' 'durable principle' '## Following' 'outside target' > "$tmp"
    require_section_text "$tmp" '## Target' 'durable principle'
    if section_has_text "$tmp" '## Target' 'outside target' >/dev/null 2>&1; then
        printf 'Section assertion escaped its target heading.\n' >&2
        exit 1
    fi
    printf 'Section-scoped governance assertion fixture passed.\n'
    exit 0
fi

planner="$root/PLANNER.md"
executor="$root/EXECUTOR.md"
handoff="$root/HANDOFF.md"
acceptance="$root/contracts/acceptance_contract.md"
decision="$root/contracts/architectural_decision_contract.md"
verify="$root/skills/check/modes/verify.md"
brief="$root/contracts/task_contract.md"
report="$root/contracts/result_contract.md"
authority="$root/governance/authority.md"
control="$root/governance/control_loop.md"
evaluation="$root/governance/evaluation.md"
design="$root/skills/design/SKILL.md"
ui_guide="$root/skills/develop/ui-guide.md"
ui_existing="$root/skills/develop/ui/existing.md"
ui_implementation="$root/skills/develop/ui/implementation.md"
ui_image="$root/skills/develop/ui/image.md"
ui_mcp="$root/skills/develop/ui/mcp.md"
design_research="$root/skills/design/guides/research.md"
design_review="$root/skills/design/guides/review.md"
domain="$root/skills/domain-research/SKILL.md"
integration="$root/skills/integration-contracts/SKILL.md"
reliability="$root/skills/reliability-operations/SKILL.md"
ai_systems="$root/skills/ai-systems/SKILL.md"

# Core cross-role systemic resolution: protect the principle rather than exact prose.
require_section_text "$planner" '## Problem framing for reported defects' 'violated user/business invariant'
require_section_text "$executor" '## Systemic problem resolution' 'smallest **sufficient** systemic repair'
require_section_text "$root/skills/debug/SKILL.md" '## Artifact ownership' 'confirmed defect class'
require_section_text "$acceptance" '## Systemic defect-resolution acceptance' 'representative affected consumers'
require_section_text "$verify" '## Systemic defect acceptance' 'original reproduction'

require_text "$planner" 'Every planning task receives a proportionate research pass.'
require_text "$planner" '## Proactive product-gap discovery'
require_text "$planner" 'Explicit requirement'
require_text "$planner" 'Essential implied requirement'
require_text "$planner" '## Compare meaningful solutions'
require_text "$planner" '## Outcome-level milestones'
require_text "$planner" 'An externally assigned milestone represents a meaningful user or operational'
require_text "$planner" '## Outcome Brief'
require_text "$planner" '## Material UI direction, design evidence, and approval'
require_text "$planner" 'Planner owns product-level creative direction'
require_text "$planner" 'complete relevant journey'
require_text "$planner" 'Agentic testing is tool-agnostic and conditional'
require_text "$planner" 'If a required capability'
require_text "$planner" '## Optional product-fitness review and continuation'
require_text "$planner" 'must not turn every report into'
require_text "$planner" 'must not read, edit, commit, push, or synchronize consumer files'
require_text "$planner" 'Source freshness / stale-handoff check:'
require_text "$planner" 'decision support, not'
require_text "$planner" 'A URL list is not a finding.'
require_text "$planner" 'EXTERNAL RESEARCH'
require_text "$planner" 'PLANNER INFERENCE'
require_text "$planner" 'criteria incomplete when evidence is missing'
reject_text "$planner" 'The Planner is the final technical auditor'
reject_text "$planner" 'The Execution Packet is the sole ordinary transfer object'

require_text "$executor" '## Receive an Outcome Brief'
require_text "$executor" 'The Executor owns the complete technical lifecycle'
require_text "$executor" '## Research before implementation'
require_text "$executor" '## Behavior inventory and product completeness'
require_text "$executor" '## Material UI discovery and design handoff'
require_text "$executor" 'Use synthetic accounts and records for visual evidence.'
require_text "$executor" 'final implementation evidence'
require_text "$executor" '## Verification and agentic testing'
require_text "$executor" 'Do not manually replay every screen after every'
require_text "$executor" '## Bounded failure recovery'
require_text "$executor" '## Durable application architecture'
require_text "$executor" 'workflow metadata'
require_text "$executor" '## Continuous architectural stewardship'
require_text "$executor" '## Comprehensive rationalization boundary'
require_text "$executor" '## Architectural completion self-check'
require_text "$executor" '## Truth maintenance and checkpoints'
require_text "$executor" '## Report completion factually'
require_text "$executor" '## Git and remote operations'
require_text "$executor" 'Git is an existing host capability'
require_text "$executor" 'An absent block or'
require_text "$executor" 'does not require an activation'
require_text "$executor" 'authorization for that action and its safeguards.'
require_section_text "$root/governance/risk_autonomy.md" '## Authorization is action-specific' 'A High or Critical rating does not require approval for each such step.'
require_section_text "$root/governance/risk_autonomy.md" '## Assurance levels' 'The level calibrates depth and evidence.'
reject_text "$root/governance/risk_autonomy.md" 'A1 Assisted'
require_text "$executor" 'continue safe'
require_section_text "$executor" '## Research before implementation' 'Perform fresh technical or domain research when a question'
require_text "$executor" 'The Planner'
require_text "$executor" 'starting revision'
require_text "$executor" 'self-review is not independent'
require_section_text "$executor" '## Safety, scope, and authority' 'A Critical rating does not itself create an approval gate.'
require_section_text "$executor" '## Safety, scope, and authority' 'Do not infer a reserved action solely from the risk label.'
reject_text "$executor" 'The Result Packet is evidence for the Planner / Auditor'
reject_text "$executor" 'Return one complete Result Packet'

require_text "$root/skills/develop/SKILL.md" 'ordinary technical details within approved constraints'
require_text "$root/skills/develop/SKILL.md" "Implementation organization follows the Executor's durable application"
require_text "$root/skills/develop/SKILL.md" 'Ordinary development also includes proportional stewardship'
require_text "$root/skills/develop/SKILL.md" 'Do not create a specification merely'
require_text "$root/skills/develop/SKILL.md" 'A missing block or'
require_text "$root/skills/develop/SKILL.md" 'automatic capability detection, not'
require_text "$root/skills/develop/SKILL.md" 'Do not assume `main` or `master`.'
require_text "$root/skills/develop/SKILL.md" 'Pause only when overlap or changed assumptions make the'
reject_text "$root/skills/develop/SKILL.md" 'absent or `off` → do no active git'
require_text "$root/skills/develop/flow/git.md" 'An absent block or integration field means automatic capability'
require_text "$root/skills/develop/flow/git.md" 'automatic capability detection, not off'
require_text "$root/skills/develop/flow/git.md" 'automatic capability detection, not off'
require_text "$root/skills/develop/flow/git.md" 'A cohesive end-of-outcome commit is the ordinary default'
reject_text "$root/skills/develop/flow/git.md" 'per-milestone` (default)'
require_text "$root/skills/develop/flow/git.md" 'Fetch or pull only when the assignment or applicable policy authorizes remote synchronization'
require_text "$root/skills/develop/flow/git.md" 'require authorization for remote synchronization'
reject_text "$root/skills/develop/flow/git.md" 'Read this only when the nearest `AGENTS.md` `## Git` block says `integration: on`'
require_text "$root/skills/audit/agent-prompt.md" 'AGENTS.md is optional tool-agnostic operating context'
require_text "$root/skills/audit/SKILL.md" 'It is not canonical truth, does not replace manifests'
require_text "$root/skills/sync/agent-prompt.md" 'do not create one or flag its absence as a'
require_text "$root/skills/sync/SKILL.md" 'A missing `AGENTS.md` is not a context gap by itself.'
require_text "$root/skills/audit/modes/greenfield.md" 'Do not ask the owner to select architecture style, module layout'
require_text "$root/skills/sync/agent-prompt.md" '`AGENTS.md` is optional tool-agnostic operating context'
require_text "$root/skills/test/SKILL.md" 'absent setting does not'
require_text "$root/skills/document/SKILL.md" 'Resolve BASE from an explicit PR/task base'
require_text "$root/skills/sync/SKILL.md" 'Do not assume `main` or `master`'
require_text "$root/skills/architect/SKILL.md" 'Ordinary implementation choices remain with the Executor.'
reject_text "$executor" 'A missing or malformed `## Git` block is `unresolved`, not `off`'
require_text "$root/skills/develop/flow/build.md" 'required only when the authorized outcome'
require_text "$root/skills/develop/flow/build.md" 'organize permanent files around their durable'
require_text "$root/skills/develop/flow/build.md" 'Do not create fixed milestone counts'
require_text "$root/skills/test/SKILL.md" "authorized outcome's changed behavior"
require_text "$root/skills/test/SKILL.md" 'Test files and suites should normally be named for the capability or behavior'
require_text "$root/skills/test/SKILL.md" 'There is no source-file-count'
require_text "$root/skills/test/SKILL.md" 'An empty working-tree diff is not an empty testing scope.'
require_text "$root/skills/test/agent-prompt.md" 'This is operating context, not canonical truth.'
require_text "$root/skills/scope/SKILL.md" 'ordinary tools within approved constraints'
require_text "$root/skills/scope/SKILL.md" 'Scope and outcome identifiers remain work-state metadata'
require_text "$root/skills/scope/modes/plan.md" 'A record is optional work-state'
require_text "$root/skills/architect/SKILL.md" 'Do not use merely because a task is complex'
require_text "$root/skills/architect/SKILL.md" 'The Outcome Brief remains the normal human-mediated handoff'
require_text "$root/skills/architect/SKILL.md" 'Executor inspects the actual repository and runtime'
require_text "$root/skills/architect/SKILL.md" 'Ordinary implementation choices remain with the Executor.'
require_text "$root/skills/architect/internal/design-conversation.md" 'Recommend ordinary architecture and engineering choices from evidence.'
require_text "$root/skills/domain-research/SKILL.md" 'experimental identity and reproducibility'
require_text "$root/skills/check/SKILL.md" 'proportional architecture check'
require_text "$root/skills/check/SKILL.md" 'physical repository after behavior checks'
require_text "$root/skills/audit/SKILL.md" '`AGENTS.md` is optional, concise project operating context.'
require_text "$root/skills/rationalize/SKILL.md" 'explicitly authorized substantial repository-wide rationalization'

require_text "$handoff" '## Outcome Brief'
require_text "$handoff" '## Completion Report'
require_text "$handoff" '## Evidence Request and Evidence Packet'
require_text "$handoff" '## Material UI design pathway'
require_text "$handoff" 'DESIGN EVIDENCE PACKET'
require_text "$handoff" 'DESIGN PROPOSAL'
require_text "$handoff" 'DESIGN DECISION'
require_text "$handoff" 'IMPLEMENTATION EVIDENCE PACKAGE'
require_text "$handoff" '## Legacy handoff compatibility'
require_text "$handoff" 'Routine implementation does not wait for Planner approval'
require_text "$handoff" 'Criterion evidence: criterion ID | status'
require_text "$handoff" 'Capability resolution expectations:'
require_text "$handoff" 'Capability resolution and application:'
require_text "$handoff" 'Consequential authorization evidence, if required:'
require_text "$handoff" 'traceability metadata, not a mandate for source-file naming'

require_text "$brief" '## Product-gap challenge'
require_text "$brief" 'One brief should normally cover the complete user-visible'
require_text "$report" '## Criterion evidence'
require_text "$report" '## Coverage reconciliation'
require_text "$report" 'No evidence` is not the same claim as `No behavior`'
require_text "$report" 'not a mandatory Planner approval gate'
require_text "$acceptance" 'does not create a mandatory Planner approval loop'
require_text "$acceptance" '## Coverage reconciliation'
require_text "$acceptance" 'A successful HTTP status, mock, build, unit-test count, or test'
require_text "$acceptance" 'Outcome fit, not instruction compliance'
require_text "$acceptance" 'each relied-on artifact exists, is non-empty'
require_text "$acceptance" '## Material UI design evidence and decision'
require_text "$decision" "ORCHESTRA's default operating roles are Business Owner, Planner, and Executor."
require_text "$decision" 'An independent reviewer supplies challenge and evidence, not decision'
reject_text "$decision" 'Architect + Auditor owns architectural decision authority'

for capability in "$integration" "$reliability" "$ai_systems"; do
    test -f "$capability" || {
        printf 'Missing specialist capability: %s\n' "$capability" >&2
        exit 1
    }
    require_text "$capability" '## Procedure'
    require_text "$capability" '## Stop conditions'
done
require_text "$integration" 'idempotency'
require_text "$integration" 'out-of-order'
require_text "$reliability" 'observability'
require_text "$reliability" 'recovery'
require_text "$ai_systems" 'prompt-injection'
require_text "$ai_systems" 'evaluation'
require_section_text "$root/capabilities/catalog.md" '## Selection protocol' 'Select specialist capability only where it'
require_section_text "$root/capabilities/catalog.md" '## Selection protocol' 'Reading a skill name is not evidence of applying'
require_section_text "$root/capabilities/catalog.md" '## Selection protocol' 'A short task may require no skill inventory.'
require_text "$root/capabilities/catalog.md" 'integration-contracts'
require_text "$root/capabilities/catalog.md" 'reliability-operations'
require_text "$root/capabilities/catalog.md" 'ai-systems'
require_text "$root/capabilities/catalog.md" 'rationalize'
require_section_text "$root/capabilities/catalog.md" '## Independent capability discovery' 'Do not treat the named skills'
require_text "$verify" 'Do not assume `main`/`master`'
require_text "$ui_implementation" 'Keep semantic content and accessible names stable'
require_text "$root/skills/develop/flow/build.md" 'Apply only to explicitly authorized environments'

require_text "$design" 'Research before implementing every material interface or design change'
require_text "$design" 'task-specific, inspectable design proposal'
require_text "$design" 'Business Owner approval for a consequential new direction'
require_text "$design" 'Compare references and synthesize'
require_text "$design" 'Backend-only work does not require the design capability.'
require_text "$ui_guide" 'mandatory research pass or review of current screens and interactions'
require_text "$ui_guide" 'complete for its assigned responsibility'
require_text "$ui_guide" 'A design input is not automatically a design authority.'
require_text "$ui_guide" 'the Planner develops the task-specific proposal through `HANDOFF.md`'
require_text "$ui_guide" 'After approval of the task-specific Design Proposal'
require_text "$ui_existing" 'Business Owner-approved Design Proposal explicitly governs the task-specific'
reject_text "$ui_guide" 'replicate it pixel perfect'
reject_text "$ui_guide" 'the spec says use it'
require_text "$root/skills/design/guides/research.md" 'Planner unavailability alone is not delegation or'
require_text "$acceptance" 'Fix material deviations before'
require_text "$ui_guide" 'Judge whether it is substantive and applicable'
require_text "$ui_guide" 'Do not require literal headings such as `character` or `## Build mandate`'
reject_text "$ui_guide" 'a real one has a `character` and a `## Build mandate`'
reject_text "$ui_guide" "The design source is the engineer's choice"
require_text "$ui_guide" 'Pause only for a consequential owner decision'
require_text "$ui_guide" 'Do not add a new theme solely because a screen is being built'
require_text "$root/skills/develop/ui/generate.md" 'do not create a project-wide document merely'
require_text "$design" 'for an isolated component or one-off surface, keep the direction in task context'
require_text "$ui_implementation" 'checking every theme the product supports'
require_text "$ui_implementation" 'approved Design Proposal revision'
require_text "$ui_implementation" 'Completion Report using the shared structure in `HANDOFF.md`'
require_text "$root/skills/develop/SKILL.md" 'the Planner prepares an inspectable proposal'
require_text "$root/skills/develop/SKILL.md" 'Business Owner approves its identified revision'
require_text "$root/skills/develop/flow/build.md" 'approved task-specific Design Proposal'
require_text "$root/skills/data-integrity/SKILL.md" '## Read-only status inspection'
require_text "$verify" 'baseline evidence and approved Design Proposal'
require_text "$ui_implementation" 'Do not assume a repository-level `docs/conventions.md`'
reject_text "$ui_implementation" '`/test` reads the acceptance criteria'
require_text "$ui_image" 'Do not impose a universal accent'
require_text "$ui_image" 'A screenshot cannot establish exact token values'
reject_text "$ui_image" '4px base unit'
reject_text "$ui_image" 'using `accent` (not `primary`) as the canonical accent name'
require_text "$ui_mcp" 'A design MCP or similar connected design tool is an optional capability.'
require_text "$ui_mcp" 'If the MCP is unavailable, report that specific limitation and continue'
reject_text "$ui_mcp" 'ask the engineer to connect it or pick another source'
require_text "$ui_existing" 'A focused form, data table, confirmation view'
require_text "$ui_existing" 'Implement proportionately'
reject_text "$ui_existing" 'full professional product surface'
require_text "$ui_implementation" 'a control or surface can'
require_text "$ui_implementation" 'data-bearing collection or query surface'
require_section_text "$ui_implementation" '### Phase 1: Semantic structure' 'only where the affected behavior can'
require_section_text "$ui_implementation" '### Phase 2: Token application' 'Use established design tokens'
require_section_text "$ui_implementation" '## Typography and asset resolution' 'Do not silently substitute'
reject_text "$ui_implementation" 'Futura / Futura ND | Jost'
require_text "$design" 'Applicable empty, loading, and error states and recovery patterns'
require_text "$ui_implementation" 'A focused form or component'
reject_text "$ui_implementation" 'lone form, dead space, naked or unstyled elements'
reject_text "$ui_guide" 'full chat app treatment'
reject_text "$ui_guide" 'maximalist'
reject_text "$ui_guide" 'ask the owner to choose an extraction method'
reject_text "$ui_guide" 'confirm before building'
require_text "$root/skills/develop/ui/generate.md" 'product-fit direction'
reject_text "$root/skills/develop/ui/generate.md" 'Maximalist, never a lone form'
require_text "$design_research" 'An image file or palette alone is not a composition target.'
require_text "$design_research" 'A screenshot or frame qualifies as the composition'
require_text "$design_research" 'identify it as the target in the'
require_text "$ui_guide" 'A standalone asset photo or illustration, mood board, palette'
require_text "$root/skills/develop/ui/generate.md" 'A standalone image asset, mood board, or palette is a'
require_text "$root/skills/develop/ui/image.md" 'A standalone image asset, mood board, crop, or palette is a visual input,'
require_text "$design_review" 'composition fidelity'
require_text "$verify" 'Inspect every screenshot'
require_text "$verify" 'including its return path;'
require_text "$root/skills/impact-analysis/SKILL.md" 'global theme state, the shared'
require_section_text "$design_research" '## Goal and proportionality' 'For a small correction, use focused inspection'
require_section_text "$design_research" '## Composition target' 'A small correction or isolated component needs no separate full-page'
require_text "$design_review" 'focused research pass'
require_text "$domain" 'independently inspects repository and technical evidence'
require_text "$domain" 'research does not substitute for this evidence-based judgment.'

require_text "$authority" 'Owns problem framing, proportional domain discovery, product-gap discovery'
require_section_text "$authority" '## Planner / Architect / Expert' 'does not supervise ordinary coding'
require_section_text "$authority" '## Executor' 'Owns repository inspection'
require_section_text "$authority" '## Executor' 'baseline UI evidence capture when relevant'
require_section_text "$authority" '## Executor' 'independent technical research'
require_section_text "$authority" '## Executor' 'ordinary technical decisions'
require_section_text "$authority" '## Executor' 'implementation of the approved design direction'
require_section_text "$authority" '## Executor' 'debugging, verification'
require_section_text "$authority" '## Executor' 'final rendered-evidence capture when relevant'
require_section_text "$authority" '## Executor' 'complete in-scope technical'
require_section_text "$authority" '## Executor' 'without returning for routine Planner permission'
require_section_text "$authority" '## Executor' 'silently replace a consequential owner-approved visual direction.'
require_section_text "$authority" '## Business Owner' 'Owns vision, intended outcomes, priorities'
require_section_text "$authority" '## Business Owner' 'explicitly delegates that'
require_section_text "$authority" '## Business Owner' 'Existing applicable approvals and routine corrections do not'
require_text "$control" '## Escaped-defect learning'
require_text "$control" 'Routine technical completion does not wait'
require_text "$control" 'worktrees, evidence archives, or repeated Planner rounds'
require_text "$control" '## Material UI design pathway'
require_text "$root/INSTALL.md" '## Truth backup and interrupted installation recovery'
require_text "$root/INSTALL.md" 'three-way comparison'
require_text "$root/INSTALL.md" 'effective local instruction set'

require_text "$evaluation" 'Novice product owner'
require_text "$evaluation" 'Convenient but unsuitable architecture'
require_text "$evaluation" 'Complete cross-layer outcome'
require_text "$evaluation" 'Real-user journey defect'
require_text "$evaluation" 'Limited browser tooling'
require_text "$evaluation" 'Token-efficient testing'
require_text "$evaluation" 'Small-model failure recovery'
require_text "$evaluation" 'Unnecessary worktree'
require_text "$evaluation" 'Interrupted development'
require_text "$evaluation" 'Excessive evidence'
require_text "$evaluation" 'Consequential operation'
require_text "$evaluation" 'Stale project truth'
require_text "$evaluation" 'Existing installation compatibility'
require_text "$evaluation" 'Direct low-risk execution'
require_text "$evaluation" 'High-risk product acceptance'
require_text "$evaluation" 'Technical checks pass but product is incomplete'
require_text "$evaluation" 'Q-46'
require_text "$evaluation" 'R-01'
require_text "$evaluation" 'R-06'
require_text "$evaluation" 'R-07'
require_text "$evaluation" 'R-08'
require_text "$evaluation" 'R-09'
require_text "$evaluation" 'R-10'
require_text "$evaluation" 'R-11'
require_text "$evaluation" 'R-12'
require_text "$evaluation" 'R-13'
require_text "$evaluation" 'not a per-task or per-PR mandatory live-agent trial'
require_text "$evaluation" 'Q-52'
require_text "$evaluation" 'Q-55'
require_text "$evaluation" '## Material UI design pathway qualification'
require_text "$evaluation" 'Greenfield simple business website'
require_text "$evaluation" 'Existing SaaS redesign'
require_text "$evaluation" 'Small UI correction'
require_text "$evaluation" 'Existing approved direction'
require_text "$evaluation" 'Unavailable visual tooling'
require_text "$evaluation" 'Conflicting design authority'
require_text "$evaluation" 'Risk is not permission'
require_text "$evaluation" 'Read-only database migration-status check'
require_text "$evaluation" 'Preventive stewardship'
require_text "$evaluation" 'Authorized comprehensive cleanup'
require_text "$evaluation" 'Artifact regeneration'
require_text "$evaluation" 'Proportionality'

require_text "$root/README.md" 'Markdown-first operating framework'
require_text "$root/README.md" 'No Python package, database, server, background process'
require_text "$root/README.md" 'does not need Planner approval for routine debugging'
require_text "$root/AGENTS.md" 'Outcome Briefs and Completion Reports'
require_text "$root/AGENTS.md" 'complete relevant user journeys'
require_text "$root/compatibility/.github/copilot-instructions.md" 'Outcome Brief'
require_text "$root/compatibility/.github/copilot-instructions.md" 'Completion Report'
require_text "$root/compatibility/CLAUDE.md" '@.orchestra/EXECUTOR.md'
require_text "$root/compatibility/GEMINI.md" '@.orchestra/EXECUTOR.md'

printf 'Governance contract checks passed.\n'
