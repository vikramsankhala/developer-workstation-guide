import numpy as np
from scipy.integrate import solve_ivp
T0, Ta, m, cp = 90.0, 28.0, 10.0, 3900.0   # C, C, kg, J/kg/K
for UA in (1.0, 2.0, 4.0):                  # W/K
    k = UA/(m*cp)
    s = solve_ivp(lambda t,T: -k*(T-Ta), (0,3*3600), [T0], rtol=1e-9)
    exact = Ta + (T0-Ta)*np.exp(-k*3*3600)
    print(f"UA {UA}: after 3 h {s.y[0,-1]:.2f} C, exact {exact:.2f} C, safe {s.y[0,-1] >= 65}")
