import numpy as np, pandas as pd, statsmodels.formula.api as smf
r = np.random.default_rng(9); n = 5000
motivation = r.normal(size=n)
course = (motivation + r.normal(size=n) > 0).astype(int)
score = 60 + 3*course + 6*motivation + r.normal(0,5,n)
d = pd.DataFrame(dict(m=motivation, c=course, y=score))
print("naive difference", round(d[d.c==1].y.mean()-d[d.c==0].y.mean(),2))
print("adjusted", round(smf.ols("y ~ c + m", d).fit().params["c"],2))
d["fake"] = r.permutation(d.c.values)
print("placebo", round(smf.ols("y ~ fake + m", d).fit().params["fake"],2))
