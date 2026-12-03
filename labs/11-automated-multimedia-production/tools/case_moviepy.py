from moviepy import ColorClip, concatenate_videoclips
main=ColorClip((180,320),color=(31,58,95),duration=2); outro=ColorClip((180,320),color=(14,124,123),duration=1)
c=concatenate_videoclips([main,outro]); c.write_videofile("with_outro.mp4",fps=12,logger=None); print(c.duration)
