# Stop Renting Your Memory

**Instructor field guide · 90 minutes · Build Stuff Lithuania · November/December 2026**

**Core promise:** participants leave with a portable Markdown knowledge base, a working local Basic Memory MCP connection (where their client supports it), a visual graph of that memory, and an application modification that respects a decision retrieved in a *new* agent session. The optional Cognee comparison is an instructor demonstration, not a participant requirement.

> **Say in the opening:** “The model can be replaced. The IDE can be replaced. The accumulated decisions, architecture, constraints, and preferences shouldn't disappear when you swap either one. Today, we're going to make those assets visible, editable, and portable.”

## 1. Workshop contract and outcomes

**Audience:** intermediate developers who can open a local project, use a coding assistant, and run a test command. **Languages:** starter uses Python 3.10+ and JavaScript; the memory folder and MCP protocol don't depend on programming language. **Models:** attendees bring an agent-capable model in their preferred tool; the local app and files are usable without a model. **Operating systems:** macOS, Windows PowerShell, Linux. **Network:** required to install tools the first time, but the demo app and the file-graph viewer operate offline after distribution.

| By minute 90 | Minimum evidence |
|---|---|
| Memory lives outside a chat | `memory/` contains reviewable Markdown, linked to raw sources |
| Agent can reach it | Real Basic Memory MCP search/read call, or explicitly named file-only fallback |
| Memory affects code | `haversine_km` implemented and tested against active DEC-001 |
| Memory survives chat | New conversation retrieves rules without pasted transcript |
| Corrections are governed | Old decision superseded, new active decision cited |
| Portability is clear | Another tool or Basic Memory CLI reads same folder |

**Avoid overclaiming:** a portable file format does not mean all IDEs support arbitrary LLM providers. A client with MCP may still refuse external tools for some models. Basic Memory's index is disposable; the Markdown is what you own. The browser graph is a file visualization, **not** the internal Basic Memory database or a semantics-rich inferred knowledge graph.

## 2. Two-day preflight and equipment

### Two days before

1. Send `QUICKSTART.md` and this ZIP. Ask attendees to configure a coding assistant with one working model, then run the appropriate setup script. They should see the city app at **http://127.0.0.1:8765** and the memory tab. Do not require Docker.
2. Rehearse the full flow on **OpenCode macOS** and **VS Code + Cline** as the two primary lab targets. Have one successful read and one write via Basic Memory MCP in each. Label other combinations *documented but not classroom-tested* unless you actually test them.
3. Create an instructor **completed checkout** by copying `solutions/geo_solution.py` into `app/geo.py` and updating the example exercises, rather than modifying the distributed starter. This gives you a quick visual fallback.
4. Prepare a second compatible MCP client to show cross-agent portability, preferably Codex CLI or Claude Code already authorized. Do not ask attendees to sign up for another provider during class.
5. If showing Cognee, clone and start it **before** entering the room; model downloads and container initialization are unpredictable. Keep screenshots or a recorded local demo as fallback.

### 20 minutes before the room opens

Open two terminal windows: one in the repo root running `python -m app.server`; one ready for `basic-memory` commands and tests. Open the app at `/`, select Cathedral Square and Gediminas' Tower, and confirm that the distance says **Not yet**. Click **Memory graph**: expect at least seven nodes and visible links. Open the project's `memory/index.md` in an editor. Open your coding assistant with the **repo root**, not merely `app/`.

Run these commands from the root:

```sh
python setup/doctor.py
basic-memory project list
basic-memory status --wait
python -m unittest discover -s tests -v
```

**Expected before any code:** memory and server smoke tests pass; the four geo tests fail intentionally because `app/geo.py` raises `NotImplementedError`. This is the planned red stage of red → green. Instructors should not treat it as a broken download.

### Models and providers

The memory layer is model-independent, but **MCP tool invocation depends on the coding client and its selected model**. Use any provider-backed tool-call-capable model already working in the participant's IDE. Do not demonstrate that a model “used memory” solely because its answer is correct; inspect an actual MCP call or use explicit file-only fallback.

## 3. Timeline and instructor cues

