"""Instructor reference; copy only the function into app/geo.py in a participant checkout."""
from math import asin, cos, radians, sin, sqrt


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    r = 6371.0088
    p1, p2 = radians(lat1), radians(lat2)
    dp = radians(lat2 - lat1)
    dl = radians(lon2 - lon1)
    a = sin(dp / 2)**2 + cos(p1) * cos(p2) * sin(dl / 2)**2
    return 2 * r * asin(min(1, sqrt(a)))
