#!/usr/bin/env bash
# Scaffold project documentation from templates. Never overwrites existing files.
#
# Usage:
#   scaffold.sh <project-folder> "<Project Name>" --confirmed [--with <pack>[,<pack>...]|all] [--packs-only]
#   scaffold.sh <project-folder> --check
#   scaffold.sh --list-packs
#
# --confirmed  means Gate 0 of references/00-intake.md was answered by the user.
# --with       adds optional packs the user chose (see --list-packs). Core documents are always created
#              unless --packs-only is given (use it when core already exists, so dropped files are not recreated).
set -euo pipefail

SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")/../templates" && pwd)"
PACKS="data-model flows design-system uat server-access audit review-package copilot"

pack_desc() {
  case "$1" in
    data-model)     echo "architecture/02-data-model.md. For projects that store or exchange structured data. Presumes: a data model worth documenting.";;
    flows)          echo "architecture/03-flow-diagrams.md. For complex or misunderstanding-prone flows. Presumes: such flows exist.";;
    design-system)  echo "architecture/04-design-system.md. For projects with a user interface. Presumes: a UI.";;
    uat)            echo "development/uat-checklist.md. Release sign-off scenarios. Presumes: someone approves the release.";;
    server-access)  echo "development/server-access.md (gitignored). Presumes: the project is deployed to a server.";;
    audit)          echo "docs/audit/. Code-vs-docs audit, fix-log, re-audit, client-review. Presumes: existing code, a git history, and (for client-review) an outside client.";;
    review-package) echo "docs/review-package/ + PDF tooling. Presumes: a running test environment with seeded data and accounts, a client reader, and Python + weasyprint.";;
    copilot)        echo ".github/copilot-instructions.md. Pointer for GitHub Copilot users.";;
  esac
}
pack_index_line() {
  case "$1" in
    data-model)    echo "- [architecture/02-data-model.md](architecture/02-data-model.md) — data model";;
    flows)         echo "- [architecture/03-flow-diagrams.md](architecture/03-flow-diagrams.md) — flow diagrams";;
    design-system) echo "- [architecture/04-design-system.md](architecture/04-design-system.md) — design system";;
    uat)           echo "- [development/uat-checklist.md](development/uat-checklist.md) — UAT checklist";;
    server-access) echo "- [development/server-access.md](development/server-access.md) — server access (gitignored)";;
    audit)         echo "- [audit/README.md](audit/README.md) — audit, fix-log, re-audit, client-review";;
    review-package) echo "- [review-package/README.md](review-package/README.md) — client review package (PDF)";;
    copilot)       echo "";;
  esac
}

if [ "${1:-}" = "--list-packs" ]; then
  for p in $PACKS; do printf '%-15s %s\n' "$p" "$(pack_desc "$p")"; done; echo; echo "Offer a pack only if its presupposition holds for this project; the user chooses."
  exit 0
fi

if [ "${2:-}" = "--check" ]; then
  cd "$1"
  FILES=(AGENTS.md CLAUDE.md .gitignore docs .github)
  count() { grep -rnE "$1" "${FILES[@]}" 2>/dev/null | wc -l | tr -d ' '; }
  echo "Placeholder report for $1"
  echo "  FILL markers:            $(count '<!-- FILL')"
  echo "  {{...}} placeholders:    $(count '\{\{[A-Z_]+\}\}')"
  echo "  (candidate) rules:       $(count '\(candidate')"
  echo "  (assumed, confirm) tags: $(count '\(assumed, confirm\)')"
  echo "  \"Section rule\" blockquotes still present: $(count '> \*\*Section rule')  (remove once a file is filled)"
  echo "  \"Not applicable\" decisions recorded: $(count 'Not applicable — decided [0-9]{4}|Tidak berlaku — diputuskan [0-9]{4}')"
  echo "  blanks (____, <module> links): $(count '_{4,}|\]\((\.\./)*(prd/)?(NN-|01-<|01-module)')"
  echo
  echo "FILL markers are acceptable ONLY for items the user skipped. Each (assumed, confirm) must be confirmed or removed."
  echo "Per-file FILL counts:"
  grep -rcE '<!-- FILL' "${FILES[@]}" 2>/dev/null | grep -v ':0$' | sort -t: -k2 -nr | head -30 || true
  echo
  echo "Broken relative links:"
  python3 - <<'PY'
