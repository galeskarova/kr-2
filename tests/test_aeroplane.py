import unittest

from src.aircraft_monitor.aeroplane import Aeroplane


class TestAeroplane(unittest.TestCase):
    def test_create_valid(self):
        plane = Aeroplane("abc123", "AFL123", "Russia", 250.5, 10000.0)
        self.assertEqual(plane.icao24, "abc123")
        self.assertEqual(plane.callsign, "AFL123")
        self.assertEqual(plane.origin_country, "Russia")
        self.assertEqual(plane.velocity, 250.5)
        self.assertEqual(plane.altitude, 10000.0)

    def test_invalid_velocity(self):
        with self.assertRaises(ValueError):
            Aeroplane("abc", "CALL", "USA", -10.0, 5000)

    def test_invalid_altitude(self):
        with self.assertRaises(ValueError):
            Aeroplane("abc", "CALL", "USA", 200, -500)

    def test_none_velocity(self):
        plane = Aeroplane("abc", "CALL", "USA", None, 5000)
        self.assertEqual(plane.velocity, 0.0)

    def test_comparison_altitude(self):
        p1 = Aeroplane("1", "A", "R", 100, 9000)
        p2 = Aeroplane("2", "B", "R", 120, 10000)
        self.assertTrue(p1 < p2)
        self.assertEqual(p1.compare_altitude(p2), -1)
        self.assertEqual(p2.compare_altitude(p1), 1)

    def test_comparison_speed(self):
        p1 = Aeroplane("1", "A", "R", 100, 9000)
        p2 = Aeroplane("2", "B", "R", 120, 10000)
        self.assertEqual(p1.compare_speed(p2), -1)
        self.assertEqual(p2.compare_speed(p1), 1)

    def test_cast_to_object_list(self):
        raw = [
            {
                "icao24": "abc",
                "callsign": "TST1",
                "origin_country": "Russia",
                "velocity": 200,
                "baro_altitude": 11000,
            },
            {
                "icao24": "def",
                "callsign": "",
                "origin_country": "",
                "velocity": None,
                "baro_altitude": None,
            },
        ]
        planes = Aeroplane.cast_to_object_list(raw)
        self.assertEqual(len(planes), 2)
        self.assertEqual(planes[1].velocity, 0.0)

    def test_equality(self):
        p1 = Aeroplane("abc", "A", "R", 100, 5000)
        p2 = Aeroplane("abc", "B", "R", 200, 6000)
        self.assertEqual(p1, p2)
