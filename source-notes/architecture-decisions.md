# Original architecture decisions (raw source)

Decision A: Python stdlib HTTP server plus ordinary HTML/CSS/JS; no npm dependencies. Use `http://127.0.0.1:8765` as the default local address.

Decision B: 10 locations and approximate coordinates live in `app/data/vilnius_places.json`.

Decision C: mean Earth radius 6371.0088 km; Haversine great-circle formula; use one decimal place in the initial display.

Decision D: leave the geodesic function as an exercise. Make the initial map and memory graph work without the solution.
