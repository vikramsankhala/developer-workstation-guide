from z3 import Ints, Solver, Distinct
a,b,c=Ints("a b c"); s=Solver(); s.add(Distinct(a,b,c), a>=1,a<=2,b>=1,b<=2,c>=1,c<=2)
print(s.check())
