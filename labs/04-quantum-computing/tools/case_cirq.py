import cirq
a,b = cirq.LineQubit.range(2)
c = cirq.Circuit(cirq.H(a), cirq.CNOT(a,b), cirq.measure(a,b,key="m"))
print(c)
print(sorted(cirq.Simulator(seed=3).run(c,repetitions=500).histogram(key="m")))
