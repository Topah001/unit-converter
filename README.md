# Unit Converter

A standard-library Python 3.13 CLI for distance, weight (mass), volume, and speed. It uses exact documented factors: international mile and yard, international avoirdupois pound/ounce, US customary gallon/cup, imperial gallon, and the international knot. Conversions preserve negative values (useful for signed deltas) but reject non-finite or non-numeric values.

## Usage

```powershell
python converter.py distance 5 mi km
python converter.py weight 2 kg lb
python converter.py volume 1 us_gal l
python converter.py speed 60 mph km/h
python converter.py distance --help
```

Abbreviations: distance `m km cm mm mi yd ft in`; weight `kg g mg lb oz`; volume `l ml m3 us_gal us_cup uk_gal`; speed `m/s km/h mph kn`. Conversion values are printed to 10 significant digits. The `--units` option lists all supported units:

```powershell
python converter.py --units
```

## Test

```powershell
python -m unittest -v
```
