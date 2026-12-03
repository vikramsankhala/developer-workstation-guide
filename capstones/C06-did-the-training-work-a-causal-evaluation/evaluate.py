import numpy as np
r = np.random.default_rng(42); n = 120
base = r.normal(8.0, 2.0, n)
arm = r.permutation(np.repeat([1,0], n//2))
after = 0.7*base + 2.4 - 0.8*arm + r.normal(0, 1.2, n)
def effect(a):
    X = np.c_[np.ones(n), a, base]
    return np.linalg.lstsq(X, after, rcond=None)[0][1]
obs = effect(arm)
perm = np.array([effect(r.permutation(arm)) for _ in range(4000)])
p = (np.sum(np.abs(perm) >= abs(obs)) + 1) / (len(perm) + 1)
boot = []
for _ in range(2000):
    i = r.integers(0,n,n); X = np.c_[np.ones(n), arm[i], base[i]]
    boot.append(np.linalg.lstsq(X, after[i], rcond=None)[0][1])
lo, hi = np.percentile(boot,[2.5,97.5])
print(f"effect on rework {obs:.2f} points, 95% interval {lo:.2f} to {hi:.2f}, p={p:.4f}")
