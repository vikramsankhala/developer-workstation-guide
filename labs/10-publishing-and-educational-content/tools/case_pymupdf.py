import pymupdf
d=pymupdf.open(); p=d.new_page(); p.insert_text((72,72),"Safety first")
r=p.search_for("Safety"); p.add_highlight_annot(r[0])
p.get_pixmap(dpi=50).save("prev.png"); print(len(r))
