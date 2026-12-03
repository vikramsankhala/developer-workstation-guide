import sympy as sp
n,k=sp.symbols("n k",integer=True,positive=True)
print(sp.factor(sp.summation(k,(k,1,n))))
