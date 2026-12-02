#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
if command -v python3 >/dev/null 2>&1 && python3 -c 'import sys; assert sys.version_info >= (3, 10)' 2>/dev/null; then
  exec python3 -m app.server "$@"
fi
exec uv run --no-project --python 3.12 python -m app.server "$@"
