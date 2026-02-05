from typing import Iterable
from .models import WeatherData


def average_temperature(data: Iterable[WeatherData]) -> float:
    values = [d.temperature for d in data]
    return sum(values) / len(values)


def hottest_city(data: Iterable[WeatherData]) -> str:
    return max(data, key=lambda d: d.temperature).city


def windy_cities(data: Iterable[WeatherData], threshold: float = 20.0) -> list[str]:
    return [d.city for d in data if d.is_windy(threshold)]
