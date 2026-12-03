from jinja2 import Template
from docx import Document
from pypdf import PdfReader
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

students=[{"name":"Asha","paid":18000},{"name":"Ravi","paid":9000}]
fee=18000
t=Template("{{ s.name }} paid Rs {{ s.paid }}. Balance Rs {{ fee - s.paid }}.")
doc=Document(); doc.add_heading("Fee statement",1)
c=canvas.Canvas("receipts.pdf", pagesize=A4)
for s in students:
    line=t.render(s=s, fee=fee); doc.add_paragraph(line)
    c.drawString(72,760,line); c.showPage()
doc.save("statement.docx"); c.save()

pages=PdfReader("receipts.pdf").pages
print(len(pages), "pages")
for p in pages: print(p.extract_text().strip())
