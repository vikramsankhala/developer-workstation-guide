# Laboratory 17: Scientific and engineering simulation

A simulation is an argument. It needs units, a check against something known and a measurement to compare with.

**Time:** about 6 hours  
**Environment:** Labs\Simulation\.venv

## The case

A school kitchen wants to keep cooked food above a safe temperature for three hours in insulated containers. Test the design before buying 200.

## You will be able to

- Model a physical process with units
- Compare numerical and analytical solutions
- Study sensitivity
- State where the model stops being valid

## Worked laboratory

File: [`cooling.py`](cooling.py)

Output from the Linux test run:

```text
UA 1.0: after 3 h 75.00 C, exact 75.00 C, safe True
UA 2.0: after 3 h 63.63 C, exact 63.63 C, safe False
UA 4.0: after 3 h 48.48 C, exact 48.48 C, safe False
```

Numerical and exact values agree. The leakier container loses much more heat; whether it stays above the threshold depends on UA.

**Prompt for an AI coding assistant**

```text
Fit UA in cooling.py to a CSV of measured temperatures I provide, report residuals, and say how long the food stays safe with an uncertainty range. Confirm the safety threshold with the applicable food-safety rule rather than assuming it.
```

**Verify:** With UA zero the temperature must stay at 90.

## Costs

### Free

- ParaView, NumPy, SciPy, SimPy, CoolProp, OpenMDAO, Cantera, Mesa, PyBaMM, OpenFOAM, FEniCSx, FreeFEM, CalculiX, Code_Aster, Elmer, Gmsh, OpenModelica, Scilab/Xcos, OpenSees (check redistribution terms), NetLogo, SUMO, EnergyPlus

### Free tier or free with conditions

- None of this laboratory's catalogue entries depends on a free tier

### Paid options

- ANSYS
- COMSOL Multiphysics
- Abaqus
- MATLAB Simulink
- Cloud compute for large meshes
- Commercial support for open solvers

## Software tutorials

### Free

#### paraview

*Full · Scoop*

**Case.** Inspect a temperature field from a heat solver.

Steps, not run:

1. Open the VTK file and apply a clip filter.
2. Colour by temperature with a fixed range.
3. Save a state file with the screenshot.

**Check.** Reloading the state reproduces the view.

#### numpy

*Lite · Python wheel*

**Case.** Explicit finite differences for a rod, with the stability limit.

File: [`tools/case_numpy.py`](tools/case_numpy.py)

```python
import numpy as np
T=np.zeros(21); T[10]=100; r=0.4
for _ in range(200): T[1:-1]+=r*(T[2:]-2*T[1:-1]+T[:-2])
print(round(T.max(),2), T.min()>=0)
```

Output from the Linux test run:

```text
1.38 True
```

**Check.** Smooth decay; rerun with r = 0.6 to see instability.

#### scipy

*Lite · Python wheel*

**Case.** A pendulum with large swing differs from the textbook formula.

File: [`tools/case_scipy.py`](tools/case_scipy.py)

```python
import numpy as np
from scipy.special import ellipk
L,g,th=1.0,9.81,np.radians(60)
print(round(2*np.pi*np.sqrt(L/g),3), round(4*np.sqrt(L/g)*ellipk(np.sin(th/2)**2),3))
```

Output from the Linux test run:

```text
2.006 2.153
```

**Check.** The true period is about 7 percent longer.

#### simpy

*Lite · Python wheel*

**Case.** Can one dishwasher keep up with lunch?

File: [`tools/case_simpy.py`](tools/case_simpy.py)

```python
import simpy
env=simpy.Environment(); w=simpy.Resource(env,1); done=[]
def tray(i):
    yield env.timeout(i*0.5)
    with w.request() as q:
        yield q; yield env.timeout(0.7); done.append(env.now)
for i in range(120): env.process(tray(i))
env.run(); print(round(max(done),1), "min")
```

Output from the Linux test run:

```text
84.0 min
```

**Check.** The last tray finishes well after the 60-minute service.

#### coolprop

*Lite · Python wheel*

**Case.** Where does water boil at a hill station?

File: [`tools/case_coolprop.py`](tools/case_coolprop.py)

```python
from CoolProp.CoolProp import PropsSI
for p in (101325, 80000): print(p, round(PropsSI("T","P",p,"Q",0,"Water")-273.15,1))
```

Output from the Linux test run:

```text
101325 100.0
80000 93.5
```

**Check.** About 100 C at sea-level pressure and 93.5 C at 80 kPa.

#### openmdao

*Full · Python wheel*

**Case.** Choose insulation thickness to minimise cost plus heat loss.

File: [`tools/case_openmdao.py`](tools/case_openmdao.py)

```python
import openmdao.api as om
p=om.Problem(); p.model.add_subsystem("c", om.ExecComp("f = 50*t + 4.0/t"), promotes=["*"])
p.driver=om.ScipyOptimizeDriver(); p.driver.options["disp"]=False
p.model.add_design_var("t",lower=0.01,upper=2); p.model.add_objective("f")
p.setup(); p.set_val("t",1.0); p.run_driver(); print(p.get_val("t").round(3))
```

Output from the Linux test run:

```text
[0.283]
```

**Check.** Optimum near 0.283, matching the square root of 4/50.

#### cantera

*Full · Python wheel*

**Case.** Compare flame temperature of the kitchen's two fuels, for teaching.

File: [`tools/case_cantera.py`](tools/case_cantera.py)

