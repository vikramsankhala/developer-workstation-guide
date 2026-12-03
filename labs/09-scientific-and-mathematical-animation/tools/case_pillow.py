from PIL import Image, ImageDraw
fr=[]
for on in (0,1):
    im=Image.new("RGB",(160,100),"white"); ImageDraw.Draw(im).ellipse([50,20,110,80], fill="#E8A317" if on else "#D5DCE5"); fr.append(im)
fr[0].save("led.gif", save_all=True, append_images=fr[1:], duration=700, loop=0)
print(Image.open("led.gif").n_frames)
