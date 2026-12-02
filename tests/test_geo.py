import math
import unittest
from app.geo import haversine_km
from app.itinerary import build_itinerary


class GeoTests(unittest.TestCase):
    def test_same_point(self):
        self.assertEqual(haversine_km(54.68, 25.28, 54.68, 25.28), 0)

    def test_equatorial_degree(self):
        self.assertAlmostEqual(haversine_km(0, 0, 0, 1), 111.195, delta=0.02)

    def test_symmetry(self):
        a = haversine_km(54.68, 25.29, 54.685, 25.28)
        b = haversine_km(54.685, 25.28, 54.68, 25.29)
        self.assertTrue(math.isfinite(a))
        self.assertAlmostEqual(a, b, places=9)

    def test_order_and_rounding(self):
        places = [
            {"id": "x", "lat": 0, "lon": 0},
            {"id": "y", "lat": 0, "lon": 1},
            {"id": "z", "lat": 0, "lon": 2},
        ]
        result = build_itinerary(places)
        self.assertEqual(result["total_km"], 222.39)
        self.assertEqual(result["segments"][0]["from"], "x")
        self.assertEqual(result["segments"][1]["to"], "z")
        self.assertEqual(result["segments"][0]["km"], 111.20)
        self.assertEqual(result["method"], "straight-line")

    def test_total_uses_full_precision_segments(self):
        places = [{"id": str(i), "lat": 0, "lon": i * 0.001} for i in range(11)]
        result = build_itinerary(places)
        self.assertEqual(result["total_km"], 1.11)
        self.assertEqual(sum(s["km"] for s in result["segments"]), 1.1)


if __name__ == "__main__":
    unittest.main()
