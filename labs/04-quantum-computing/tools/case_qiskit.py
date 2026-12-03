from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
qc = QuantumCircuit(2); qc.h(0); qc.cx(0,1)
print({k: round(float(v),3) for k,v in Statevector(qc).probabilities_dict().items()})
