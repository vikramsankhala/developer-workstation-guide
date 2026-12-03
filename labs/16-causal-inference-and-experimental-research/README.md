# Laboratory 16: Causal inference and experimental research

Causal claims need a design and a stated graph, not a bigger model.

**Time:** about 6 hours  
**Environment:** Labs\Causal\.venv

## The case

A company says its employees performed better after the studio's course. Motivated employees volunteered. Did the course do anything?

## You will be able to

- Draw assumptions as a graph
- Separate association from effect
- Estimate with adjustment and with randomisation
- Try to break your own estimate

## Worked laboratory

File: [`confounded_course.py`](confounded_course.py)

Output from the Linux test run:

```text
naive difference 10.07
adjusted 2.98
placebo 0.13
```

The naive difference is far above the true effect of 3. Adjusting for motivation recovers about 3, and the shuffled placebo is near zero.

**Prompt for an AI coding assistant**

```text
Hide motivation from the adjusted model in confounded_course.py and replace it with a noisy proxy. Show how bias returns as the proxy gets worse, and say what design would remove the problem.
```

**Verify:** With a perfect proxy the estimate must return to about 3.

## Costs

### Free

- NumPy, pandas, NetworkX, DoWhy, EconML, DoubleML, causal-learn, pgmpy, CausalML, Tigramite, MatchIt, dagitty, OpenMx, TwoSampleMR, MendelianRandomization, PsychoPy, OpenSesame, jsPsych
- CausalNex (check its current maintenance and Python support)

### Free tier or free with conditions

- Pavlovia, used to host PsychoPy studies online, is a separate hosted service (check current credit terms)

### Paid options

- Stata treatment-effects tooling
- Commercial experimentation platforms
- Online participant panels

## Software tutorials

### Free

#### numpy

*Lite · Python wheel*

**Case.** Randomise 60 volunteers into two arms reproducibly.

File: [`tools/case_numpy.py`](tools/case_numpy.py)

```python
import numpy as np
arm=np.random.default_rng(2026).permutation(np.repeat(["course","wait"],30))
print(arm[:6], (arm=="course").sum())
```

Output from the Linux test run:

```text
['wait' 'course' 'course' 'wait' 'course' 'course'] 30
```

**Check.** Exactly 30 per arm and the seed is recorded in advance.

#### pandas

*Lite · Python wheel*

**Case.** Check balance after randomisation.

File: [`tools/case_pandas.py`](tools/case_pandas.py)

```python
import pandas as pd
d=pd.DataFrame({"arm":list("TTTCCC"),"years":[2,5,8,3,5,7]})
print(d.groupby("arm").years.mean())
```

Output from the Linux test run:

```text
arm
C    5.0
T    5.0
Name: years, dtype: float64
```

**Check.** Group means are close; large gaps are reported.

#### networkx

*Lite · Python wheel*

**Case.** Find common causes in the drawn graph.

File: [`tools/case_networkx.py`](tools/case_networkx.py)

```python
import networkx as nx
g=nx.DiGraph([("motivation","course"),("motivation","score"),("course","score"),("manager","course")])
print(nx.ancestors(g,"course") & nx.ancestors(g,"score"))
```

Output from the Linux test run:

```text
{'motivation', 'manager'}
```

**Check.** Motivation is listed as a common ancestor.

#### dowhy

*Lite · Python wheel*

**Case.** Make the identification step explicit.

File: [`tools/case_dowhy.py`](tools/case_dowhy.py)

```python
import numpy as np, pandas as pd
from dowhy import CausalModel
r=np.random.default_rng(0); m=r.normal(size=2000); c=(m+r.normal(size=2000)>0)
d=pd.DataFrame({"m":m,"c":c,"y":3*c+6*m+r.normal(size=2000)})
cm=CausalModel(d,treatment="c",outcome="y",common_causes=["m"])
est=cm.estimate_effect(cm.identify_effect(proceed_when_unidentifiable=True), method_name="backdoor.linear_regression")
print(round(float(est.value),1))
```

Output from the Linux test run:

```text
3.0
```

**Check.** The estimate is about 3.

**Cost and limits.** The DoWhy version tested here failed with the newest NetworkX. Install it with networkx<3.5 in this lab, or check for a newer DoWhy release.

#### econml

*Full · Python wheel*

**Case.** Does the course help new joiners more than veterans?

Steps, not run:

1. Fit LinearDML with treatment, outcome, effect modifier tenure and controls.
2. Plot the effect by tenure with intervals.
3. Validate on simulated data with a known pattern first.

**Check.** The known pattern is recovered before real data are touched.

#### doubleml

*Full · Python wheel*

**Case.** Many controls, one effect, flexible learners.

Steps, not run:

1. Build DoubleMLData with y, d and controls.
2. Fit DoubleMLPLR with two random-forest learners.
3. Repeat over several sample splits.

**Check.** Estimates are stable across splits.

#### causal-learn

*Full · Python wheel*

**Case.** Explore which structure the data are compatible with.

