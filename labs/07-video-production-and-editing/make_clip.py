import numpy as np, imageio.v3 as iio, webvtt

frames = []
for i in range(48):
    f = np.zeros((144,256,3), np.uint8)
    f[:] = (31,58,95) if i < 24 else (14,124,123)
    f[60:84, 4*i:4*i+24] = 255
    frames.append(f)
iio.imwrite("lesson.mp4", np.stack(frames), fps=24, codec="libx264")

v = webvtt.WebVTT()
v.captions.append(webvtt.Caption("00:00:00.000","00:00:01.000","Part one: the problem"))
v.captions.append(webvtt.Caption("00:00:01.000","00:00:02.000","Part two: the method"))
v.save("lesson.vtt")

meta = iio.immeta("lesson.mp4")
print("duration", meta["duration"], "fps", meta["fps"])
print("captions", len(webvtt.read("lesson.vtt")))
