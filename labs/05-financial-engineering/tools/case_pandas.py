import pandas as pd
a = pd.DataFrame({"ref":[1,2,3],"book":[500,700,900]})
b = pd.DataFrame({"ref":[1,2,4],"bank":[500,750,100]})
m = a.merge(b, on="ref", how="outer", indicator=True)
print(m[(m.book!=m.bank)|(m._merge!="both")])
