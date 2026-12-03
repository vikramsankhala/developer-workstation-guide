import numpy as np
from arch import arch_model
rng = np.random.default_rng(2); r = rng.standard_t(6, 1500)
res = arch_model(r, vol="GARCH", p=1, q=1, dist="t").fit(disp="off")
print(res.params.round(3).to_dict())
