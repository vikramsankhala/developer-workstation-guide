# Laboratory 10: Publishing and educational content

Write once, build many. Numbers in a document should come from code, so they cannot quietly go stale.

**Time:** about 6 hours  
**Environment:** Labs\Publishing\.venv

## The case

A 120-page course workbook must ship as PDF, Word, slides and a website from one source, with 60 fee receipts generated on the side.

## You will be able to

- Generate documents, slides and spreadsheets from data
- Build a book from plain text sources
- Manage references
- Verify the output by reading it back

## Worked laboratory

File: [`build_pack.py`](build_pack.py)

Output from the Linux test run:

```text
2 pages
Asha paid Rs 18000. Balance Rs 0.
Ravi paid Rs 9000. Balance Rs 9000.
```

Two pages, with Ravi's balance shown as 9000 and Asha's as 0.

**Prompt for an AI coding assistant**

```text
Extend build_pack.py to add a PowerPoint summary slide and an Excel sheet with a live total. Then write a check that reads every output back and compares the totals.
```

**Verify:** Change one payment and rebuild; all four outputs must agree.

## Costs

### Free

- Pandoc, Quarto, Typst, python-docx, python-pptx, ReportLab, pypdf, openpyxl, Jinja2, LibreOffice, Scribus, Zotero, MiKTeX, Jupyter Book, MkDocs, Sphinx, pdfplumber, PyMuPDF (AGPL)

### Free tier or free with conditions

- Typst has a hosted web app with a free level; Zotero cloud storage is free up to a small quota

### Paid options

- Microsoft 365
- Zotero storage upgrades
- PyMuPDF commercial licence when AGPL terms do not suit
- ReportLab commercial products

## Software tutorials

### Free

#### pandoc

*Lite · Scoop*

**Case.** Convert the workbook to Word using the college's styles.

PowerShell, not run:

```powershell
pandoc book.md -o book.docx --reference-doc=college.docx --toc
```

**Check.** Headings pick up the college styles and the contents list updates.

#### quarto

*Lite · Scoop*

**Case.** A statistics handout must recompute its own tables.

PowerShell, not run:

```powershell
quarto render handout.qmd --to pdf
quarto render handout.qmd --to html
```

**Check.** Changing the data file changes both outputs without hand edits.

**Cost and limits.** PDF output needs a LaTeX or Typst engine.

#### typst

*Lite · Scoop*

**Case.** Print 60 certificates with fast rebuilds.

PowerShell, not run:

```powershell
'#set page(paper:"a4", flipped:true)`n#align(center+horizon)[#text(28pt)[Certificate of completion]]' -replace '`n',"`n" | Set-Content cert.typ
typst compile cert.typ
```

**Check.** cert.pdf is a landscape page with centred text.

**Cost and limits.** The compiler is free; the hosted app has paid plans.

#### python-docx

*Lite · Python wheel*

**Case.** Produce a lab manual with a table of equipment.

File: [`tools/case_python-docx.py`](tools/case_python-docx.py)

```python
from docx import Document
d=Document(); d.add_heading("Equipment",1); t=d.add_table(rows=1,cols=2); t.style="Light Grid Accent 1"
t.rows[0].cells[0].text="Item"; t.rows[0].cells[1].text="Qty"
c=t.add_row().cells; c[0].text="Multimeter"; c[1].text="12"; d.save("eq.docx")
print([c.text for c in Document("eq.docx").tables[0].rows[1].cells])
```

Output from the Linux test run:

```text
['Multimeter', '12']
```

**Check.** Reading back returns Multimeter and 12.

#### python-pptx

*Lite · Python wheel*

**Case.** Weekly progress slides come straight from the register.

File: [`tools/case_python-pptx.py`](tools/case_python-pptx.py)

```python
from pptx import Presentation
p=Presentation(); s=p.slides.add_slide(p.slide_layouts[1])
s.shapes.title.text="Attendance reached 86% this week"; s.placeholders[1].text="Batch A 91%\nBatch B 79%"
p.save("week.pptx"); print(Presentation("week.pptx").slides[0].shapes.title.text)
```

Output from the Linux test run:

```text
Attendance reached 86% this week
```

**Check.** The title states the takeaway.

#### reportlab

*Lite · Python wheel*

**Case.** Generate an ID card with a barcode.

File: [`tools/case_reportlab.py`](tools/case_reportlab.py)

```python
from reportlab.pdfgen import canvas
from reportlab.graphics.barcode import code128
c=canvas.Canvas("id.pdf",pagesize=(243,153)); c.drawString(20,120,"Asha Kulkarni")
code128.Code128("MGS-0042").drawOn(c,20,40); c.save(); print("ok")
```

Output from the Linux test run:

```text
ok
```

**Check.** A phone scanner reads MGS-0042.

#### pypdf

*Lite · Python wheel*

**Case.** Merge the signed pages and stamp page count.

File: [`tools/case_pypdf.py`](tools/case_pypdf.py)

```python
from pypdf import PdfWriter, PdfReader
for n in ("a","b"):
    w=PdfWriter(); w.add_blank_page(595,842); w.write(f"{n}.pdf")
