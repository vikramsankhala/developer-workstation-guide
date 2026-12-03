from pypdf import PdfWriter, PdfReader
for n in ("a","b"):
    w=PdfWriter(); w.add_blank_page(595,842); w.write(f"{n}.pdf")
m=PdfWriter(); m.append("a.pdf"); m.append("b.pdf"); m.write("m.pdf")
print(len(PdfReader("m.pdf").pages))
