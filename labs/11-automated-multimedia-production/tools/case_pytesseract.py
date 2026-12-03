from PIL import Image, ImageDraw
import pytesseract
im=Image.new("RGB",(700,120),"white"); ImageDraw.Draw(im).text((20,30),"Pin your versions",fill="black",font_size=48)
print(pytesseract.image_to_string(im).strip())
