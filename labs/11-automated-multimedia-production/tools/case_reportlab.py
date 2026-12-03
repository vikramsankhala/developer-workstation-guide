from reportlab.pdfgen import canvas
c=canvas.Canvas("approve.pdf")
for i,t in enumerate(["t1 Pin versions","t2 Back up weekly"]):
    c.rect(72,720-i*30,10,10); c.drawString(90,720-i*30,t)
c.drawString(72,620,"Reviewer signature:"); c.save(); print("ok")
