#!/usr/bin/env bash
set -euo pipefail

if ! command -v brew >/dev/null 2>&1; then
  cat <<'EOF'
Homebrew is not installed or not on PATH.

Install Homebrew first:
  /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

Then rerun:
  bash scripts/setup_macos.sh
EOF
  exit 1
fi

brew install node ffmpeg
npm install
npx hyperframes doctor || true

echo "Setup complete. Run: npm run check"
