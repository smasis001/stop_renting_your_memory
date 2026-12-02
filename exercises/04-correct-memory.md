# Exercise 4 — Correct a decision without accumulating contradictions (11 min)

The owner has changed the requirement: **show kilometre distances rounded to two decimal places instead of one**. The raw calculation should still be full precision; units remain kilometres and distances remain straight-line estimates.

**Agent prompt:**

> This is a new, confirmed requirement: display segment and total kilometre distances to TWO decimal places. Supersede the old one-decimal display decision; create a new *active* DEC-005-distance-precision note with source `source-notes/change-request.md` and link the new/old notes. Keep the earlier decision for audit history. Update `app/itinerary.py`, the browser display, and tests to comply. Use memory tools to save/retrieve the current rule, and tell me how you avoided stale memory.

**First:** create `source-notes/change-request.md` containing the confirmed request (or use the included reference text in `solutions/instructor-answers.md`). **Verify:** the graph shows an active new decision and a superseded old decision. Run the updated test suite. The original test expectation of one decimal place must be changed, not silently ignored.
