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

require_text "$install" '## Single installation procedure'
require_text "$install" 'no second setup procedure is needed'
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
require_text "$install" 'an existing equivalent rule that already covers its path'
require_text "$install" 'update it rather than'
require_text "$install" 'These files are intentionally not distributed'
require_text "$readme" 'follow [INSTALL.md](INSTALL.md) once'
require_text "$readme" 'they are scaffolding, not evidence'
require_text "$root/ORCHESTRA-GUIDE.md" 'installs a local-only `.gitignore` block'
require_text "$root/ORCHESTRA-GUIDE.md" 'an ignore rule does not protect an already tracked'

if grep -Fq '## Greenfield truth scaffolding' "$install"; then
    printf 'Greenfield scaffolding must remain part of the primary procedure.\n' >&2
    exit 1
fi

for template in vision architecture repo_truth; do
    file="$root/templates/$template.md"
    test -f "$file"
    require_text "$file" 'UNINITIALIZED TEMPLATE'
done

for required in EXECUTOR.md HANDOFF.md; do
    test -f "$root/$required"
    git -C "$root" ls-files --error-unmatch -- "$required" >/dev/null
done
test -d "$root/contracts"
test -d "$root/governance"
test -d "$root/skills"

for source in INSTALL.md README.md AGENTS.md templates/vision.md templates/architecture.md \
    templates/repo_truth.md skills/audit/SKILL.md \
    compatibility/AGENTS.md compatibility/CLAUDE.md \
    compatibility/GEMINI.md compatibility/.github/copilot-instructions.md; do
    test -f "$root/$source"
    git -C "$root" ls-files --error-unmatch -- "$source" >/dev/null
done

