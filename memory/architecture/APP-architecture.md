---
type: architecture
status: active
source: source-notes/technical-overview.md
updated: 2026-11-29
permalink: vilnius-quest/architecture/app-architecture
---

# APP-architecture

The backend is Python standard-library `http.server` in `app/server.py`, with read-only JSON endpoints for places, itineraries, and memory. The frontend is `app/static/index.html`, `site.css`, `main.js` and `memory.js`; no API key or framework build is required.

`app/geo.py` holds a pure Haversine function. `app/itinerary.py` preserves user selection order and computes straight-line segment distances. `app/memory_graph.py` parses Markdown links into a *viewer graph* and is **not Basic Memory's retrieval index**.

Automated acceptance tests use `python -m unittest discover -s tests -v`.

## Relationships
- implements [[DEC-001-distance]]
- implements [[DEC-002-dataset]]
- affected by [[ISSUE-001-itinerary-distance]]