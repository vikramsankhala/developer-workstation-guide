import numpy as np, plotly.express as px, pandas as pd
t=np.linspace(0,10,100)
df=pd.concat([pd.DataFrame({"t":t,"x":np.exp(-c*t)*np.cos(3*t),"damping":c}) for c in (0.1,0.3,0.6)])
fig=px.line(df,x="t",y="x",animation_frame="damping",range_y=[-1,1]); fig.write_html("damp.html")
print(len(fig.frames))
