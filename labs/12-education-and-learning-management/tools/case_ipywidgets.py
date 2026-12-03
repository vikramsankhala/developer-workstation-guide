import ipywidgets as w
def amt(rate): return round(10000*(1+rate/100)**5)
s=w.IntSlider(value=8,min=1,max=15,description="Rate %")
print(type(s).__name__, s.value, amt(s.value))
