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
require_text "$install" 'git check-ignore -v -- .aios/ .orchestra/'
require_text "$install" 'git ls-files --full-name -- .aios/ .orchestra/'
require_text "$install" 'Copy the complete `skills/` tree'
require_text "$install" 'Do not copy `PLANNER.md`'
require_text "$install" 'Recognize equivalent'
require_text "$install" 'Compare managed files with the selected source'
require_text "$install" 'every canonical skill file/support file'
require_text "$install" 'complete the single'
require_text "$install" 'installation procedure above'
require_text "$readme" 'follow [INSTALL.md](INSTALL.md) once'
require_text "$readme" 'they are scaffolding, not evidence'
require_text "$root/ORCHESTRA-GUIDE.md" 'That single procedure creates the required `.aios/` templates'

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
done
test -d "$root/contracts"
test -d "$root/governance"
test -d "$root/skills"

skill_count=0
for skill in "$root"/skills/*/SKILL.md; do
    test -f "$skill"
    test "$(sed -n '1p' "$skill")" = '---'
    skill_count=$((skill_count + 1))
done
test "$skill_count" -gt 0

for rule in '.aios/' '.orchestra/'; do
    count=$(grep -Fxc "$rule" "$root/.gitignore" || true)
    test "$count" -eq 1
done

tracked=$(git -C "$root" ls-files --full-name -- .aios/ .orchestra/)
if test -n "$tracked"; then
    printf 'Consumer-local paths must not be tracked in the framework checkout:\n%s\n' "$tracked" >&2
    exit 1
fi

tmp=$(mktemp -d "${TMPDIR:-/tmp}/orchestra-install-contract.XXXXXX")
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
cp "$root/.gitignore" "$tmp/.gitignore"
git -C "$tmp" init -q
git -C "$tmp" check-ignore -q -- .aios/
git -C "$tmp" check-ignore -q -- .orchestra/

printf 'Installation contract structure, canonical sources, and Git ignore behavior passed (%s skills).\n' "$skill_count"
