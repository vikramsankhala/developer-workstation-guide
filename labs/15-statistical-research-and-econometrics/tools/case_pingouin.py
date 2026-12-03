import pingouin as pg, numpy as np, pandas as pd
r=np.random.default_rng(1); f=r.normal(size=100)
d=pd.DataFrame({f"q{i}":f+r.normal(0,0.7,100) for i in range(4)})
print(round(float(pg.cronbach_alpha(d)[0]),2))
