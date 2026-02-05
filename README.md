# Weather Analytics System

## Overview

The Weather Analytics System is a structured Python project that models weather observations and performs basic analytical operations on them.  
The project focuses on clean architecture, explicit domain modeling, validation, automated testing, and continuous integration.

Each weather observation is represented as a strongly defined domain object, enabling safe and predictable processing of weather-related data.

---

## Disclaimer

This project is created **exclusively for educational purposes and portfolio demonstration**.  
It is **not intended for production use**, meteorological forecasting, safety-critical systems, or operational decision-making.

All cities, values, and examples used in this repository are fictional or illustrative.  
Use of this code is entirely at the user’s own discretion and risk.

---

## Motivation

A minimal weather data example demonstrates syntax but does not reflect how real-world Python systems are structured.  
This project extends that idea into a modular, testable, and maintainable codebase that mirrors common professional development practices.

---

## High-Level Improvements Over the Original Code

Compared to a basic class definition, this project introduces:

- Explicit domain modeling
- Centralized validation and error handling
- Controlled access to internal state
- Parameterized business rules
- Separation of domain logic and analytics
- Automated unit testing
- Continuous integration via GitHub Actions
- Clear repository and package structure

---

## Repository Structure

weather-analytics/
│
├── src/
│ └── weather_analytics/
│ ├── __init__.py
│ ├── exceptions.py
│ ├── models.py
│ ├── analytics.py
│ └── validators.py
│
├── tests/
│ ├── __init__.py
│ ├── test_weatherdata.py
│ └── test_analytics.py
│
├── .github/
│ └── workflows/
│ └── ci.yml
│
├── .gitignore
├── pyproject.toml
├── README.md
└── LICENSE

---

## Architecture Overview

### Domain Layer

- `WeatherData` represents a single weather observation.
- Internal state is validated and exposed through read-only properties.
- Domain behavior is expressed through clear, intention-revealing methods.

### Analytics Layer

- Aggregation and analysis logic is separated from domain entities.
- This prevents domain objects from becoming tightly coupled to reporting logic.

### Testing Layer

- Unit tests verify both valid behavior and invalid input handling.
- Pytest is used for concise and readable test definitions.

### Automation

- GitHub Actions runs the test suite on every push and pull request.

---

## Usage Example

```python
from weather_analytics.models import WeatherData

weather = WeatherData("Delhi", 35, 60, 15)

print(weather.is_hot())    # True
print(weather.is_windy())  # False
```

## Testing

Run the test suite locally:
pytest
The tests cover:
• Validation of weather parameters
• Threshold-based evaluations
• Analytical computations

## Continuous Integration

A GitHub Actions workflow automatically executes the test suite using Python 3.12 whenever changes are pushed or proposed.

## Technologies Used

• Python 3.14.2
• Pytest
• GitHub Actions
• Dataclasses
• Static type hints

## License

This project is licensed under the MIT License.
See the [LICENSE](https://github.com/cherryaugusta/weather-analytics/blob/main/LICENSE) file for details.
