import numpy as np, imageio.v3 as iio, av
iio.imwrite("s.mp4", np.zeros((12,64,64,3),np.uint8), fps=12)
with av.open("s.mp4") as c:
    for s in c.streams: print(s.type, s.codec_context.name, s.frames)
