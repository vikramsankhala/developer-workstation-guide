import pandas as pd
d=pd.DataFrame({"arm":list("TTTCCC"),"years":[2,5,8,3,5,7]})
print(d.groupby("arm").years.mean())
