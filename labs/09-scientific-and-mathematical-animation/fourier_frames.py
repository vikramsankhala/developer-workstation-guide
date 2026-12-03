import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

x = np.linspace(-np.pi, np.pi, 600); target = np.sign(np.sin(x))
partial = lambda n: sum(4/np.pi*np.sin(k*x)/k for k in range(1, 2*n, 2))
fig, ax = plt.subplots(figsize=(6,3.4)); ax.plot(x, target, ":")
line, = ax.plot(x, partial(1)); ax.set_ylim(-1.5,1.5)
def frame(i):
    line.set_ydata(partial(i+1)); ax.set_title(f"{i+1} odd harmonics")
FuncAnimation(fig, frame, frames=12).save("fourier.gif", writer=PillowWriter(fps=3))

for n in (1,4,12):
    print(n, "rms error", round(float(np.sqrt(np.mean((partial(n)-target)**2))),3))
