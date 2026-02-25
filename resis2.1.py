import numpy as np
from math import sqrt, pi

## some constants/conversions
g0 = 9.81  # m/s^2
psi_to_pa = 6894.76

def findThroatAndMassFlow(
    thrust_N, # thrust in newtons
    Pc_psia, # chamber pressure
    T0, # chamber temperature (ideally)
    Pe_pa=101325.0, #atmospheric pressure
    gamma=1.4, # specific heat ratio
    R=296.8 # specific gas constant for Nitrogen in J/kgK
):
    
    Pc = Pc_psia * psi_to_pa ## get the chamber pressure in Pascals

    # calculate the exhaust velocity (ideal, isentropic) 
    # I used the Isentropic Flow Exit Velocity Formula below
    # https://soaneemrana.com/onewebmedia/MECHANICS%20AND%20THERMODYNAMICS1.pdf
    ve = sqrt(2 * gamma / (gamma - 1) * R * T0 * (1 - (Pe_pa / Pc) ** ((gamma - 1) / gamma)))

    # Mass flow from thrust
    mdot = thrust_N / ve

    # I used NASA's choked (sonic) mass flow rate equation
    # https://www.grc.nasa.gov/www/k-12/airplane/mflchk.html
    mdot_per_area = (Pc * sqrt(gamma / (R * T0)) * (2 / (gamma + 1)) ** ((gamma + 1) / (2 * (gamma - 1))))

    # get throat area
    At = mdot / mdot_per_area

    # find diameter from throat area
    dt = 2 * sqrt(At / pi)

    return {
        "thrust_N": thrust_N,
        "Pc_pa": Pc,
        "T0_K": T0,
        "Pe_pa": Pe_pa,
        "mdot_kg_s": mdot,
        "exhaust_velocity_m_s": ve,
        "Isp_s": ve / g0,
        "throat_area_m2": At,
        "throat_diameter_mm": dt * 1e3
    }

result = findThroatAndMassFlow(
    thrust_N=0.25,
    Pc_psia=25,
    T0=1000 + 273.15,
    Pe_pa=101325,
    gamma=1.4,
    R=296.8  # N2
)

for i, j in result.items():
    print(f"{i}: {j}")