from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
qc = QuantumCircuit(1,1); qc.h(0); qc.measure(0,0)
for n in (100,10000):
    c = AerSimulator(seed_simulator=1).run(qc,shots=n).result().get_counts()
    print(n, round(c.get("1",0)/n,3))
