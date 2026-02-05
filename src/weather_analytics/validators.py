from .exceptions import (
    InvalidTemperatureError,
    InvalidHumidityError,
    InvalidWindSpeedError,
)


def validate_temperature(temperature: float) -> None:
    if temperature < -90 or temperature > 60:
        raise InvalidTemperatureError(
            "Temperature must be between -90 and 60 degrees Celsius."
        )


def validate_humidity(humidity: float) -> None:
    if humidity < 0 or humidity > 100:
        raise InvalidHumidityError(
            "Humidity must be between 0 and 100 percent."
        )


def validate_wind_speed(wind_speed: float) -> None:
    if wind_speed < 0:
        raise InvalidWindSpeedError(
            "Wind speed must be a non-negative value."
        )
