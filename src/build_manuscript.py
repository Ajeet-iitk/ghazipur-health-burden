# -*- coding: utf-8 -*-
"""Build the IJCM-formatted Ghazipur health-burden manuscript (DOCX)."""
import os
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor, Emu

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import content  # noqa: E402

OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)
FIG = ROOT / "figures"

FONT = "Calibri"
BODY_PT = 11
NAVY = RGBColor(0x1F, 0x3A, 0x5F)


# ----------------------------------------------------------------------------
# helpers
# ----------------------------------------------------------------------------
def set_run_font(run, name=FONT, size=None, bold=None, italic=None, color=None):
    run.font.name = name
    r = run._element
    rPr = r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(attr), name)
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if color is not None:
        run.font.color.rgb = color


def add_page_number(paragraph):
    """Add 'Page X of Y' field to paragraph."""
    def field(instr):
        r1 = OxmlElement("w:r")
        fld1 = OxmlElement("w:fldChar")
        fld1.set(qn("w:fldCharType"), "begin")
        r1.append(fld1)
        r2 = OxmlElement("w:r")
        it = OxmlElement("w:instrText")
        it.set(qn("xml:space"), "preserve")
        it.text = instr
        r2.append(it)
        r3 = OxmlElement("w:r")
        fld2 = OxmlElement("w:fldChar")
        fld2.set(qn("w:fldCharType"), "separate")
        r3.append(fld2)
        r4 = OxmlElement("w:r")
        t = OxmlElement("w:t")
        t.text = "1"
        r4.append(t)
        r5 = OxmlElement("w:r")
        fld3 = OxmlElement("w:fldChar")
        fld3.set(qn("w:fldCharType"), "end")
        r5.append(fld3)
        return [r1, r2, r3, r4, r5]

    for el in field(" PAGE "):
        paragraph._p.append(el)
    run = paragraph.add_run(" of ")
    set_run_font(run, size=9)
    for el in field(" NUMPAGES "):
        paragraph._p.append(el)


def set_cell_shading(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)


def set_repeat_table_header(row):
    tr = row._tr
    trPr = tr.get_or_add_trPr()
    tblHeader = OxmlElement("w:tblHeader")
    tblHeader.set(qn("w:val"), "true")
    trPr.append(tblHeader)


def prevent_row_split(row):
    tr = row._tr
    trPr = tr.get_or_add_trPr()
    cantSplit = OxmlElement("w:cantSplit")
    cantSplit.set(qn("w:val"), "true")
    trPr.append(cantSplit)


def set_cell_margins(cell, top=40, start=70, bottom=40, end=70):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for tag, val in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        el = OxmlElement(f"w:{tag}")
        el.set(qn("w:w"), str(val))
        el.set(qn("w:type"), "dxa")
        tcMar.append(el)
    tcPr.append(tcMar)


def set_left_border_none(table):
    """Remove outer table borders except horizontal rules (three-line table style)."""
    tbl = table._tbl
    tblPr = tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        if edge in ("top", "bottom"):
            el.set(qn("w:val"), "single")
            el.set(qn("w:sz"), "8")
            el.set(qn("w:color"), "1F3A5F")
        elif edge == "insideH":
            el.set(qn("w:val"), "single")
            el.set(qn("w:sz"), "4")
            el.set(qn("w:color"), "BFBFBF")
        else:
            el.set(qn("w:val"), "nil")
        borders.append(el)
    old = tblPr.find(qn("w:tblBorders"))
    if old is not None:
        tblPr.remove(old)
    tblPr.append(borders)


CITE_RE = re.compile(r"\{\{([^}]+)\}\}")


def add_rich_text(paragraph, text, size=BODY_PT, bold=False, italic=False):
    """Add text to paragraph, rendering {{n}} citations as superscripts."""
    pos = 0
    for m in CITE_RE.finditer(text):
        if m.start() > pos:
            r = paragraph.add_run(text[pos:m.start()])
            set_run_font(r, size=size, bold=bold, italic=italic)
        cite = m.group(1).strip()
        cite = cite.replace("-", "\u2013")
        r = paragraph.add_run(cite)
        set_run_font(r, size=size, bold=bold, italic=italic)
        r.font.superscript = True
        pos = m.end()
    if pos < len(text):
        r = paragraph.add_run(text[pos:])
        set_run_font(r, size=size, bold=bold, italic=italic)


