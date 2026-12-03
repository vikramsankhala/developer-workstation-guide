# Laboratory 09: Scientific and mathematical animation

Animate mathematics so that every frame is computed from the equation it claims to show.

**Time:** about 5 hours  
**Environment:** Labs\ScientificAnimation\.venv

## The case

Students memorise that a Fourier series approximates a square wave but cannot picture it. The trainer wants a 20-second animation that shows the error shrinking.

## You will be able to

- Generate frames from a formula
- Assemble frames into video or GIF
- Label axes, units and parameters on screen
- Verify one frame numerically

## Worked laboratory

File: [`fourier_frames.py`](fourier_frames.py)

Output from the Linux test run:

```text
1 rms error 0.437
4 rms error 0.228
12 rms error 0.136
```

The root-mean-square error falls as harmonics are added, while the overshoot at the jump remains.

**Prompt for an AI coding assistant**

```text
Add a second panel to fourier_frames.py showing the error against number of harmonics, growing in step with the animation. Annotate the Gibbs overshoot value.
```

**Verify:** The printed errors must strictly decrease; if not, the harmonic formula is wrong.

## Costs

### Free

- FFmpeg, Graphviz, NumPy, Matplotlib, SymPy, Pillow, MiKTeX, Manim, Plotly, Bokeh, VPython

### Free tier or free with conditions

- None of this laboratory's catalogue entries depends on a free tier

### Paid options

- Mathematica animation tools
- Adobe After Effects
- Commercial 3D animation suites

## Software tutorials

### Free

#### ffmpeg

*Lite · Scoop*

**Case.** Turn 600 numbered frames into a smooth lesson clip.

PowerShell, not run:

```powershell
ffmpeg -framerate 30 -i frame_%04d.png -c:v libx264 -pix_fmt yuv420p fourier.mp4
```

**Check.** The clip lasts 20 seconds and plays on a phone.

#### graphviz

*Lite · Scoop*

**Case.** Show a recursion tree for Fibonacci(4).

PowerShell, not run:

```powershell
'digraph{f4->f3;f4->f2;f3->"f2 ";f3->f1}' | Set-Content tree.dot
dot -Tsvg tree.dot -o tree.svg
```

**Check.** The SVG shows the repeated subproblem on two branches.

#### numpy

*Lite · Python wheel*

**Case.** Compute travelling-wave frames without loops.

File: [`tools/case_numpy.py`](tools/case_numpy.py)

```python
import numpy as np
x = np.linspace(0,2*np.pi,100); t = np.arange(30)[:,None]/30
F = np.sin(x - 2*np.pi*t); print(F.shape, np.allclose(F[0], np.sin(x)))
```

Output from the Linux test run:

```text
(30, 100) True
```

**Check.** 30 frames of 100 points, first frame equal to a sine.

#### matplotlib

*Lite · Python wheel*

**Case.** Animate a population approaching carrying capacity.

File: [`tools/case_matplotlib.py`](tools/case_matplotlib.py)

```python
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
t=np.linspace(0,10,50); p=100/(1+9*np.exp(-t))
f,a=plt.subplots(); a.set(xlim=(0,10),ylim=(0,110),xlabel="years",ylabel="population"); l,=a.plot([],[])
FuncAnimation(f,lambda i:l.set_data(t[:i],p[:i]),frames=50).save("logistic.gif",writer=PillowWriter(fps=10))
print(round(p[0]), round(p[-1],1))
```

Output from the Linux test run:

```text
10 100.0
```

**Check.** Starts at 10 and approaches 100.

#### sympy

*Lite · Python wheel*

**Case.** Display the exact Taylor polynomial being animated.

File: [`tools/case_sympy.py`](tools/case_sympy.py)

```python
import sympy as sp
x = sp.symbols("x")
for n in (2,4,6): print(sp.latex(sp.series(sp.cos(x),x,0,n).removeO()))
```

Output from the Linux test run:

