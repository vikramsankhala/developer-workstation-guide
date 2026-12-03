from ortools.algorithms.python import knapsack_solver as ks
s = ks.KnapsackSolver(ks.SolverType.KNAPSACK_DYNAMIC_PROGRAMMING_SOLVER, "k")
s.init([60,100,120],[[10,20,30]],[50])
print(s.solve(), [i for i in range(3) if s.best_solution_contains(i)])
