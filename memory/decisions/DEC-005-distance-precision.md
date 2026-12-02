---
title: DEC-005-distance-precision
type: decision
permalink: vilnius-quest/decisions/dec-005-distance-precision
id: DEC-005
status: active
source: source-notes/change-request.md
supersedes: DEC-001
updated: '2026-12-02'
---

# DEC-005 Distance display precision

Supersedes [[DEC-001-distance]] for display precision only.

Display **all itinerary distances in kilometres, rounded to two decimal places**: each segment distance and the total. The earlier one-decimal display rule in DEC-001 is no longer active.

Unchanged from DEC-001:
- Use great-circle (Haversine) distances; Earth mean radius 6371.0088 km.
- Label every distance as a *straight-line estimate*, never a walking or driving route distance.
- Keep the raw calculation unrounded in `app/geo.py`. Sum segments at full precision in `app/itinerary.py`, and round only for presentation (the total is rounded once, not the sum of rounded segments).

## Relationships
- supersedes [[DEC-001-distance]]
- follows [[DEC-004-itinerary-order]]
- informs [[ISSUE-001-itinerary-distance]]
- respects [[PREF-visitor-experience]]

## Source
- `source-notes/change-request.md`: "Display all itinerary distances in kilometres rounded to two decimal places instead of one."

## Review note
Active until superseded by a newer decision file. Earlier decisions stay for audit history; do not silently overwrite them.
