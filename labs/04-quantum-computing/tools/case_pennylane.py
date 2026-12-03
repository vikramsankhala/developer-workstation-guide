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
