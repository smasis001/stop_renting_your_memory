"""Itinerary calculations. Keep selection order; do not optimize the route."""

from .geo import haversine_km


def build_itinerary(places: list[dict]) -> dict:
    """Return segments and rounded totals in kilometres (straight line, not walking)."""
    segments = []
    total = 0.0
    for left, right in zip(places, places[1:]):
        distance = haversine_km(left["lat"], left["lon"], right["lat"], right["lon"])
        if not isinstance(distance, (float, int)) or distance < 0:
            raise ValueError("distance must be nonnegative")
        total += distance
        segments.append({"from": left["id"], "to": right["id"], "km": round(distance, 2)})
    return {"ready": True, "segments": segments, "total_km": round(total, 2), "unit": "km", "method": "straight-line"}
