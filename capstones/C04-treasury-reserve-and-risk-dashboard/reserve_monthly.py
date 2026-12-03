import numpy as np, pandas as pd, pandera.pandas as pa, hashlib
bills = pd.DataFrame({"year":[1,3,5],"amount":[150000,900000,600000]})
opening, yearly_in = 800000, 160000
schema = pa.DataFrameSchema({"year":pa.Column(int,pa.Check.in_range(1,5)),"amount":pa.Column(int,pa.Check.gt(0))})
schema.validate(bills)
SCEN = {"cautious":(0.060,0.02),"base":(0.070,0.05),"volatile":(0.085,0.12)}
def shortfall(mu, sd, paths=50000, seed=1):
    r = np.random.default_rng(seed).normal(mu, sd, (paths,5))
    bal = np.full(paths, float(opening)); failed = np.zeros(paths, bool)
    for y in range(1,6):
        bal = bal*(1+r[:,y-1]) + yearly_in - bills.loc[bills.year==y,"amount"].sum()
        failed |= bal < 0
    return failed.mean()
for k,(mu,sd) in SCEN.items():
    print(f"{k:9s} mean {mu:.1%} sd {sd:.0%}  P(shortfall within 5y) {shortfall(mu,sd):.1%}")
print("input hash", hashlib.sha256(bills.to_csv(index=False).encode()).hexdigest()[:12])
