import numpy as np, imageio.v3 as iio
from scenedetect import detect, ContentDetector
f = np.zeros((90,64,64,3),np.uint8); f[30:60]=(200,40,40); f[60:]=(230,230,230)
iio.imwrite("sc.mp4", f, fps=30)
print([round(a.seconds,1) for a,b in detect("sc.mp4", ContentDetector())])