| Time | Segment | Instructor delivery and expected artifact |
|---|---|---|
| **00–07** | The disappearing context problem | Show two fresh conversations and why the second lacks the first's decisions; introduce external memory |
| **07–20** | Setup & recovery | Open app, verify Python, Basic Memory and MCP; reserve approximately 6 minutes for connection failures |
| **20–30** | What deserves to persist? | Examine raw `source-notes/` vs curated `memory/`; provenance, status and wikilinks |
| **30–45** | Create memory | Add DEC-004 through MCP, index it, see node and edge appear in viewer |
| **45–60** | Build the visual feature | Agent implements Haversine, tests turn green, itinerary distance appears |
| **60–71** | Fresh session & correction | Retrieve without transcript, then supersede one-decimal display rule with two-decimal |
| **71–79** | Portability across agents | Switch to preconfigured second client or Basic Memory CLI; read same note |
| **79–86** | Recovery + advanced demo | Catch-up buffer; if participants are ready, instructor-only Cognee graph comparison |
| **86–90** | Summary and decisions | Ownership vs index, model vs harness, wiki vs graph vs vector, next steps |

**Timing rule:** if fewer than half the room has a working agent at minute 20, switch to file-only memory and the application exercise. Do **not** sacrifice the fresh-session recall demonstration to repair one vendor-specific login flow.

## 4. Segment 00–07 — Hook: a fresh agent has amnesia

**Say:** “Imagine spending three days teaching an assistant why your application uses kilometres, why user click order matters, and why a location map can't claim walking distances. Tomorrow you switch from Claude to Codex or from one IDE to another. Where did those decisions go?”

Open `source-notes/architecture-decisions.md`; briefly show the choice of straight-line Haversine and the one-decimal presentation rule. Start a new agent conversation and ask it to “continue implementing our sightseeing app” with no memory. It may be unsure what policy you agreed on. Don't turn this into a long model-comparison debate. State three distinct portability layers:

- **Data portability:** the original Markdown files can be opened anywhere.
- **Access portability:** MCP gives compatible agents a common read/search/write interface.
- **Behavioral portability:** instructions and retrieval practices still depend on the agent, permissions and model.

**Transition line:** “Before choosing a database, let's decide what is worth remembering.”

## 5. Segment 07–20 — Setup without a room-wide bottleneck

Ask everyone to open the repository and run the OS-specific script. Mac: `bash setup/setup-macos.sh`. Linux: `bash setup/setup-linux.sh`. Windows: `powershell -ExecutionPolicy Bypass -File .\setup\setup-windows.ps1`. Then run the corresponding `setup/run-*` launcher and open **http://127.0.0.1:8765**.

**What they should see:** a left attraction list, center geographic schematic, right itinerary builder, a dark “Memory graph” tab. Browser `localStorage` remembers selected attractions in the UI only; it is **not** agent memory. The durable agent memory is `memory/*.md`. Selection and graph should work immediately. A missing distance is intentional. No map account, routing service, Google API key, or JavaScript build system is required.

Open `integrations/README.md`. Have each attendee connect **one** agent only. Most will use OpenCode or Cline, but other pathways are documented. In OpenCode 2, the generated project-root `opencode.jsonc` uses `mcp.servers` and a `type: local` stdio command. In Cline, open the MCP management UI and enter the generated `cline-mcp.json` command/args, not OpenCode's JSON format. After configuring a client, restart/reload the agent and start a new conversation.

**Verification prompt (copy exactly):**

```text
Search the Basic Memory project `vilnius-quest` for the currently active distance-calculation rule. Give me the note filename, whether the distance is straight-line or walking, and the unit/rounding. Say which MCP tool you actually used; if no memory tool is available, say so.
```

The expected source is `DEC-001-distance.md`; initial rule is Haversine, kilometre units, one decimal place. If the agent replies correctly *without using a memory tool*, count that as a correct **file-reading fallback** only if a file read is visible. Require honesty about the access method.

### Rescue plan at minute 15

- **Basic Memory installed but agent can't see tools:** leave the memory folder as files; proceed to code and graph. Retry MCP after the next break.
- **Python app won't run:** use `uv run --no-project --python 3.12 python -m app.server` after installation, or view the screenshot/prepared instructor app.
- **Student has no model authorization:** pair with a neighbor or inspect the memory manually and run the deterministic tests; no API key is necessary for the app itself.

