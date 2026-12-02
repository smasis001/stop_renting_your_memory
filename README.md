# Stop Renting Your Memory. Build Stuff 26' Workshop

**A 90-minute, offline-first workshop on portable project memory for AI coding agents.**

In this repo, you will extend a visually interactive Vilnius tourism explorer while maintaining a durable, portable Markdown memory layer. You can use **OpenCode, Cline, Cursor, Claude Code, Codex CLI, VS Code Copilot, or a compatible MCP client**. An existing LLM account and a model with tool-calling capability are required for the *agent* exercises, but the web app and Markdown memory viewer work without any model, token usage, provider account, Docker, npm, or network access.

**Success at the end:** you have a working attraction-itinerary distance feature, a graph of linked local notes, and a fresh coding-agent conversation that retrieves project rules through Basic Memory MCP rather than from an old chat.

## 1 · Get running (macOS / Windows / Linux)

Extract this ZIP to a folder without moving its contents around. Open a terminal **in that folder**. Setup installs `uv`, a managed Python runtime, Basic Memory, and generates project/client MCP snippets. It uses the official `uv` bootstrap script when `uv` isn't installed; inspect `setup/` before running if you prefer manual installation.

### macOS

```sh
bash setup/setup-macos.sh
bash setup/run-macos.sh
```

### Linux

```sh
bash setup/setup-linux.sh
bash setup/run-linux.sh
```

### Windows PowerShell

```powershell
powershell -ExecutionPolicy Bypass -File .\setup\setup-windows.ps1
powershell -ExecutionPolicy Bypass -File .\setup\run-windows.ps1
```

Open **http://127.0.0.1:8765**. You should see a map with ten landmarks. The browser may remember your selected attractions for convenience; this UI selection storage is not agent memory. Click two or more: the selection works, but the straight-line distance initially says **Not yet**. That's deliberate, because it is the workshop exercise.

You can start just the app on machines that already have Python 3.10+ without installing Basic Memory:

```sh
python -m app.server
```

This is the emergency/demo fallback if installing packages is slow. Memory graph visualization still works because it reads local Markdown directly. The MCP-powered agent exercise requires Basic Memory.

## 2 · Connect your agent to memory

The setup scripts register a Basic Memory project named **`vilnius-quest`**, pointing at the repo's `memory/` folder. They generate `opencode.jsonc` and examples under `integrations/generated/` using your machine's executable path. The memory files themselves remain in the repository.

Choose your agent and follow [integrations/README.md](integrations/README.md). Don't configure every tool; **configure only the one you plan to use**. Reopen/restart its agent server after adding an MCP server.

**Check that memory is truly connected** in a new agent conversation:

> Search Basic Memory's `vilnius-quest` project for the decision about distance calculations. Tell me the note filename, the unit, the numerical precision and **which MCP tool you used**. If you cannot access MCP, tell me explicitly.

If the agent cannot use MCP, open `memory/index.md` manually as a file-based fallback. Explain clearly that you're testing file portability, **not live MCP retrieval**.

## 3 · Try the workflow (in this order)

1. **Understand the context** (Exercise 1): see `source-notes/` for original project material, inspect the links in `memory/`, and add `DEC-004-itinerary-order.md` as a durable linked memory.
2. **Build the feature** (Exercise 2): instruct your coding agent to implement the Haversine function in `app/geo.py`, according to the active decisions. Refresh the browser to reveal distances.
3. **Fresh-session recall** (Exercise 3): start a new agent conversation in the **same repository**. Ask it to retrieve the decision you stored. Don't paste the original chat or re-explain the rule.
4. **Supersede old memory** (Exercise 4): replace a one-decimal display policy with an active two-decimal policy, preserve historical provenance, ask a fresh-session agent to update code and tests.
5. **Port it** (Exercise 5): ask another agent, or the Basic Memory CLI, the same question. It should use the *same* memory folder, not a proprietary export.

Detailed exercise prompts live in [`exercises/`](exercises/). An instructor answer key and solution are in [`solutions/`](solutions/), but avoid looking at those until you're done.

## 4 · Run tests

```sh
python -m unittest discover -s tests -v
```

