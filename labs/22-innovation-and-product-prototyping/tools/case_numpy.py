import numpy as np
x=np.array([27,27.2,35,27.1,27.3,27.2])
print([float(np.median(x[max(i-1,0):i+2]).round(2)) for i in range(len(x))])
