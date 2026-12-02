#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
if ! command -v uv >/dev/null 2>&1; then
  echo 'Installing uv with the official astral.sh installer…'
  curl -LsSf https://astral.sh/uv/install.sh | sh
  export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
fi
uv python install 3.12
uv tool install --python 3.12 basic-memory || uv tool upgrade basic-memory
export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
uvx basic-memory project add vilnius-quest "$ROOT/memory"
uv run --no-project --python 3.12 python "$ROOT/setup/configure_clients.py"
echo; echo 'Done. In a new Terminal window, run:'
echo "  cd \"$ROOT\" && ./setup/run-macos.sh"
echo 'Then open http://127.0.0.1:8765 and your preferred coding IDE.'