m=PdfWriter(); m.append("a.pdf"); m.append("b.pdf"); m.write("m.pdf")
print(len(PdfReader("m.pdf").pages))
```

Output from the Linux test run:

```text
2
```

**Check.** Two pages.

#### openpyxl

*Lite · Python wheel*

**Case.** Marks sheet with a pass formula and frozen header.

File: [`tools/case_openpyxl.py`](tools/case_openpyxl.py)

```python
from openpyxl import Workbook
wb=Workbook(); s=wb.active; s.append(["Name","Score","Result"]); s.append(["Ravi",38,'=IF(B2>=40,"Pass","Resit")']); s.freeze_panes="A2"; wb.save("marks.xlsx")
print(s["C2"].value)
```

Output from the Linux test run:

```text
=IF(B2>=40,"Pass","Resit")
```

**Check.** Opening in a spreadsheet shows Resit.

#### jinja2

*Lite · Python wheel*

**Case.** 60 reminder letters with the right amount and no copy-paste.

File: [`tools/case_jinja2.py`](tools/case_jinja2.py)

```python
from jinja2 import Environment, StrictUndefined
t=Environment(undefined=StrictUndefined).from_string("Dear {{name}}, Rs {{due}} is due.")
print(t.render(name="Ravi", due=9000))
try: t.render(name="Asha")
except Exception as e: print(type(e).__name__)
```

Output from the Linux test run:

```text
Dear Ravi, Rs 9000 is due.
UndefinedError
```

**Check.** A missing amount raises an error instead of printing a blank.

#### libreoffice

*Full · Scoop*

**Case.** Batch-convert 40 DOCX files to PDF overnight.

PowerShell, not run:

```powershell
soffice --headless --convert-to pdf --outdir pdf (Get-ChildItem *.docx).FullName
```

**Check.** The pdf folder holds 40 files; spot-check three for layout.

#### scribus

*Full · Scoop*

**Case.** A folded brochure needs bleed and CMYK output.

Steps, not run:

1. Create a trifold document with 3 mm bleed.
2. Place images at 300 dpi and run the preflight verifier.
3. Export PDF/X with fonts embedded.

**Check.** Preflight reports no errors.

#### zotero

*Full · Scoop*

**Case.** The workbook cites 80 sources without a reference mess.

Steps, not run:

1. Add items with the browser connector and correct metadata.
2. Export a collection as BibTeX with stable keys.
3. Cite keys in Markdown and build with pandoc --citeproc.

**Check.** Every in-text citation appears in the bibliography.

**Cost and limits.** Software is free; extra cloud storage is paid.

#### miktex

*Full · Scoop*

**Case.** A maths appendix needs journal-quality equations.

PowerShell, not run:

```powershell
miktex packages update
latexmk -pdf appendix.tex
```

**Check.** No unresolved references remain in the log.

**Cost and limits.** latexmk needs Perl on Windows.

#### jupyter-book

*Full · Python wheel*

**Case.** Notebooks become a course website.

Steps, not run:

1. Create a project with jupyter-book init (check the command for your installed major version).
2. List chapters in the table of contents file.
3. Build and open the local site.

**Check.** Every notebook renders with outputs and the search works.

#### mkdocs

*Full · Python wheel*

**Case.** Staff procedures need a searchable intranet page.

PowerShell, not run:

```powershell
mkdocs new handbook
Set-Location handbook
mkdocs build --strict
```

**Check.** The strict build passes with no broken internal links.

#### sphinx

*Full · Python wheel*

**Case.** The studio's Python helpers need API documentation.

PowerShell, not run:

```powershell
sphinx-quickstart docs
sphinx-build -W -b html docs docs\_build
```

**Check.** The build passes with warnings treated as errors.

#### pdfplumber

*Full · Python wheel*

**Case.** Pull a table out of a published fee circular.

File: [`tools/case_pdfplumber.py`](tools/case_pdfplumber.py)

```python
from reportlab.pdfgen import canvas
c=canvas.Canvas("tb.pdf")
for i,r in enumerate([("Course","Fee"),("Data","18000")]):
    for j,v in enumerate(r): c.rect(72+j*100,700-i*20,100,20); c.drawString(78+j*100,706-i*20,v)
c.save()
import pdfplumber
print(pdfplumber.open("tb.pdf").pages[0].extract_table())
```

Output from the Linux test run:

```text
[['Course', 'Fee'], ['Data', '18000']]
```

**Check.** The two rows come back as lists.

#### pymupdf

*Full · Python wheel*

**Case.** Render page previews and highlight a term.

File: [`tools/case_pymupdf.py`](tools/case_pymupdf.py)

```python
import pymupdf
d=pymupdf.open(); p=d.new_page(); p.insert_text((72,72),"Safety first")
r=p.search_for("Safety"); p.add_highlight_annot(r[0])
p.get_pixmap(dpi=50).save("prev.png"); print(len(r))
```

Output from the Linux test run:

```text
1
```

**Check.** One match, and the preview shows the highlight.

**Cost and limits.** Licensed AGPL or commercial; read the terms before shipping it inside a product.

## Pitfalls

- Hand-editing a generated file loses the change at the next build
- Fonts missing on another machine reflow pages
- Check licence terms before embedding libraries in a product

## Checkpoint

1. Why read outputs back?
2. What belongs in version control?
3. Why single-source?

<details><summary>Answers</summary>

1. To confirm what was written is what was intended.
2. Sources, templates and build scripts.
3. One correction reaches every format.

</details>
