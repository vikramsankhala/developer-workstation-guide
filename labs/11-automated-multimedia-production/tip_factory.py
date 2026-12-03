import csv, numpy as np
from PIL import Image, ImageDraw
from moviepy import ImageClip

rows=[{"id":"t1","tip":"Pin your package versions","approved":"yes"},
      {"id":"t2","tip":"Never commit a key","approved":"no"}]
for r in rows:
    if r["approved"]!="yes":
        print(r["id"], "held for review"); continue
    im=Image.new("RGB",(720,1280),"#1F3A5F"); d=ImageDraw.Draw(im)
    d.text((60,600), r["tip"], fill="white", font_size=40)
    im.save(r["id"]+".png")
    ImageClip(np.array(im)).with_duration(3).write_videofile(r["id"]+".mp4", fps=12, logger=None)
    print(r["id"], "rendered")
