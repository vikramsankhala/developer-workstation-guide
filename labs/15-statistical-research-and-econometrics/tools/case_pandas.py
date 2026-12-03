import pandas as pd
d=pd.DataFrame({"b":list("AAABBB"),"s":[70,72,68,60,65,61]})
print(d.groupby("b").s.agg(["count","mean","std"]).round(2))
