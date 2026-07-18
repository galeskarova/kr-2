from typing import Optional


class Aeroplane:
    """
    Класс, представляющий один самолёт.
    Атрибуты: icao24, позывной, страна регистрации, скорость, высота (baro_altitude),
    географические координаты (latitude, longitude).
    """

    def __init__(
        self,
        icao24: str,
        callsign: str,
        origin_country: str,
        velocity: Optional[float],
        altitude: Optional[float],
        latitude: Optional[float] = None,
        longitude: Optional[float] = None,
    ):
        self.__icao24 = icao24
        self.__callsign = callsign.strip() if callsign else "N/A"
        self.__origin_country = origin_country.strip() if origin_country else "Unknown"
        self.velocity = velocity  # вызовет сеттер с валидацией
        self.altitude = altitude  # вызовет сеттер с валидацией
        self.__latitude = latitude
        self.__longitude = longitude

    # --- Геттеры ---
    @property
    def icao24(self) -> str:
        return self.__icao24

    @property
    def callsign(self) -> str:
        return self.__callsign

    @property
    def origin_country(self) -> str:
        return self.__origin_country

    @property
    def velocity(self) -> float:
        return self.__velocity

    @property
    def altitude(self) -> float:
        return self.__altitude

    @property
    def latitude(self) -> Optional[float]:
        return self.__latitude

    @property
    def longitude(self) -> Optional[float]:
        return self.__longitude

    # --- Сеттеры с валидацией ---
    @velocity.setter
    def velocity(self, value: Optional[float]):
        if value is None:
            self.__velocity = 0.0
        elif value < 0:
            raise ValueError("Скорость не может быть отрицательной")
        else:
            self.__velocity = float(value)

    @altitude.setter
    def altitude(self, value: Optional[float]):
        if value is None:
            self.__altitude = 0.0
        elif value < 0:
            raise ValueError("Высота не может быть отрицательной")
        else:
            self.__altitude = float(value)

    # --- Методы сравнения ---
    def __lt__(self, other: "Aeroplane") -> bool:
        """Сравнение по высоте (для сортировки по возрастанию высоты)."""
        return self.altitude < other.altitude

    def __eq__(self, other: "Aeroplane") -> bool:
        return self.icao24 == other.icao24

    def compare_speed(self, other: "Aeroplane") -> int:
        """
        Сравнение по скорости.
        Возвращает -1, 0 или 1 (self медленнее, равны, быстрее).
        """
        if self.velocity < other.velocity:
            return -1
        elif self.velocity > other.velocity:
            return 1
        else:
            return 0

    def compare_altitude(self, other: "Aeroplane") -> int:
        """
        Сравнение по высоте.
        Возвращает -1, 0 или 1.
        """
        if self.altitude < other.altitude:
            return -1
        elif self.altitude > other.altitude:
            return 1
        else:
            return 0

    def __repr__(self):
        return (
            f"Aeroplane({self.callsign}, {self.origin_country}, "
            f"spd={self.velocity:.1f} m/s, alt={self.altitude:.1f} m)"
        )

    @classmethod
    def cast_to_object_list(cls, raw_data: list[dict]) -> list["Aeroplane"]:
        """Преобразует список словарей (из API) в список объектов Aeroplane."""
        aeroplanes = []
        for item in raw_data:
            try:
                plane = cls(
                    icao24=item.get("icao24", ""),
                    callsign=item.get("callsign", ""),
                    origin_country=item.get("origin_country", ""),
                    velocity=item.get("velocity"),
                    altitude=item.get("baro_altitude"),
                    latitude=item.get("latitude"),
                    longitude=item.get("longitude"),
                )
                aeroplanes.append(plane)
            except Exception:
                # Пропускаем некорректные записи
                continue
        return aeroplanes
