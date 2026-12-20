#!/bin/sh
set -eu

root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
install="$root/INSTALL.md"
readme="$root/README.md"

require_text() {
    if ! grep -Fq "$2" "$1"; then
        printf 'Missing required installation contract text: %s\n' "$2" >&2
        exit 1
    fi
}

reject_text() {
    if grep -Fq "$2" "$1"; then
        printf 'Unexpected installation contract text: %s\n' "$2" >&2
        exit 1
    fi
}

require_text "$install" '## Single installation procedure'
require_text "$install" 'Resolve the requested ref to a full immutable commit SHA'
require_text "$install" 'resolved full'
require_text "$install" 'no second setup procedure is needed'
require_text "$install" '## Truth backup and interrupted installation recovery'
require_text "$install" '## Git capability and migration'
require_text "$install" 'Git is an existing host capability'
require_text "$install" 'An approved Executor assignment may use the'
require_text "$install" 'treat the absence as `off`'
require_text "$install" 'Do not infer authorization from prior commits or metadata'
require_text "$install" 'do not generate a Git activation field'
reject_text "$install" 'record legacy authorization as `unresolved`'
reject_text "$install" 'The owner must explicitly choose `on` or `off`'
require_text "$install" 'leave current files in place'
require_text "$install" 'owner-controlled backup'
require_text "$install" 'three-way comparison'
require_text "$install" 'effective local instruction set'
require_text "$install" 'replace or retire only confirmed'
require_text "$install" 'Markdown link does'
require_text "$install" 'Compare discoverable skill directories by skill `name`'
require_text "$install" 'no known active legacy conflict remains'
require_text "$install" 'If `.aios/` does not exist, create it'
require_text "$install" 'preserve every existing file byte-for-byte'
require_text "$install" 'add only any of those required files that are missing'
require_text "$install" 'UNINITIALIZED TEMPLATE'
require_text "$install" 'leave it unchanged and report the exact conflict'
require_text "$install" 'do not remove it from the index'
require_text "$install" 'git ls-files --full-name --'
require_text "$install" 'Copy the complete `skills/` tree'
require_text "$install" 'Do not copy `PLANNER.md`'
require_text "$install" 'recognize'
require_text "$install" 'an existing equivalent rule anywhere in `.gitignore`'
require_text "$install" 'Preserve custom exact rules in the block'
require_text "$install" 'whether ORCHESTRA or another provider created it'
require_text "$install" 'These local AI instructions and setup are intentionally not distributed'
require_text "$install" 'Do not ignore all of `.github/`, every'
require_text "$readme" 'follow [INSTALL.md](INSTALL.md) once'
require_text "$readme" 'Fresh templates are scaffolding, not evidence'
require_text "$root/ORCHESTRA-GUIDE.md" 'regardless of'
require_text "$root/ORCHESTRA-GUIDE.md" 'an ignore rule does not protect an'
require_text "$root/compatibility/AGENTS.md" '.orchestra/EXECUTOR.md'
require_text "$root/compatibility/AGENTS.md" 'A missing setting is'
require_text "$root/compatibility/AGENTS.md" 'not disabled'
reject_text "$root/compatibility/AGENTS.md" 'Missing or malformed `## Git` configuration is unresolved'
reject_text "$root/compatibility/AGENTS.md" '.orchestra/AGENTS.md'

if grep -Fq '## Greenfield truth scaffolding' "$install"; then
    printf 'Greenfield scaffolding must remain part of the primary procedure.\n' >&2
    exit 1
fi

for template in vision architecture repo_truth; do
    file="$root/templates/$template.md"
    test -f "$file"
    require_text "$file" 'UNINITIALIZED TEMPLATE'
    git -C "$root" ls-files --error-unmatch -- "templates/$template.md" >/dev/null
    if git -C "$root" check-ignore -q -- "templates/$template.md"; then
        printf 'Canonical framework template unexpectedly ignored: %s\n' "$template" >&2
        exit 1
    fi
done

for required in EXECUTOR.md HANDOFF.md; do
    test -f "$root/$required"
    git -C "$root" ls-files --error-unmatch -- "$required" >/dev/null
done
test -d "$root/contracts"
test -d "$root/governance"
test -d "$root/skills"

for source in INSTALL.md README.md AGENTS.md templates/vision.md \
    templates/architecture.md templates/repo_truth.md skills/audit/SKILL.md \
    compatibility/AGENTS.md compatibility/CLAUDE.md \
    compatibility/GEMINI.md compatibility/.github/copilot-instructions.md; do
    test -s "$root/$source"
    git -C "$root" ls-files --error-unmatch -- "$source" >/dev/null
    if git -C "$root" check-ignore -q -- "$source"; then
        printf 'Canonical framework source unexpectedly ignored: %s\n' "$source" >&2
        exit 1
    fi
