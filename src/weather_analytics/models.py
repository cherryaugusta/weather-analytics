from __future__ import annotations
from dataclasses import dataclass, field

from .validators import (
    validate_temperature,
    validate_humidity,
    validate_wind_speed,
)


@dataclass(slots=True)
class WeatherData:
    city: str
    _temperature: float = field(repr=False)
    _humidity: float = field(repr=False)
    _wind_speed: float = field(repr=False)

    def __post_init__(self) -> None:
        validate_temperature(self._temperature)
        validate_humidity(self._humidity)
        validate_wind_speed(self._wind_speed)

    @property
    def temperature(self) -> float:
        return self._temperature

    @property
    def humidity(self) -> float:
        return self._humidity

    @property
    def wind_speed(self) -> float:
        return self._wind_speed

    def is_hot(self, threshold: float = 30.0) -> bool:
        return self._temperature > threshold

    def is_windy(self, threshold: float = 20.0) -> bool:
        return self._wind_speed > threshold