```text
1
1 - \frac{x^{2}}{2}
\frac{x^{4}}{24} - \frac{x^{2}}{2} + 1
```

**Check.** Terms alternate in sign with factorial denominators.

#### pillow

*Lite · Python wheel*

**Case.** Build a two-state blinking diagram for a logic lesson.

File: [`tools/case_pillow.py`](tools/case_pillow.py)

```python
from PIL import Image, ImageDraw
fr=[]
for on in (0,1):
    im=Image.new("RGB",(160,100),"white"); ImageDraw.Draw(im).ellipse([50,20,110,80], fill="#E8A317" if on else "#D5DCE5"); fr.append(im)
fr[0].save("led.gif", save_all=True, append_images=fr[1:], duration=700, loop=0)
print(Image.open("led.gif").n_frames)
```

Output from the Linux test run:

```text
2
```

**Check.** The GIF has two frames.

#### miktex

*Full · Scoop*

**Case.** Equation labels must be typeset properly.

PowerShell, not run:

```powershell
"\documentclass[preview]{standalone}\begin{document}`$e^{i\pi}+1=0`$\end{document}" | Set-Content eq.tex
pdflatex eq.tex
```

**Check.** eq.pdf contains the typeset identity.

**Cost and limits.** Missing packages install on demand; do the first run while online.

#### manim

*Full · Python wheel*

**Case.** Morph a square into a circle while narrating area.

Steps, not run:

1. Write a Scene subclass whose construct method plays Create(Square()) then Transform(square, Circle()).
2. Render a draft with manim -pql scene.py MorphScene.
3. Render final quality only after the timing is approved.

**Check.** The draft's timing matches the narration script.

**Cost and limits.** Needs native text and video libraries; follow the Manim install guide for Windows.

#### plotly

*Full · Python wheel*

**Case.** Let students scrub a slider through damping values.

File: [`tools/case_plotly.py`](tools/case_plotly.py)

```python
import numpy as np, plotly.express as px, pandas as pd
t=np.linspace(0,10,100)
df=pd.concat([pd.DataFrame({"t":t,"x":np.exp(-c*t)*np.cos(3*t),"damping":c}) for c in (0.1,0.3,0.6)])
fig=px.line(df,x="t",y="x",animation_frame="damping",range_y=[-1,1]); fig.write_html("damp.html")
print(len(fig.frames))
```

Output from the Linux test run:

```text
3
```

**Check.** Three frames, one per damping value.

#### bokeh

*Full · Python wheel*

**Case.** A dashboard-style plot needs hover read-outs for each point.

File: [`tools/case_bokeh.py`](tools/case_bokeh.py)

```python
from bokeh.plotting import figure, output_file, save
p=figure(x_axis_label="time (s)", y_axis_label="height (m)", tooltips=[("t","@x"),("h","@y")])
p.line(x=[0,1,2], y=[0,15.1,20.4]); output_file("h.html"); save(p); print("saved")
```

Output from the Linux test run:

```text
saved
```

**Check.** Hovering shows time and height.

#### vpython

*Full · Python wheel*

**Case.** Show a ball bouncing in 3D with energy loss.

Steps, not run:

1. Create sphere and box objects and a velocity vector.
2. Update in a loop with rate(100) and multiply velocity by -0.9 at each bounce.
3. Print each peak height.

**Check.** Successive peaks shrink by roughly 0.81.

**Cost and limits.** Opens a browser window.

## Pitfalls

- Autoscaled axes make nothing appear to change
- Fast frame rates defeat learning
- LaTeX on Windows needs MiKTeX packages installed on demand

## Checkpoint

1. Why fix axis limits?
2. What is Gibbs overshoot?
3. How do you verify a frame?

<details><summary>Answers</summary>

1. So visual change reflects data change.
2. A persistent spike near a jump in a truncated Fourier series.
3. Compute the plotted values and compare with an independent calculation.

</details>
