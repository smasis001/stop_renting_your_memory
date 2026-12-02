# Instructions for any coding agent in this repository

1. Before modifying the application, read `memory/index.md` and only the linked notes relevant to the task. When connected, use the **Basic Memory MCP** tools to search/read notes rather than injecting the whole memory folder into your prompt.
2. Check `source-notes/` when a memory claim needs provenance. Cite the exact source filename when stating a design rule.
3. Store only durable, verified decisions and constraints. No secrets, personal data, raw transcripts or transient logs. When a decision changes, mark the old note superseded and link a new active note.
4. Do not treat Basic Memory's local index as the portable artifact. The canonical portable artifact is `memory/*.md`. Other agents should be able to read it as ordinary files.
5. This is a Python standard-library backend with ordinary HTML, CSS and JavaScript frontend. No additional package is required for the app itself. Keep it offline-first.
6. Acknowledge that the city map is schematic and distances are straight-line estimates, not walking-route estimates. Preserve attraction click order.
7. Run `python -m unittest discover -s tests -v`. In the starter project the Haversine tests intentionally fail until Exercise 2 is solved.
8. If Basic Memory MCP is absent, read/write Markdown in `memory/` directly and explain that you are using file-based fallback. Do not claim MCP tools were called.
