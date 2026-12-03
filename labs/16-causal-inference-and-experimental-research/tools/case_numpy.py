import numpy as np
arm=np.random.default_rng(2026).permutation(np.repeat(["course","wait"],30))
print(arm[:6], (arm=="course").sum())
