from reportlab.pdfgen import canvas
from reportlab.graphics.barcode import code128
c=canvas.Canvas("id.pdf",pagesize=(243,153)); c.drawString(20,120,"Asha Kulkarni")
code128.Code128("MGS-0042").drawOn(c,20,40); c.save(); print("ok")
