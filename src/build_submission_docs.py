# -*- coding: utf-8 -*-
"""Build title page, cover letter and submission notes for the Ghazipur manuscript."""
from pathlib import Path
import sys

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import content  # noqa: E402

OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)

FONT = "Calibri"
NAVY = RGBColor(0x1F, 0x3A, 0x5F)
GREY = RGBColor(0x55, 0x55, 0x55)


def set_font(run, size=11, bold=None, italic=None, color=None, name=FONT):
    run.font.name = name
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(attr), name)
    run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if color is not None:
        run.font.color.rgb = color


def base_doc():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.3)
    sec.bottom_margin = Cm(2.2)
    sec.left_margin = Cm(2.4)
    sec.right_margin = Cm(2.4)
    style = doc.styles["Normal"]
    style.font.name = FONT
    style.font.size = Pt(11)
    style.paragraph_format.space_after = Pt(6)
    style.paragraph_format.line_spacing = 1.15
    return doc


def para(doc, text="", size=11, bold=False, italic=False, align=None,
         before=0, after=6, spacing=1.15, color=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = spacing
    if align is not None:
        p.alignment = align
    if text:
        r = p.add_run(text)
        set_font(r, size=size, bold=bold, italic=italic, color=color)
    return p


def add_bottom_border(paragraph, color="1F3A5F", sz="8"):
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), sz)
    bottom.set(qn("w:space"), "4")
    bottom.set(qn("w:color"), color)
    pBdr.append(bottom)
    pPr.append(pBdr)


def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)


def table_borders(table):
    tblPr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "4")
        el.set(qn("w:color"), "BFC7D2")
        borders.append(el)
    tblPr.append(borders)


# ============================================================================
# TITLE PAGE
# ============================================================================
doc = base_doc()
p = para(doc, "TITLE PAGE", size=10, bold=True, color=NAVY, after=10)
add_bottom_border(p)

para(doc, content.TITLE, size=18, bold=True, color=NAVY, after=8, spacing=1.08)
para(doc, "Running title: " + content.RUNNING_TITLE, size=11, italic=True, after=18)

para(doc, "Authors", size=10, bold=True, color=NAVY, after=3)
for i, author in enumerate(content.AUTHORS, 1):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(author)
    set_font(r, size=11.5, bold=True)
    r = p.add_run(str(i))
    set_font(r, size=8, bold=True)
    r.font.superscript = True

para(doc, "Affiliations", size=10, bold=True, color=NAVY, before=12, after=3)
for i, aff in enumerate(content.AFFILIATIONS, 1):
    para(doc, f"{i} {aff}", size=10.5, after=2)

para(doc, "Corresponding author", size=10, bold=True, color=NAVY, before=14, after=3)
for line in [
    content.CORRESPONDING["name"],
    content.CORRESPONDING["address"],
    "Email: " + content.CORRESPONDING["email"],
    "Telephone: " + content.CORRESPONDING["phone"],
    "ORCID iD: " + content.CORRESPONDING["orcid"],
]:
    para(doc, line, size=10.5, after=2)

para(doc, "Manuscript metrics", size=10, bold=True, color=NAVY, before=16, after=3)
for line in [
    "Article type: Original Article",
    "Abstract: 248 words (structured; limit 250 words)",
    "Main text: 2,974 words (Introduction to Conclusion; excluding abstract, references, tables and figure legends)",
    "Display items: 4 figures and 1 table (limit 5)",
    "References: 19 (Vancouver style)",
    "Supplementary material: 1 workbook (10 supplementary tables)",
]:
    para(doc, line, size=10.5, after=2)

para(doc, "Declarations", size=10, bold=True, color=NAVY, before=16, after=3)
for line in [
    ("Acknowledgments", "None."),
    ("Funding", content.DECLARATIONS["Funding"]),
    ("Conflicts of interest", content.DECLARATIONS["Conflicts of interest"]),
    ("Data availability", content.DECLARATIONS["Data availability"]),
    ("Ethics statement", content.DECLARATIONS["Ethics"]),
    ("Author contributions", content.DECLARATIONS["Author contributions"]),
]:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = p.add_run(line[0] + ": ")
    set_font(r, size=10.5, bold=True)
    r = p.add_run(line[1])
    set_font(r, size=10.5)

para(doc, "Note", size=10, bold=True, color=NAVY, before=14, after=3)
para(
    doc,
    "This title page should be uploaded as a separate file for double-anonymous review. "
    "The main manuscript file contains no author names, affiliations, contact details or "
    "acknowledgments that could identify the authors. Replace all bracketed placeholders "
    "before submission.",
    size=9.5, italic=True, color=GREY, after=4,
)
doc.save(OUT / "Ghazipur_title_page.docx")


