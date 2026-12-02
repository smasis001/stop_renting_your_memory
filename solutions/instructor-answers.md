# Instructor answer key

## Exercise 1: Write memory
Create a note `memory/decisions/DEC-004-itinerary-order.md` with status `active`, source `source-notes/product-brief.md`, and a wikilink to `[[DEC-001-distance]]`. State that the visitor's click order is maintained; do not auto-sort.

## Exercise 2: Implement distance
`solutions/geo_solution.py` includes the minimal implementation. Copy its function into `app/geo.py`, save, then run `python -m unittest discover -s tests -v`. Refresh the web page and select at least two attractions; the distance now appears. Do not copy over the skeleton until the participant has attempted it.

## Exercise 3: New-session recall
Use a fresh agent conversation and ask for current distance and itinerary rules. It should retrieve DEC-001 and DEC-004 using memory tools, not rely on previous chat. Verify the call/response or inspect Basic Memory activity. For participants without MCP, read `memory/index.md` manually and be explicit this is the file fallback.

## Exercise 4: Correct stale memory
Update DEC-001 to status `superseded` and create `DEC-005-distance-precision.md` with `status: active`, specifying **two decimal places** for displayed kilometre distances (previously one). Link the notes. Ask the fresh-session agent to update `app/itinerary.py` rounding from 1 to 2 based on the current policy. Test that `tests/test_geo.py` expects the original 1-digit policy, then have the agent update tests too. The automatic base grader will flag that difference until tests are updated; this is intentional and is an opportunity to discuss evolving acceptance criteria.

## Exercise 5: Portability
Connect another IDE or use the CLI (`basic-memory tool search-notes 'distance'`) and verify it reads the same Markdown folder. No migration/import should be needed when both clients point to the same locked Basic Memory project.