## 6. Segment 20–30 — The memory model (talk track)

Open `source-notes/` next to `memory/` and show the distinction. Raw source documents explain *why* a rule exists; the memory notes summarize what the agent needs to act. Demonstrate `memory/decisions/DEC-001-distance.md`: frontmatter for `type`, `status`, `source`, `updated`, and the narrow design decision. Look at `[[APP-architecture]]` and `[[ISSUE-001-itinerary-distance]]`.

Use four rules of thumb on screen:

1. **Durable:** will this still matter next week or in another conversation?
2. **Actionable:** can the agent use it to select behavior, not just repeat a fact?
3. **Grounded:** can a reader trace it to evidence or a confirmed owner decision?
4. **Correctable:** can we supersede it without silently losing history?

Contrast **instructions** (`AGENTS.md`, how the agent should behave), **source evidence** (`source-notes/`), **curated memory** (`memory/`), and **indexes/search** (the Basic Memory local database). A knowledge graph can be as simple as file links; an inferred graph from Cognee is a different system with extraction errors and index freshness concerns. Don't call the viewer an autonomous graph database.

**Say:** “A memory store is useful when it's selective. A dumping ground of transcripts is not automatically a better memory.”

## 7. Segment 30–45 — Hands-on Exercise 1: Write useful memory

Open `exercises/01-create-memory.md` and ask attendees to paste its prompt. The intended output is `memory/decisions/DEC-004-itinerary-order.md` with `type: decision`, `status: active`, and `source: source-notes/product-brief.md`, stating user selection order must be maintained. Add a link to `DEC-004` in `memory/index.md` and to `DEC-001` in the new note.

**Check the result:** switch to the Memory graph tab and press **Refresh memory**. The graph should gain a node and at least one resolved edge. Click the new node; the inspector displays the real Markdown text. The UI polls for updates every six seconds when the tab is visible. The `unresolved links` count is a useful early-warning sign for typos and orphan links.

**If Basic Memory writes in its own format:** that's fine, as long as the generated `.md` file is in the intended `memory/` directory and the viewer can parse its H1 title and wikilinks. If the note is in a different Basic Memory project, fix project scope, not the graph rendering.

**Micro-discussion:** ask “Should we store the last 100 code search results?” Expected answer: no, they are noisy and re-queryable. “Should we store a user-approved rule about itinerary order?” Yes, with source and versioning.

## 8. Segment 45–60 — Hands-on Exercise 2: Make something happen

Open the app's Explore tab and select Cathedral Square → Gediminas' Tower → St. Anne's Church. Selected place count updates, but distance remains **Not yet**.

Explain the deliberately missing function in `app/geo.py` and the fixed API `haversine_km(lat1, lon1, lat2, lon2) -> float`. The code should use Earth radius **6371.0088 km**, input coordinates in degrees, and **return an unrounded float**. `app/itinerary.py` handles display rounding to one decimal place.

Paste the prompt from `exercises/02-build-feature.md`. Encourage participants to have the agent retrieve the decision and issue notes first, then implement only the one missing function.

**Tests:**

```sh
python -m unittest discover -s tests -v
```

**Expected before:** four geo tests fail with `NotImplementedError`; memory graph and server tests pass. **Expected after:** the distance tests pass and the browser displays a nonzero total in kilometres. The real-world *walking* distance is not shown or implied. Do not ask for authentication or geographic routing APIs.

**Instructor rescue:** if someone cannot complete the function within the coding window, show `solutions/geo_solution.py` and discuss the Haversine formula. Copy the solution into `app/geo.py` only as an explicit fallback. The purpose is *use of durable context*, not a contest in trigonometry.

## 9. Segment 60–71 — Fresh session, update, and stale-memory test

### First: Prove continuity

Have the students start a **new conversation in the same repository**, keeping Basic Memory pointed at the same project. Do not attach the earlier transcript. Paste `exercises/03-fresh-session.md`. The agent should retrieve DEC-001 and DEC-004 through MCP or read the Markdown directly, then report the current policies correctly.

### Then: Show that memory needs governance