import os, re
bad = 0
for root, _, files in os.walk('.'):
    if '/.git' in root or '/node_modules' in root:
        continue
    for f in files:
        if not f.endswith('.md'):
            continue
        p = os.path.join(root, f)
        text = open(p, encoding='utf-8', errors='ignore').read()
        text = re.sub(r'```.*?```', '', text, flags=re.S)
        for m in re.finditer(r'\]\(([^)\s]+)\)', text):
            t = m.group(1).split('#')[0]
            if not t or re.match(r'^[a-z]+:', t) or '<' in t or '{' in t:
                continue
            if not os.path.exists(os.path.normpath(os.path.join(root, t))):
                print(f"  {p}: {m.group(1)}"); bad += 1
print("  none" if bad == 0 else f"  total: {bad}")
PY
  exit 0
fi

CONFIRMED=0; WITH=""; PACKS_ONLY=0; POS=()
while [ $# -gt 0 ]; do
  case "$1" in
    --confirmed) CONFIRMED=1;;
    --packs-only) PACKS_ONLY=1;;
    --with) shift; WITH="${1:-}";;
    --with=*) WITH="${1#--with=}";;
    early|late) echo "The early/late stages were replaced by packs. Use: --with <pack,...> (see --list-packs)." >&2; exit 1;;
    *) POS+=("$1");;
  esac
  shift
done
if [ ${#POS[@]} -lt 2 ]; then
  echo "Usage: $0 <project-folder> \"<Project Name>\" --confirmed [--with <pack,...>|all] [--packs-only]" >&2
  exit 1
fi
if [ "$CONFIRMED" -ne 1 ]; then
  echo "Refusing to scaffold: ask the user the Gate 0 questions first (references/00-intake.md), then re-run with --confirmed." >&2
  exit 2
fi

TARGET="${POS[0]}"; NAME="${POS[1]}"
SLUG="$(printf '%s' "$NAME" | sed -E 's/[^A-Za-z0-9]+/-/g; s/^-+|-+$//g')"
[ "$WITH" = "all" ] && WITH="${PACKS// /,}"
# escape characters special to sed's replacement part: \ & and the delimiter /
NAME_ESC="$(printf '%s' "$NAME" | sed -e 's/[\\&/]/\\&/g')"

created=0; skipped=0
copy_tree() { # $1 = source dir
  local base="$1" f dest
  while IFS= read -r f; do
    dest="$TARGET/${f#$base/}"
    if [ -e "$dest" ]; then skipped=$((skipped+1)); echo "skip   $dest"; continue; fi
    mkdir -p "$(dirname "$dest")"
    sed "s/{{PROJECT_NAME}}/${NAME_ESC}/g; s/{{PROJECT_SLUG}}/${SLUG}/g" "$f" > "$dest"
    created=$((created+1)); echo "create $dest"
  done < <(find "$base" -type f)
}

mkdir -p "$TARGET"
if [ "$PACKS_ONLY" -eq 0 ]; then copy_tree "$SRC/core"; fi

IFS=',' read -ra CHOSEN <<< "$WITH"
for p in "${CHOSEN[@]}"; do
  [ -z "$p" ] && continue
  case " $PACKS " in *" $p "*) ;; *) echo "Unknown pack: $p (see --list-packs)" >&2; exit 1;; esac
  copy_tree "$SRC/packs/$p"
  line="$(pack_index_line "$p")"
  idx="$TARGET/docs/INDEX.md"
  if [ -n "$line" ] && [ -f "$idx" ] && ! grep -qF -- "$line" "$idx"; then
    if grep -q 'scaffold:optional-docs' "$idx"; then
      awk -v l="$line" '{print} /scaffold:optional-docs/{print l}' "$idx" > "$idx.tmp" && mv "$idx.tmp" "$idx"
      echo "update $idx (+ $p)"
    else
      printf '\n%s\n' "$line" >> "$idx"
      echo "WARNING: marker 'scaffold:optional-docs' not found in $idx; appended the $p link at the end. Move it under the optional-documents section." >&2
    fi
  fi
  GI="$TARGET/.gitignore"
  if [ "$p" = "server-access" ] && ! grep -qs 'docs/development/server-access.md' "$GI" 2>/dev/null; then
    printf '\n# Server access notes (never commit)\ndocs/development/server-access.md\n' >> "$GI"; echo "update $GI"
  fi
  if [ "$p" = "review-package" ] && ! grep -qs '^.venv-pdf' "$GI" 2>/dev/null; then
    printf '.venv-pdf/\n' >> "$GI"; echo "update $GI"
  fi
done

echo
echo "Done: $created created, $skipped skipped."
echo "Next: fill from the user's answers; run \"$0 $TARGET --check\" to list leftovers."
