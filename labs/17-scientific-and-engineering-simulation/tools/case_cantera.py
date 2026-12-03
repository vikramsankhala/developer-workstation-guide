import cantera as ct
g=ct.Solution("gri30.yaml")
for fuel in ("CH4","C3H8"):
    g.set_equivalence_ratio(1.0,fuel,"O2:0.21,N2:0.79"); g.TP=300,ct.one_atm; g.equilibrate("HP")
    print(fuel, round(g.T))
