from docx import Document
d=Document(); d.add_heading("Equipment",1); t=d.add_table(rows=1,cols=2); t.style="Light Grid Accent 1"
t.rows[0].cells[0].text="Item"; t.rows[0].cells[1].text="Qty"
c=t.add_row().cells; c[0].text="Multimeter"; c[1].text="12"; d.save("eq.docx")
print([c.text for c in Document("eq.docx").tables[0].rows[1].cells])
