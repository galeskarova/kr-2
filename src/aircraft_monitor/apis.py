from abc import ABC, abstractmethod

import requests


class BaseAPI(ABC):
    """Абстрактный класс для работы с API."""

    @abstractmethod
    def get_country_bounds(self, country: str) -> tuple:
        """Возвращает координаты (south, north, west, east) boundingbox страны."""
        pass

    @abstractmethod
    def get_aeroplanes(self, bounds: tuple) -> list[dict]:
        """Возвращает список словарей с данными о самолётах в заданной области."""
        pass


class AeroplaneAPI(BaseAPI):
    """
    Конкретная реализация для Nominatim и OpenSky Network.
    """

    NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"
    OPENSKY_URL = "https://opensky-network.org/api/states/all"

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update(
            {"User-Agent": "AircraftMonitor/1.0 (educational project)"}
        )

    def get_country_bounds(self, country: str) -> tuple:
        """
        Получает boundingbox страны через Nominatim API.
        Возвращает (south, north, west, east).
        """
        params = {"q": country, "format": "json", "limit": 1}
        try:
            resp = self.session.get(self.NOMINATIM_URL, params=params, timeout=10)
            resp.raise_for_status()
            data = resp.json()
            if not data:
                raise ValueError(f"Страна '{country}' не найдена.")
            bbox = data[0]["boundingbox"]
            south, north, west, east = map(float, bbox)
            return south, north, west, east
        except requests.RequestException as e:
            raise ConnectionError(f"Ошибка запроса к Nominatim: {e}")

    def get_aeroplanes(self, bounds: tuple) -> list[dict]:
        """
        Получает данные о самолётах в прямоугольной области через OpenSky API.
        bounds = (south, north, west, east)
        Возвращает список словарей с ключами:
        icao24, callsign, origin_country, velocity, altitude, ...
        """
        south, north, west, east = bounds
        params = {"lamin": south, "lamax": north, "lomin": west, "lomax": east}
        try:
            resp = self.session.get(self.OPENSKY_URL, params=params, timeout=15)
            resp.raise_for_status()
            data = resp.json()
            states = data.get("states")
            if states is None:
                return []
            # Преобразуем массив в список словарей для удобства
            keys = [
                "icao24",
                "callsign",
                "origin_country",
                "time_position",
                "last_contact",
                "longitude",
                "latitude",
                "baro_altitude",
                "on_ground",
                "velocity",
                "true_track",
                "vertical_rate",
                "sensors",
                "geo_altitude",
                "squawk",
                "spi",
                "position_source",
            ]
            aeroplanes = []
            for state in states:
                plane_dict = dict(zip(keys, state))
                aeroplanes.append(plane_dict)
            return aeroplanes
        except requests.RequestException as e:
            raise ConnectionError(f"Ошибка запроса к OpenSky: {e}")
