#!/usr/bin/env bash
set -euo pipefail

if [ "${1:-}" = "" ]; then
  echo "Usage: bash scripts/03_render_hyperframes.sh <project_slug>" >&2
  exit 2
fi

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SLUG="$1"
PROJECT="$ROOT/projects/$SLUG"
INPUT="$PROJECT/composition.html"
OUTPUT="$PROJECT/renders/hyperframes.mp4"

if command -v hyperframes >/dev/null 2>&1; then
  HF=(hyperframes)
elif command -v npx >/dev/null 2>&1 && [ -d "$ROOT/node_modules/hyperframes" ]; then
  HF=(npx hyperframes)
else
  echo "Missing hyperframes. Run: bash scripts/setup_macos.sh" >&2
  exit 1
fi

if [ ! -f "$INPUT" ]; then
  echo "Missing composition: $INPUT" >&2
  exit 1
fi

mkdir -p "$PROJECT/renders"
"${HF[@]}" render "$INPUT" "$OUTPUT" --json
echo "Rendered: $OUTPUT"
