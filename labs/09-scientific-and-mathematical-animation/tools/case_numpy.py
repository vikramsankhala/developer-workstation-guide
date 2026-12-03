import numpy as np
x = np.linspace(0,2*np.pi,100); t = np.arange(30)[:,None]/30
F = np.sin(x - 2*np.pi*t); print(F.shape, np.allclose(F[0], np.sin(x)))
