import numpy as np
x = np.r_[0.3*np.ones(1000), 0.02*np.ones(1000)]
rms = np.sqrt((x.reshape(-1,500)**2).mean(axis=1))
print(np.round(20*np.log10(rms),1))