The owner now wants **two decimal places** in kilometre display, replacing the earlier one-decimal rule. Create the evidence file `source-notes/change-request.md` (one sentence suffices). Ask the agent to mark DEC-001 superseded, create DEC-005 active, link it to the old decision, and then update `app/itinerary.py`, `app/static/main.js`, and the tests.

**Copy prompt from** `exercises/04-correct-memory.md`. Explain that a one-decimal assertion becoming outdated is a *test maintenance* lesson, not a bug in the new policy. A useful memory store should avoid retrieving both contradictory decisions as equally current.

**Expected in graph:** DEC-001 is displayed faded/superseded, DEC-005 is active, source is recorded, and links connect them. **Expected in app:** total distance now shows two decimals. **Expected in tests:** updated assertions pass. A fresh agent should prefer the active note.

**If short on time:** have the instructor demonstrate the correction while participants observe the graph, rather than requiring everyone to finish the code change.

## 10. Segment 71–79 — Switch tools without migrating memory

Preferred live demonstration: open a second, preconfigured IDE or coding agent connected to the **same** `vilnius-quest` Basic Memory project, open the same repository, and ask it for the current distance precision rule. It should identify DEC-005 as active and DEC-001 as superseded. Don't create a second memory folder or copy chat transcripts.

Universal fallback: run the Basic Memory CLI:

```sh
basic-memory project list
basic-memory tool search-notes "distance precision"
```

Then open `memory/decisions/` in a plain text editor. Even if Basic Memory's database vanished, the Markdown is still accessible. The CLI demonstration proves cross-client access to the memory engine; a text editor proves **data portability**. Neither proves that every IDE supports every model.

**Ask the room:** “Which part would we keep if tomorrow our agent vendor discontinued its service?” Correct answer: our sources, curated notes, links, tests, and governance practices. The MCP integration is replaceable.

## 11. Segment 79–86 — Buffer or advanced demo

First use this time to catch up anyone who hasn't reached the new-session test. If the room is on schedule, open the already-prepared Cognee instance. Explain:

- **Plain files:** direct and inspectable, no retrieval abstraction.
- **Basic Memory wiki:** Markdown + local indexing + hybrid search + MCP tools.
- **Graph engine (Cognee):** richer derived relationships and potentially automated extraction, but more storage, dependencies and validation.
- **Vector search:** good for semantically similar passages but not a substitute for approved decisions or clean entity relationships.

Show a query about DEC-001 and APP-architecture. Distinguish a relationship explicitly stated by a wikilink from one inferred by extraction. Acknowledge that a graph database's edges may be wrong or stale. The same Markdown can be ingested into Cognee, but that **does not** mean the Cognee graph is the canonical portable memory.

If Cognee is not prepared, skip it. Do not run `docker compose` from scratch in the room.

## 12. Segment 86–90 — Wrap-up and questions

**Closing script:** “Today our code changed twice, our conversation changed several times, and our agent could have changed too. The project's decisions didn't have to vanish. We stored a small amount of curated, linked, source-grounded memory outside the agent, used it in a new session, corrected it when requirements changed, and left it in a folder any tool can read.”

Ask participants to keep three habits: (1) record only durable, actionable facts, (2) attach provenance and supersede decisions, (3) test retrieval and correctness instead of assuming the agent remembers.

**Take-home work:** try an alternative editor/client, version the Markdown folder with Git, or use the optional `TheAlgorithms/Python` clone and an agent memory experiment. Headroom compression is an optional separate topic, not a component of the workshop's core promise.

## 13. Client compatibility and boundaries

| Environment | Setup path | Confidence and boundaries |
|---|---|---|
| **OpenCode 2 Desktop/CLI** | Project `opencode.jsonc`, `mcp.servers`, local `uvx` command | Documented primary; verify actual MCP call and project scope |
| **VS Code + Cline** | Cline MCP Servers UI, generated `cline-mcp.json` command/args | Documented primary; uses Cline's own settings, not VS Code Copilot's |
| **VS Code + Copilot** | MCP: Add Server, select Command; Copilot Global or workspace config according to installed version | Officially documented; harness/config location changes across versions |
| **Cursor** | `.cursor/mcp.json` or Settings → MCP | Published Basic Memory local integration |
| **Claude Code** | `claude mcp add --scope project ...`, then `/mcp` | Published local MCP support; needs account/model configured |
| **Codex CLI** | `codex mcp add ...`, then `codex mcp list` | Published local stdio support; model/auth separate |
| **Codex app** | Local HTTP MCP server at `http://127.0.0.1:8000/mcp`; keep process running | Different transport from CLI; app-version support varies |
| **JetBrains / PyCharm** | Settings → Tools → AI Assistant → MCP | JetBrains local command MCP supported, but certain local models cannot call external MCP tools |
| **Antigravity** | MCP management UI, local command if supported | Treat as **best effort** until tested on that exact build |
| **Other** | Any compatible local stdio MCP client or file-only fallback | Explicitly separate supported MCP from model choice |