File: [`tools/case_causal-learn.py`](tools/case_causal-learn.py)

```python
import numpy as np
from causallearn.search.ConstraintBased.PC import pc
r=np.random.default_rng(0); a=r.normal(size=1500); b=r.normal(size=1500); c=a+b+0.5*r.normal(size=1500)
g=pc(np.c_[a,b,c], show_progress=False)
print(g.G.graph)
```

Output from the Linux test run:

```text
[[ 0  0 -1]
 [ 0  0 -1]
 [ 1  1  0]]
```

**Check.** The matrix orients A and B into C.

#### pgmpy

*Full · Python wheel*

**Case.** Model help-desk escalation as a small Bayesian network.

File: [`tools/case_pgmpy.py`](tools/case_pgmpy.py)

```python
from pgmpy.models import DiscreteBayesianNetwork as BN
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination
m=BN([("Docs","Escalate")])
m.add_cpds(TabularCPD("Docs",2,[[0.3],[0.7]]), TabularCPD("Escalate",2,[[0.4,0.9],[0.6,0.1]],evidence=["Docs"],evidence_card=[2]))
print(VariableElimination(m).query(["Docs"],evidence={"Escalate":1},show_progress=False))
```

Output from the Linux test run:

```text
+---------+-------------+
| Docs    |   phi(Docs) |
+=========+=============+
| Docs(0) |      0.7200 |
+---------+-------------+
| Docs(1) |      0.2800 |
+---------+-------------+
```

**Check.** Given escalation, missing documents become more likely.

#### CausalML

*Manual / server / web*

**Case.** Who should receive a reminder call?

Steps, not run:

1. Use randomised reminder data only.
2. Fit an uplift model and rank learners.
3. Evaluate with an uplift curve on held-out data.

**Check.** The curve beats random targeting on unseen data.

#### CausalNex

*Manual / server / web*

**Case.** A stakeholder wants to edit the causal graph by hand.

Steps, not run:

1. Confirm the supported Python version before installing in its own environment.
2. Learn a structure, then remove edges experts reject.
3. Document every manual change.

**Check.** The final graph has a written reason per edge.

#### Tigramite

*Manual / server / web*

**Case.** Do reminder messages lead attendance, or follow it?

Steps, not run:

1. Arrange daily series in a Tigramite DataFrame.
2. Run PCMCI with a stated maximum lag.
3. Check stationarity assumptions.

**Check.** Links are reported with lag and caveats.

#### MatchIt / dagitty / OpenMx

*Manual / server / web*

**Case.** Match course takers with similar non-takers in R.

PowerShell, not run:

```powershell
Rscript -e "install.packages(c('MatchIt','dagitty'), repos='https://cloud.r-project.org')"
Rscript -e "library(dagitty); g<-dagitty('dag{m->c; m->y; c->y}'); print(adjustmentSets(g,'c','y'))"
```

**Check.** The adjustment set is m; balance tables follow any matching.

#### TwoSampleMR

*Manual / server / web*

**Case.** A health-research visitor studies genetic instruments.

Steps, not run:

1. Install from the project's documented repository.
2. Harmonise exposure and outcome summary data.
3. Run the main estimator and sensitivity tests.

**Check.** Pleiotropy and heterogeneity results accompany the estimate.

**Cost and limits.** Some data services need registration.

#### MendelianRandomization

*Manual / server / web*

**Case.** Cross-check the Mendelian randomisation estimate with a second package.

Steps, not run:

1. Build the input object from the same summary statistics.
2. Run mr_ivw and mr_egger.
3. Compare with the first package.

**Check.** Disagreement is investigated and reported.

#### OpenSesame

*Manual / server / web*

**Case.** A student builds a memory experiment without code.

Steps, not run:

1. Create a loop over a table of word pairs.
2. Add keyboard response and logger items.
3. Run a two-person pilot.

**Check.** The log has one row per trial.

#### jsPsych

*Manual / server / web*

**Case.** Run the experiment in a browser on the intranet.

Steps, not run:

1. Create an HTML file loading a pinned jsPsych version.
2. Define a timeline with instructions and trials.
3. Save data to your own server, not only the screen.

**Check.** A completed run produces a data file with a participant code.

### Free tier

#### PsychoPy

*Manual / server / web*

**Case.** Measure reaction time to two slide designs.

Steps, not run:

1. Build a routine in Builder with randomised trial order.
2. Pilot on yourself and inspect the CSV.
3. Add consent and exit screens.

**Check.** Timing and conditions are recorded for every trial.

**Cost and limits.** The software is free; online hosting through Pavlovia has separate terms.

## Pitfalls

- Adjusting for a collider creates bias
- No algorithm proves the graph is right
- Experiments on people need consent and ethics review

## Checkpoint

1. Why was the naive difference too large?
2. What does a placebo test check?
3. What removes confounding by design?

<details><summary>Answers</summary>

1. Motivation raised both enrolment and score.
2. That the method reports nothing where nothing exists.
3. Random assignment.

</details>
