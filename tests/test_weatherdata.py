import pytest
from weather_analytics.models import WeatherData
from weather_analytics.exceptions import InvalidTemperatureError


def test_is_hot():
    weather = WeatherData("Delhi", 35, 60, 15)
    assert weather.is_hot() is True


def test_is_windy():
    weather = WeatherData("Mumbai", 28, 70, 25)
    assert weather.is_windy() is True


def test_invalid_temperature():
    with pytest.raises(InvalidTemperatureError):
        WeatherData("Mars", 120, 20, 10)
