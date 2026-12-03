import numpy as np, pandas as pd
from dowhy import CausalModel
r=np.random.default_rng(0); m=r.normal(size=2000); c=(m+r.normal(size=2000)>0)
d=pd.DataFrame({"m":m,"c":c,"y":3*c+6*m+r.normal(size=2000)})
cm=CausalModel(d,treatment="c",outcome="y",common_causes=["m"])
est=cm.estimate_effect(cm.identify_effect(proceed_when_unidentifiable=True), method_name="backdoor.linear_regression")
print(round(float(est.value),1))
