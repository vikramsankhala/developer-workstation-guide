import qutip as qt, numpy as np
H = 0*qt.sigmaz()
t = np.linspace(0,5,6)
res = qt.mesolve(H, qt.basis(2,1), t, c_ops=[np.sqrt(0.5)*qt.destroy(2)], e_ops=[qt.num(2)])
print(np.round(res.expect[0],3))
