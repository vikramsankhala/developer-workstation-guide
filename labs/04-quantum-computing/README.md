# Laboratory 04: Quantum computing

All learning in this laboratory starts on local simulators. Real hardware is a separate, budgeted decision.

**Time:** about 4 hours  
**Environment:** Labs\Quantum\.venv

## The case

A visiting college asks for a one-day quantum workshop that is honest: what a circuit does, what noise does to it, and what it costs to leave the simulator.

## You will be able to

- Build and simulate a two-qubit entangled circuit
- Read counts statistically
- Add noise and measure its effect
- Estimate cost before using cloud hardware

## Worked laboratory

File: [`bell_with_noise.py`](bell_with_noise.py)

Output from the Linux test run:

```text
ideal {'00': 981, '11': 1019} error 0.0
noisy {'00': 983, '01': 33, '10': 48, '11': 936} error 0.0405
```

The ideal run shows only 00 and 11, near half each. The noisy run leaks a few percent into 01 and 10.

**Prompt for an AI coding assistant**

```text
Sweep the two-qubit error rate from 0 to 0.2 in bell_with_noise.py, plot the forbidden-outcome fraction and compare it with the theoretical value. Explain any gap.
```

**Verify:** At error rate zero the forbidden fraction must be exactly zero.

## Costs

### Free

- Qiskit, Qiskit Aer, Cirq, PennyLane, QuTiP, Amazon Braket SDK local simulator

### Free tier or free with conditions

- IBM Quantum Open Plan: up to 10 minutes per 28-day rolling window
- AWS Free Tier: 1 hour of managed Braket simulation per month for the first 12 months

### Paid options

- Braket SV1 simulator at USD 0.075 per minute
- Braket quantum processors at USD 0.30 per task plus a per-shot fee
- IBM Pay-As-You-Go at USD 96 per minute, with Flex and Premium plans

## Software tutorials

### Free

#### qiskit

*Lite · Python wheel*

**Case.** Show workshop students the state before any measurement.

File: [`tools/case_qiskit.py`](tools/case_qiskit.py)

```python
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
qc = QuantumCircuit(2); qc.h(0); qc.cx(0,1)
print({k: round(float(v),3) for k,v in Statevector(qc).probabilities_dict().items()})
```

Output from the Linux test run:

```text
{np.str_('00'): 0.5, np.str_('11'): 0.5}
```

**Check.** 00 and 11 each with probability 0.5.

**Cost and limits.** The SDK is free. IBM hardware access has a limited free plan and paid plans.

#### qiskit-aer

*Lite · Python wheel*

**Case.** A student asks whether 100 shots are enough.

File: [`tools/case_qiskit-aer.py`](tools/case_qiskit-aer.py)

```python
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
qc = QuantumCircuit(1,1); qc.h(0); qc.measure(0,0)
for n in (100,10000):
    c = AerSimulator(seed_simulator=1).run(qc,shots=n).result().get_counts()
    print(n, round(c.get("1",0)/n,3))
```

Output from the Linux test run:

```text
100 0.48
10000 0.5
```

**Check.** The larger run sits much closer to 0.5.

#### cirq

*Lite · Python wheel*

**Case.** The same circuit must be shown in a second framework to separate idea from syntax.

File: [`tools/case_cirq.py`](tools/case_cirq.py)

```python
import cirq
a,b = cirq.LineQubit.range(2)
c = cirq.Circuit(cirq.H(a), cirq.CNOT(a,b), cirq.measure(a,b,key="m"))
print(c)
print(sorted(cirq.Simulator(seed=3).run(c,repetitions=500).histogram(key="m")))
```

Output from the Linux test run:

```text
0: ───H───@───M('m')───
          │   │
1: ───────X───M────────
[0, 3]
```

**Check.** Only integer outcomes 0 and 3 appear.

#### pennylane

*Lite · Python wheel*

**Case.** Tune a rotation angle by gradient descent to reach a target measurement.

File: [`tools/case_pennylane.py`](tools/case_pennylane.py)

```python
import pennylane as qml
from pennylane import numpy as np
dev = qml.device("default.qubit", wires=1)
@qml.qnode(dev)
def f(t):
    qml.RY(t, wires=0); return qml.expval(qml.PauliZ(0))
t = np.array(0.4, requires_grad=True)
opt = qml.GradientDescentOptimizer(0.4)
for _ in range(60): t = opt.step(f, t)
print(round(float(f(t)),3))
```

Output from the Linux test run:

```text
-1.0
```

**Check.** The expectation approaches -1.

#### qutip

*Lite · Python wheel*

**Case.** Explain how a qubit loses energy over time.

File: [`tools/case_qutip.py`](tools/case_qutip.py)

```python
import qutip as qt, numpy as np
H = 0*qt.sigmaz()
t = np.linspace(0,5,6)
res = qt.mesolve(H, qt.basis(2,1), t, c_ops=[np.sqrt(0.5)*qt.destroy(2)], e_ops=[qt.num(2)])
print(np.round(res.expect[0],3))
```

Output from the Linux test run:

```text
[1.    0.607 0.368 0.223 0.135 0.082]
```

**Check.** Excited population falls as exp(-0.5 t).

### Free tier

#### amazon-braket-sdk

*Lite · Python wheel*

**Case.** The college wants to see the same Bell circuit in a cloud vendor's SDK without spending money.

File: [`tools/case_amazon-braket-sdk.py`](tools/case_amazon-braket-sdk.py)

```python
from braket.circuits import Circuit
from braket.devices import LocalSimulator
c = Circuit().h(0).cnot(0,1)
r = LocalSimulator().run(c, shots=500).result()
print(sorted(r.measurement_counts))
```

Output from the Linux test run:

```text
['00', '11']
```

**Check.** Only 00 and 11 appear, and no AWS account was used.

**Cost and limits.** Local simulation is free. Managed simulators have a time-limited free tier; quantum processors are paid.

## Pitfalls

- Counts vary between runs; fix a seed for teaching
- Bit order differs between libraries
- A cloud job in a loop can spend money quickly

## Checkpoint

1. Why never see 01 in the ideal Bell state?
2. What does noise change?
3. First step before hardware?

<details><summary>Answers</summary>

1. The two qubits are perfectly correlated.
2. It moves probability into outcomes the ideal circuit forbids.
3. Compute the cost of tasks, shots and minutes, and set a budget alert.

</details>
