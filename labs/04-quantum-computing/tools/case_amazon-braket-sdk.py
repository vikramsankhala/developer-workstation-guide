from braket.circuits import Circuit
from braket.devices import LocalSimulator
c = Circuit().h(0).cnot(0,1)
r = LocalSimulator().run(c, shots=500).result()
print(sorted(r.measurement_counts))