done

for source_dir in contracts governance; do
    source_count=0
    for source in "$root/$source_dir"/*; do
        test -f "$source"
        relative=${source#"$root"/}
        git -C "$root" ls-files --error-unmatch -- "$relative" >/dev/null
        if git -C "$root" check-ignore -q -- "$relative"; then
            printf 'Canonical framework source unexpectedly ignored: %s\n' "$relative" >&2
            exit 1
        fi
        source_count=$((source_count + 1))
    done
    test "$source_count" -gt 0
done

git -C "$root" ls-files --error-unmatch -- tests/check-install-contract.sh >/dev/null

skill_count=0
for skill in "$root"/skills/*/SKILL.md; do
    test -f "$skill"
    test "$(sed -n '1p' "$skill")" = '---'
    source=${skill#"$root"/}
    git -C "$root" ls-files --error-unmatch -- "$source" >/dev/null
    if git -C "$root" check-ignore -q -- "$source"; then
        printf 'Canonical framework skill unexpectedly ignored: %s\n' "$source" >&2
        exit 1
    fi
    skill_count=$((skill_count + 1))
done
test "$skill_count" -gt 0

tmp=$(mktemp -d "${TMPDIR:-/tmp}/orchestra-install-contract.XXXXXX")
cleanup() {
    rm -rf "$tmp"
}
trap cleanup EXIT
trap 'exit 1' HUP INT TERM

# A legacy consumer can have current managed files while its mixed root
# entrypoint still points to removed framework context. File equality alone
# must not be treated as a complete migration.
legacy_fixture="$tmp/legacy-entrypoint"
mkdir -p "$legacy_fixture/.orchestra"
cat > "$legacy_fixture/AGENTS.md" <<'EOF'
# ORCHESTRA Executor entrypoint
Read `.orchestra/EXECUTOR.md` before implementation.

# Project-owned instructions
Keep the production database out of scope.

<!-- ORCHESTRA:BEGIN -->
Read `.orchestra/AGENTS.md` for the local ORCHESTRA Executor context.
<!-- ORCHESTRA:END -->
EOF
printf 'current executor context\n' > "$legacy_fixture/.orchestra/EXECUTOR.md"
if ! grep -Fq '.orchestra/AGENTS.md' "$legacy_fixture/AGENTS.md"; then
    printf 'Legacy-upgrade fixture lost its active stale reference.\n' >&2
    exit 1
fi
if test -e "$legacy_fixture/.orchestra/AGENTS.md"; then
    printf 'Legacy-upgrade fixture must model a removed managed context path.\n' >&2
    exit 1
fi
if ! grep -Fq 'Keep the production database out of scope.' "$legacy_fixture/AGENTS.md"; then
    printf 'Legacy-upgrade fixture lost project-specific instruction content.\n' >&2
    exit 1
fi
awk '
    $0 == "<!-- ORCHESTRA:BEGIN -->" { legacy = 1; next }
    legacy && $0 == "<!-- ORCHESTRA:END -->" { legacy = 0; next }
    !legacy { print }
    END { if (legacy) exit 1 }
' "$legacy_fixture/AGENTS.md" > "$legacy_fixture/AGENTS.reconciled.md"
if grep -Fq '.orchestra/AGENTS.md' "$legacy_fixture/AGENTS.reconciled.md"; then
    printf 'Legacy-upgrade reconciliation fixture retained a stale active reference.\n' >&2
    exit 1
fi
for preserved in '.orchestra/EXECUTOR.md' 'Keep the production database out of scope.'; do
    if ! grep -Fq "$preserved" "$legacy_fixture/AGENTS.reconciled.md"; then
        printf 'Legacy-upgrade reconciliation fixture lost required content: %s\n' "$preserved" >&2
        exit 1
    fi
done

# These are framework-source policies, not the consumer installation block.
for rule in '.aios/' '.orchestra/'; do
    count=$(grep -Fxc "$rule" "$root/.gitignore" || true)
    test "$count" -eq 1
done
if grep -Fq '# BEGIN ORCHESTRA LOCAL-ONLY AI ARTIFACTS' "$root/.gitignore"; then
    printf 'Consumer ignore block must not be copied into the framework root ignore file.\n' >&2
    exit 1
fi

# Root AGENTS.md is framework project context. All other listed destinations
# are consumer installation paths and must not be tracked in this checkout.
tracked=$(git -C "$root" ls-files --full-name -- .aios/ .orchestra/ \
    .agent/ .agents/ .claude/ .cursor/ .codex/ .windsurf/ .roo/ \
    .clinerules/ .cline/rules/ .continue/ .opencode/ .gemini/ \
    .qwen/QWEN.local.md .kiro/steering/ \
    .github/copilot-instructions.md .github/instructions/ \
    .github/prompts/ .github/agents/ .github/skills/ CLAUDE.md \
    CLAUDE.local.md GEMINI.md QWEN.md .cursorrules .windsurfrules \
    .aider.conf.yml .aiderignore .roomodes)
if test -n "$tracked"; then
    printf 'Consumer-local AI artifacts must not be tracked in the framework checkout:\n%s\n' "$tracked" >&2
    exit 1
fi
git -C "$root" ls-files --error-unmatch -- AGENTS.md >/dev/null

policy="$tmp/policy.gitignore"
awk '
    /^[[:space:]]*```gitignore$/ && !found { found = 1; in_fence = 1; next }
    found && in_fence && /^[[:space:]]*```$/ { closed = 1; in_fence = 0; next }
    in_fence { sub(/^   /, ""); print }
    END { if (!found || !closed) exit 1 }
' "$install" > "$policy"
grep '^/' "$policy" > "$tmp/policy-rules"

for marker in '# BEGIN ORCHESTRA LOCAL-ONLY AI ARTIFACTS' \
    '# END ORCHESTRA LOCAL-ONLY AI ARTIFACTS'; do
    count=$(grep -Fxc "$marker" "$policy" || true)
    test "$count" -eq 1
done

for rule in \
    '/.aios/' '/.orchestra/' \
    '/AGENTS.md' '/CLAUDE.md' '/CLAUDE.local.md' '/GEMINI.md' '/QWEN.md' \
    '/.agent/' '/.agents/' '/.claude/' '/.cursor/' '/.codex/' \
    '/.windsurf/' '/.roo/' '/.clinerules/' '/.cline/rules/' \
    '/.continue/' '/.opencode/' '/.gemini/' '/.qwen/QWEN.local.md' \
    '/.kiro/steering/' \
    '/.cursorrules' '/.windsurfrules' '/.aider.conf.yml' \
    '/.aiderignore' '/.roomodes' \
    '/.github/copilot-instructions.md' '/.github/instructions/' \
    '/.github/prompts/' '/.github/agents/' '/.github/skills/'; do
    if ! grep -Fqx "$rule" "$tmp/policy-rules"; then
        printf 'Required consumer ignore rule missing: %s\n' "$rule" >&2
        exit 1
    fi
done

git -C "$tmp" init -q
gitignore="$tmp/.gitignore"
cat > "$gitignore" <<'EOF'
# Existing consumer rules must survive installation.
/build/
*.cache
.aios/
.orchestra/
# BEGIN ORCHESTRA LOCAL-ONLY AI ARTIFACTS
# Previous consumer block with a local-only customization.
/.legacy-agent-context/
/.personal-agent-notes/
# END ORCHESTRA LOCAL-ONLY AI ARTIFACTS
EOF

apply_policy() {
    awk '
        $0 == "# BEGIN ORCHESTRA LOCAL-ONLY AI ARTIFACTS" { inside = 1; next }
        inside && $0 == "# END ORCHESTRA LOCAL-ONLY AI ARTIFACTS" { inside = 0; next }
        inside { if ($0 ~ /^\//) print; next }
        !inside { next }
        END { if (inside) exit 1 }
    ' "$gitignore" > "$tmp/old-block"
    awk '
        $0 == "# BEGIN ORCHESTRA LOCAL-ONLY AI ARTIFACTS" { inside = 1; next }
        inside && $0 == "# END ORCHESTRA LOCAL-ONLY AI ARTIFACTS" { inside = 0; next }
        !inside { print }
        END { if (inside) exit 1 }
    ' "$gitignore" > "$tmp/preserved"

    : > "$tmp/custom-rules"
    while IFS= read -r line || test -n "$line"; do
        if ! grep -Fqx "$line" "$tmp/policy-rules"; then
            printf '%s\n' "$line" >> "$tmp/custom-rules"
        fi
    done < "$tmp/old-block"

    cp "$tmp/preserved" "$gitignore"
    cat "$tmp/preserved" > "$tmp/next"
    if test -s "$tmp/preserved" &&
        test "$(tail -c 1 "$tmp/preserved" | wc -l | tr -d ' ')" -eq 0; then
        printf '\n' >> "$tmp/next"
    fi

    while IFS= read -r line || test -n "$line"; do
        case "$line" in
            '# END ORCHESTRA LOCAL-ONLY AI ARTIFACTS')
                cat "$tmp/custom-rules" >> "$tmp/next"
                printf '%s\n' "$line" >> "$tmp/next"
                ;;
            /*)
                probe=${line#/}
                case "$probe" in
                    */) probe="${probe}__orchestra_probe__" ;;
                esac
                if ! git -C "$tmp" check-ignore -q --no-index -- "$probe"; then
                    printf '%s\n' "$line" >> "$tmp/next"
                fi
                ;;
            *)
                printf '%s\n' "$line" >> "$tmp/next"
                ;;
        esac
    done < "$policy"
    mv "$tmp/next" "$gitignore"
}

