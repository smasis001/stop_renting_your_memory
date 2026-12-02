---
type: decision
id: DEC-002
status: active
source: source-notes/architecture-decisions.md
updated: 2026-11-29
permalink: vilnius-quest/decisions/dec-002-dataset
---

# DEC-002 Local landmarks dataset

The app ships with ten local places in `app/data/vilnius_places.json`, approximate coordinates, and short descriptions. It must function without network access. The map is a geographic *schematic*; it does not include street routing or authoritative travel times.

Never claim that straight-line distance equals travel distance. Avoid fetching arbitrary remote sources at runtime for the core exercise.

## Relationships
- supports [[APP-architecture]]
- follows [[PREF-visitor-experience]]