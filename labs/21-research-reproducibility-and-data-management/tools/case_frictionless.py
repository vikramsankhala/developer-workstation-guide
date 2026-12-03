import pandas as pd
from frictionless import describe
pd.DataFrame({"id":[1,2],"date":["2026-12-01","2026-12-02"]}).to_csv("d.csv",index=False)
print([(f.name,f.type) for f in describe("d.csv").schema.fields])
