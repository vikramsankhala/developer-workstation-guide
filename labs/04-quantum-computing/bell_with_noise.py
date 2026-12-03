from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error

qc = QuantumCircuit(2,2); qc.h(0); qc.cx(0,1); qc.measure([0,1],[0,1])
ideal = AerSimulator(seed_simulator=7).run(qc, shots=2000).result().get_counts()

noise = NoiseModel(); noise.add_all_qubit_quantum_error(depolarizing_error(0.08,2), ["cx"])
noisy = AerSimulator(noise_model=noise, seed_simulator=7).run(qc, shots=2000).result().get_counts()

bad = lambda c: (c.get("01",0)+c.get("10",0))/2000
print("ideal", dict(sorted(ideal.items())), "error", bad(ideal))
print("noisy", dict(sorted(noisy.items())), "error", bad(noisy))
