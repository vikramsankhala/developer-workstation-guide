from ortools.sat.python import cp_model

sessions = ["Python","Stats","Quantum","Design"]
trainer = {"Python":"Asha","Stats":"Ravi","Quantum":"Asha","Design":"Meena"}
slots, rooms = range(2), range(2)

m = cp_model.CpModel()
x = {(s,t,r): m.NewBoolVar(f"{s}_{t}_{r}") for s in sessions for t in slots for r in rooms}
for s in sessions:
    m.AddExactlyOne(x[s,t,r] for t in slots for r in rooms)
for t in slots:
    for r in rooms:
        m.AddAtMostOne(x[s,t,r] for s in sessions)
    for who in set(trainer.values()):
        m.AddAtMostOne(x[s,t,r] for s in sessions for r in rooms if trainer[s]==who)

solver = cp_model.CpSolver()
status = solver.Solve(m)
print(solver.StatusName(status))
plan = sorted((t,r,s) for (s,t,r),v in x.items() if solver.Value(v))
for t,r,s in plan: print(f"slot {t} room {r}: {s} ({trainer[s]})")
assert len({(t,trainer[s]) for t,r,s in plan}) == len(plan), "trainer clash"
