import numpy as np
T=np.zeros(21); T[10]=100; r=0.4
for _ in range(200): T[1:-1]+=r*(T[2:]-2*T[1:-1]+T[:-2])
print(round(T.max(),2), T.min()>=0)
