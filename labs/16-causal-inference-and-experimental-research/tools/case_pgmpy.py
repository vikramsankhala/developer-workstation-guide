from pgmpy.models import DiscreteBayesianNetwork as BN
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination
m=BN([("Docs","Escalate")])
m.add_cpds(TabularCPD("Docs",2,[[0.3],[0.7]]), TabularCPD("Escalate",2,[[0.4,0.9],[0.6,0.1]],evidence=["Docs"],evidence_card=[2]))
print(VariableElimination(m).query(["Docs"],evidence={"Escalate":1},show_progress=False))
