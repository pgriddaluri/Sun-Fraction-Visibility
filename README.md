# Sun Fraction Visibility

Python scripts for calculating solar visibility and Sun position in Earth-Centered Inertial (ECI) coordinates for an Earth-orbiting satellite.

## Scripts

- `eci_sun_vector.py`: Computes the Sun's ECI position vector `(x, y, z)` in kilometers for a given UTC date and time (`year month day hour minute second`) using Julian Day / J2000 offset, solar mean anomaly, ecliptic longitude, and obliquity of the ecliptic
- `sun_frac_visible.py`: Computes the visible fraction of the Sun disk (`0.0` to `1.0`, rounded to six decimal places) from given satellite and Sun ECI coordinates in kilometers, accounting for full visibility, full eclipse, and partial circular overlap using `R_E_KM = 6378.137` and `R_S_KM = 696300.0`

## Usage

### `eci_sun_vector.py`

```bash
python3 eci_sun_vector.py year month day hour minute second
```
### `sun_frac_visible.py`

```bash
python3 sun_frac_visible.py eci_sat_x_km eci_sat_y_km eci_sat_z_km eci_sun_x_km eci_sun_y_km eci_sun_z_km

```

## Author
Written by Pranav Griddaluri.
