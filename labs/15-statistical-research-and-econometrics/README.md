# Laboratory 15: Statistical research and econometrics

Describe, then model, then say how uncertain you are, in that order.

**Time:** about 6 hours  
**Environment:** Labs\Statistics\.venv

## The case

The studio claims its weekend batch scores higher than the weekday batch. Before it goes into a brochure, someone has to test it.

## You will be able to

- Choose a test that fits the design
- Report effect size and interval, not only p
- Check assumptions
- Plan sample size before collecting data

## Worked laboratory

File: [`two_batches.py`](two_batches.py)

Output from the Linux test run:

```text
T                 0.538847
dof              76.304368
alternative      two-sided
p_val             0.591561
CI95         [-3.53, 6.14]
cohen_d            0.12049
power             0.083033
BF10                 0.264
difference 1.3
needed per group for d=0.4: 100
```

A difference of 1.3 marks with a 95 percent interval of about -3.5 to 6.1. This sample does not support the brochure claim, and it does not prove the batches are equal. About 100 learners per group are needed to detect a modest effect reliably.

**Prompt for an AI coding assistant**

```text
Add assumption checks and a permutation test to two_batches.py. Write a three-sentence finding a brochure editor cannot misread, including what the data do not show.
```

**Verify:** Shuffle the batch labels; the difference should usually vanish.

## Costs

### Free

- R, NumPy, SciPy, pandas, statsmodels, Pingouin, RStudio Desktop open source, PyMC, ArviZ, semopy, lifelines, scikit-posthocs, JASP, jamovi desktop, PSPP, gretl, GNU Octave, Stan, NumPyro, Pyro, G*Power, R packages

### Free tier or free with conditions

- jamovi and Posit offer hosted cloud services with free levels (check vendor terms)

### Paid options

- SPSS
- Stata
- SAS
- Mplus
- SmartPLS
- Posit commercial products

## Software tutorials

### Free

#### r

*Lite · Scoop*

**Case.** The same comparison must be confirmed in R.

PowerShell, not run:

```powershell
Rscript -e "set.seed(5); a<-rnorm(40,68,12); b<-rnorm(40,63,12); print(t.test(a,b))"
```

**Check.** Welch's test prints with an interval; numbers differ from Python because generators differ.

#### numpy

*Lite · Python wheel*

**Case.** Bootstrap an interval for the median fee delay.

File: [`tools/case_numpy.py`](tools/case_numpy.py)

```python
import numpy as np
r=np.random.default_rng(0); d=np.array([2,3,3,5,8,13,21,4,6,7])
bs=np.median(r.choice(d,(5000,d.size)),axis=1); print(np.percentile(bs,[2.5,97.5]))
```

Output from the Linux test run:

```text
[ 3. 10.]
```

**Check.** The interval is wide because the sample is small.

#### scipy

*Lite · Python wheel*

**Case.** Scores are skewed; compare ranks.

File: [`tools/case_scipy.py`](tools/case_scipy.py)

```python
from scipy.stats import mannwhitneyu
print(round(mannwhitneyu([55,61,64,70,90],[40,48,52,58,60]).pvalue,3))
```

Output from the Linux test run:

```text
0.032
```

**Check.** p is small; report it with the group medians.

#### pandas

*Lite · Python wheel*

**Case.** Descriptives by batch before any test.

File: [`tools/case_pandas.py`](tools/case_pandas.py)

```python
import pandas as pd
d=pd.DataFrame({"b":list("AAABBB"),"s":[70,72,68,60,65,61]})
print(d.groupby("b").s.agg(["count","mean","std"]).round(2))
```

Output from the Linux test run:

```text
   count  mean   std
b                   
A      3  70.0  2.00
B      3  62.0  2.65
```

**Check.** Counts match the register.

#### statsmodels

*Lite · Python wheel*

**Case.** Does attendance predict score after allowing for prior marks?

