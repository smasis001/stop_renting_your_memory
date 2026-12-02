# Technical overview (raw source)

Python modules: `app.server`, `app.geo`, `app.itinerary`, `app.memory_graph`.
Endpoints: `/api/health`, `/api/places`, `/api/itinerary?ids=a,b`, `/api/memory/graph`.
Frontend: `app/static`. The memory viewer does not contain an independent database; it reads Markdown files each time.
Test runner: `python -m unittest discover -s tests -v`.
