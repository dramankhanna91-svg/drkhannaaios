"""Build author_queries.docx from author_queries.md: landscape A4, sized columns, blank answer column."""
import os
import re

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

HERE = os.path.dirname(os.path.abspath(__file__))
lines = open(os.path.join(HERE, "author_queries.md"), encoding="utf-8").read().splitlines()
rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines if l.startswith("| AQ")]
intro = [l for l in lines if l and not l.startswith(("|", "#", "-"))]
notes = [l[2:] for l in lines if l.startswith("- ")]
BLOCKING = {"AQ1", "AQ3", "AQ4", "AQ6"}

doc = Document()
sec = doc.sections[0]
sec.orientation = WD_ORIENT.LANDSCAPE
sec.page_width, sec.page_height = Cm(29.7), Cm(21.0)
for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
    setattr(sec, side, Cm(1.5))
style = doc.styles["Normal"]
style.font.name, style.font.size = "Calibri", Pt(10)


def add_runs(par, text):
    """Write text with **bold** segments."""
    for i, part in enumerate(re.split(r"\*\*(.+?)\*\*", text)):
        if part:
            par.add_run(part).bold = bool(i % 2)


def shade(cell, colour):
    tc = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), colour)
    tc.append(shd)


doc.add_heading("Author queries", level=1)
p = doc.add_paragraph()
add_runs(p, "Manuscript: Early outcomes of uncemented total hip arthroplasty versus cemented bipolar "
            "hemiarthroplasty for femoral neck fracture in patients aged 55 to 70 years.")
p = doc.add_paragraph()
add_runs(p, "Each **[AQ]** marker in the manuscript refers to a row below. Please write the answer in the "
            "last column. The four shaded queries (**AQ1, AQ3, AQ4, AQ6**) must be answered before the "
            "manuscript can be submitted; the others are needed for a complete submission.")

widths = [Cm(1.3), Cm(9.2), Cm(6.2), Cm(2.6), Cm(7.4)]
table = doc.add_table(rows=1, cols=5)
table.style = "Table Grid"
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.autofit = False
for cell, head, w in zip(table.rows[0].cells, ["No.", "Query", "Why it matters", "Where", "Author's answer"], widths):
    cell.width = w
    cell.paragraphs[0].add_run(head).bold = True
    shade(cell, "D9D9D9")
# repeat the header row on every page
trpr = table.rows[0]._tr.get_or_add_trPr()
hdr = OxmlElement("w:tblHeader"); hdr.set(qn("w:val"), "true"); trpr.append(hdr)

for no, query, why, where in rows:
    cells = table.add_row().cells
    for cell, text, w in zip(cells, [no, query, why, where, ""], widths):
        cell.width = w
        add_runs(cell.paragraphs[0], text)
    if no in BLOCKING:
        shade(cells[0], "FCE4D6")
        cells[0].paragraphs[0].runs[0].bold = True

# fixed layout with explicit grid widths, so Word and LibreOffice both honour the column sizes
tblpr = table._tbl.tblPr
layout = OxmlElement("w:tblLayout"); layout.set(qn("w:type"), "fixed"); tblpr.append(layout)
for col, w in zip(table.columns, widths):
    col.width = w
for gc, w in zip(table._tbl.tblGrid.findall(qn("w:gridCol")), widths):
    gc.set(qn("w:w"), str(int(w.twips)))

doc.add_heading("Discrepancies in the thesis already resolved in the draft", level=2)
for n in notes:
    add_runs(doc.add_paragraph(style="List Bullet"), n)
doc.save(os.path.join(HERE, "author_queries.docx"))
print(len(rows), "queries written")
