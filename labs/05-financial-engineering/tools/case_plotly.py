import plotly.express as px
fig = px.bar(x=["3%","6%","12%"], y=[0.01,0.17,0.33], labels={"x":"Volatility","y":"Illustrative shortfall"})
fig.write_html("risk.html", include_plotlyjs="cdn"); print("written")
