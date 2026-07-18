import json
import os
from abc import ABC, abstractmethod
from typing import List

from .aeroplane import Aeroplane


class BaseSaver(ABC):
    """Абстрактный класс для работы с хранилищем данных о самолётах."""

    @abstractmethod
    def add_aeroplane(self, plane: Aeroplane) -> None:
        pass

    @abstractmethod
    def get_aeroplanes(self, **criteria) -> List[Aeroplane]:
        pass

    @abstractmethod
    def delete_aeroplane(self, plane: Aeroplane) -> None:
        pass


class JSONSaver(BaseSaver):
    """
    Сохраняет список самолётов в JSON-файл внутри папки data/.
    """

    DEFAULT_DIR = "data"

    def __init__(self, filename: str = "aeroplanes.json"):
        os.makedirs(self.DEFAULT_DIR, exist_ok=True)
        self.filepath = os.path.join(self.DEFAULT_DIR, filename)
        self._data: List[Aeroplane] = []
        self._load()

    def _load(self):
        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                raw = json.load(f)
            self._data = Aeroplane.cast_to_object_list(raw)
        except (FileNotFoundError, json.JSONDecodeError):
            self._data = []

    def _save(self):
        serializable = []
        for plane in self._data:
            serializable.append(
                {
                    "icao24": plane.icao24,
                    "callsign": plane.callsign,
                    "origin_country": plane.origin_country,
                    "velocity": plane.velocity,
                    "altitude": plane.altitude,
                    "latitude": plane.latitude,
                    "longitude": plane.longitude,
                }
            )
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(serializable, f, ensure_ascii=False, indent=2)

    def add_aeroplane(self, plane: Aeroplane):
        if plane not in self._data:
            self._data.append(plane)
            self._save()

    def get_aeroplanes(self, **criteria) -> List[Aeroplane]:
        result = self._data[:]
        for key, value in criteria.items():
            if key == "origin_country":
                result = [
                    p for p in result if p.origin_country.lower() == value.lower()
                ]
            elif key == "callsign":
                result = [p for p in result if p.callsign.lower() == value.lower()]
        return result

    def delete_aeroplane(self, plane: Aeroplane):
        if plane in self._data:
            self._data.remove(plane)
            self._save()
