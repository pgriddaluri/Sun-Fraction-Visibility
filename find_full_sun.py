import datetime 
import subprocess

# Start date and time
start_time = datetime.datetime(2025, 10, 2, 18, 36, 20)

for dt_sec in range(0, 7200):  # Check up to 2 hours (7200 seconds)
    current_time = start_time + datetime.timedelta(seconds=dt_sec)

    year = current_time.year
    month = current_time.month
    day = current_time.day
    hour = current_time.hour
    minute = current_time.minute
    second = current_time.second

    # 1. Get Satellite ECI vector
    sat_res = subprocess.check_output(
        [
            "python3",
            "tle_ymdhms_to_eci.py",
            "ISS_ZARYA.txt",
            str(year),
            str(month),
            str(day),
            str(hour),
            str(minute),
            str(second),
        ],
        text=True,
    ).split()

    # 2. Get Sun ECI vector
    sun_res = subprocess.check_output(
        [
            "python3",
            "eci_sun_vector.py",
            str(year),
            str(month),
            str(day),
            str(hour),
            str(minute),
            str(second),
        ],
        text=True,
    ).split()

    # Form the 6-argument input for sun_frac_visible.py
    args = sat_res + sun_res

    # 3. Get Sun fraction visible
    frac_res = subprocess.check_output(
        ["python3", "sun_frac_visible.py"] + args, text=True
    ).strip()

    frac = float(frac_res)

    # Check if the Sun is fully visible (fraction == 1.0)
    if frac >= 0.999999:  # Accounting for potential rounding
        print(
            f"Full Sun visibility reached at {dt_sec} seconds after start time."
        )
        break