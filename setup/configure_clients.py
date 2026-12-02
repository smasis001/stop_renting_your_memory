#!/usr/bin/env python3
"""Generate machine-specific IDE snippets, without overwriting users' IDE settings.
Only the project-root opencode.jsonc is written, after an interactive-aware check.
"""
import argparse
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "integrations" / "generated"
PROJECT = "vilnius-quest"


def dump(path: Path, value: dict):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"  ✓ {path.relative_to(ROOT)}")


def main():
    parser = argparse.ArgumentParser(description="Generate project-scoped MCP examples for local Basic Memory")
    parser.add_argument("--no-opencode", action="store_true", help="Do not generate opencode.jsonc")
    args = parser.parse_args()
    uvx = shutil.which("uvx")
    if not uvx:
        for possible in (Path.home() / ".local" / "bin" / "uvx", Path.home() / ".cargo" / "bin" / "uvx"):
            if possible.exists():
                uvx = str(possible)
                break
    bm = shutil.which("basic-memory")
    if not uvx and not bm:
        print("No Basic Memory executable found. Run the platform setup script first.", file=sys.stderr)
        return 2
    cmd = uvx or bm
    argv = (["basic-memory", "mcp", "--project", PROJECT] if uvx else ["mcp", "--project", PROJECT])
    legacy = {"mcpServers": {"basic-memory": {"command": cmd, "args": argv}}}
    vs = {"servers": {"basic-memory": {"type": "stdio", "command": cmd, "args": argv}}}
    opencode = {"$schema": "https://opencode.ai/config.json", "mcp": {"servers": {"basic-memory": {"type": "local", "command": [cmd, *argv], "codemode": False}}}}
    print("Generating client examples (does not modify IDE global settings):")
    dump(OUT / "cursor-mcp.json", legacy)
    dump(OUT / "cline-mcp.json", legacy)
    dump(OUT / "jetbrains-mcp.json", legacy)
    dump(OUT / "vscode-mcp.json", vs)
    dump(OUT / "copilot-workspace-mcp.json", legacy)
    dump(OUT / "codex-local-mcp-reference.json", legacy)
    if not args.no_opencode:
        target = ROOT / "opencode.jsonc"
        if target.exists():
            print("  ↪ opencode.jsonc already exists; not overwritten. Compare with generated snippets.")
            dump(OUT / "opencode-example.jsonc", opencode)
        else:
            dump(target, opencode)
    print("\nBasic Memory project: vilnius-quest")
    print("Canonical memory directory:", ROOT / "memory")
    print("Remember: IDE model authentication is separate from MCP configuration.")
    print("Verify actual MCP tool invocation before claiming compatibility.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
