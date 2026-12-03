import pandas as pd
from pypfopt import EfficientFrontier
S = pd.DataFrame([[0.0009,0,0],[0,0.0064,0.001],[0,0.001,0.04]], index=list("DGE"), columns=list("DGE"))
mu = pd.Series([0.065,0.075,0.12], index=list("DGE"))
ef = EfficientFrontier(mu, S); ef.min_volatility()
print(ef.clean_weights())
