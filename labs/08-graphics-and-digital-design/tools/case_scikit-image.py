import numpy as np
from skimage import draw, measure
img = np.zeros((100,300), bool)
for x in (40,120,220):
    rr,cc = draw.disk((50,x),12); img[rr,cc]=True
print(measure.label(img).max())
