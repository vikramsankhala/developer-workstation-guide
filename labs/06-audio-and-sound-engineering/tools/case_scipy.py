import numpy as np
from scipy.signal import welch
sr=8000; t=np.arange(sr)/sr
x=np.sin(2*np.pi*2350*t)+0.1*np.random.default_rng(0).normal(size=sr)
f,p=welch(x,sr,nperseg=1024); print(round(f[p.argmax()]))
