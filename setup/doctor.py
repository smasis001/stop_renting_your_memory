#!/usr/bin/env python3
"""Safe local environment readiness check; never prints environment secrets."""
from pathlib import Path
import importlib.util
import shutil
import subprocess
import sys
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
checks = []

def add(label, status, detail):
    checks.append(bool(status))
    print(f"{'OK  ' if status else 'NOTE'} {label:<28} {detail}")

add("Python version", sys.version_info >= (3, 10), sys.version.split()[0])
add("Workshop files", (ROOT / "app/data/vilnius_places.json").is_file(), "local dataset available")
add("Memory notes", (ROOT / "memory/index.md").is_file(), "Markdown files available")
add("uv / uvx", bool(shutil.which('uvx')), shutil.which('uvx') or 'run platform setup to install')
add("Basic Memory", bool(shutil.which('basic-memory') or shutil.which('uvx')), 'CLI or uvx launcher present' if (shutil.which('basic-memory') or shutil.which('uvx')) else 'not found')
try:
    with urllib.request.urlopen('http://127.0.0.1:8765/api/health', timeout=1) as response:
        live = response.status == 200
    add("App server", live, 'http://127.0.0.1:8765')
except Exception:
    add("App server", False, 'not running; launch via run script')
add("OpenCode config", (ROOT / "opencode.jsonc").exists(), 'generated project config' if (ROOT / 'opencode.jsonc').exists() else 'use setup/configure_clients.py')
print("\nThe agent MCP connection and LLM provider must be verified inside the chosen IDE.")
print("NOTE entries may be optional. Starter distance-function tests intentionally fail.")