apply_policy
cp "$gitignore" "$tmp/migrated-once"
apply_policy
if ! cmp -s "$tmp/migrated-once" "$gitignore"; then
    diff -u "$tmp/migrated-once" "$gitignore" >&2 || true
    exit 1
fi
for existing in '/build/' '*.cache' '.aios/' '.orchestra/' \
    '/.legacy-agent-context/' '/.personal-agent-notes/'; do
    if ! grep -Fqx "$existing" "$gitignore"; then
        printf 'Existing ignore rule was not preserved: %s\n' "$existing" >&2
        exit 1
    fi
done
for marker in '# BEGIN ORCHESTRA LOCAL-ONLY AI ARTIFACTS' \
    '# END ORCHESTRA LOCAL-ONLY AI ARTIFACTS'; do
    count=$(grep -Fxc "$marker" "$gitignore" || true)
    test "$count" -eq 1
done

# A fresh consumer has no legacy policy block or AI rules to rely on.
cat > "$gitignore" <<'EOF'
# Existing consumer rules must survive installation.
/build/
*.cache
EOF
apply_policy
cp "$gitignore" "$tmp/fresh-once"
apply_policy
if ! cmp -s "$tmp/fresh-once" "$gitignore"; then
    diff -u "$tmp/fresh-once" "$gitignore" >&2 || true
    exit 1
