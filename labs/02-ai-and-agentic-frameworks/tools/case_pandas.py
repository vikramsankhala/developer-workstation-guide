import pandas as pd
t = pd.DataFrame({"topic":["fee","hostel","fee","visa","hostel","hostel"],"escalated":[0,1,0,1,1,1]})
print(t.groupby("topic")["escalated"].mean().sort_values(ascending=False))
