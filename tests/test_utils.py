import unittest

from src.aircraft_monitor.aeroplane import Aeroplane
from src.aircraft_monitor.utils import (
    filter_aeroplanes,
    get_aeroplanes_by_altitude,
    get_top_n,
    sort_aeroplanes,
)


class TestUtils(unittest.TestCase):
    def setUp(self):
        self.planes = [
            Aeroplane("1", "A1", "Russia", 250, 11000),
            Aeroplane("2", "B2", "USA", 300, 12000),
            Aeroplane("3", "C3", "Russia", 200, 9000),
            Aeroplane("4", "D4", "China", 280, 10000),
        ]

    def test_filter_by_country(self):
        res = filter_aeroplanes(self.planes, ["Russia"])
        self.assertEqual(len(res), 2)
        self.assertTrue(all(p.origin_country == "Russia" for p in res))

    def test_filter_empty_countries(self):
        res = filter_aeroplanes(self.planes, [])
        self.assertEqual(len(res), 4)

    def test_altitude_range(self):
        res = get_aeroplanes_by_altitude(self.planes, "10000 - 12000")
        self.assertEqual(len(res), 3)

    def test_altitude_range_invalid(self):
        with self.assertRaises(ValueError):
            get_aeroplanes_by_altitude(self.planes, "10000")

    def test_sort_altitude(self):
        sorted_p = sort_aeroplanes(self.planes, "altitude")
        self.assertEqual(sorted_p[0].altitude, 12000)

    def test_sort_speed(self):
        sorted_p = sort_aeroplanes(self.planes, "speed")
        self.assertEqual(sorted_p[0].velocity, 300)

    def test_top_n(self):
        top = get_top_n(self.planes, 2)
        self.assertEqual(len(top), 2)
