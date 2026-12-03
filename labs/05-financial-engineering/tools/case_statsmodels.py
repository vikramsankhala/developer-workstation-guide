import numpy as np, statsmodels.api as sm
rng = np.random.default_rng(1); age = np.arange(1,31)
cost = 50 + 4*age + rng.normal(0,10,30)
fit = sm.OLS(cost, sm.add_constant(age)).fit()
print(fit.params.round(2), fit.conf_int()[1].round(2))
