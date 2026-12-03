import sympy as sp
x = sp.symbols("x")
for n in (2,4,6): print(sp.latex(sp.series(sp.cos(x),x,0,n).removeO()))
