#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

if command -v uv >/dev/null; then
  exec uv run --offline --no-project verify/check.py
fi
exec python3 verify/check.py
