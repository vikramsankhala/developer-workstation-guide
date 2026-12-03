from pypdf import PdfWriter, PdfReader
w = PdfWriter(); w.add_blank_page(595,842); w.add_blank_page(595,842); w.write("p.pdf")
r = PdfReader("p.pdf")
for n,page in enumerate(r.pages,1):
    print(n, repr(page.extract_text()))
