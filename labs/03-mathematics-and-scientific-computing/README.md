# Laboratory 03: Mathematics and scientific computing

Here you state a problem exactly, solve it numerically or symbolically, and then check the answer by an independent route.

**Time:** about 5 hours  
**Environment:** Labs\Math\.venv

## The case

Twelve trainers, nine rooms and a festival week. The timetable made by hand has three clashes, and the director wants proof that the new one has none.

## You will be able to

- Solve symbolic, numeric and optimisation problems in Python
- Prove a constraint holds with a solver
- Cross-check one result with a second method
- Turn checks into pytest tests

## Worked laboratory

File: [`timetable_check.py`](timetable_check.py)

Output from the Linux test run:

```text
OPTIMAL
slot 0 room 0: Python (Asha)
slot 0 room 1: Design (Meena)
slot 1 room 0: Stats (Ravi)
slot 1 room 1: Quantum (Asha)
```

The status is OPTIMAL or FEASIBLE and Asha's two sessions fall in different slots. The final assert re-checks the plan without trusting the solver.

**Prompt for an AI coding assistant**

```text
Add a fifth session to timetable_check.py so that no timetable exists. Make the script explain which constraint family caused infeasibility, and add a pytest test for both outcomes.
```

**Verify:** The five-session case must report INFEASIBLE, because two slots and two rooms hold only four sessions.

## Costs

### Free

- Julia, NumPy, SciPy, SymPy, Matplotlib, JupyterLab, CVXPY, OR-Tools, Pyomo, HiGHS, Z3, NetworkX, mpmath, pytest

### Free tier or free with conditions

- None of this laboratory's catalogue entries depends on a free tier

### Paid options

- MATLAB and Simulink
- Wolfram Mathematica
- Gurobi and CPLEX commercial solvers (academic licences exist; check vendor terms)

## Software tutorials

### Free

#### julia

*Lite · Scoop*

**Case.** A nightly simulation written in loops is too slow in the prototype.

PowerShell, not run:

```powershell
julia -e "f(n)=sum(1/k^2 for k in 1:n); println(f(10^7)); println(pi^2/6)"
```

**Check.** The partial sum agrees with pi squared over six to about six decimals.

#### numpy

*Lite · Python wheel*

**Case.** Marks from three tests must be weighted for 200 learners at once.

File: [`tools/case_numpy.py`](tools/case_numpy.py)

```python
import numpy as np
marks = np.array([[70,80,90],[40,50,30]])
w = np.array([0.2,0.3,0.5])
print(marks @ w)
```

Output from the Linux test run:

```text
[83. 38.]
```

**Check.** Results are 83 and 38.

#### scipy

*Lite · Python wheel*

**Case.** Find the ticket price that maximises revenue when demand falls linearly.

File: [`tools/case_scipy.py`](tools/case_scipy.py)

```python
from scipy.optimize import minimize_scalar
r = minimize_scalar(lambda p: -(p*(1000-4*p)), bounds=(0,250), method="bounded")
print(round(r.x,2), round(-r.fun))
```

Output from the Linux test run:

```text
125.0 62500
```

**Check.** Price 125 and revenue 62500, matching calculus by hand.

#### sympy

*Lite · Python wheel*

**Case.** A trainer needs the derivative of the revenue curve shown step by step.

File: [`tools/case_sympy.py`](tools/case_sympy.py)

```python
import sympy as sp
p = sp.symbols("p")
R = p*(1000-4*p)
print(sp.diff(R,p), sp.solve(sp.diff(R,p),p))
```

Output from the Linux test run:

```text
1000 - 8*p [125]
```

**Check.** The root 125 equals the numeric optimum.

#### matplotlib

*Lite · Python wheel*

**Case.** The same revenue curve must go into a printed handout.

File: [`tools/case_matplotlib.py`](tools/case_matplotlib.py)

```python
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
p = np.linspace(0,250,200)
plt.plot(p, p*(1000-4*p)); plt.xlabel("Price (Rs)"); plt.ylabel("Revenue (Rs)")
plt.axvline(125, ls="--"); plt.savefig("revenue.png", dpi=150)
import os; print(os.path.getsize("revenue.png")>0)
```

Output from the Linux test run:

```text
True
```

**Check.** The image has labelled axes with units and a marked optimum.

#### jupyterlab

*Lite · Python wheel*

**Case.** A lesson must run top to bottom in front of a class.

PowerShell, not run:

```powershell
jupyter lab
jupyter nbconvert --to notebook --execute lesson.ipynb --output checked.ipynb
```

**Check.** The second command finishes without errors from a fresh kernel.

#### cvxpy

*Lite · Python wheel*

**Case.** Split a marketing budget between two channels with diminishing returns.

File: [`tools/case_cvxpy.py`](tools/case_cvxpy.py)

```python
import cvxpy as cp
x = cp.Variable(2, nonneg=True)
prob = cp.Problem(cp.Maximize(3*cp.sqrt(x[0]) + 4*cp.sqrt(x[1])), [cp.sum(x) <= 100])
prob.solve()
print(prob.status, x.value.round(1))
```

Output from the Linux test run:

```text
optimal [36. 64.]
```

