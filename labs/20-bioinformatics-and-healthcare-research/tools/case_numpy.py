import numpy as np
s="ATATATGC"; k=[s[i:i+2] for i in range(len(s)-1)]
u,c=np.unique(k,return_counts=True); print(dict(zip(u.tolist(),c.tolist())))