# ============================================================================
# COVER LETTER
# ============================================================================
doc = base_doc()

para(doc, "[Date: 29 December 2026]", size=10.5, after=14)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(2)
r = p.add_run("The Editor-in-Chief")
set_font(r, size=10.5, bold=True)
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(2)
r = p.add_run("Indian Journal of Community Medicine")
set_font(r, size=10.5)
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(14)
r = p.add_run("Indian Association of Preventive and Social Medicine")
set_font(r, size=10.5)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(12)
r = p.add_run("Subject: ")
set_font(r, size=10.5, bold=True)
r = p.add_run(
    "Submission of an Original Article — \u201cThe double burden of disease in Ghazipur district, "
    "Uttar Pradesh: a multi-source analysis of survey, surveillance and health-system data, 2005\u20132024\u201d"
)
set_font(r, size=10.5)

para(doc, "Dear Editor-in-Chief,", size=10.5, after=10)

body = [
    "We are pleased to submit the above-titled Original Article for consideration for publication in the "
    "Indian Journal of Community Medicine. The manuscript presents a district-level synthesis of health and "
    "disease burden in Ghazipur, a predominantly rural district of eastern Uttar Pradesh with a projected "
    "population of about 4.3 million. It brings together National Family Health Survey data from NFHS-3 "
    "(Uttar Pradesh state baseline) to NFHS-6 (Ghazipur district), National Vector Borne Disease Control "
    "Programme malaria data, tuberculosis notifications, National Health Mission monitoring data, the "
    "National Health Profile, National Sample Survey rounds 75 and 80, IFPRI modelled estimates, and "
    "non-governmental reports.",

    "The study describes a district in epidemiological transition. Institutional births and full immunisation "
    "have risen substantially and malaria is close to elimination, but child undernutrition, anaemia, "
    "tuberculosis and cardiometabolic risk remain important. The public health system has substantial "
    "shortfalls in specialist staffing, child development services and cancer screening. A particular "
    "contribution of the paper is its explicit assessment of data comparability: NFHS-6 shows abrupt changes "
    "in child undernutrition and contraceptive method mix that differ from state patterns, and district-level "
    "dengue, HIV and repeated leprosy series are unavailable. We believe these findings and the accompanying "
    "data-gap analysis will be of practical value to community-medicine researchers, district health teams and "
    "policy-makers, and fit well with the Journal's focus on public health and primary care in India.",

    "The manuscript is original, has not been published previously and is not under consideration elsewhere. "
    "All authors have read and approved the submitted version and agree to its submission to the Indian Journal "
    "of Community Medicine. The study analysed publicly available, de-identified aggregate data; no human "
    "participants or individual-level records were involved, and institutional ethics committee review was not "
    "required. The authors declare no "
    "conflicts of interest and no specific funding. All data sources and extracted values are documented in the "
    "Supplementary Material.",

    "The manuscript contains a structured abstract of 248 words, a main text of 2,974 words, four figures, one "
    "table and 19 references. A separate title page with author, affiliation and correspondence details is "
    "provided for double-anonymous review.",
]
for t in body:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.line_spacing = 1.18
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = p.add_run(t)
    set_font(r, size=10.5)

para(doc, "We thank you for considering our manuscript and look forward to the reviewers' comments.", size=10.5, after=16)

for line, bold in [
    ("Sincerely,", False),
    (content.CORRESPONDING["name"], True),
    ("Corresponding author, on behalf of all authors", False),
    (content.CORRESPONDING["address"], False),
    ("Email: " + content.CORRESPONDING["email"], False),
    ("Telephone: " + content.CORRESPONDING["phone"], False),
    ("ORCID iD: " + content.CORRESPONDING["orcid"], False),
]:
    para(doc, line, size=10.5, bold=bold, after=1 if line != "Sincerely," else 8)

doc.save(OUT / "Cover_letter_IJCM.docx")


# ============================================================================
# CHECKLIST AND JOURNAL OPTIONS
# ============================================================================
doc = base_doc()
p = para(doc, "SUBMISSION NOTES", size=10, bold=True, color=NAVY, after=2)
add_bottom_border(p)
para(doc, "IJCM checklist, journal alternatives and data-gap notes", size=17, bold=True, color=NAVY, after=4, spacing=1.08)
para(doc, "Prepared 29 December 2026. Verify current journal instructions immediately before submission.",
     size=10, italic=True, color=GREY, after=14)

