import sympy as sp
p = sp.symbols("p")
R = p*(1000-4*p)
print(sp.diff(R,p), sp.solve(sp.diff(R,p),p))
