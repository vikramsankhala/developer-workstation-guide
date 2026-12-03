import numpy as np, pingouin as pg
rng = np.random.default_rng(5)
weekend = rng.normal(68, 12, 40); weekday = rng.normal(63, 12, 40)
res = pg.ttest(weekend, weekday, correction=True)
row = res.iloc[0]
print(res.T.to_string(header=False))
print("difference", round(weekend.mean()-weekday.mean(),1))
n = pg.power_ttest(d=0.4, power=0.8, alpha=0.05)
print("needed per group for d=0.4:", int(np.ceil(n)))
