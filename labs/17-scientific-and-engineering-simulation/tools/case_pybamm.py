import pybamm
sim=pybamm.Simulation(pybamm.lithium_ion.SPM())
sol=sim.solve([0,1800])
v=sol["Voltage [V]"].entries; print(round(float(v[0]),2), round(float(v[-1]),2), v[-1]<v[0])
