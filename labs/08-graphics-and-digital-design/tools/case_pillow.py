from PIL import Image, ImageDraw
im = Image.new("RGB",(1080,1080),"#F7F8FA"); d = ImageDraw.Draw(im)
d.rectangle([0,840,1080,1080], fill="#1F3A5F"); d.text((40,930),"Open Lab Saturday", fill="white", font_size=64)
im.save("post.png"); print(im.size, im.getpixel((10,1000)))
