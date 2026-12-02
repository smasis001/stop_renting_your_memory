# Exercise 1 — Turn project notes into portable memory (15 min)

**Goal:** learn the difference between original source text and curated, reviewable memory. Open the browser's **Memory graph** tab. Inspect `source-notes/product-brief.md`, `source-notes/architecture-decisions.md`, and `memory/index.md`.

**Agent prompt (paste into your chosen coding agent):**

> Use Basic Memory MCP to search this project's memory about itinerary ordering and display distances. Read the original requirements in `source-notes/product-brief.md`. Create a new *active* memory note `DEC-004-itinerary-order` in the `decisions/` memory folder that states: the app preserves the visitor's click order and does not auto-optimize the itinerary. Include the source path and link it to `[[DEC-001-distance]]`. Add a link to it in `memory/index.md`. Do not store the full transcript or any secrets. Confirm the actual MCP tools used.

**Verify:** the `memory/decisions/` folder gains a Markdown file with a status and source; refresh the graph and see a new linked node. If MCP is unavailable, write the Markdown directly and explicitly acknowledge the fallback.
