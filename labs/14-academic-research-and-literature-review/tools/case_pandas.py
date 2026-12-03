import pandas as pd
d=pd.Series(["duplicate","excluded","included","excluded","included"])
print(d.value_counts().to_dict(), "total", len(d))
