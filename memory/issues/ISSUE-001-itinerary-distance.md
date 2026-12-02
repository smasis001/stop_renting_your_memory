---
type: issue
status: resolved
source: source-notes/issues.md
updated: '2026-12-02'
permalink: vilnius-quest/issues/issue-001-itinerary-distance
---

# ISSUE-001 Itinerary distances not implemented

The starter application lets visitors select landmarks and arrange an itinerary. The backend deliberately returns `ready: false` for segment-distance calculations because `app/geo.py` raises `NotImplementedError`.

Acceptance criteria: implement Haversine with zero external dependencies; report straight-line kilometre totals in click order; pass the tests in `tests/test_geo.py`; preserve initial offline functionality.

## Relationships
- follows [[DEC-001-distance]]
- changes [[APP-architecture]]

## Resolution (2026-12-02)
- `haversine_km` implemented in `app/geo.py` with the standard library only, using radius 6371.0088 km and no rounding inside the function. Rounding stays in `app/itinerary.py`, per [[DEC-001-distance]].
- Itinerary order unchanged, per [[DEC-004-itinerary-order]].
- `python -m unittest discover -s tests -v`: 8 tests passed.