# Checklist
para(doc, "A. IJCM submission checklist", size=12.5, bold=True, color=NAVY, after=4)
checklist = [
    ("Title page", "Template ready; author names, affiliations, ORCIDs and corresponding details are placeholders.", "Needs author input"),
    ("Blinded main manuscript", "No author identifiers; separate title page prepared for double-anonymous review.", "Ready after placeholders removed"),
    ("Structured abstract", "248 words including section labels (limit 250).", "Ready"),
    ("Keywords", "8 alphabetical keywords (required 5–8).", "Ready"),
    ("Main text", "2,974 words from Introduction to Conclusion, excluding abstract, references, tables and legends (limit ~3,000).", "Ready"),
    ("Display items", "4 figures and 1 table (limit 5).", "Ready"),
    ("References", "19 references in Vancouver style, numbered in order of first citation.", "Verify journal style"),
    ("Ethics statement", "Aggregate public data; ethics review not required; institutional confirmation pending.", "Confirm with institution"),
    ("Consent statement", "Not applicable: no individual participant data.", "Not applicable"),
    ("Conflicts of interest / funding", "None declared by all authors.", "Author confirmation needed"),
    ("Author contributions", "CRediT-style statement using placeholders.", "Needs author input"),
    ("Data availability", "Public aggregate data; extracted values in Supplementary Material.", "Ready"),
    ("Figures", "PNG at 320 dpi plus SVG vector files; check separate-upload format and resolution.", "Ready; verify format"),
    ("Supplementary material", "Workbook with 10 supplementary tables and source register.", "Ready"),
    ("Cover letter", "Prepared; author details and date placeholders must be completed.", "Needs author input"),
    ("Suggested reviewers", "Optional; avoid conflicts; confirm journal requires or permits suggestions.", "Author input"),
    ("Plagiarism/similarity check", "Run before submission and retain report.", "To do"),
    ("APC and licence", "DOAJ lists IJCM APC of INR 5,000 (no waiver listed); confirm at submission. Open access CC BY-NC-SA according to DOAJ.", "Budget confirmation"),
    ("Copyright/licence forms", "Complete at submission for all authors.", "At submission"),
]
table = doc.add_table(rows=1, cols=3)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.autofit = False
table_borders(table)
widths = (Cm(3.8), Cm(9.1), Cm(3.4))
headers = ("Item", "Status", "Action")
for j, h in enumerate(headers):
    c = table.rows[0].cells[j]
    c.text = ""
    p = c.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(h)
    set_font(r, size=9.5, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))
    shade(c, "1F3A5F")
for item, status, action in checklist:
    row = table.add_row()
    for j, val in enumerate((item, status, action)):
        c = row.cells[j]
        c.text = ""
        p = c.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(val)
        set_font(r, size=8.8, bold=(j == 0))
for row in table.rows:
    for j, c in enumerate(row.cells):
        c.width = widths[j]

para(doc, "", after=4)

# Journal options
para(doc, "B. Journal options", size=12.5, bold=True, color=NAVY, before=10, after=4)
para(doc,
     "IJCM remains the preferred target because it is the official journal of the Indian Association of "
     "Preventive and Social Medicine, is indexed in PubMed, Scopus and Web of Science, and reaches the "
     "district and academic public-health audience for whom this paper is intended. The alternatives below "
     "are fallbacks; fees and limits must be rechecked on the journal websites.",
     size=9.8, after=8)
jrows = [
    ("Indian Journal of Community Medicine (IJCM)",
     "Best fit: community medicine, public health, district health systems and policy in India. Double-anonymous peer review.",
     "Original Article; main text around 3,000 words; structured abstract 250 words; 5–8 keywords; up to 5 tables/figures (as checked December 2026).",
     "INR 5,000 APC listed in DOAJ (no waiver listed); verify current fee and licence."),
    ("Journal of Family Medicine and Primary Care (JFMPC)",
     "Good fallback: primary care, family medicine and primary-care delivery. Broad scope and frequent publication.",
     "Original research; check current word, abstract, table and reference limits. Double-anonymous peer review.",
     "Approximately USD 1,000 APC listed by DOAJ (waiver policy advertised); verify current fee."),
    ("Journal of Health, Population and Nutrition (JHPN)",
     "International fallback: population health and nutrition, but less targeted to Indian district health systems.",
     "BMC/Springer journal; structured abstract up to 350 words for research; longer word allowance than IJCM; check current article-type limits.",
     "Open access APC approximately USD 2,990 / GBP 2,290 (verify current fee and waiver eligibility)."),
]
table = doc.add_table(rows=1, cols=4)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.autofit = False
table_borders(table)
headers = ("Journal", "Fit", "Format", "Cost / access")
widths = (Cm(3.6), Cm(4.6), Cm(4.8), Cm(3.3))
for j, h in enumerate(headers):
    c = table.rows[0].cells[j]
    c.text = ""
    p = c.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(h)
    set_font(r, size=9.5, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))
    shade(c, "1F3A5F")
