import pyomo.environ as pyo
m = pyo.ConcreteModel()
m.a = pyo.Var(domain=pyo.NonNegativeReals); m.b = pyo.Var(domain=pyo.NonNegativeReals)
m.cost = pyo.Objective(expr=40*m.a + 30*m.b)
m.protein = pyo.Constraint(expr=2*m.a + m.b >= 10)
m.energy = pyo.Constraint(expr=m.a + 3*m.b >= 15)
pyo.SolverFactory("appsi_highs").solve(m)
print(round(pyo.value(m.a),2), round(pyo.value(m.b),2), round(pyo.value(m.cost),2))