**Check.** Allocation is about 36 and 64.

#### ortools

*Lite · Python wheel*

**Case.** Pack workshop kits into the fewest courier boxes.

File: [`tools/case_ortools.py`](tools/case_ortools.py)

```python
from ortools.algorithms.python import knapsack_solver as ks
s = ks.KnapsackSolver(ks.SolverType.KNAPSACK_DYNAMIC_PROGRAMMING_SOLVER, "k")
s.init([60,100,120],[[10,20,30]],[50])
print(s.solve(), [i for i in range(3) if s.best_solution_contains(i)])
```

Output from the Linux test run:

```text
220 [1, 2]
```

**Check.** Value 220 using items 1 and 2.

#### pyomo

*Lite · Python wheel*

**Case.** The kitchen plan for a residential camp should read like the algebra on the whiteboard.

File: [`tools/case_pyomo.py`](tools/case_pyomo.py)

```python
import pyomo.environ as pyo
m = pyo.ConcreteModel()
m.a = pyo.Var(domain=pyo.NonNegativeReals); m.b = pyo.Var(domain=pyo.NonNegativeReals)
m.cost = pyo.Objective(expr=40*m.a + 30*m.b)
m.protein = pyo.Constraint(expr=2*m.a + m.b >= 10)
m.energy = pyo.Constraint(expr=m.a + 3*m.b >= 15)
pyo.SolverFactory("appsi_highs").solve(m)
print(round(pyo.value(m.a),2), round(pyo.value(m.b),2), round(pyo.value(m.cost),2))
```

Output from the Linux test run:

```text
3.0 4.0 240.0
```

**Check.** a=3, b=4, cost 240.

#### highspy

*Lite · Python wheel*

**Case.** The same camp plan must be solved directly for a nightly batch job.

File: [`tools/case_highspy.py`](tools/case_highspy.py)

```python
import highspy
h = highspy.Highs(); h.setOptionValue("output_flag", False)
a = h.addVariable(lb=0); b = h.addVariable(lb=0)
h.addConstr(2*a + b >= 10); h.addConstr(a + 3*b >= 15)
h.minimize(40*a + 30*b)
print(round(h.val(a),2), round(h.val(b),2))
```

Output from the Linux test run:

```text
3.0 4.0
```

**Check.** Matches the Pyomo answer, which is the independent cross-check.

#### z3-solver

*Lite · Python wheel*

**Case.** Prove that a discount rule can never produce a negative bill.

File: [`tools/case_z3-solver.py`](tools/case_z3-solver.py)

```python
from z3 import Real, Solver, And, If
fee, d = Real("fee"), Real("d")
disc = If(d > 100, 100, d)
s = Solver(); s.add(And(fee >= 0, d >= 0), fee*(1 - disc/100) < 0)
print(s.check())
```

Output from the Linux test run:

```text
unsat
```

**Check.** unsat means no counterexample exists under the stated assumptions.

#### networkx

*Lite · Python wheel*

**Case.** Course prerequisites form a tangle; learners need a legal order.

File: [`tools/case_networkx.py`](tools/case_networkx.py)

```python
import networkx as nx
g = nx.DiGraph([("Python","Stats"),("Stats","ML"),("Python","ML")])
print(nx.is_directed_acyclic_graph(g), list(nx.topological_sort(g)))
```

Output from the Linux test run:

```text
True ['Python', 'Stats', 'ML']
```

**Check.** Acyclic, with Python before Stats before ML.

#### mpmath

*Lite · Python wheel*

**Case.** A finance exercise loses accuracy when subtracting nearly equal numbers.

File: [`tools/case_mpmath.py`](tools/case_mpmath.py)

```python
from mpmath import mp, mpf, sqrt
x = 1e16
print((x+1)**0.5 - x**0.5)
mp.dps = 50
print(sqrt(mpf("1e16")+1) - sqrt(mpf("1e16")))
```

Output from the Linux test run:

```text
0.0
0.0000000049999999999999998750000000000000063299258140208737
```

**Check.** Standard floats print zero; high precision shows about 5e-9.

#### pytest

*Lite · Python wheel*

**Case.** The timetable rules must not silently break after next week's edit.

File: [`tools/case_pytest.py`](tools/case_pytest.py)

```python
open("test_rules.py","w").write("def slots_ok(n): return n <= 4\ndef test_ok(): assert slots_ok(4)\ndef test_over(): assert not slots_ok(5)\n")
import pytest
print("exit", int(pytest.main(["-q","-p","no:cacheprovider","test_rules.py"])))
```

Output from the Linux test run:

```text
..                                                                       [100%]
2 passed in 0.90s
exit 0
```

**Check.** Exit code 0 with two passing tests.

## Pitfalls

- Floating-point equality needs a tolerance
- A solver status must be read before its values
- A plot is not a proof

## Checkpoint

1. What does INFEASIBLE tell you?
2. Why re-check a solver's plan?
3. When use symbolic work?

<details><summary>Answers</summary>

1. No assignment satisfies all constraints as written.
2. The model may encode the wrong rule; an independent check catches that.
3. When you need an exact expression rather than a number.

</details>
