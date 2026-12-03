# Laboratory 05: Financial engineering

Pricing, portfolios, volatility, backtests and survival models, each with its assumptions written beside the number. This is education and analysis, not investment advice.

**Time:** about 6 hours  
**Environment:** Labs\Finance\.venv

## The case

A cooperative housing society asks the studio how risky its reserve fund is, and whether it can meet a repair bill due in three years.

## You will be able to

- Price a bond two independent ways
- Measure portfolio risk and its limits
- Backtest without looking ahead
- State assumptions next to every figure

## Worked laboratory

File: [`reserve_risk.py`](reserve_risk.py)

Output from the Linux test run:

```text
median 1237532
probability of shortfall 0.376
volatility 0.03 shortfall 0.24
volatility 0.12 shortfall 0.455
```

A median near 12.4 lakh, and a shortfall probability that rises sharply with volatility.

**Prompt for an AI coding assistant**

```text
Replace the normal returns in reserve_risk.py with a block bootstrap of a return series I provide. Report both results side by side and state which assumption moves the answer most.
```

**Verify:** With volatility set to zero the end value must equal 1,000,000 times 1.075 cubed.

## Costs

### Free

- QuantLib, PyPortfolioOpt, statsmodels, arch, Backtrader, lifelines, SimPy, pandas, Plotly, openpyxl, Riskfolio-Lib, PyMC

### Free tier or free with conditions

- yfinance is a free library over Yahoo Finance data; use is subject to Yahoo's terms and it is not a guaranteed service

### Paid options

- Bloomberg, LSEG and other licensed market data
- Commercial risk platforms
- Plotly Dash Enterprise (check vendor terms)

## Software tutorials

### Free

#### QuantLib

*Lite · Python wheel*

**Case.** Value a 3-year, 7 percent annual-coupon bond when the market yield is 8 percent.

File: [`tools/case_quantlib.py`](tools/case_quantlib.py)

```python
import QuantLib as ql
today = ql.Date(1,12,2026); ql.Settings.instance().evaluationDate = today
sch = ql.Schedule(today, ql.Date(1,12,2029), ql.Period(ql.Annual), ql.NullCalendar(), ql.Unadjusted, ql.Unadjusted, ql.DateGeneration.Backward, False)
bond = ql.FixedRateBond(0, 100.0, sch, [0.07], ql.Thirty360(ql.Thirty360.BondBasis))
print(round(bond.cleanPrice(0.08, ql.Thirty360(ql.Thirty360.BondBasis), ql.Compounded, ql.Annual),4))
print(round(sum(7/1.08**t for t in (1,2,3)) + 100/1.08**3, 4))
```

Output from the Linux test run:

```text
97.4229
97.4229
```

**Check.** Both lines agree near 97.42.

#### PyPortfolioOpt

*Lite · Python wheel*

**Case.** Find the lowest-variance mix of three assets for the reserve.

File: [`tools/case_pyportfolioopt.py`](tools/case_pyportfolioopt.py)

```python
import pandas as pd
from pypfopt import EfficientFrontier
S = pd.DataFrame([[0.0009,0,0],[0,0.0064,0.001],[0,0.001,0.04]], index=list("DGE"), columns=list("DGE"))
mu = pd.Series([0.065,0.075,0.12], index=list("DGE"))
ef = EfficientFrontier(mu, S); ef.min_volatility()
print(ef.clean_weights())
```

Output from the Linux test run:

```text
OrderedDict({'D': 0.86452, 'G': 0.119, 'E': 0.01648})
```

**Check.** Most weight goes to the least volatile asset and weights sum to one.

#### statsmodels

*Lite · Python wheel*

**Case.** Do maintenance costs really rise with building age?

File: [`tools/case_statsmodels.py`](tools/case_statsmodels.py)

```python
import numpy as np, statsmodels.api as sm
rng = np.random.default_rng(1); age = np.arange(1,31)
cost = 50 + 4*age + rng.normal(0,10,30)
fit = sm.OLS(cost, sm.add_constant(age)).fit()
print(fit.params.round(2), fit.conf_int()[1].round(2))
```

Output from the Linux test run:

```text
[53.28  3.75] [3.39 4.1 ]
```

**Check.** The slope interval excludes zero and contains about 4.

#### arch

*Lite · Python wheel*

**Case.** Calm and turbulent months cluster in the fund's returns.

File: [`tools/case_arch.py`](tools/case_arch.py)

```python
import numpy as np
from arch import arch_model
rng = np.random.default_rng(2); r = rng.standard_t(6, 1500)
res = arch_model(r, vol="GARCH", p=1, q=1, dist="t").fit(disp="off")
print(res.params.round(3).to_dict())
```

Output from the Linux test run:

```text
{'mu': 0.016, 'omega': 0.048, 'alpha[1]': 0.0, 'beta[1]': 0.97, 'nu': 5.732}
```

**Check.** Parameters print with a converged fit; on independent noise the persistence is not meaningful, which is the lesson.

#### backtrader

*Lite · Python wheel*

**Case.** A committee member claims a moving-average rule beats holding.

Steps, not run:

1. Load a dated price CSV with bt.feeds.GenericCSVData.
2. Write a Strategy using bt.ind.SMA and orders that fill on the next bar.
3. Add commission with cerebro.broker.setcommission and compare with buy-and-hold on an unseen period.

