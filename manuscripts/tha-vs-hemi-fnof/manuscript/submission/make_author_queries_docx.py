"""Build author_queries.docx from author_queries.md: landscape A4, sized columns, blank answer column.

Part 1 ("Still needed from the authors") gets an empty "Author's answer" column; Part 2
("Answered or resolved") is a plain three-column table.
"""
import os
import re

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

HERE = os.path.dirname(os.path.abspath(__file__))
lines = open(os.path.join(HERE, "author_queries.md"), encoding="utf-8").read().splitlines()
BLOCKING = {"AQ1", "AQ17", "AQ27"}

p1 = next(i for i, l in enumerate(lines) if l.startswith("## Still needed"))
p2 = next(i for i, l in enumerate(lines) if l.startswith("## Answered"))


def table_rows(start, end):
    out = []
    for l in lines[start:end]:
        if l.startswith("| AQ"):
            out.append([c.strip() for c in l.strip().strip("|").split("|")])
    return out


rows1 = table_rows(p1, p2)   # No., Query, Why it matters, Where
rows2 = table_rows(p2, len(lines))  # No., Query in short form, Answer and what was done
notes = [l[2:] for l in lines if l.startswith("- ")]
assert all(len(r) == 4 for r in rows1), "Part 1 rows must have four columns"
assert all(len(r) == 3 for r in rows2), "Part 2 rows must have three columns"
open_count = len(rows1)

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


def make_table(headers, widths, rows):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    for cell, head, w in zip(table.rows[0].cells, headers, widths):
        cell.width = w
        cell.paragraphs[0].add_run(head).bold = True
        shade(cell, "D9D9D9")
    # repeat the header row on every page
    trpr = table.rows[0]._tr.get_or_add_trPr()
    hdr = OxmlElement("w:tblHeader"); hdr.set(qn("w:val"), "true"); trpr.append(hdr)
    for row in rows:
        cells = table.add_row().cells
        for cell, text, w in zip(cells, row, widths):
            cell.width = w
            add_runs(cell.paragraphs[0], text)
        if row[0] in BLOCKING:
            shade(cells[0], "FCE4D6")
            cells[0].paragraphs[0].runs[0].bold = True
    # fixed layout with explicit grid widths, so Word and LibreOffice both honour the column sizes
    tblpr = table._tbl.tblPr
    layout = OxmlElement("w:tblLayout"); layout.set(qn("w:type"), "fixed"); tblpr.append(layout)
    for col, w in zip(table.columns, widths):
        col.width = w
    for gc, w in zip(table._tbl.tblGrid.findall(qn("w:gridCol")), widths):
        gc.set(qn("w:w"), str(int(w.twips)))
    return table


doc.add_heading("Author queries", level=1)
p = doc.add_paragraph()
add_runs(p, "Manuscript: Early outcomes of uncemented total hip arthroplasty versus cemented "
            "hemiarthroplasty for femoral neck fracture in patients aged 55 to 70 years.")
p = doc.add_paragraph()
add_runs(p, f"Each **[AQ]** marker in the manuscript refers to a row below. Please write the answer in the "
            f"last column of the first table. {open_count} queries remain open. The three shaded queries "
            "(**AQ1, AQ17, AQ27**) must be answered before the manuscript can be submitted; the others are "
            "needed for a complete submission. The second table lists queries already answered or resolved.")

doc.add_heading("Still needed from the authors", level=2)
make_table(["No.", "Query", "Why it matters", "Where", "Author's answer"],
           [Cm(1.3), Cm(9.2), Cm(6.2), Cm(2.6), Cm(7.4)],
           [r + [""] for r in rows1])

doc.add_heading("Answered or resolved", level=2)
make_table(["No.", "Query in short form", "Answer and what was done"],
           [Cm(1.3), Cm(9.2), Cm(16.2)],
           rows2)

doc.add_heading("Notes", level=2)
for n in notes:
    add_runs(doc.add_paragraph(style="List Bullet"), n)
doc.save(os.path.join(HERE, "author_queries.docx"))
print(len(rows1), "open queries,", len(rows2), "answered or resolved")