```python
import cantera as ct
g=ct.Solution("gri30.yaml")
for fuel in ("CH4","C3H8"):
    g.set_equivalence_ratio(1.0,fuel,"O2:0.21,N2:0.79"); g.TP=300,ct.one_atm; g.equilibrate("HP")
    print(fuel, round(g.T))
```

Output from the Linux test run:

```text
CH4 2225
C3H8 2266
```

**Check.** Both near 2200 to 2300 K.

#### mesa

*Full · Python wheel*

**Case.** How does a rumour spread among learners?

Steps, not run:

1. Define an agent with a heard flag and a step method that tells neighbours.
2. Follow the current Mesa tutorial for the installed major version.
3. Run 20 seeds and plot spread over time.

**Check.** Results are reported as a distribution across seeds.

#### pybamm

*Full · Python wheel*

**Case.** Will the kiosk battery sag under load?

File: [`tools/case_pybamm.py`](tools/case_pybamm.py)

```python
import pybamm
sim=pybamm.Simulation(pybamm.lithium_ion.SPM())
sol=sim.solve([0,1800])
v=sol["Voltage [V]"].entries; print(round(float(v[0]),2), round(float(v[-1]),2), v[-1]<v[0])
```

Output from the Linux test run:

```text
3.78 3.63 True
```

**Check.** Voltage falls during discharge.

#### OpenFOAM

*Manual / server / web*

**Case.** Airflow through a classroom with two windows.

Steps, not run:

1. Run in WSL or a Linux container and copy the cavity tutorial first.
2. Build the room mesh and run checkMesh.
3. Repeat on a finer mesh.

**Check.** The key velocity changes little between meshes.

#### FEniCSx

*Manual / server / web*

**Case.** Solve heat conduction in an irregular plate.

Steps, not run:

1. Install with conda or a container as documented.
2. Run the Poisson tutorial.
3. Compare with a manufactured solution.

**Check.** Error falls at the expected rate with refinement.

#### FreeFEM

*Manual / server / web*

**Case.** Teach finite elements in a few lines.

Steps, not run:

1. Write mesh, space and weak form in an .edp file.
2. Run and plot the solution.
3. Halve the mesh size and compare.

**Check.** Solution converges visibly.

#### CalculiX

*Manual / server / web*

**Case.** Will a shelf bracket bend too far?

Steps, not run:

1. Mesh the bracket and set fixed face and load.
2. Run ccx and view displacement.
3. Compare tip deflection with beam theory.

**Check.** The two agree within a stated margin.

#### Code_Aster

*Manual / server / web*

**Case.** A partner engineer needs a thermal-stress study.

Steps, not run:

1. Use a supported Linux package or container.
2. Run a documented test case first.
3. Record units in the command file header.

**Check.** The reference case reproduces published values.

#### Elmer

*Manual / server / web*

**Case.** Couple heat and flow in a solar dryer.

Steps, not run:

1. Import the mesh in ElmerGUI.
2. Add heat and flow equations and boundaries.
3. Solve and export VTK.

**Check.** Energy in and out balance within tolerance.

#### Gmsh

*Manual / server / web*

**Case.** Create a parametric mesh of the container wall.

PowerShell, not run:

```powershell
gmsh wall.geo -2 -o wall.msh
```

**Check.** Element quality statistics are inspected before solving.

#### ParaView

*Manual / server / web*

**Case.** Make the same view for 30 time steps.

Steps, not run:

1. Load the time series.
2. Fix the colour range across all steps.
3. Export an animation.

**Check.** Colours mean the same in every frame.

#### OpenModelica

*Manual / server / web*

**Case.** Model a tank, pump and controller as connected parts.

Steps, not run:

1. Drag components into a diagram in OMEdit.
2. Simulate and plot level.
3. Change controller gain and compare.

**Check.** Mass balance closes.

#### Scilab / Xcos

*Manual / server / web*

**Case.** Show a PID loop response in class.

Steps, not run:

1. Build the loop in Xcos.
2. Apply a step input.
3. Record overshoot for three gains.

**Check.** Overshoot grows with proportional gain.

#### OpenSees

*Manual / server / web*

**Case.** A civil-engineering group studies a frame under shaking.

Steps, not run:

1. Define nodes, elements and a ground motion in a script.
2. Run gravity analysis first.
3. Check the first natural period by hand estimate.

**Check.** Period is in the expected range.

**Cost and limits.** Check licence terms before commercial redistribution.

#### NetLogo

*Manual / server / web*

**Case.** Model queue behaviour at an exit.

Steps, not run:

1. Start from a library model and rename variables clearly.
2. Run BehaviorSpace across two parameters.
3. Export the table.

**Check.** Conclusions use repeated runs.

#### SUMO

*Manual / server / web*

**Case.** Will a one-way rule ease school-gate traffic?

Steps, not run:

1. Import a small road network.
2. Generate demand for the morning peak.
3. Compare delay before and after.

**Check.** Baseline is calibrated against a real count.

#### EnergyPlus

*Manual / server / web*

**Case.** Estimate cooling load of the training room.

Steps, not run:

1. Adapt an example IDF with a local weather file.
2. Run and check the error file.
3. Compare monthly energy with the electricity bill.

**Check.** Differences are explained before suggesting retrofits.

## Pitfalls

- A converged solver can still solve the wrong model
- Mixed units
- Colourful plots without a mesh study

## Checkpoint

1. What is verification?
2. What is validation?
3. Why a sensitivity study?

<details><summary>Answers</summary>

1. Checking the equations are solved correctly.
2. Checking the model matches reality.
3. To find which uncertain input matters.

</details>
