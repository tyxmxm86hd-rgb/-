#!/usr/bin/env bash
set -euo pipefail

if [ "${1:-}" = "" ]; then
  echo "Usage: bash scripts/04_export_ffmpeg.sh <project_slug>" >&2
  exit 2
fi

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SLUG="$1"
PROJECT="$ROOT/projects/$SLUG"
INPUT="$PROJECT/renders/hyperframes.mp4"
OUTPUT="$ROOT/exports/$SLUG.mp4"

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "Missing ffmpeg. Install with: brew install ffmpeg" >&2
  exit 1
fi

if ! command -v ffprobe >/dev/null 2>&1; then
  echo "Missing ffprobe. Install with: brew install ffmpeg" >&2
  exit 1
fi

if [ ! -f "$INPUT" ]; then
  echo "Missing render: $INPUT" >&2
  exit 1
fi

mkdir -p "$ROOT/exports"
ffmpeg -y \
  -i "$INPUT" \
  -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,format=yuv420p" \
  -c:v libx264 -preset medium -crf 18 \
  -movflags +faststart \
  "$OUTPUT"

ffprobe -v error \
  -select_streams v:0 \
  -show_entries stream=width,height,r_frame_rate,duration \
  -of default=noprint_wrappers=1 \
  "$OUTPUT"

echo "Exported: $OUTPUT"
