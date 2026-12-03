import numpy as np
from causallearn.search.ConstraintBased.PC import pc
r=np.random.default_rng(0); a=r.normal(size=1500); b=r.normal(size=1500); c=a+b+0.5*r.normal(size=1500)
g=pc(np.c_[a,b,c], show_progress=False)
print(g.G.graph)