**Check.** The out-of-sample comparison is reported with costs included.

**Cost and limits.** The project sees little recent maintenance; pin versions and test.

#### lifelines

*Lite · Python wheel*

**Case.** When do water pumps in the society tend to fail?

File: [`tools/case_lifelines.py`](tools/case_lifelines.py)

```python
from lifelines import KaplanMeierFitter
k = KaplanMeierFitter().fit([5,8,8,12,15,20], event_observed=[1,1,0,1,0,1])
print(k.median_survival_time_)
```

Output from the Linux test run:

```text
12.0
```

**Check.** Censored pumps are counted as still working, not as failures.

#### simpy

*Lite · Python wheel*

**Case.** How long will residents queue at one payment counter on the last due date?

File: [`tools/case_simpy.py`](tools/case_simpy.py)

```python
import simpy, random
random.seed(4); waits=[]
env = simpy.Environment(); desk = simpy.Resource(env,1)
def person():
    t=env.now
    with desk.request() as r:
        yield r; waits.append(env.now-t); yield env.timeout(random.expovariate(1/4))
def arrive():
    for _ in range(200):
        env.process(person()); yield env.timeout(random.expovariate(1/5))
env.process(arrive()); env.run()
print(round(sum(waits)/len(waits),1), "minutes")
```

Output from the Linux test run:

```text
21.0 minutes
```

**Check.** Adding a second counter must reduce the mean wait.

#### pandas

*Lite · Python wheel*

**Case.** Monthly collections must be reconciled with the bank statement.

File: [`tools/case_pandas.py`](tools/case_pandas.py)

```python
import pandas as pd
a = pd.DataFrame({"ref":[1,2,3],"book":[500,700,900]})
b = pd.DataFrame({"ref":[1,2,4],"bank":[500,750,100]})
m = a.merge(b, on="ref", how="outer", indicator=True)
print(m[(m.book!=m.bank)|(m._merge!="both")])
```

Output from the Linux test run:

```text
   ref   book   bank      _merge
1    2  700.0  750.0        both
2    3  900.0    NaN   left_only
3    4    NaN  100.0  right_only
```

**Check.** Three exceptions: a mismatch, a missing bank item and an unbooked item.

#### plotly

*Lite · Python wheel*

**Case.** Members want to hover over scenarios at the annual meeting.

File: [`tools/case_plotly.py`](tools/case_plotly.py)

```python
import plotly.express as px
fig = px.bar(x=["3%","6%","12%"], y=[0.01,0.17,0.33], labels={"x":"Volatility","y":"Illustrative shortfall"})
fig.write_html("risk.html", include_plotlyjs="cdn"); print("written")
```

Output from the Linux test run:

```text
written
```

**Check.** The HTML opens offline only if the library is embedded; test it where it will be shown.

#### openpyxl

*Lite · Python wheel*

**Case.** The treasurer insists on a spreadsheet with live formulas.

File: [`tools/case_openpyxl.py`](tools/case_openpyxl.py)

```python
from openpyxl import Workbook, load_workbook
wb = Workbook(); ws = wb.active
ws.append(["Start",1000000]); ws.append(["Rate",0.075]); ws.append(["After 3y","=B1*(1+B2)^3"])
wb.save("reserve.xlsx"); print(load_workbook("reserve.xlsx").active["B3"].value)
```

Output from the Linux test run:

```text
=B1*(1+B2)^3
```

**Check.** The formula is stored, so changing the rate recalculates in the spreadsheet.

#### riskfolio-lib

*Full · Python wheel*

**Case.** The committee asks for a portfolio that limits bad-month losses, not just variance.

Steps, not run:

1. Build a returns DataFrame from the saved data.
2. Create rp.Portfolio(returns=df), run assets_stats, then optimization(rm="CVaR", obj="MinRisk").
3. Compare weights with the minimum-variance result.

**Check.** Weights sum to one and the CVaR of this mix is not higher than the variance-based mix in sample.

#### pymc

*Full · Python wheel*

**Case.** Only eight repair bills exist; how uncertain is the average?

Steps, not run:

1. Define a model with a weak prior on the mean cost and a HalfNormal on spread.
2. Run pm.sample with a fixed random_seed.
3. Inspect arviz.summary for r_hat and the credible interval.

**Check.** r_hat is near 1.00 and the interval is reported, not only the mean.

### Free tier

#### yfinance

*Lite · Python wheel*

**Case.** A classroom needs a quick public price history for practice.

Steps, not run:

1. Call yfinance.Ticker(symbol).history(period="1y").
2. Save the result to CSV with the download date in the file name.
3. Run all later analysis from the saved file.

**Check.** The analysis reruns identically offline.

**Cost and limits.** Unofficial access to Yahoo data; terms apply and it can change without notice. Use licensed data for client work.

## Pitfalls

- Look-ahead bias makes any backtest look brilliant
- Day-count conventions change prices
- A single volatility number hides tail risk

## Checkpoint

1. Why show shortfall probability, not only the average?
2. What is look-ahead bias?
3. What must accompany a model result?

<details><summary>Answers</summary>

1. The society cares about failing to pay the bill.
2. Using information that was not available at the decision date.
3. Its data source, period and assumptions.

</details>
