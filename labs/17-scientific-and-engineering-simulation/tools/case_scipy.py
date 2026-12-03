import numpy as np
from scipy.special import ellipk
L,g,th=1.0,9.81,np.radians(60)
print(round(2*np.pi*np.sqrt(L/g),3), round(4*np.sqrt(L/g)*ellipk(np.sin(th/2)**2),3))
