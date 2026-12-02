---
title: DEC-004-itinerary-order
type: decision
permalink: vilnius-quest/decisions/dec-004-itinerary-order
id: DEC-004
status: active
source: source-notes/product-brief.md
updated: 2026-12-02
---

# DEC-004 Itinerary order

The app preserves the visitor's **click (selection) order** for itinerary stops. It does **not** automatically optimize, reorder, or shortest-path the itinerary. Segment and total distances are computed in that same visitor order, as stated in [[DEC-001-distance]].

Reordering happens only if the visitor explicitly asks for it.

## Relationships
- follows [[DEC-001-distance]]
- respects [[PREF-visitor-experience]]
- informs [[ISSUE-001-itinerary-distance]]

## Source
- `source-notes/product-brief.md`: "The tour stops should stay in **selection order**."