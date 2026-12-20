#!/bin/sh
set -eu

ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
SELF_TEST=0
case "${1-}" in
    '') ;;
    --self-test) SELF_TEST=1 ;;
    *) printf 'Usage: %s [--self-test]\n' "$0" >&2; exit 2 ;;
esac

fail() { printf 'validate_repository: %s\n' "$*" >&2; exit 1; }
require_text() {
    grep -Fq "$2" "$1" || fail "missing required text in ${1#"$ROOT"/}: $2"
}
reject_text() {
    ! grep -Fq "$2" "$1" || fail "contradictory text in ${1#"$ROOT"/}: $2"
}

check_core_policy() {
    grep -Fq '## Proactive product-gap discovery' "$1" &&
        grep -Fq '## Verification and real user journeys' "$1" &&
        grep -Fq 'If a required capability' "$1"
}

check_skill() {
    file=$1
    test "$(sed -n '1p' "$file")" = '---' || fail "skill lacks opening frontmatter: $file"
    closing=$(awk 'NR > 1 && /^---$/ { print NR; exit }' "$file")
    test -n "$closing" || fail "skill lacks closing frontmatter: $file"
    name=$(awk 'NR < 20 && /^name:[[:space:]]*/ { sub(/^name:[[:space:]]*/, ""); gsub(/^"|"$/, ""); print; exit }' "$file")
    desc=$(awk 'NR < 20 && /^description:[[:space:]]*/ { sub(/^description:[[:space:]]*/, ""); print; exit }' "$file")
    test -n "$name" || fail "skill name missing: $file"
    test -n "$desc" || fail "skill description missing: $file"
    case "$name" in *[!a-z0-9-]*|--*|*-*-) fail "invalid skill name: $file";; esac
    case "$name" in *--*) fail "consecutive hyphens in skill name: $file";; esac
    test "${#name}" -le 64 || fail "skill name exceeds 64 characters: $file"
    test "${#desc}" -le 1024 || fail "skill description exceeds 1024 characters: $file"
    test "$(wc -l < "$file" | tr -d ' ')" -lt 500 || fail "skill exceeds 500 lines: $file"
    directory=$(basename "$(dirname "$file")")
    test "$name" = "$directory" || fail "skill name does not match directory: $file"
    git -C "$ROOT" ls-files --error-unmatch -- "${file#"$ROOT"/}" >/dev/null || fail "skill is not tracked: $file"
}

