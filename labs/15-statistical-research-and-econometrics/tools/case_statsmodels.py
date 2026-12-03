import numpy as np, pandas as pd, statsmodels.formula.api as smf
r=np.random.default_rng(3); prior=r.normal(60,10,200); att=r.uniform(40,100,200)
d=pd.DataFrame({"prior":prior,"att":att,"score":5+0.7*prior+0.2*att+r.normal(0,5,200)})
print(smf.ols("score ~ prior + att",d).fit().params.round(2).to_dict())
