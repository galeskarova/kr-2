import unittest
from unittest.mock import MagicMock, patch

from src.aircraft_monitor.apis import AeroplaneAPI


class TestAPI(unittest.TestCase):
    @patch("src.aircraft_monitor.apis.requests.Session.get")
    def test_get_country_bounds(self, mock_get):
        mock_resp = MagicMock()
        mock_resp.json.return_value = [
            {"boundingbox": ["40.0", "45.0", "30.0", "35.0"]}
        ]
        mock_resp.raise_for_status = MagicMock()
        mock_get.return_value = mock_resp

        api = AeroplaneAPI()
        bounds = api.get_country_bounds("Testland")
        self.assertEqual(bounds, (40.0, 45.0, 30.0, 35.0))

    @patch("src.aircraft_monitor.apis.requests.Session.get")
    def test_get_aeroplanes(self, mock_get):
        mock_resp = MagicMock()
        mock_resp.json.return_value = {
            "states": [
                [
                    "abc123",
                    "AFL123",
                    "Russia",
                    123456,
                    123456,
                    37.6,
                    55.7,
                    10000.0,
                    False,
                    230.0,
                    180.0,
                    0.0,
                    None,
                    10050.0,
                    "1000",
                    False,
                    0,
                ]
            ]
        }
        mock_resp.raise_for_status = MagicMock()
        mock_get.return_value = mock_resp

        api = AeroplaneAPI()
        planes = api.get_aeroplanes((40, 45, 30, 35))
        self.assertEqual(len(planes), 1)
        self.assertEqual(planes[0]["callsign"], "AFL123")
        self.assertEqual(planes[0]["baro_altitude"], 10000.0)
