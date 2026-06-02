#!/usr/bin/env bash
set -euo pipefail

missing=0

check_cmd() {
  local name="$1"
  if command -v "$name" >/dev/null 2>&1; then
    printf "ok: %s -> %s\n" "$name" "$(command -v "$name")"
  else
    printf "missing: %s\n" "$name"
    missing=1
  fi
}

check_cmd node
check_cmd npm
if command -v hyperframes >/dev/null 2>&1; then
  printf "ok: hyperframes -> %s\n" "$(command -v hyperframes)"
elif command -v npx >/dev/null 2>&1 && [ -d "node_modules/hyperframes" ]; then
  printf "ok: hyperframes -> npx hyperframes\n"
else
  printf "missing: hyperframes\n"
  missing=1
fi
check_cmd ffmpeg
check_cmd ffprobe

if command -v ffmpeg >/dev/null 2>&1; then
  ffmpeg -version | head -1
fi

if command -v hyperframes >/dev/null 2>&1; then
  hyperframes doctor || true
elif command -v npx >/dev/null 2>&1 && [ -d "node_modules/hyperframes" ]; then
  npx hyperframes doctor || true
fi

if [ "$missing" -ne 0 ]; then
  cat <<'EOF'

需要补齐的基础环境：
  bash scripts/setup_macos.sh

如果已安装 npm，也可以只安装本项目依赖：
  npm install

说明：安装后请再次运行本检查脚本。
EOF
  exit 1
fi