File: [`tools/case_statsmodels.py`](tools/case_statsmodels.py)

```python
import numpy as np, pandas as pd, statsmodels.formula.api as smf
r=np.random.default_rng(3); prior=r.normal(60,10,200); att=r.uniform(40,100,200)
d=pd.DataFrame({"prior":prior,"att":att,"score":5+0.7*prior+0.2*att+r.normal(0,5,200)})
print(smf.ols("score ~ prior + att",d).fit().params.round(2).to_dict())
```

Output from the Linux test run:

```text
{'Intercept': 6.3, 'prior': 0.68, 'att': 0.21}
```

**Check.** Coefficients recover roughly 0.7 and 0.2.

#### pingouin

*Lite · Python wheel*

**Case.** Is the four-item satisfaction scale internally consistent?

File: [`tools/case_pingouin.py`](tools/case_pingouin.py)

```python
import pingouin as pg, numpy as np, pandas as pd
r=np.random.default_rng(1); f=r.normal(size=100)
d=pd.DataFrame({f"q{i}":f+r.normal(0,0.7,100) for i in range(4)})
print(round(float(pg.cronbach_alpha(d)[0]),2))
```

Output from the Linux test run:

```text
0.88
```

**Check.** Alpha is high for items built from one factor.

#### rstudio

*Full · Scoop*

**Case.** A colleague wants projects, plots and reports in one window.

Steps, not run:

1. Create an R Project for the study.
2. Add renv::init() to record package versions.
3. Render a Quarto report.

**Check.** A fresh clone restores packages and renders.

**Cost and limits.** Desktop open-source edition is free; commercial products are paid.

#### pymc

*Full · Python wheel*

**Case.** Estimate the pass rate with only 18 learners.

Steps, not run:

1. Model passes as Binomial with a Beta(1,1) prior.
2. Sample with a fixed seed.
3. Report the 94 percent interval.

**Check.** The interval is wide and contains the raw proportion.

#### arviz

*Full · Python wheel*

**Case.** Did the sampler converge?

File: [`tools/case_arviz.py`](tools/case_arviz.py)

```python
import arviz as az, numpy as np
chains=np.random.default_rng(0).normal(size=(4,1000))
print(round(float(az.rhat(chains)),2), int(az.ess(chains))>2000)
```

Output from the Linux test run:

```text
1.0 True
```

**Check.** R-hat 1.00 and large effective sample size for well-mixed draws.

#### semopy

*Full · Python wheel*

**Case.** Does confidence mediate the effect of practice on score?

Steps, not run:

1. Write a model description with the paths in lavaan style.
2. Fit with semopy.Model(desc).fit(df).
3. Inspect estimates and fit statistics.

**Check.** Mediation wording is cautious because the design is observational.

#### lifelines

*Full · Python wheel*

**Case.** When do learners drop out?

File: [`tools/case_lifelines.py`](tools/case_lifelines.py)

```python
from lifelines import KaplanMeierFitter
k=KaplanMeierFitter().fit([2,3,3,6,8,8,8],[1,1,0,1,0,0,0])
print(k.survival_function_.round(2).iloc[:,0].to_dict())
```

Output from the Linux test run:

```text
{0.0: 1.0, 2.0: 0.86, 3.0: 0.71, 6.0: 0.54, 8.0: 0.54}
```

**Check.** Learners who finished are censored at week 8.

#### scikit-posthocs

*Full · Python wheel*

**Case.** Three teaching methods differ; which pairs?

File: [`tools/case_scikit-posthocs.py`](tools/case_scikit-posthocs.py)

```python
import scikit_posthocs as sp
print(sp.posthoc_dunn([[10,12,11,13],[20,22,21,23],[11,13,12,14]],p_adjust="holm").round(3))
```

Output from the Linux test run:

```text
      1      2      3
1  1.00  0.020  0.490
2  0.02  1.000  0.087
3  0.49  0.087  1.000
```

**Check.** Only comparisons with the middle group stand out.

