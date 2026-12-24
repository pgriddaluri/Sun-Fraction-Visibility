# eci_sun_vector.py
#
# Usage: python3 eci_sun_vector.py year month day hour minute second
# Calculates the Sun vector in Earth-Centered Inertial (ECI) coordinates (in km)
# for a given UTC date and time.
#
# Parameters:
# year: Year (e.g., 2006)
# month: Month (1-12)
# day: Day of the month (1-31)
# hour: Hour of the day (0-23)
# minute: Minute of the hour (0-59)
# second: Second of the minute (0-59.999...)
#
# Output:
# Prints the ECI Sun vector components (x, y, z) in kilometers.
#
# Written by Pranav Griddaluri
# Other contributors: None
#

import math
import sys

# "constants"
AU_KM = 149597870.700

# initialize script arguments
year = 0
month = 0
day = 0
hour = 0
minute = 0
second = 0.0

# parse script arguments
if len(sys.argv) == 7:
    year = int(sys.argv[1])
    month = int(sys.argv[2])
    day = int(sys.argv[3])
    hour = int(sys.argv[4])
    minute = int(sys.argv[5])
    second = float(sys.argv[6])
else:
    print('Usage: python3 eci_sun_vector.py year month day hour minute second')
    sys.exit(1)

# compute J2000 epoch offset (n)
jd = (
    day
    - 32075
    + int(1461 * (year + 4800 + int((month - 14) / 12)) / 4)
    + int(367 * (month - 2 - 12 * int((month - 14) / 12)) / 12)
    - int(3 * int((year + 4900 + int((month - 14) / 12)) / 100) / 4)
)

JD_midnight = jd - 0.5
D_frac = (second + 60.0 * (minute + 60.0 * hour)) / 86400.0
JD_frac = JD_midnight + D_frac
n = JD_frac - 2451545.0

# Mean anomaly (g) in degrees and radians
g_deg = math.fmod(357.528 + 0.9856003 * n, 360.0)
if g_deg < 0:
    g_deg += 360.0
g_rad = math.radians(g_deg)

# Sun-Earth distance in AU
R_au = 1.00014 - 0.01671 * math.cos(g_rad) - 0.00014 * math.cos(2.0 * g_rad)

# Sun mean longitude (L) in degrees
L_deg = math.fmod(280.460 + 0.9856474 * n, 360.0)
if L_deg < 0:
    L_deg += 360.0

# Ecliptic longitude in degrees and radians
lambda_deg = L_deg + 1.915 * math.sin(g_rad) + 0.020 * math.sin(2.0 * g_rad)
lambda_rad = math.radians(lambda_deg)

# Obliquity of ecliptic in degrees and radians
epsilon_deg = 23.439 - 0.0000004 * n
epsilon_rad = math.radians(epsilon_deg)

# Calculate ECI coordinates in A.U.
x_au = R_au * math.cos(lambda_rad)
y_au = R_au * math.cos(epsilon_rad) * math.sin(lambda_rad)
z_au = R_au * math.sin(epsilon_rad) * math.sin(lambda_rad)

# Convert ECI coordinates to kilometers
eci_x_km = x_au * AU_KM
eci_y_km = y_au * AU_KM
eci_z_km = z_au * AU_KM

# Output formatting
print('{:.6f}'.format(eci_x_km))
print('{:.6f}'.format(eci_y_km))
print('{:.6f}'.format(eci_z_km))