def para(text="", style=None, size=BODY_PT, bold=False, italic=False,
         align=None, space_before=0, space_after=6, line_spacing=1.5,
         keep_with_next=False, first_line_indent=None):
    p = doc.add_paragraph(style=style)
    pf = p.paragraph_format
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.line_spacing = line_spacing
    if align is not None:
        p.alignment = align
    if keep_with_next:
        pf.keep_with_next = True
    if first_line_indent is not None:
        pf.first_line_indent = first_line_indent
    if text:
        add_rich_text(p, text, size=size, bold=bold, italic=italic)
    return p


def heading(text, level=1):
    if level == 1:
        p = doc.add_paragraph(style="Heading 1")
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        p.paragraph_format.line_spacing = 1.2
        r = p.add_run(text)
        set_run_font(r, size=13, bold=True, color=NAVY)
    else:
        p = doc.add_paragraph(style="Heading 2")
        p.paragraph_format.space_before = Pt(9)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.keep_with_next = True
        p.paragraph_format.line_spacing = 1.2
        r = p.add_run(text)
        set_run_font(r, size=11, bold=True, italic=True, color=NAVY)
    return p


def page_break():
    doc.add_page_break()


def word_count(text):
    text = CITE_RE.sub("", text)
    return len(text.split())


# ----------------------------------------------------------------------------
# document setup
# ----------------------------------------------------------------------------
doc = Document()

# core properties
doc.core_properties.title = content.TITLE
doc.core_properties.author = ""
doc.core_properties.last_modified_by = ""
doc.core_properties.subject = "Health and disease burden in Ghazipur district, Uttar Pradesh"
doc.core_properties.keywords = "; ".join(content.KEYWORDS)
doc.core_properties.comments = "Blinded manuscript for double-anonymous review"

# page setup: A4, 2.54 cm margins
sec = doc.sections[0]
sec.page_width = Cm(21.0)
sec.page_height = Cm(29.7)
sec.top_margin = Cm(2.4)
sec.bottom_margin = Cm(2.3)
sec.left_margin = Cm(2.3)
sec.right_margin = Cm(2.3)
sec.header_distance = Cm(1.1)
sec.footer_distance = Cm(1.1)

# Normal style
st = doc.styles["Normal"]
st.font.name = FONT
st.font.size = Pt(BODY_PT)
st.paragraph_format.space_after = Pt(6)
st.paragraph_format.line_spacing = 1.5

# header
header = sec.header
hp = header.paragraphs[0]
hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
hr = hp.add_run("Disease burden in Ghazipur, Uttar Pradesh")
set_run_font(hr, size=8.5, italic=True, color=RGBColor(0x55, 0x55, 0x55))
# tab and page number right
hp2 = header.add_paragraph()
hp2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
r = hp2.add_run("Page ")
set_run_font(r, size=8.5, color=RGBColor(0x55, 0x55, 0x55))
# page number field helper on same paragraph
def add_field_to_para(paragraph, instr):
    r1 = OxmlElement("w:r")
    fld1 = OxmlElement("w:fldChar"); fld1.set(qn("w:fldCharType"), "begin"); r1.append(fld1)
    r2 = OxmlElement("w:r")
    it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = instr; r2.append(it)
    r3 = OxmlElement("w:r")
    fld2 = OxmlElement("w:fldChar"); fld2.set(qn("w:fldCharType"), "separate"); r3.append(fld2)
    r4 = OxmlElement("w:r")
    t = OxmlElement("w:t"); t.text = "1"; r4.append(t)
    r5 = OxmlElement("w:r")
    fld3 = OxmlElement("w:fldChar"); fld3.set(qn("w:fldCharType"), "end"); r5.append(fld3)
    for el in (r1, r2, r3, r4, r5):
        paragraph._p.append(el)

