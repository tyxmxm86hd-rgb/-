#!/usr/bin/env bash
set -euo pipefail

if [ "${1:-}" = "" ]; then
  echo "Usage: bash scripts/run_workflow.sh inbox/briefs/my-video.json" >&2
  exit 2
fi

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BRIEF="$1"

python3 "$ROOT/scripts/01_create_project.py" "$BRIEF"

SLUG="$(
  python3 - "$ROOT" "$BRIEF" <<'PY'
import json, re, sys
from pathlib import Path
root = Path(sys.argv[1])
brief = Path(sys.argv[2])
if not brief.is_absolute():
    brief = root / brief
data = json.loads(brief.read_text(encoding="utf-8"))
value = (data.get("project_slug") or data.get("title") or brief.stem).strip().lower()
value = re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "-", value)
value = re.sub(r"-+", "-", value).strip("-")
print(value or "untitled-short")
PY
)"

python3 "$ROOT/scripts/02_compile_composition.py" "$SLUG"

if command -v hyperframes >/dev/null 2>&1 && command -v ffmpeg >/dev/null 2>&1; then
  bash "$ROOT/scripts/03_render_hyperframes.sh" "$SLUG"
  bash "$ROOT/scripts/04_export_ffmpeg.sh" "$SLUG"
else
  echo "Project is ready. Install HyperFrames and FFmpeg, then render/export:"
  echo "  bash scripts/03_render_hyperframes.sh $SLUG"
  echo "  bash scripts/04_export_ffmpeg.sh $SLUG"
fi
