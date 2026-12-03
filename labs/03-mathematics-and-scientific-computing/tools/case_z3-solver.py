from z3 import Real, Solver, And, If
fee, d = Real("fee"), Real("d")
disc = If(d > 100, 100, d)
s = Solver(); s.add(And(fee >= 0, d >= 0), fee*(1 - disc/100) < 0)
print(s.check())
