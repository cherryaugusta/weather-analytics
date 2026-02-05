from weather_analytics.models import WeatherData
from weather_analytics.analytics import average_temperature, hottest_city


def test_average_temperature():
    data = [
        WeatherData("Delhi", 35, 60, 10),
        WeatherData("London", 20, 80, 5),
    ]
    assert average_temperature(data) == 27.5


def test_hottest_city():
    data = [
        WeatherData("Delhi", 35, 60, 10),
        WeatherData("London", 20, 80, 5),
    ]
    assert hottest_city(data) == "Delhi"
