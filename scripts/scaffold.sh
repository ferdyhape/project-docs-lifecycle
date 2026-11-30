#!/usr/bin/env bash
# Scaffold the project documentation skeleton.
# Usage: scaffold.sh <project-folder> "<Project Name>" [early|late|all] --confirmed
#        scaffold.sh <project-folder> --check      (list leftover placeholders)
# --confirmed means Gate 0 of references/00-intake.md was answered by the user.
#   early (default): AGENTS.md, CLAUDE.md, copilot pointer, docs/{INDEX,spec,prd,architecture,development}
#   late           : docs/audit, docs/review-package (+ PDF build tooling)
# Never overwrites existing files. Replaces {{PROJECT_NAME}} and {{PROJECT_SLUG}}.
set -euo pipefail

if [ "${2:-}" = "--check" ]; then
  cd "$1"
  echo "Leftover placeholders in $1:"
  OUT=$(grep -rnE '\{\{[A-Z_]+\}\}|<!-- FILL|\(candidate|\]\((\.\./)*(prd/)?(NN-|01-<|01-module)' AGENTS.md CLAUDE.md docs .github 2>/dev/null || true)
  if [ -z "$OUT" ]; then echo "none"; else echo "$OUT"; echo; echo "Total: $(echo "$OUT" | wc -l) lines in $(echo "$OUT" | cut -d: -f1 | sort -u | wc -l) files"; fi
  exit 0
fi

CONFIRMED=0; ARGS=()
for a in "$@"; do if [ "$a" = "--confirmed" ]; then CONFIRMED=1; else ARGS+=("$a"); fi; done
set -- "${ARGS[@]}"
if [ $# -lt 2 ]; then
  echo "Usage: $0 <project-folder> \"<Project Name>\" [early|late|all] --confirmed" >&2
  exit 1
fi
if [ "$CONFIRMED" -ne 1 ]; then
  echo "Refusing to scaffold: ask the user the Gate 0 questions first (references/00-intake.md), then re-run with --confirmed." >&2
  exit 2
fi

TARGET="$1"; NAME="$2"; PHASE="${3:-early}"
SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")/../templates" && pwd)"
SLUG="$(printf '%s' "$NAME" | sed -E 's/[^A-Za-z0-9]+/-/g; s/^-+|-+$//g')"

case "$PHASE" in
  early) DIRS=(root docs/INDEX.md docs/spec docs/prd docs/architecture docs/development) ;;
  late)  DIRS=(docs/audit docs/review-package) ;;
  all)   DIRS=(root docs/INDEX.md docs/spec docs/prd docs/architecture docs/development docs/audit docs/review-package) ;;
  *) echo "Phase must be early, late, or all" >&2; exit 1 ;;
esac

created=0; skipped=0
copy_file() { # $1 = absolute source file, $2 = destination path
  if [ -e "$2" ]; then skipped=$((skipped+1)); echo "skip   $2"; return; fi
  mkdir -p "$(dirname "$2")"
  sed "s/{{PROJECT_NAME}}/${NAME//\//\\/}/g; s/{{PROJECT_SLUG}}/${SLUG}/g" "$1" > "$2"
  created=$((created+1)); echo "create $2"
}

for entry in "${DIRS[@]}"; do
  if [ "$entry" = "root" ]; then
    base="$SRC/root"
    while IFS= read -r f; do copy_file "$f" "$TARGET/${f#$base/}"; done < <(find "$base" -type f)
  elif [ -f "$SRC/$entry" ]; then
    copy_file "$SRC/$entry" "$TARGET/$entry"
  else
    base="$SRC/$entry"
    while IFS= read -r f; do copy_file "$f" "$TARGET/$entry/${f#$base/}"; done < <(find "$base" -type f)
  fi
done

# server-access.md must never be committed
if [ "$PHASE" != "late" ]; then
  GI="$TARGET/.gitignore"
  if ! grep -qs 'docs/development/server-access.md' "$GI" 2>/dev/null; then
    printf '\n# Server access notes (never commit)\ndocs/development/server-access.md\n' >> "$GI"
    echo "update $GI (ignore server-access.md)"
  fi
fi
if [ "$PHASE" != "early" ]; then
  GI="$TARGET/.gitignore"
  grep -qs '^.venv-pdf' "$GI" 2>/dev/null || printf '.venv-pdf/\n' >> "$GI"
fi

echo
echo "Done: $created created, $skipped skipped."
echo "Next: fill from the user's answers; run \"$0 $TARGET --check\" to list leftovers. PROJECT_NAME/SLUG are already substituted."