for row_vals in jrows:
    row = table.add_row()
    for j, val in enumerate(row_vals):
        c = row.cells[j]
        c.text = ""
        p = c.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(val)
        set_font(r, size=8.5, bold=(j == 0))
for row in table.rows:
    for j, c in enumerate(row.cells):
        c.width = widths[j]

para(doc,
     "Fees, word limits, abstract limits and indexing claims above were checked from journal websites and "
     "DOAJ/journal summaries on 29 December 2026. Always confirm against the current Instructions for Authors.",
     size=8.5, italic=True, color=GREY, before=5, after=10)

# Pre-submission notes
para(doc, "C. Points to confirm before submission", size=12.5, bold=True, color=NAVY, before=8, after=4)
notes = [
    "Author details are placeholders. Provide full names, degrees, affiliations, department, city, State, PIN, "
    "email addresses, telephone numbers, ORCID iDs and the final authorship order.",
    "The manuscript's main text is 2,974 words; check whether IJCM counts headings and in-text citations in its "
    "3,000-word limit and whether the current limit has changed. Keep a small buffer.",
    "The ethics statement assumes that secondary analysis of aggregate public data does not require ethics "
    "committee review. Many journals still request an institutional exemption/waiver letter; obtain one from "
    "the corresponding author's institution before submission.",
    "Note the NFHS-6 caveats in the manuscript. Do not allow the abstract or cover letter to present NFHS-6 "
    "improvements as established population change without the comparability qualification.",
    "Dengue, HIV and repeated leprosy series are not available at district level in the reviewed sources. Do not "
    "substitute state or media counts for district incidence.",
    "Check that all figures meet IJCM's separate-upload requirements (format, resolution, font size and file "
    "naming). SVG files are provided, but the journal may require TIFF/EPS for production.",
    "Run a plagiarism/similarity check and verify that no confidential or identifying information appears in the "
    "blinded manuscript file or its properties.",
    "Prepare a response-ready data availability statement and retain the source PDFs and extraction workbook.",
]
for i, n in enumerate(notes, 1):
    p = doc.add_paragraph(style="List Number")
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.12
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = p.add_run(n)
    set_font(r, size=9.8)

# Data gaps
para(doc, "D. Principal evidence gaps", size=12.5, bold=True, color=NAVY, before=12, after=4)
gaps = [
    ("Dengue", "State-level NCVBDC counts only; no district time series or laboratory-confirmed district dataset."),
    ("Malaria", "Near-elimination counts and ABER available, but infection-level data and private-sector testing are lacking."),
    ("Tuberculosis", "Notifications, not incidence; 2021-22 is a financial-year programme figure whereas 2022-2024 are calendar-year Ni-kshay notifications."),
    ("Leprosy", "One programme-year snapshot (174 cases in 2021-22) and no repeated district series."),
    ("HIV", "No district prevalence or incidence estimate identified; TB programme HIV-status recording is not a population estimate."),
    ("NCDs", "Both NFHS-5 and NFHS-6 cover adults aged 15 years and above; no district cancer registry or repeated screening series."),
    ("Child nutrition", "NFHS-6 changes are abrupt and partly opposite to state patterns; NFHS-6 did not report anaemia."),
    ("Health system", "PRC-IEG data are 2021-22 and contain some internal inconsistencies; HMIS/IDSP facility data require access."),
]
table = doc.add_table(rows=1, cols=2)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.autofit = False
table_borders(table)
for j, h in enumerate(("Domain", "Gap")):
    c = table.rows[0].cells[j]
    c.text = ""
    p = c.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(h)
    set_font(r, size=9.5, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))
    shade(c, "1F3A5F")
for domain, gap in gaps:
    row = table.add_row()
    for j, val in enumerate((domain, gap)):
        c = row.cells[j]
        c.text = ""
        p = c.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(val)
        set_font(r, size=8.8, bold=(j == 0))
for row in table.rows:
    row.cells[0].width = Cm(3.0)
    row.cells[1].width = Cm(13.2)

doc.save(OUT / "Submission_checklist_and_journal_options.docx")
print("Saved title page, cover letter and submission notes.")