skill_count=0
for skill in "$root"/skills/*/SKILL.md; do
    test -f "$skill"
    test "$(sed -n '1p' "$skill")" = '---'
    source=${skill#"$root"/}
    git -C "$root" ls-files --error-unmatch -- "$source" >/dev/null
    skill_count=$((skill_count + 1))
done
test "$skill_count" -gt 0

for rule in '.aios/' '.orchestra/'; do
    count=$(grep -Fxc "$rule" "$root/.gitignore" || true)
    test "$count" -eq 1
done

# Root AGENTS.md is this framework's own tracked project context, not a
# consumer-installed payload. The remaining paths are consumer destinations.
tracked=$(git -C "$root" ls-files --full-name -- .aios/ .orchestra/ \
    AGENTS.md CLAUDE.md GEMINI.md .github/copilot-instructions.md \
    .agents/skills/ .github/skills/ .claude/skills/ .gemini/skills/)
tracked=$(printf '%s\n' "$tracked" | grep -v '^AGENTS\.md$' || true)
if test -n "$tracked"; then
    printf 'Consumer-local paths must not be tracked in the framework checkout:\n%s\n' "$tracked" >&2
    exit 1
fi

tmp=$(mktemp -d "${TMPDIR:-/tmp}/orchestra-install-contract.XXXXXX")
cleanup() {
    rm -rf "$tmp"
}
trap cleanup EXIT
trap 'exit 1' HUP INT TERM

policy="$tmp/policy.gitignore"
awk '
    /^[[:space:]]*```gitignore$/ && !found { found = 1; in_fence = 1; next }
    found && in_fence && /^[[:space:]]*```$/ { closed = 1; in_fence = 0; next }
    in_fence { sub(/^   /, ""); print }
    END { if (!found || !closed) exit 1 }
' "$install" > "$policy"

for marker in '# BEGIN ORCHESTRA LOCAL-ONLY AI ARTIFACTS' \
    '# END ORCHESTRA LOCAL-ONLY AI ARTIFACTS'; do
    count=$(grep -Fxc "$marker" "$policy" || true)
    test "$count" -eq 1
done

gitignore="$tmp/.gitignore"
cat > "$gitignore" <<'EOF'
# Existing consumer rules must survive installation.
/build/
*.cache
.aios/
.orchestra/
EOF
git -C "$tmp" init -q

apply_policy() {
    awk '
        $0 == "# BEGIN ORCHESTRA LOCAL-ONLY AI ARTIFACTS" { inside = 1; next }
        inside && $0 == "# END ORCHESTRA LOCAL-ONLY AI ARTIFACTS" { inside = 0; next }
        !inside { print }
        END { if (inside) exit 1 }
    ' "$gitignore" > "$tmp/.gitignore.preserved"

    cp "$tmp/.gitignore.preserved" "$gitignore"
    cat "$tmp/.gitignore.preserved" > "$tmp/.gitignore.next"
    if test -s "$tmp/.gitignore.preserved" &&
        test "$(tail -c 1 "$tmp/.gitignore.preserved" | wc -l | tr -d ' ')" -eq 0; then
        printf '\n' >> "$tmp/.gitignore.next"
    fi
    while IFS= read -r line || test -n "$line"; do
        case "$line" in
            /*)
                probe=$(printf '%s' "$line" | sed 's|^/||')
                if ! git -C "$tmp" check-ignore -q --no-index -- "$probe"; then
                    printf '%s\n' "$line" >> "$tmp/.gitignore.next"
                fi
                ;;
            *)
                printf '%s\n' "$line" >> "$tmp/.gitignore.next"
                ;;
        esac
    done < "$policy"
    mv "$tmp/.gitignore.next" "$gitignore"
}

apply_policy
cp "$gitignore" "$tmp/.gitignore.once"
apply_policy
cmp "$tmp/.gitignore.once" "$gitignore"

for marker in '# BEGIN ORCHESTRA LOCAL-ONLY AI ARTIFACTS' \
    '# END ORCHESTRA LOCAL-ONLY AI ARTIFACTS'; do
    count=$(grep -Fxc "$marker" "$gitignore" || true)
    test "$count" -eq 1
done
for rule in '.aios/' '.orchestra/'; do
    count=$(grep -Fxc "$rule" "$gitignore" || true)
    test "$count" -eq 1
done
for rule in '/.aios/' '/.orchestra/'; do
    count=$(grep -Fxc "$rule" "$gitignore" || true)
    test "$count" -eq 0
done
git -C "$tmp" check-ignore -q --no-index -- .aios/
git -C "$tmp" check-ignore -q --no-index -- .orchestra/

cat > "$gitignore" <<'EOF'
# Existing consumer rules must survive installation.
/build/
*.cache
EOF
apply_policy
cp "$gitignore" "$tmp/.gitignore.fresh-once"
apply_policy
cmp "$tmp/.gitignore.fresh-once" "$gitignore"

for rule in \
    '/.aios/' \
    '/.orchestra/' \
    '/AGENTS.md' \
    '/CLAUDE.md' \
    '/GEMINI.md' \
    '/.github/copilot-instructions.md' \
    '/.agents/skills/' \
    '/.github/skills/' \
    '/.claude/skills/' \
    '/.gemini/skills/'; do
    count=$(grep -Fxc "$rule" "$gitignore" || true)
    test "$count" -eq 1
done

mkdir -p "$tmp/app" "$tmp/.aios" "$tmp/.orchestra" \
    "$tmp/.agents/skills/example" "$tmp/.github/skills/example" \
    "$tmp/.github/workflows" "$tmp/.github/instructions" \
    "$tmp/.github/prompts" "$tmp/.claude/skills/example" \
    "$tmp/.gemini/skills/example" "$tmp/templates" "$tmp/skills/audit"

for path in \
    .aios/vision.md \
    .orchestra/EXECUTOR.md \
    AGENTS.md \
    CLAUDE.md \
    GEMINI.md \
    .github/copilot-instructions.md \
    .agents/skills/example/SKILL.md \
    .github/skills/example/SKILL.md \
    .github/instructions/review.instructions.md \
    .github/prompts/review.prompt.md \
    .claude/skills/example/SKILL.md \
    .gemini/skills/example/SKILL.md \
    app/source.txt \
    .github/workflows/ci.yml \
    app/state.cache \
    INSTALL.md \
    templates/vision.md \
    skills/audit/SKILL.md; do
    printf 'fixture\n' > "$tmp/$path"
done

for path in \
    .aios/vision.md \
    .orchestra/EXECUTOR.md \
    AGENTS.md \
    CLAUDE.md \
    GEMINI.md \
    .github/copilot-instructions.md \
    .agents/skills/example/SKILL.md \
    .github/skills/example/SKILL.md \
    .claude/skills/example/SKILL.md \
    .gemini/skills/example/SKILL.md; do
    if ! git -C "$tmp" check-ignore -q -- "$path"; then
        printf 'Expected consumer-local path to be ignored: %s\n' "$path" >&2
        exit 1
    fi
done

for path in build/output.bin app/state.cache; do
    git -C "$tmp" check-ignore -q -- "$path"
done

for path in app/source.txt .github/workflows/ci.yml \
    .github/instructions/review.instructions.md \
    .github/prompts/review.prompt.md \
    INSTALL.md templates/vision.md skills/audit/SKILL.md; do
    if git -C "$tmp" check-ignore -q -- "$path"; then
        printf 'Unexpectedly ignored existing or distributable path: %s\n' "$path" >&2
        exit 1
    fi
done

if git -C "$tmp" ls-files --error-unmatch -- .aios/vision.md >/dev/null 2>&1; then
    printf 'Ignored untracked fixture unexpectedly appears in the index.\n' >&2
    exit 1
fi

git -C "$tmp" add -f -- .aios/vision.md
git -C "$tmp" ls-files --error-unmatch -- .aios/vision.md >/dev/null
if git -C "$tmp" check-ignore -q -- .aios/vision.md; then
    printf 'Tracked fixture was reported as an ordinary ignored untracked file.\n' >&2
    exit 1
fi
git -C "$tmp" check-ignore -q --no-index -- .aios/vision.md

printf 'Installation contract structure, canonical sources, and disposable Git ignore/index behavior passed (%s skills).\n' "$skill_count"
