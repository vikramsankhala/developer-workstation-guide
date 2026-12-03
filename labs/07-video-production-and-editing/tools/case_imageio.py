import numpy as np, imageio.v3 as iio
iio.imwrite("t.mp4", np.full((24,64,64,3),120,np.uint8), fps=12)
frame = iio.imread("t.mp4", index=12)
iio.imwrite("thumb.png", frame); print(frame.shape)
