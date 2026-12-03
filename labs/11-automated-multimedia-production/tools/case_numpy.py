import numpy as np
img=np.arange(100*100).reshape(100,100)
frames=[img[k:100-k, k:100-k] for k in range(0,10,2)]
print([f.shape[0] for f in frames])
