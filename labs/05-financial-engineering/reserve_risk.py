import numpy as np
rng = np.random.default_rng(11)
start, need, years = 1_000_000, 1_200_000, 3
mu, sigma, paths = 0.075, 0.06, 100_000
ret = rng.normal(mu, sigma, (paths, years))
end = start * np.prod(1 + ret, axis=1)
print("median", round(float(np.median(end))))
print("probability of shortfall", round(float((end < need).mean()), 3))
for s in (0.03, 0.12):
    e = start*np.prod(1+rng.normal(mu, s, (paths, years)), axis=1)
    print("volatility", s, "shortfall", round(float((e < need).mean()), 3))