anchor_exists() {
    file=$1
    anchor=$2
    awk -v want="$anchor" '
        function slug(s) {
            s=tolower(s); gsub(/[^[:alnum:]]+/, "-", s)
            sub(/^-+/, "", s); sub(/-+$/, "", s); return s
        }
        /^[[:space:]]*#/ {
            s=$0; sub(/^[[:space:]]*#+[[:space:]]*/, "", s)
            sub(/[[:space:]]+#+[[:space:]]*$/, "", s)
            if (slug(s) == want) found=1
        }
        END { exit(found ? 0 : 1) }
    ' "$file"
}

check_links() {
    markdown=$1
    in_fence=0
    awk '
        /^[[:space:]]*```/ { in_fence = !in_fence; next }
        !in_fence { print }
    ' "$markdown" | grep -oE '\]\([^)]*\)' | sed 's/^](//' | sed 's/)$//' |
    while IFS= read -r target; do
        case "$target" in '<'*|'*>'*) continue ;; esac
        target=$(printf '%s' "$target" | sed 's/[[:space:]].*$//; s/^<//; s/>$//')
        case "$target" in
            ''|http://*|https://*|mailto:*|'<'*|'...'*|NNNN-*|0001-*|*'/NNNN-'*|*'/0001-'*|*'…'*) continue ;;
        esac
        case "$target" in
            \#*) file=$markdown; anchor=${target#\#} ;;
            *) file=${target%%#*}; anchor=${target#*#}; [ "$anchor" = "$target" ] && anchor='' ;;
        esac
        case "$file" in /*) continue ;; esac
        resolved=$(CDPATH= cd -- "$(dirname "$markdown")" && printf '%s/%s' "$(pwd)" "$file") || fail "cannot resolve link in $markdown: $target"
        test -e "$resolved" || fail "broken local link in ${markdown#"$ROOT"/}: $target"
        if test -n "$anchor" && test -f "$resolved"; then
            anchor_exists "$resolved" "$anchor" || fail "broken anchor in ${markdown#"$ROOT"/}: $target"
        fi
    done
}

test -z "$(git -C "$ROOT" diff --check)" || fail 'git diff --check failed'
sh "$ROOT/tests/check-governance-contract.sh"
sh "$ROOT/tests/check-install-contract.sh"

for script in "$ROOT"/scripts/*.sh "$ROOT"/tests/*.sh; do
    test -f "$script" && sh -n "$script"
done

for skill in "$ROOT"/skills/*/SKILL.md; do check_skill "$skill"; done
for markdown in $(git -C "$ROOT" ls-files '*.md'); do check_links "$ROOT/$markdown"; done

check_core_policy "$ROOT/PLANNER.md" || fail 'missing Planner product-gap and journey policy'
require_text "$ROOT/EXECUTOR.md" '## Behavior inventory and product completeness'
require_text "$ROOT/EXECUTOR.md" '## Verification and agentic testing'
require_text "$ROOT/contracts/acceptance_contract.md" '## Coverage reconciliation'
require_text "$ROOT/contracts/result_contract.md" 'source-state identity'
require_text "$ROOT/HANDOFF.md" 'Specified / discovered / observed reconciliation:'
require_text "$ROOT/HANDOFF.md" 'Verification source state: start | tested | final | working tree/diff | environment'
require_text "$ROOT/governance/control_loop.md" '## Escaped-defect learning'
require_text "$ROOT/governance/evaluation.md" '## Gap register'
require_text "$ROOT/governance/evaluation.md" '## Coverage qualification matrix'
require_text "$ROOT/governance/evaluation.md" 'Q-30'
reject_text "$ROOT/skills/develop/SKILL.md" 'Assumed spec does not block `done`'
reject_text "$ROOT/skills/scope/SKILL.md" 'assumed decision note does not block `done`'
reject_text "$ROOT/skills/test/SKILL.md" 'An `Assumed` spec does not block `done`'
for skill_doc in "$ROOT"/skills/*/SKILL.md "$ROOT"/skills/*/modes/*.md \
    "$ROOT"/skills/*/internal/*.md "$ROOT"/skills/*/flow/*.md \
    "$ROOT"/skills/*/agent-prompt.md; do
    test -f "$skill_doc" || continue
    if grep -Eiq 'does not block.*(done|accepted)|can still be.*done|feature can still be marked.*done' "$skill_doc"; then
        fail "legacy Assumed completion bypass in ${skill_doc#"$ROOT"/}"
    fi
done
test ! -e "$ROOT/.github/workflows" || fail 'GitHub Actions workflow directory is out of scope'

if test "$SELF_TEST" -eq 1; then
    tmp=$(mktemp -d "${TMPDIR:-/tmp}/orchestra-validate.XXXXXX")
    trap 'rm -rf "$tmp"' EXIT HUP INT TERM
    sed '/^## Proactive product-gap discovery$/,/^## Compare meaningful solutions$/d' \
        "$ROOT/PLANNER.md" > "$tmp/PLANNER.md"
    if check_core_policy "$tmp/PLANNER.md"; then
        fail '--self-test did not detect a missing coverage policy'
    fi
    printf 'Self-test negative fixture passed.\n'
    ORCHESTRA_GOVERNANCE_HELPER_SELF_TEST=1 sh "$ROOT/tests/check-governance-contract.sh"
fi

printf 'Repository validation passed.\n'
