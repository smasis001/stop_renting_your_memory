# Connecting any coding assistant to the same local memory

Run the OS-specific setup script **first**, so `integrations/generated/` contains commands pointing at the actual installed `uvx` executable on *this machine*. The authoritative memory source remains `memory/`; the Basic Memory project `vilnius-quest` is locked to that folder using `mcp --project vilnius-quest`.

## OpenCode 2 (macOS app and CLI)

`setup/configure_clients.py` writes `opencode.jsonc` in the repository root if it does not already exist. Open this folder as a project and create a fresh conversation. The V2 format is `mcp.servers.basic-memory` with `type: local` and a string-array `command`. In OpenCode, inspect MCP status (`/mcps` or CLI `opencode mcp list`). Ask the agent to search your stored distance rules and report which memory tool it invoked.

## Cursor

Copy **the contents of** `integrations/generated/cursor-mcp.json` into `.cursor/mcp.json` (or merge its `mcpServers` entry into an existing file), then reload Cursor. Do not overwrite an existing MCP file blindly.

## VS Code + Cline

Open Cline's MCP Servers management UI and add a local/stdio server named `basic-memory` with the command and `args` from `integrations/generated/cline-mcp.json`. Cline manages its own settings; do not assume `.vscode/mcp.json` configures Cline.

## VS Code + Copilot

Use the VS Code MCP: Add Server command and select Command (stdio). Supply command and arguments from `integrations/generated/vscode-mcp.json`. Modern Copilot harness setups may use a **Copilot Global** configuration or workspace-root `.mcp.json`, while legacy VS Code setups use `.vscode/mcp.json`; follow the destination shown in your installed version rather than assuming that all VS Code agents use the same location. The generated Copilot workspace snippet is provided for clients that accept `mcpServers`.

## Claude Code

In a terminal where `claude` is installed, add Basic Memory to the project scope using the generated absolute `uvx` command. Example on macOS/Linux (replace path with your generated `command`):

```sh
claude mcp add --scope project basic-memory -- /absolute/path/to/uvx basic-memory mcp --project vilnius-quest
claude mcp list
```

Check `/mcp` in Claude Code, then start a fresh conversation.

## Codex CLI versus Codex app

For **Codex CLI**, register a local stdio server using the generated command. Check the actual CLI usage with `codex mcp add --help`, then register `basic-memory` and inspect `codex mcp list`. An example is:

```sh
codex mcp add basic-memory -- /absolute/path/to/uvx basic-memory mcp --project vilnius-quest
```

For the **Codex app**, the published Basic Memory guide uses an HTTP MCP connection. Start in a terminal (and keep it running):

```sh
basic-memory mcp --project vilnius-quest --transport streamable-http --port 8000
```

Then add `http://127.0.0.1:8000/mcp` in app MCP settings. This server is bound locally by default; do not expose its unauthenticated endpoint on a shared network. Test this only if your Codex app build accepts local HTTP endpoints.

## JetBrains / PyCharm

In Settings → Tools → AI Assistant → Model Context Protocol, add a **command** MCP server using the `command` and `args` from `integrations/generated/jetbrains-mcp.json`. Note that certain JetBrains AI Assistant + local-model combinations do not support external MCP tool calls. If so, use the file-only fallback or another agent plugin.

## Antigravity

MCP configuration changes across builds. Use the IDE's MCP/server management screen and a local stdio definition with the same `command` and `args`. Validate a real Basic Memory search; if the installed build cannot expose a local stdio server, declare it unsupported and use the file-based fallback. No unverified automatic configuration is included.

## Verification prompt (every agent)

> Search the Basic Memory project `vilnius-quest` for the current policy on distance calculation. Tell me its memory note filename, how distances are labeled, and the MCP tool you used. If you cannot access MCP, tell me so rather than inventing a tool call.

## Multi-language support

Memory files and MCP do not depend on the language of the project being edited. The exercises here use Python, but notes can describe TypeScript, JavaScript, Java, C, C++, C#, Rust, etc. Whether an agent can *edit or run* those languages depends on its own code tools and local toolchain, not Basic Memory.
