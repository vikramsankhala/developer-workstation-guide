import numpy as np
r=np.random.default_rng(0); d=np.array([2,3,3,5,8,13,21,4,6,7])
bs=np.median(r.choice(d,(5000,d.size)),axis=1); print(np.percentile(bs,[2.5,97.5]))
