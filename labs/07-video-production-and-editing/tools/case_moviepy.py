from moviepy import ColorClip, concatenate_videoclips
a = ColorClip((256,144), color=(31,58,95), duration=1)
b = ColorClip((256,144), color=(14,124,123), duration=2)
v = concatenate_videoclips([a,b]); v.write_videofile("opened.mp4", fps=24, logger=None)
print(v.duration)