fi
for existing in '/build/' '*.cache'; do
    grep -Fqx "$existing" "$gitignore"
done

for marker in '# BEGIN ORCHESTRA LOCAL-ONLY AI ARTIFACTS' \
    '# END ORCHESTRA LOCAL-ONLY AI ARTIFACTS'; do
    count=$(grep -Fxc "$marker" "$gitignore" || true)
    test "$count" -eq 1
done

# Create a representative file for every rule extracted from INSTALL.md.
while IFS= read -r rule; do
    path=${rule#/}
    case "$path" in
        */) probe="${path}__orchestra_probe__" ;;
        *) probe="$path" ;;
    esac
    parent=$(dirname "$tmp/$probe")
    mkdir -p "$parent"
    printf 'fixture\n' > "$tmp/$probe"
    if ! git -C "$tmp" check-ignore -q -- "$probe"; then
        printf 'Policy rule does not ignore its fixture: %s (%s)\n' "$probe" "$rule" >&2
        exit 1
    fi
done < "$tmp/policy-rules"

for path in \
    .github/workflows/ci.yml \
    .github/ISSUE_TEMPLATE/bug_report.md \
    .github/PULL_REQUEST_TEMPLATE.md \
    .github/PULL_REQUEST_TEMPLATE/default.md \
    .github/CODEOWNERS \
    README.md CONTRIBUTING.md \
    src/main.py tests/test_main.py migrations/001.sql \
    docs/product.md package.json pyproject.toml application.yaml \
    .qwen/settings.json .kiro/specs/requirements.md \
    .vscode/settings.json .product/config.json; do
    mkdir -p "$tmp/$(dirname "$path")"
    printf 'project fixture\n' > "$tmp/$path"
    if git -C "$tmp" check-ignore -q -- "$path"; then
        printf 'Normal project file unexpectedly ignored: %s\n' "$path" >&2
        exit 1
    fi
done

for path in build/output.bin app/state.cache; do
    if ! git -C "$tmp" check-ignore -q -- "$path"; then
        printf 'Existing consumer ignore rule was not preserved: %s\n' "$path" >&2
        exit 1
    fi
done

untracked=.agent/__orchestra_probe__
if git -C "$tmp" ls-files --error-unmatch -- "$untracked" >/dev/null 2>&1; then
    printf 'Ignored untracked fixture unexpectedly appears in the index.\n' >&2
    exit 1
fi
git -C "$tmp" add -f -- "$untracked"
git -C "$tmp" ls-files --error-unmatch -- "$untracked" >/dev/null
if git -C "$tmp" check-ignore -q -- "$untracked"; then
    printf 'Tracked fixture was reported as an ordinary ignored untracked file.\n' >&2
    exit 1
fi
git -C "$tmp" check-ignore -q --no-index -- "$untracked"

printf 'Installation contract structure, canonical sources, and disposable Git ignore/index behavior passed (%s skills, %s policy rules).\n' \
    "$skill_count" "$(wc -l < "$tmp/policy-rules" | tr -d ' ')"