If `python` isn't available (common on some macOS/Linux systems), use `python3`, or:

```sh
uv run --no-project --python 3.12 python -m unittest discover -s tests -v
```

**Expected before Exercise 2:** the memory graph and server smoke tests pass, but the four geodesic tests fail because `app/geo.py` deliberately raises `NotImplementedError`. **Expected after implementation:** all tests pass. Exercise 4 changes the acceptance policy, so update the corresponding rounding assertion in the tests as well.

Additional checks:

```sh
python setup/doctor.py
basic-memory project list
basic-memory status --wait
basic-memory tool search-notes "distance"
```

## 5 · What belongs in project memory?

| Keep (curated) | Leave out |
|---|---|
| Decisions and reasons | Full chat transcripts |
| Interfaces and architectural constraints | Unverified guesses as facts |
| User/team preferences relevant to the work | Credentials, secrets, sensitive personal data |
| Issues, acceptance criteria and test policies | Noisy logs and temporary outputs |
| Source links and supersession history | Copied files that can be read from source |

The **canonical artifact** is `memory/**/*.md`. Basic Memory's search index is derivative; the viewer's graph is also derivative. This distinction is the heart of portable memory. When you switch models or editors, the source folder stays unchanged.

## 6 · Architecture

```text
Your coding agent (any supported provider + MCP client)
               │  MCP read / search / write
               ▼
  Basic Memory local MCP ─── local retrieval index
               │  indexes and writes
               ▼
      memory/*.md    ← canonical, Git-friendly notes
          ▲    │
          │    └──── browser memory graph (read-only)
          │
 source-notes/*.md    ← original evidence; kept separate

          app/server.py (local HTTP server)
                     │
          app/static/ (map + memory graph)
                     │
            app/geo.py (exercise)
```

All sample application code is Python/JavaScript, but MCP and Markdown memory are language-agnostic: use the same pattern with Java, Node.js, C/C++, C#, or Rust. Model provider portability is limited by the chosen coding assistant's available models and tool support.

## 7 · Troubleshooting (participant quick reference)

| Symptom | What to check first |
|---|---|
| `uv` / `uvx` not found after setup | Open a new terminal; check PATH and `uv --version` |
| App won't open | Keep the run script running; try `http://127.0.0.1:8765/api/health` |
| Distances still say Not yet | `app/geo.py` still raises `NotImplementedError`; run tests |
| Memory graph empty | Check `memory/` path, `python -m unittest discover -s tests -v`, refresh graph |
| MCP tools missing | Open project root, inspect client MCP settings, restart client and verify tool call |
| MCP search finds the wrong notes | Check `basic-memory project list` and MCP's `--project vilnius-quest` lock |
| Python GUI or terminal mismatch | Use same repository folder; MCP configuration may be different across clients |
| Model doesn't call tools | Choose an agent-capable model; ask explicitly to call Basic Memory search |

More details and environment-specific fallback procedures are in the instructor manual: `instructor/instructor-manual.html` (also delivered separately).

## 8 · Optional after the workshop

- [`optional/cognee/`](optional/cognee/): graph-indexing demonstration, requires Docker and upstream setup.
- [`optional/headroom/`](optional/headroom/): compression comparison with recorded token usage.
- [`optional/large-repo/`](optional/large-repo/): clone TheAlgorithms/Python or `llama.cpp` and test portability against a large codebase.

### Resources

- [Basic Memory local docs](https://docs.basicmemory.com/start-here/quickstart-local)
- [Basic Memory project scoping](https://docs.basicmemory.com/local/user-guide#single-project-mode-locked)
- [OpenCode MCP (v2)](https://opencode.ai/docs/mcp-servers)
- [VS Code MCP](https://code.visualstudio.com/docs/agent-customization/mcp-servers)
- [Cursor local MCP](https://docs.basicmemory.com/integrations/cursor)
- [Codex MCP](https://docs.basicmemory.com/integrations/codex)
- [JetBrains MCP](https://www.jetbrains.com/help/ai-assistant/mcp.html)
- [Cognee](https://github.com/topoteretes/cognee)

License: MIT for this workshop's original files. Upstream tools have their own licenses.