**Operating systems:** local files and Python server are OS-neutral; the setup scripts provide platform-specific uv/Basic Memory installations. **Programming languages:** Markdown notes and MCP tools are language-neutral; building or testing another language's code requires that language's toolchain.

**Data controls:** Basic Memory's local server can keep the memory index on the user's machine. The user's selected LLM provider may still receive whichever notes the agent includes in prompts; do not describe that as entirely offline when inference is remote. Do not use the optional Basic Memory Cloud connection in a workshop positioned as local ownership.

## 14. Troubleshooting runbook

### “`uv` or `uvx` is not found.”

Run `uv --version` in a **new terminal**. On macOS/Linux, check `$HOME/.local/bin` and `$HOME/.cargo/bin` are in PATH. On Windows, re-open PowerShell after the official installer. If the app itself needs to run urgently, use an existing Python 3.10+ interpreter: `python -m app.server`. The browser app has no third-party package dependencies.

### “The Python app won't start or the page is blank.”

Check that you started it **from the repository root** via platform `run-*` script. Try `http://127.0.0.1:8765/api/health`. If occupied, run `python -m app.server --port 8766` and browse port 8766. No internet tiles or Google Maps API should be involved. Check browser console for JavaScript errors before changing Python packages.

### “I see the map but no distance.”

That's **expected before Exercise 2**. Run tests. Ensure the actual file edited was `app/geo.py`, not an unsaved copy. After implementing, refresh the browser. `app/itinerary.py` currently catches `NotImplementedError` through the server and sends `ready: false`.

### “The agent doesn't see Basic Memory tools.”

First run `basic-memory project list` and `basic-memory status --wait`. Check generated absolute launcher path in `integrations/generated/`. Verify the IDE is using the **repo root** (OpenCode project config lives there). Restart/reload the agent. Check the client MCP status, not only the model's prose. Cline and VS Code Copilot have different MCP configuration surfaces.

### “Basic Memory is connected, but it retrieves unrelated notes.”

Confirm `mcp --project vilnius-quest` was applied to the server process and that `basic-memory project list` maps the name to this repository's `memory/`. In Basic Memory 1.0, setting the CLI *default project* alone does not constrain every MCP tool call. Lock the project. Reindex with `basic-memory project index vilnius-quest` if notes were edited outside the app and not yet indexed.

### “The Markdown graph doesn't match the memory search.”

They are different views: the browser parses direct file wikilinks; Basic Memory builds an index that may also include semantic/observational relationships. The browser polls every six seconds, but try **Refresh memory**. Check whether notes landed in the right folder. Inspect the unresolved-links counter. Linking `[[Note Stem]]` needs the target note to have a matching filename stem or title.

### “Basic Memory wrote a note but nothing was saved.”

Inspect the MCP tool response and check the actual `memory/` path; Basic Memory might be writing to its `main` project instead. Use a local write with a full folder path or explicit project constraint. Confirm file timestamp, not just the assistant's statement.

### “The agent claims to remember but did no retrieval.”

Call this out respectfully. A correct guess or implicit project scan is not proof of MCP memory. Ask it to search for DEC-004 using the tool and identify the result ID/path. For file fallback, show a visible file read and explain the difference.

### “My model doesn't support tools.”

Select a tool-call-capable model through the participant's coding assistant, if available. JetBrains AI Assistant has documented limitations on external MCP tools with some local models. Do not change the memory layer because of this limitation; use file mode or pair with a neighbor.

### “The IDE doesn't inherit my terminal PATH.”

