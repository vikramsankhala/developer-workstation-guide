import cvxpy as cp
x = cp.Variable(2, nonneg=True)
prob = cp.Problem(cp.Maximize(3*cp.sqrt(x[0]) + 4*cp.sqrt(x[1])), [cp.sum(x) <= 100])
prob.solve()
print(prob.status, x.value.round(1))
