from scipy.optimize import minimize_scalar
r = minimize_scalar(lambda p: -(p*(1000-4*p)), bounds=(0,250), method="bounded")
print(round(r.x,2), round(-r.fun))
