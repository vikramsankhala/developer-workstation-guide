import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
t=np.linspace(0,10,50); p=100/(1+9*np.exp(-t))
f,a=plt.subplots(); a.set(xlim=(0,10),ylim=(0,110),xlabel="years",ylabel="population"); l,=a.plot([],[])
FuncAnimation(f,lambda i:l.set_data(t[:i],p[:i]),frames=50).save("logistic.gif",writer=PillowWriter(fps=10))
print(round(p[0]), round(p[-1],1))
