# sun_frac_visible.py
#
# Usage: python3 sun_frac_visible.py eci_sat_x_km eci_sat_y_km eci_sat_z_km eci_sun_x_km eci_sun_y_km eci_sun_z_km
# Calculates the fraction of the Sun disk visible from an Earth-orbiting satellite.
#
# Parameters:
# eci_sat_x_km: Satellite ECI x-coordinate in kilometers
# eci_sat_y_km: Satellite ECI y-coordinate in kilometers
# eci_sat_z_km: Satellite ECI z-coordinate in kilometers
# eci_sun_x_km: Sun ECI x-coordinate in kilometers
# eci_sun_y_km: Sun ECI y-coordinate in kilometers
# eci_sun_z_km: Sun ECI z-coordinate in kilometers
#
# Output:
# Prints the fraction of the Sun disk visible rounded to six decimal places.
#
# Written by Pranav Griddaluri
# Other contributors: None
#

# import Python modules
import math
import sys

# "constants"
R_E_KM = 6378.137  # Earth radius in km
R_S_KM = 696300.0  # Sun radius in km

# helper functions
def dot(v1, v2):
    return v1[0] * v2[0] + v1[1] * v2[1] + v1[2] * v2[2]

def mag(v):
    return math.sqrt(v[0]**2 + v[1]**2 + v[2]**2)

# initialize script arguments
eci_sat_x_km = 0.0
eci_sat_y_km = 0.0
eci_sat_z_km = 0.0
eci_sun_x_km = 0.0
eci_sun_y_km = 0.0
eci_sun_z_km = 0.0

# parse script arguments
if len(sys.argv) == 7:
    eci_sat_x_km = round(float(sys.argv[1]), 6)
    eci_sat_y_km = round(float(sys.argv[2]), 6)
    eci_sat_z_km = round(float(sys.argv[3]), 6)
    eci_sun_x_km = round(float(sys.argv[4]), 6)
    eci_sun_y_km = round(float(sys.argv[5]), 6)
    eci_sun_z_km = round(float(sys.argv[6]), 6)
else:
    print('Usage: python3 sun_frac_visible.py eci_sat_x_km eci_sat_y_km eci_sat_z_km eci_sun_x_km eci_sun_y_km eci_sun_z_km')
    sys.exit(1)

# write script below this line

# pos vectors
rho_E = [-eci_sat_x_km, -eci_sat_y_km, -eci_sat_z_km]

# sun sat vector
rho_S = [
    eci_sun_x_km - eci_sat_x_km,
    eci_sun_y_km - eci_sat_y_km,
    eci_sun_z_km - eci_sat_z_km
]

rho_E_mag = mag(rho_E)
rho_S_mag = mag(rho_S)

theta_E = math.asin(R_E_KM / rho_E_mag)
theta_S = math.asin(R_S_KM / rho_S_mag)

# angle btwn Earth and Sun relative to satellite
cos_theta = dot(rho_E, rho_S) / (rho_E_mag * rho_S_mag)
cos_theta = max(-1.0, min(1.0, cos_theta))
theta = math.acos(cos_theta)

# occlusion state and calculate fraction visible
if theta >= theta_E + theta_S:
    # Case 1
    f_v = 1.0
elif theta < theta_E - theta_S:
    # Case 3
    f_v = 0.0
else:
    # Case 2
    term1 = (theta**2 + theta_S**2 - theta_E**2) / (2.0 * theta * theta_S)
    
    
    term2 = (theta**2 + theta_E**2 - theta_S**2) / (2.0 * theta * theta_E)
    
    sqrt_term = (-theta + theta_S + theta_E) * (theta + theta_S - theta_E) * (theta - theta_S + theta_E) * (theta + theta_S + theta_E)
    
    a_O = (theta_S**2 * math.acos(term1)) + (theta_E**2 * math.acos(term2)) - (0.5 * math.sqrt((-theta + theta_S + theta_E) * (theta + theta_S - theta_E) * (theta - theta_S + theta_E) * (theta + theta_S + theta_E)))
    
    # Sun disk area
    a_S = math.pi * (theta_S**2)
    
    # Fraction visible
    f_v = (a_S - a_O) / a_S

f_v = max(0.0, min(1.0, f_v))

# output
print('{:.6f}'.format(f_v))