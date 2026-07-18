from typing import List

from .aeroplane import Aeroplane


def filter_aeroplanes(planes: List[Aeroplane], countries: List[str]) -> List[Aeroplane]:
    """Возвращает самолёты, страна регистрации которых входит в переданный список."""
    if not countries:
        return planes
    countries_lower = [c.lower() for c in countries]
    return [p for p in planes if p.origin_country.lower() in countries_lower]


def get_aeroplanes_by_altitude(
    planes: List[Aeroplane], altitude_range: str
) -> List[Aeroplane]:
    """
    Фильтрует самолёты по диапазону высот.
    Формат строки: "min - max", например "5000 - 10000".
    """
    try:
        parts = altitude_range.split("-")
        min_alt = float(parts[0].strip())
        max_alt = float(parts[1].strip())
    except (ValueError, IndexError):
        raise ValueError("Неверный формат диапазона. Пример: '5000 - 10000'")
    return [p for p in planes if min_alt <= p.altitude <= max_alt]


def sort_aeroplanes(planes: List[Aeroplane], by: str = "altitude") -> List[Aeroplane]:
    """
    Сортирует самолёты по указанному полю.
    by: 'altitude' (по убыванию высоты) или 'speed' (по убыванию скорости).
    """
    if by == "altitude":
        return sorted(planes, key=lambda p: p.altitude, reverse=True)
    elif by == "speed":
        return sorted(planes, key=lambda p: p.velocity, reverse=True)
    else:
        raise ValueError("Параметр 'by' должен быть 'altitude' или 'speed'")


def get_top_n(planes: List[Aeroplane], n: int) -> List[Aeroplane]:
    """Возвращает первые n элементов из отсортированного списка."""
    return planes[:n]
