# Exercise 5 — Move the memory without moving the chat (8 min)

**Goal:** show that the memory is independent of a specific model or agent UI.

Option A (fast and universal): query the *same* folder through the Basic Memory CLI:

```sh
basic-memory project list
basic-memory tool search-notes "distance precision"
```

Option B (for those with a second IDE ready): register the same locked project using `integrations/README.md`, open this repo, and ask the new coding agent which decision is active. Do not import/export a new proprietary memory database.

Option C (no MCP): open `memory/index.md` in a plain text editor, inspect the linked decision notes, and demonstrate that source data remains readable without any app or model. This proves file portability, not MCP retrieval.

**Talk about:** portability of the *data* vs portability of the *tool protocol* vs availability of *models* in each coding assistant.
