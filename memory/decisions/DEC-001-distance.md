---
type: decision
id: DEC-001
status: superseded
source: source-notes/architecture-decisions.md
updated: '2026-12-02'
permalink: vilnius-quest/decisions/dec-001-distance
superseded_by: DEC-005
---

# DEC-001 Distance calculations

Use **great-circle (Haversine) distances** between geographic coordinates. Display **kilometres, rounded to one decimal place**. Label them *straight-line estimates*, never walking/driving route distances.

Keep the raw calculation unrounded in `app/geo.py`; presentation rounding happens in `app/itinerary.py`. Mean Earth radius: 6371.0088 km. No routing API or account is needed.

## Relationships
- supports [[APP-architecture]]
- informs [[ISSUE-001-itinerary-distance]]
- respects [[PREF-visitor-experience]]

## Review note
This is an active decision until superseded by a newer decision file. Do not silently overwrite prior decisions; link the replacement.


## Superseded
- Status changed to `superseded` on 2026-12-02 by [[DEC-005-distance-precision]].
- The one-decimal display rule above is historical and no longer active. The rest of this note (Haversine, straight-line labelling, unrounded raw calculation, radius) still holds through DEC-005.
- Kept for audit history.