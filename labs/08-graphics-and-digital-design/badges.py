import svgwrite, cairosvg
from PIL import Image

def lum(h):
    c=[int(h[i:i+2],16)/255 for i in (1,3,5)]
    c=[x/12.92 if x<=0.03928 else ((x+0.055)/1.055)**2.4 for x in c]
    return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]
ratio=(lum("#FFFFFF")+0.05)/(lum("#1F3A5F")+0.05)
print("contrast", round(ratio,1))

for i,name in enumerate(["Asha Kulkarni","Ravi Nair"]):
    d=svgwrite.Drawing(f"badge{i}.svg", size=(600,360))
    d.add(d.rect((0,0),(600,360), fill="#1F3A5F"))
    d.add(d.rect((40,250),(120,8), fill="#0E7C7B"))
    d.add(d.text(name, insert=(40,200), fill="#FFFFFF", font_size=48, font_family="Calibri"))
    d.save(); cairosvg.svg2png(url=f"badge{i}.svg", write_to=f"badge{i}.png")
    print(f"badge{i}.png", Image.open(f"badge{i}.png").size)