This is common with desktop apps. The generator uses an absolute `uvx` executable path in MCP snippets. If the executable moved, rerun `setup/configure_clients.py` and merge regenerated snippets. Check permissions and process launch logs. Restart the IDE after changing MCP config.

### “The first version of a decision is still showing.”

Inspect both old/new note statuses. The new active note must be linked to the old superseded one and ideally added to `memory/index.md`. Ask the agent to filter on active decisions or retrieve both and resolve by status and update date. This is the main lesson about memory correction.

### “Windows PowerShell refuses the setup script.”

Use the provided command with `-ExecutionPolicy Bypass -File` in the current invocation, not a permanent machine-wide execution-policy change. If organization policy blocks script execution, run official `uv` and Basic Memory installation steps manually and use `python -m app.server`.

### “The city is in the wrong place.”

This is **not a street map**. Place positions are projected from approximate coordinates onto an abstract city schematic. It deliberately avoids routing and live geolocation. The map is a teaching interface, not navigational advice.

### “Cognee / Headroom will not start.”

Skip it. These are optional after the core workshop. Do not debug Docker, CUDA, telemetry policy, or vendor-specific proxies at minute 60. The participant's Markdown notes, Basic Memory MCP and visible app fulfill the workshop objectives.

## 15. Instructor checklist and assessment

Before the room opens, confirm: [ ] base app loads [ ] memory graph renders [ ] tests fail only where expected [ ] one agent calls Basic Memory [ ] Basic Memory project locked [ ] completed instructor checkout available [ ] browser works offline [ ] fallback prompt printed [ ] optional Cognee already up if shown.

After Exercise 1, verify the graph has DEC-004. After Exercise 2, verify a passing `tests/test_geo.py` result. After Exercise 3, verify a **new chat**, not a continuation. After Exercise 4, verify DEC-001 superseded and DEC-005 active. After Exercise 5, verify another interface reads the same Markdown folder.

**Evidence-based scoring (informal):**

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| Source-grounded memory | None | Rule without provenance | Linked active note + source |
| Real retrieval | Guess / none | File read | Verified MCP read/search |
| Coding correctness | Not implemented | Partially working | Tests pass + correct label |
| Correction | Stale or overwritten | New note but conflicting | Superseded + linked replacement |
| Portability | Locked to one chat | Local files accessible | Another client or CLI uses same notes |

**Teaching principle:** don't fail a participant for an unsupported IDE when the data portability lesson still succeeds. Distinguish environment limitations from learning outcomes.

## 16. What to do with the memory after the workshop

1. Keep `memory/` in version control or an approved local folder. Avoid committing private information.
2. Separate authoritative source notes from synthesised memory notes.
3. Use indexes and wikilinks so the agent can progressively retrieve, rather than reading every file at every turn.
4. Periodically review active, obsolete, and contradictory decisions. Treat delete/correct/supersede as first-class operations.
5. Benchmark on a larger repo only after the small portable-memory loop works. Consider Cognee when relationship-heavy retrieval or semantic extraction justifies its complexity; use Headroom when *measured* context/token savings justify it.

## 17. Official documentation and instructor links

- Basic Memory local guide: https://docs.basicmemory.com/start-here/quickstart-local
- Basic Memory project registration and locking: https://docs.basicmemory.com/local/getting-started and https://docs.basicmemory.com/local/user-guide
- Basic Memory CLI reference: https://docs.basicmemory.com/local/cli-basics
- OpenCode 2 MCP server configuration: https://opencode.ai/docs/mcp-servers
- Cline docs: https://docs.cline.bot/
- VS Code agent MCP: https://code.visualstudio.com/docs/agent-customization/mcp-servers
- Cursor local MCP: https://docs.basicmemory.com/integrations/cursor
- Claude Code: https://docs.basicmemory.com/integrations/claude-code
- Codex CLI and app: https://docs.basicmemory.com/integrations/codex
- JetBrains AI Assistant MCP: https://www.jetbrains.com/help/ai-assistant/mcp.html
- Cognee upstream: https://github.com/topoteretes/cognee
- Headroom upstream: https://github.com/headroomlabs-ai/headroom

*Integration details reflect publicly documented behavior checked November 2026. Exact UI labels, server configurations and model availability can change; validate representative combinations in advance.*
