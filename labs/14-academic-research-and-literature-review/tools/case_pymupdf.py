import pymupdf
d=pymupdf.open(); d.new_page().insert_text((72,72),"Abstract: adults learned faster."); d.save("a.pdf")
print(pymupdf.open("a.pdf")[0].get_text().strip())