#### RStudio

*Manual / server / web*

**Case.** Students share one analysis script in class.

Steps, not run:

1. Open the script and run line by line with Ctrl+Enter.
2. Use the Environment pane to inspect objects.
3. Restart R and source the whole file.

**Check.** It runs cleanly from an empty session.

#### JASP

*Manual / server / web*

**Case.** A trainer wants Bayesian and classical tests without code.

Steps, not run:

1. Open the CSV and set variable types.
2. Run an independent t-test with descriptives and Bayes factor.
3. Save the .jasp file.

**Check.** Reopening reproduces the same tables.

#### PSPP

*Manual / server / web*

**Case.** An institute has old SPSS .sav files and no licence.

Steps, not run:

1. Open the .sav file.
2. Run frequencies and a crosstab.
3. Export output.

**Check.** Totals match the archived report.

#### Gretl

*Manual / server / web*

**Case.** Fit a time-series regression of enrolments.

Steps, not run:

1. Import monthly data and set the time structure.
2. Run OLS and inspect autocorrelation tests.
3. Use robust standard errors if needed.

**Check.** Diagnostics are reported with the coefficients.

#### Octave

*Manual / server / web*

**Case.** A legacy .m script must run without a MATLAB licence.

PowerShell, not run:

```powershell
octave --eval "x=[1 2 3 4]; disp(mean(x)); disp(std(x))"
```

**Check.** 2.5 and about 1.291; test toolbox functions separately.

#### Stan

*Manual / server / web*

**Case.** A hierarchical model across 12 centres.

Steps, not run:

1. Write the .stan model with partial pooling.
2. Compile and sample through cmdstanr or cmdstanpy.
3. Check divergences and R-hat.

**Check.** Zero divergences before conclusions.

#### NumPyro

*Manual / server / web*

**Case.** The same hierarchical model must fit faster.

Steps, not run:

1. Express the model with numpyro.sample statements.
2. Run NUTS with several chains.
3. Compare posteriors with the Stan run.

**Check.** Means agree within Monte Carlo error.

**Cost and limits.** Native Windows support for JAX varies; WSL may be easier.

#### Pyro

*Manual / server / web*

**Case.** Explore variational inference on a larger data set.

Steps, not run:

1. Define model and guide.
2. Optimise with SVI and plot the loss.
3. Compare with MCMC on a subset.

**Check.** Differences in spread are reported.

#### G*Power

*Manual / server / web*

**Case.** The ethics form asks for sample size justification.

Steps, not run:

1. Choose the t-test family, a priori analysis.
2. Enter effect size, alpha and power with sources.
3. Save the protocol output.

**Check.** The number matches the Pingouin estimate closely.

#### R packages (lavaan, seminr, cSEM, psych, mice, metafor, meta, pwr)

*Manual / server / web*

**Case.** Missing survey answers and a small meta-analysis.

PowerShell, not run:

```powershell
Rscript -e "install.packages(c('mice','metafor'), repos='https://cloud.r-project.org')"
Rscript -e "library(mice); print(md.pattern(nhanes, plot=FALSE))"
```

**Check.** The missingness pattern is examined before any imputation.

### Free tier

#### jamovi

*Manual / server / web*

**Case.** Teach ANOVA with menus and visible syntax.

Steps, not run:

1. Load data, run ANOVA with homogeneity test.
2. Turn on syntax mode.
3. Save the .omv file.

**Check.** Learners can state which assumption was checked.

**Cost and limits.** Desktop is free; hosted plans have limits and paid levels.

## Pitfalls

- Testing many things until one works
- Treating non-significance as proof of no effect
- Comparing groups that chose themselves

## Checkpoint

1. What does the interval add?
2. Why can't this show weekend classes cause higher scores?
3. When is power analysis done?

<details><summary>Answers</summary>

1. The range of effects compatible with the data.
2. Learners chose their batch.
3. Before data collection.

</details>
