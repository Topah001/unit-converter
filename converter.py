"""Validated, factor-based conversions for common measurement units."""

import argparse
import math


# Factors express each unit as the category's base unit.
UNITS = {
    "distance": {
        "m": ("meter", 1.0), "km": ("kilometer", 1000.0),
        "cm": ("centimeter", 0.01), "mm": ("millimeter", 0.001),
        "mi": ("mile", 1609.344), "yd": ("yard", 0.9144),
        "ft": ("foot", 0.3048), "in": ("inch", 0.0254),
    },
    "weight": {
        "kg": ("kilogram", 1.0), "g": ("gram", 0.001),
        "mg": ("milligram", 0.000001), "lb": ("pound (avoirdupois)", 0.45359237),
        "oz": ("ounce (avoirdupois)", 0.028349523125),
    },
    "volume": {
        "l": ("liter", 1.0), "ml": ("milliliter", 0.001),
        "m3": ("cubic meter", 1000.0), "us_gal": ("US gallon", 3.785411784),
        "us_cup": ("US customary cup", 0.2365882365),
        "uk_gal": ("imperial gallon", 4.54609),
    },
    "speed": {
        "m/s": ("meter per second", 1.0), "km/h": ("kilometer per hour", 1 / 3.6),
        "mph": ("mile per hour", 0.44704), "kn": ("knot", 0.5144444444444445),
    },
}


def convert(value, category, source, target):
    """Convert a finite numeric value, raising ValueError for invalid inputs."""
    if category not in UNITS:
        raise ValueError(f"Unknown category: {category}")
    units = UNITS[category]
    if source not in units or target not in units:
        raise ValueError(f"Unknown {category} unit. Available units: {', '.join(units)}")
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError("Value must be a number.") from exc
    if not math.isfinite(number):
        raise ValueError("Value must be finite.")
    return number * units[source][1] / units[target][1]


def _category(value):
    if value not in UNITS:
        raise argparse.ArgumentTypeError(f"choose one of: {', '.join(UNITS)}")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--units", action="store_true", help="list unit abbreviations")
    parser.add_argument("category", nargs="?", type=_category, choices=UNITS)
    parser.add_argument("value", nargs="?", type=float, help="numeric value to convert")
    parser.add_argument("from_unit", nargs="?", help="unit abbreviation (see --units)")
    parser.add_argument("to_unit", nargs="?", help="unit abbreviation (see --units)")
    args = parser.parse_args()
    if args.units:
        for category, units in UNITS.items():
            print(f"{category}: " + ", ".join(f"{key} ({name})" for key, (name, _) in units.items()))
        return
    if None in (args.category, args.value, args.from_unit, args.to_unit):
        parser.error("category, value, from_unit, and to_unit are required unless --units is used")
    try:
        result = convert(args.value, args.category, args.from_unit, args.to_unit)
    except ValueError as exc:
        parser.error(str(exc))
    source_name = UNITS[args.category][args.from_unit][0]
    target_name = UNITS[args.category][args.to_unit][0]
    print(f"{args.value:.10g} {source_name} = {result:.10g} {target_name}")


if __name__ == "__main__":
    main()
