# Change request: two-decimal distance display

Confirmed requirement:

Display all itinerary distances in kilometres rounded to two decimal places instead of one. Keep the underlying calculations at full precision and continue labeling distances as straight-line estimates, not walking distances.

Scope notes:
- Applies to all displayed itinerary distances: segment distances and the total.
- Full-precision calculation stays unrounded in `app/geo.py`; presentation rounding happens in `app/itinerary.py` and the frontend display.
- Straight-line labelling remains required.
