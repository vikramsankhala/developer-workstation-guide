import itertools, numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
E=[(0,1),(1,2),(2,3),(3,4),(4,0),(0,2)]; N=5
cut=lambda b: sum(b[i]!=b[j] for i,j in E)
best=max(cut(b) for b in itertools.product([0,1],repeat=N))
vals=np.array([cut([(k>>i)&1 for i in range(N)]) for k in range(2**N)])
def probs(g,b):
    q=QuantumCircuit(N); q.h(range(N))
    for i,j in E: q.cx(i,j); q.rz(-g,j); q.cx(i,j)
    for i in range(N): q.rx(2*b,i)
    return Statevector(q).probabilities()
grid=[(probs(g,b)@vals,g,b) for g in np.linspace(0,np.pi,25) for b in np.linspace(0,np.pi/2,13)]
ev,g,b=max(grid); p=probs(g,b)
print("exact optimum", best)
print("QAOA expected cut", round(float(ev),3), "ratio", round(float(ev/best),3))
print("P(optimal)", round(float(p[vals==best].sum()),3), "vs random", round(float((vals==best).mean()),3))
