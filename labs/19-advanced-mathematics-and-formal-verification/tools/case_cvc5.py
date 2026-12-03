import cvc5
from cvc5 import Kind
s=cvc5.Solver(); s.setLogic("QF_LIA")
x=s.mkConst(s.getIntegerSort(),"x")
s.assertFormula(s.mkTerm(Kind.GT,x,s.mkInteger(3))); s.assertFormula(s.mkTerm(Kind.LT,x,s.mkInteger(4)))
print(s.checkSat())
