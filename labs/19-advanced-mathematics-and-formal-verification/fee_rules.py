from z3 import Real, Bool, If, Solver, And, Not, sat

fee = Real("fee"); sch = Bool("scholar"); sib = Bool("sibling")
def due(cap):
    d = If(sch, 80.0, 0.0) + If(sib, 30.0, 0.0)
    if cap: d = If(d > 100, 100.0, d)
    return fee * (100 - d) / 100

for cap in (False, True):
    s = Solver(); s.add(fee > 0, Not(And(due(cap) >= 0, due(cap) <= fee)))
    if s.check() == sat:
        m = s.model()
        print("cap", cap, "BROKEN: scholar", m[sch], "sibling", m[sib], "fee", m[fee])
    else:
        print("cap", cap, "proved for all positive fees")