add_field_to_para(hp2, " PAGE ")
r = hp2.add_run(" of ")
set_run_font(r, size=8.5, color=RGBColor(0x55, 0x55, 0x55))
add_field_to_para(hp2, " NUMPAGES ")
for run in hp2.runs:
    set_run_font(run, size=8.5, color=RGBColor(0x55, 0x55, 0x55))


# ----------------------------------------------------------------------------
# BLINDED TITLE BLOCK (title page is a separate file)
# ----------------------------------------------------------------------------
p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(4)
p.paragraph_format.space_after = Pt(6)
r = p.add_run("ORIGINAL ARTICLE")
set_run_font(r, size=10, bold=True, color=NAVY)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(16)
p.paragraph_format.line_spacing = 1.12
r = p.add_run(content.TITLE)
set_run_font(r, size=17, bold=True, color=NAVY)

# ----------------------------------------------------------------------------
# ABSTRACT
# ----------------------------------------------------------------------------
p = doc.add_paragraph(style="Heading 1")
p.paragraph_format.space_before = Pt(10)
p.paragraph_format.space_after = Pt(10)
p.paragraph_format.keep_with_next = True
r = p.add_run("Abstract")
set_run_font(r, size=15, bold=True, color=NAVY)

for label, text in content.ABSTRACT.items():
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(7)
    p.paragraph_format.line_spacing = 1.45
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = p.add_run(label + ": ")
    set_run_font(r, size=BODY_PT, bold=True)
    # no citations in abstract, but use rich text for consistency
    add_rich_text(p, text, size=BODY_PT)

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(10)
p.paragraph_format.space_after = Pt(4)
r = p.add_run("Keywords: ")
set_run_font(r, size=BODY_PT, bold=True)
r = p.add_run(", ".join(content.KEYWORDS))
set_run_font(r, size=BODY_PT)

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(18)
p.paragraph_format.line_spacing = 1.15
r = p.add_run(
    "This manuscript reports a secondary analysis of publicly available aggregate data. "
    "Author identifiers, affiliations and contact details are placeholders pending confirmation "
    "by the corresponding author."
)
set_run_font(r, size=9, italic=True, color=RGBColor(0x66, 0x66, 0x66))

page_break()

# ----------------------------------------------------------------------------
# MAIN TEXT
# ----------------------------------------------------------------------------
SUBS = {
    "Study design and setting",
    "Data sources",
    "Data management and analysis",
    "Ethics statement",
    "Maternal and child health, and family planning",
    "Nutrition and anaemia",
    "Non-communicable diseases",
    "Infectious disease burden",
    "Health system readiness, financing and independent evidence",
}
DISPLAY_HEADING = {
    "Materials and methods": "Materials and Methods",
    "Conclusion": "Conclusion",
}

for h, ps in content.SECTIONS:
    heading(DISPLAY_HEADING.get(h, h), level=1)
    for item in ps:
        if item in SUBS:
            heading(item, level=2)
        else:
            para(item, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=7, line_spacing=1.45)

# ----------------------------------------------------------------------------
# DECLARATIONS
# ----------------------------------------------------------------------------
DECL_ORDER = [
    ("Acknowledgments", "Acknowledgment"),
    ("Conflicts of interest", "Conflicts of Interest"),
    ("Funding", "Funding"),
    ("Data availability", "Data Availability"),
    ("Author contributions", "Author Contributions"),
    ("Ethics", "Ethics Statement"),
]
for key, label in DECL_ORDER:
    heading(label, level=1)
    para(content.DECLARATIONS[key], align=WD_ALIGN_PARAGRAPH.JUSTIFY,
         space_after=5, line_spacing=1.35)

# ----------------------------------------------------------------------------
# REFERENCES
# ----------------------------------------------------------------------------
heading("References", level=1)
for i, ref in enumerate(content.REFERENCES, 1):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.75)
    p.paragraph_format.first_line_indent = Cm(-0.75)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.15
    r = p.add_run(f"{i}.\t")
    set_run_font(r, size=10)
    r = p.add_run(ref)
    set_run_font(r, size=10)

