#!/usr/bin/env python3
"""Convert Celsius readings to Fahrenheit and print a small table."""


def to_fahrenheit(celsius):
    """Return the Fahrenheit value of a Celsius temperature."""
    return celsius * 9 / 5 + 32


def print_table(readings):
    """Print one line per reading: city, Celsius, Fahrenheit."""
    for city, celsius in readings.items():
        fahrenheit = to_fahrenheit(celsius)
        print("{}: {}C = {:.1f}F".format(city, celsius, fahrenheit))


if __name__ == "__main__":
    print_table({"Baku": 30, "Ganja": 25, "Shusha": -5})
