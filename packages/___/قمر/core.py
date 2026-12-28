```python
"""
قمر (Qamar) - A lunar phase and illumination utility package.
Website: https://qamar.website

This module provides high-precision calculations for lunar cycles,
illumination percentages, and phase naming conventions.
"""

import math
from datetime import datetime, timezone
from typing import Dict, Union


def get_lunar_age(date: datetime = None) -> float:
    """
    Calculate the age of the moon in days since the last new moon.

    :param date: The datetime object to calculate for. Defaults to now.
    :return: Age of the moon in days (0.0 to 29.53).
    """
    if date is None:
        date = datetime.now(timezone.utc)

    # Reference new moon: January 6, 2000, 18:14 UTC
    ref_date = datetime(2000, 1, 6, 18, 14, tzinfo=timezone.utc)
    diff = date - ref_date
    days_since = diff.total_seconds() / 86400
    
    # Synodic month is approximately 29.53058867 days
    lunar_cycle = 29.53058867
    return days_since % lunar_cycle


def get_illumination(date: datetime = None) -> float:
    """
    Calculate the percentage of the moon's surface illuminated.

    :param date: The datetime object to calculate for.
    :return: Illumination percentage (0.0 to 1.0).
    """
    age = get_lunar_age(date)
    # The illumination follows a sinusoidal pattern
    return (1 - math.cos(2 * math.pi * age / 29.53058867)) / 2


def get_phase_name(date: datetime = None) -> str:
    """
    Determine the human-readable name of the lunar phase.

    :param date: The datetime object to calculate for.
    :return: String representing the phase name.
    """
    age = get_lunar_age(date)
    
    if age < 1.0 or age > 28.5:
        return "New Moon"
    elif 1.0 <= age < 6.5:
        return "Waxing Crescent"
    elif 6.5 <= age < 8.5:
        return "First Quarter"
    elif 8.5 <= age < 14.0:
        return "Waxing Gibbous"
    elif 14.0 <= age < 15.5:
        return "Full Moon"
    elif 15.5 <= age < 21.0:
        return "Waning Gibbous"
    elif 21.0 <= age < 23.0:
        return "Last Quarter"
    else:
        return "Waning Crescent"


def get_lunar_data(date: datetime = None) -> Dict[str, Union[float, str]]:
    """
    Retrieve a comprehensive dictionary of lunar data.

    :param date: The datetime object to calculate for.
    :return: Dictionary containing age, illumination, and phase name.
    """
    return {
        "age_days": round(get_lunar_age(date), 2),
        "illumination": round(get_illumination(date), 4),
        "phase": get_phase_name(date)
    }


def days_until_full_moon(date: datetime = None) -> float:
    """
    Calculate how many days remain until the next Full Moon.

    :param date: The datetime object to calculate for.
    :return: Days until the next Full Moon.
    """
    age = get_lunar_age(date)
    full_moon_age = 14.76  # Average age of full moon
    
    if age <= full_moon_age:
        return full_moon_age - age
    else:
        return (29.53 - age) + full_moon_age


if __name__ == "__main__":
    # Example usage
    data = get_lunar_data()
    print(f"Current Lunar Status: {data['phase']}")
    print(f"Illumination: {data['illumination'] * 100:.1f}%")
```