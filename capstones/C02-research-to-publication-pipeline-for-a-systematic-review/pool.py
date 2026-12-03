import numpy as np, pandas as pd
d = pd.DataFrame({"study":["S1","S2","S3","S4","S5"],
                  "g":[0.42,0.15,0.55,0.30,0.08], "se":[0.15,0.10,0.20,0.12,0.14]})
w = 1/d.se**2
fixed = (w*d.g).sum()/w.sum()
Q = (w*(d.g-fixed)**2).sum(); k = len(d)
tau2 = max(0, (Q-(k-1)) / (w.sum()-(w**2).sum()/w.sum()))
ws = 1/(d.se**2+tau2)
pooled = (ws*d.g).sum()/ws.sum(); se = np.sqrt(1/ws.sum())
I2 = max(0, (Q-(k-1))/Q) if Q > 0 else 0
print(f"pooled g {pooled:.3f}  95% CI {pooled-1.96*se:.3f} to {pooled+1.96*se:.3f}")
print(f"tau2 {tau2:.4f}  I2 {I2:.0%}")
loo = []
for i in range(k):
    m = np.arange(k) != i; loo.append((ws[m]*d.g[m]).sum()/ws[m].sum())
print("leave-one-out range", round(min(loo),3), round(max(loo),3))