# ----------------------------------------------------------------------------
# TABLE 1
# ----------------------------------------------------------------------------
page_break()
p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(0)
p.paragraph_format.space_after = Pt(7)
p.paragraph_format.line_spacing = 1.1
p.paragraph_format.keep_with_next = True
r = p.add_run(content.TABLE1_TITLE)
set_run_font(r, size=11.5, bold=True, color=NAVY)

table = doc.add_table(rows=1, cols=3)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.autofit = False
set_left_border_none(table)

# widths
widths = (Cm(3.65), Cm(8.15), Cm(4.55))
hdr = table.rows[0].cells
for j, txt in enumerate(("Domain", "Indicator", "Value")):
    hdr[j].text = ""
    p = hdr[j].paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run(txt)
    set_run_font(r, size=8.5, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))
    hdr[j].width = widths[j]
    hdr[j].vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    set_cell_shading(hdr[j], "1F3A5F")
    set_cell_margins(hdr[j], top=55, bottom=55)
set_repeat_table_header(table.rows[0])
prevent_row_split(table.rows[0])

for group, rows in content.TABLE1_ROWS:
    # group heading row merged across 3 columns
    grow = table.add_row()
    prevent_row_split(grow)
    merged = grow.cells[0].merge(grow.cells[1]).merge(grow.cells[2])
    merged.text = ""
    p = merged.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run(group)
    set_run_font(r, size=8.6, bold=True, color=NAVY)
    set_cell_shading(merged, "E8EDF3")
    set_cell_margins(merged, top=45, bottom=45)
    for ind, val in rows:
        row = table.add_row()
        prevent_row_split(row)
        for j, txt in enumerate((ind, val)):
            cell = row.cells[j + 1]
            cell.text = ""
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            r = p.add_run(txt)
            set_run_font(r, size=8.4)
            cell.width = widths[j + 1]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_margins(cell, top=30, bottom=30)
        # first cell blank for indicator row; keep domain col minimal
        c0 = row.cells[0]
        c0.text = ""
        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_after = Pt(0)
        p0.paragraph_format.line_spacing = 1.0
        c0.width = widths[0]
        set_cell_margins(c0, top=30, bottom=30)

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(6)
p.paragraph_format.space_after = Pt(0)
p.paragraph_format.line_spacing = 1.05
p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
add_rich_text(p, content.TABLE1_FOOTNOTE, size=8.3, italic=True)

# ----------------------------------------------------------------------------
# FIGURE LEGENDS
# ----------------------------------------------------------------------------
page_break()
heading("Figure Legends", level=1)
for legend in content.FIGURE_LEGENDS:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(11)
    p.paragraph_format.line_spacing = 1.3
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    # bold figure number prefix through first period
    m = re.match(r"(Figure \d+\.)\s*(.*)", legend, flags=re.S)
    if m:
        r = p.add_run(m.group(1) + " ")
        set_run_font(r, size=10.5, bold=True)
        add_rich_text(p, m.group(2), size=10.5)
    else:
        add_rich_text(p, legend, size=10.5)

# ----------------------------------------------------------------------------
# FIGURES
# ----------------------------------------------------------------------------
figures = [
    ("fig1_service_coverage_trends.png", "Figure 1", Cm(15.6)),
    ("fig2_nutrition_anaemia.png", "Figure 2", Cm(15.6)),
    ("fig3_ncd_risk_factors.png", "Figure 3", Cm(15.4)),
    ("fig4_malaria_tb_composite.png", "Figure 4", Cm(14.4)),
]
for fname, label, width in figures:
    page_break()
    path = FIG / fname
    if not path.exists():
        raise FileNotFoundError(path)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    run = p.add_run()
    run.add_picture(str(path), width=width)
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_before = Pt(2)
    r = cap.add_run(label)
    set_run_font(r, size=10, bold=True, color=NAVY)

# save
out_path = OUT / "Ghazipur_health_burden_manuscript.docx"
doc.save(out_path)
print("Saved", out_path)
body_words = sum(word_count(h) for h, _ in content.SECTIONS) + sum(word_count(p) for _, ps in content.SECTIONS for p in ps)
abstract_words = sum(word_count(v) for v in content.ABSTRACT.values()) + len(content.ABSTRACT)
print("Body words:", body_words, "| Abstract words incl. labels:", abstract_words)
