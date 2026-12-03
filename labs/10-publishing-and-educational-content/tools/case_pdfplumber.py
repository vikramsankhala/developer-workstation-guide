from reportlab.pdfgen import canvas
c=canvas.Canvas("tb.pdf")
for i,r in enumerate([("Course","Fee"),("Data","18000")]):
    for j,v in enumerate(r): c.rect(72+j*100,700-i*20,100,20); c.drawString(78+j*100,706-i*20,v)
c.save()
import pdfplumber
print(pdfplumber.open("tb.pdf").pages[0].extract_table())
