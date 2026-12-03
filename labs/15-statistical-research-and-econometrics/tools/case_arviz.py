import arviz as az, numpy as np
chains=np.random.default_rng(0).normal(size=(4,1000))
print(round(float(az.rhat(chains)),2), int(az.ess(chains))>2000)
