from ortools.sat.python import cp_model
from fastapi import FastAPI
from fastapi.testclient import TestClient
L=[("7A","maths","Iyer"),("7B","maths","Iyer"),("8A","science","Khan"),("7A","science","Khan"),("8A","art","Das")]
def solve(slots):
    m=cp_model.CpModel(); v=[m.NewIntVar(0,slots-1,f"l{i}") for i in range(len(L))]
    for key in (0,2):
        for who in {x[key] for x in L}:
            m.AddAllDifferent([v[i] for i,x in enumerate(L) if x[key]==who])
    s=cp_model.CpSolver(); s.parameters.random_seed=1
    if s.Solve(m) not in (cp_model.OPTIMAL,cp_model.FEASIBLE): return None
    return [(s.Value(v[i]),*L[i]) for i in range(len(L))]
def check(plan):
    for key in (1,3):
        seen=[(p[0],p[key]) for p in plan]
        if len(seen)!=len(set(seen)): return False
    return len(plan)==len(L)
app=FastAPI()
@app.get("/plan")
def plan(slots:int):
    p=solve(slots)
    if p is None: return {"ok":False,"why":"Not enough periods for the busiest teacher or class"}
    assert check(p); return {"ok":True,"plan":sorted(p)}
c=TestClient(app)
print(c.get("/plan?slots=1").json())
print(c.get("/plan?slots=3").json())
