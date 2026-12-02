# Exercise 2 — Build one small feature with remembered rules (15 min)

**Goal:** complete the missing great-circle distance function; the visible app updates without needing a routing service.

**Agent prompt:**

> Read the current active project memory on distance policy, architecture, and existing issue ISSUE-001. Implement `haversine_km` in `app/geo.py` using only Python's standard library. Keep input/output API unchanged; never round inside the geodesic function. Do not change the itinerary ordering or call a remote routing API. Run `python -m unittest discover -s tests -v` and explain which decision notes guided your work.

**Verify:** all four geodesic tests pass, the map still works, and two selected landmarks show a kilometre total labeled a straight-line estimate. A solution is in `solutions/geo_solution.py` for instructors.
