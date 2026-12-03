import textwrap
from PIL import Image, ImageDraw
tip="Always keep the original recording before you process anything at all"
lines=textwrap.wrap(tip,24); im=Image.new("RGB",(720,400),"white"); d=ImageDraw.Draw(im)
for i,l in enumerate(lines): d.text((40,40+i*52),l,fill="black",font_size=36)
print(len(lines), max(d.textlength(l,font_size=36) for l in lines) < 640)
