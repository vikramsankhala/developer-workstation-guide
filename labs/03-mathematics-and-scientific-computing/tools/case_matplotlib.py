import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
p = np.linspace(0,250,200)
plt.plot(p, p*(1000-4*p)); plt.xlabel("Price (Rs)"); plt.ylabel("Revenue (Rs)")
plt.axvline(125, ls="--"); plt.savefig("revenue.png", dpi=150)
import os; print(os.path.getsize("revenue.png")>0)
