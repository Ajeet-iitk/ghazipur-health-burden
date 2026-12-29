# -*- coding: utf-8 -*-
"""Render submission-ready PDFs directly with ReportLab (Word PDF export is unavailable)."""
from pathlib import Path
import re
import sys

from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle,
    Image, KeepTogether, Flowable,
)
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import content  # noqa: E402

OUT = ROOT / "output"
FIG = ROOT / "figures"
OUT.mkdir(exist_ok=True)

# Fonts ----------------------------------------------------------------------
font_dir = Path(r"C:\Users\ajeet\Python310\Lib\site-packages\matplotlib\mpl-data\fonts\ttf")
pdfmetrics.registerFont(TTFont("DVSerif", str(font_dir / "DejaVuSerif.ttf")))
pdfmetrics.registerFont(TTFont("DVSerif-Bold", str(font_dir / "DejaVuSerif-Bold.ttf")))
pdfmetrics.registerFont(TTFont("DVSerif-Italic", str(font_dir / "DejaVuSerif-Italic.ttf")))
pdfmetrics.registerFont(TTFont("DVSerif-BoldItalic", str(font_dir / "DejaVuSerif-BoldItalic.ttf")))
pdfmetrics.registerFontFamily("DVSerif", normal="DVSerif", bold="DVSerif-Bold",
                             italic="DVSerif-Italic", boldItalic="DVSerif-BoldItalic")

pdfmetrics.registerFont(TTFont("DVSans", str(font_dir / "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("DVSans-Bold", str(font_dir / "DejaVuSans-Bold.ttf")))
pdfmetrics.registerFont(TTFont("DVSans-Oblique", str(font_dir / "DejaVuSans-Oblique.ttf")))
pdfmetrics.registerFont(TTFont("DVSans-BoldOblique", str(font_dir / "DejaVuSans-BoldOblique.ttf")))
pdfmetrics.registerFontFamily("DVSans", normal="DVSans", bold="DVSans-Bold",
                             italic="DVSans-Oblique", boldItalic="DVSans-BoldOblique")

NAVY = colors.HexColor("#1F3A5F")
GREY = colors.HexColor("#555555")
LIGHT = colors.HexColor("#E8EDF3")
GRID = colors.HexColor("#BFC7D2")


def S(name, **kw):
    base = dict(fontName="DVSerif", fontSize=9.8, leading=14.2,
                textColor=colors.HexColor("#1A1A1A"), spaceAfter=6)
    base.update(kw)
    return ParagraphStyle(name, **base)


ST = {
    "kicker": S("kicker", fontName="DVSans-Bold", fontSize=9, leading=11, textColor=NAVY, spaceAfter=5),
    "title": S("title", fontName="DVSans-Bold", fontSize=17, leading=21, textColor=NAVY, spaceAfter=14),
    "h1": S("h1", fontName="DVSans-Bold", fontSize=13.2, leading=16, textColor=NAVY,
            spaceBefore=12, spaceAfter=6, keepWithNext=1),
    "h2": S("h2", fontName="DVSans-BoldOblique", fontSize=10.4, leading=13, textColor=NAVY,
            spaceBefore=8, spaceAfter=3, keepWithNext=1),
    "body": S("body", alignment=TA_JUSTIFY, spaceAfter=6.5),
    "abstract": S("abstract", alignment=TA_JUSTIFY, fontSize=9.7, leading=13.8, spaceAfter=6.5),
    "ref": S("ref", fontSize=8.4, leading=10.9, spaceAfter=2.5, leftIndent=15,
             firstLineIndent=-15, splitLongWords=1),
    "legend": S("legend", alignment=TA_JUSTIFY, fontSize=9.4, leading=13.2, spaceAfter=9),
    "caption": S("caption", fontName="DVSans-Bold", fontSize=9.5, leading=12,
                 alignment=TA_CENTER, textColor=NAVY, spaceBefore=3),
    "tabletitle": S("tabletitle", fontName="DVSans-Bold", fontSize=10.6, leading=13.4,
                    textColor=NAVY, spaceAfter=6, keepWithNext=1),
    "tablecell": S("tablecell", fontSize=7.8, leading=9.2, spaceAfter=0),
    "tablecellbold": S("tablecellbold", fontName="DVSerif-Bold", fontSize=7.8, leading=9.2, spaceAfter=0),
    "tablecellval": S("tablecellval", fontSize=7.8, leading=9.2, spaceAfter=0),
    "tablegroup": S("tablegroup", fontName="DVSans-Bold", fontSize=8.0, leading=9.5,
                    textColor=NAVY, spaceAfter=0),
    "tablefoot": S("tablefoot", fontSize=7.6, leading=9.8, alignment=TA_JUSTIFY,
                   textColor=colors.HexColor("#333333"), spaceBefore=4),
    "small": S("small", fontSize=8.6, leading=11.5, textColor=GREY),
}

CITE_RE = re.compile(r"\{\{([^}]+)\}\}")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def rich(s):
    s = esc(s)
    def repl(m):
        cite = m.group(1).strip().replace("-", "\u2013")
        return f"<super>{cite}</super>"
    return CITE_RE.sub(repl, s)


def P(text, style="body"):
    return Paragraph(rich(text), ST[style])


class Rule(Flowable):
    def __init__(self, width, thickness=0.7, color=NAVY, space_before=0, space_after=4):
        super().__init__()
        self.width = width
        self.thickness = thickness
        self.color = color
        self.space_before = space_before
        self.space_after = space_after
        self.height = thickness + space_before + space_after

    def wrap(self, availWidth, availHeight):
        return (self.width, self.height)

    def draw(self):
        self.canv.setStrokeColor(self.color)
        self.canv.setLineWidth(self.thickness)
        self.canv.line(0, self.space_after, self.width, self.space_after)


# Page decorations -----------------------------------------------------------
class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        self._saved_page_states = []
        self.header_text = kwargs.pop("header_text", "")
        canvas.Canvas.__init__(self, *args, **kwargs)

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_decorations(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_decorations(self, num_pages):
        width, height = A4
        # header
        self.saveState()
        self.setFont("DVSans-Oblique", 7.6)
        self.setFillColor(GREY)
        self.drawRightString(width - 2.3 * cm, height - 1.45 * cm, self.header_text)
        self.setStrokeColor(GRID)
        self.setLineWidth(0.35)
        self.line(2.3 * cm, height - 1.62 * cm, width - 2.3 * cm, height - 1.62 * cm)
        # footer
        self.setFont("DVSans", 7.6)
        self.setFillColor(GREY)
        self.drawString(2.3 * cm, 1.25 * cm, "Ghazipur health and disease burden, 2005\u20132024")
        self.drawRightString(width - 2.3 * cm, 1.25 * cm,
                             f"Page {self._pageNumber} of {num_pages}")
        self.restoreState()


def make_canvas(header_text):
    def maker(*args, **kwargs):
        kwargs["header_text"] = header_text
        return NumberedCanvas(*args, **kwargs)
    return maker


# ============================================================================
# MAIN MANUSCRIPT PDF
# ============================================================================
def build_manuscript_pdf():
    path = OUT / "Ghazipur_health_burden_manuscript.pdf"
    doc = SimpleDocTemplate(
        str(path), pagesize=A4,
        leftMargin=2.3 * cm, rightMargin=2.3 * cm,
        topMargin=2.05 * cm, bottomMargin=1.8 * cm,
        title=content.TITLE,
        subject="Health and disease burden in Ghazipur district, Uttar Pradesh",
        keywords="; ".join(content.KEYWORDS),
        creator="ReportLab",
    )
    story = []
    story.append(Paragraph("ORIGINAL ARTICLE", ST["kicker"]))
    story.append(Paragraph(esc(content.TITLE), ST["title"]))

    # Abstract
    story.append(Paragraph("Abstract", ST["h1"]))
    for label, text in content.ABSTRACT.items():
        story.append(Paragraph(f"<b>{esc(label)}:</b> {rich(text)}", ST["abstract"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Keywords:</b> " + esc(", ".join(content.KEYWORDS)), ST["body"]))
    story.append(PageBreak())

    subclass = {
        "Study design and setting", "Data sources", "Data management and analysis", "Ethics statement",
        "Maternal and child health, and family planning", "Nutrition and anaemia",
        "Non-communicable diseases", "Infectious disease burden",
        "Health system readiness, financing and independent evidence",
    }
    display = {"Materials and methods": "Materials and Methods"}

    for h, ps in content.SECTIONS:
        story.append(Paragraph(esc(display.get(h, h)), ST["h1"]))
        for item in ps:
            if item in subclass:
                story.append(Paragraph(esc(item), ST["h2"]))
            else:
                story.append(P(item, "body"))

    # Declarations
    declarations = [
        ("Acknowledgment", "Acknowledgments"),
        ("Conflicts of Interest", "Conflicts of interest"),
        ("Funding", "Funding"),
        ("Data Availability", "Data availability"),
        ("Author Contributions", "Author contributions"),
        ("Ethics Statement", "Ethics"),
    ]
    for heading, key in declarations:
        story.append(Paragraph(heading, ST["h1"]))
        story.append(P(content.DECLARATIONS[key], "body"))

    # References
    story.append(Paragraph("References", ST["h1"]))
    for i, ref in enumerate(content.REFERENCES, 1):
        story.append(Paragraph(f"{i}. {esc(ref)}", ST["ref"]))

    # Table 1
    story.append(PageBreak())
    story.append(Paragraph(esc(content.TABLE1_TITLE), ST["tabletitle"]))
    rows = []
    rows.append([Paragraph("Domain", ST["tablecellbold"]),
                 Paragraph("Indicator", ST["tablecellbold"]),
                 Paragraph("Value", ST["tablecellbold"])])
    style_cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("SPAN", (0, 0), (0, 0)),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("GRID", (0, 0), (-1, -1), 0.35, GRID),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 1.6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1.6),
    ]
    # header text needs white: use separate white style
    white_hdr = ParagraphStyle("white_hdr", parent=ST["tablecellbold"], textColor=colors.white)
    rows[0] = [Paragraph("Domain", white_hdr), Paragraph("Indicator", white_hdr), Paragraph("Value", white_hdr)]
    r_index = 0
    for group, items in content.TABLE1_ROWS:
        r_index += 1
        rows.append([Paragraph(esc(group), ST["tablegroup"]), "", ""])
        style_cmds += [
            ("SPAN", (0, r_index), (2, r_index)),
            ("BACKGROUND", (0, r_index), (2, r_index), LIGHT),
        ]
        for indicator, value in items:
            r_index += 1
            rows.append([
                Paragraph("", ST["tablecell"]),
                Paragraph(esc(indicator), ST["tablecell"]),
                Paragraph(esc(value), ST["tablecellval"]),
            ])
    tbl = Table(rows, colWidths=[3.85 * cm, 8.15 * cm, 4.25 * cm], repeatRows=1)
    tbl.setStyle(TableStyle(style_cmds))
    story.append(tbl)
    story.append(Paragraph(rich(content.TABLE1_FOOTNOTE), ST["tablefoot"]))

    # Figure legends
    story.append(PageBreak())
    story.append(Paragraph("Figure Legends", ST["h1"]))
    for legend in content.FIGURE_LEGENDS:
        m = re.match(r"(Figure \d+\.)\s*(.*)", legend, flags=re.S)
        if m:
            story.append(Paragraph(f"<b>{esc(m.group(1))}</b> {rich(m.group(2))}", ST["legend"]))
        else:
            story.append(Paragraph(rich(legend), ST["legend"]))

    # Figures
    figs = [
        ("fig1_service_coverage_trends.png", "Figure 1", 15.8),
        ("fig2_nutrition_anaemia.png", "Figure 2", 15.8),
        ("fig3_ncd_risk_factors.png", "Figure 3", 15.3),
        ("fig4_malaria_tb_composite.png", "Figure 4", 14.6),
    ]
    for fname, label, width_cm in figs:
        fpath = FIG / fname
        img = ImageReader(str(fpath))
        iw, ih = img.getSize()
        width = width_cm * cm
        height = width * ih / iw
        max_h = 22.4 * cm
        if height > max_h:
            height = max_h
            width = height * iw / ih
        story.append(PageBreak())
        story.append(Spacer(1, 6))
        story.append(Image(str(fpath), width=width, height=height, hAlign="CENTER"))
        story.append(Spacer(1, 3))
        story.append(Paragraph(label, ST["caption"]))

    doc.build(story, canvasmaker=make_canvas("Disease burden in Ghazipur, Uttar Pradesh"))
    return path


# ============================================================================
# HELPER FOR SIMPLE REPORTLAB DOCUMENTS
# ============================================================================
def simple_doc(path, title, header_text, story, **doc_kwargs):
    doc = SimpleDocTemplate(
        str(path), pagesize=A4,
        leftMargin=2.4 * cm, rightMargin=2.4 * cm,
        topMargin=2.05 * cm, bottomMargin=1.85 * cm,
        title=title, **doc_kwargs,
    )
    doc.build(story, canvasmaker=make_canvas(header_text))
    return path


# ============================================================================
# TITLE PAGE PDF
# ============================================================================
def build_title_page_pdf():
    path = OUT / "Ghazipur_title_page.pdf"
    story = [Rule(16.2 * cm, 0.7, NAVY, 0, 8)]
    story.append(Paragraph("TITLE PAGE", ST["kicker"]))
    story.append(Paragraph(esc(content.TITLE), ST["title"]))
    story.append(Paragraph("<i>Running title:</i> " + esc(content.RUNNING_TITLE),
                           S("rt", fontSize=10, leading=13, textColor=GREY, spaceAfter=14)))

    story.append(Paragraph("Authors", S("lab", fontName="DVSans-Bold", fontSize=9, leading=11,
                                        textColor=NAVY, spaceAfter=3)))
    for i, author in enumerate(content.AUTHORS, 1):
        story.append(Paragraph(f"<b>{esc(author)}<super>{i}</super></b>",
                               S("auth", fontSize=11, leading=14, spaceAfter=2)))
    story.append(Paragraph("Affiliations", S("lab2", fontName="DVSans-Bold", fontSize=9, leading=11,
                                             textColor=NAVY, spaceBefore=8, spaceAfter=3)))
    for i, aff in enumerate(content.AFFILIATIONS, 1):
        story.append(Paragraph(f"<super>{i}</super> {esc(aff)}",
                               S("aff", fontSize=9.5, leading=12.5, spaceAfter=2)))
    story.append(Paragraph("Corresponding author", S("lab3", fontName="DVSans-Bold", fontSize=9, leading=11,
                                                     textColor=NAVY, spaceBefore=10, spaceAfter=3)))
    corr = [
        f"<b>{esc(content.CORRESPONDING['name'])}</b>",
        esc(content.CORRESPONDING["address"]),
        "Email: " + esc(content.CORRESPONDING["email"]),
        "Telephone: " + esc(content.CORRESPONDING["phone"]),
        "ORCID iD: " + esc(content.CORRESPONDING["orcid"]),
    ]
    for line in corr:
        story.append(Paragraph(line, S("corr", fontSize=9.5, leading=12.5, spaceAfter=2)))

    story.append(Paragraph("Manuscript metrics", S("lab4", fontName="DVSans-Bold", fontSize=9, leading=11,
                                                   textColor=NAVY, spaceBefore=12, spaceAfter=3)))
    for line in [
        "Article type: Original Article",
        "Abstract: 248 words (structured; limit 250 words)",
        "Main text: 2,974 words (Introduction to Conclusion; excluding abstract, references, tables and figure legends)",
        "Display items: 4 figures and 1 table (limit 5)",
        "References: 19 (Vancouver style)",
        "Supplementary material: 1 workbook (10 supplementary tables)",
    ]:
        story.append(Paragraph(esc(line), S("met", fontSize=9.4, leading=12.2, spaceAfter=2)))

    story.append(Paragraph("Declarations", S("lab5", fontName="DVSans-Bold", fontSize=9, leading=11,
                                             textColor=NAVY, spaceBefore=12, spaceAfter=3)))
    decls = [
        ("Acknowledgments", "None."),
        ("Funding", content.DECLARATIONS["Funding"]),
        ("Conflicts of interest", content.DECLARATIONS["Conflicts of interest"]),
        ("Data availability", content.DECLARATIONS["Data availability"]),
        ("Ethics statement", content.DECLARATIONS["Ethics"]),
        ("Author contributions", content.DECLARATIONS["Author contributions"]),
    ]
    for k, v in decls:
        story.append(Paragraph(f"<b>{esc(k)}:</b> {esc(v)}",
                               S("dec", fontSize=9.3, leading=12.4, spaceAfter=3, alignment=TA_JUSTIFY)))

    story.append(Spacer(1, 8))
    story.append(Paragraph(
        "<i>This title page should be uploaded as a separate file for double-anonymous review. "
        "The main manuscript file contains no author names, affiliations, contact details or "
        "acknowledgments that could identify the authors. Replace all bracketed placeholders before submission.</i>",
        S("note", fontSize=8.5, leading=11.2, textColor=GREY)))
    return simple_doc(path, "Title page - " + content.TITLE, "", story)


# ============================================================================
# COVER LETTER PDF
# ============================================================================
def build_cover_letter_pdf():
    path = OUT / "Cover_letter_IJCM.pdf"
    body = S("clbody", fontSize=9.5, leading=13.0, alignment=TA_JUSTIFY, spaceAfter=5.5)
    story = []
    story.append(Paragraph("[Date: 29 December 2026]", S("date", fontSize=10, leading=13, spaceAfter=14)))
    story.append(Paragraph("<b>The Editor-in-Chief</b><br/>Indian Journal of Community Medicine<br/>"
                           "Indian Association of Preventive and Social Medicine",
                           S("addr", fontSize=10, leading=13.5, spaceAfter=12)))
    story.append(Paragraph(
        "<b>Subject:</b> Submission of an Original Article \u2014 \u201cThe double burden of disease in "
        "Ghazipur district, Uttar Pradesh: a multi-source analysis of survey, surveillance and health-system "
        "data, 2005\u20132024\u201d",
        S("subj", fontSize=10, leading=13.5, spaceAfter=12)))
    story.append(Paragraph("Dear Editor-in-Chief,", body))
    for t in [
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
    ]:
        story.append(Paragraph(esc(t), body))
    story.append(Paragraph("We thank you for considering our manuscript and look forward to the reviewers' comments.", body))
    story.append(Spacer(1, 6))
    story.append(Paragraph("Sincerely,", body))
    for line, bold in [
        (content.CORRESPONDING["name"], True),
        ("Corresponding author, on behalf of all authors", False),
        (content.CORRESPONDING["address"], False),
        ("Email: " + content.CORRESPONDING["email"], False),
        ("Telephone: " + content.CORRESPONDING["phone"], False),
        ("ORCID iD: " + content.CORRESPONDING["orcid"], False),
    ]:
        txt = f"<b>{esc(line)}</b>" if bold else esc(line)
        story.append(Paragraph(txt, S("sig", fontSize=9.5, leading=12, spaceAfter=0.5)))
    return simple_doc(path, "Cover letter - " + content.TITLE, "", story)


# ============================================================================
# CHECKLIST / JOURNAL OPTIONS PDF
# ============================================================================
def make_table(headers, rows, widths, font_size=8.3):
    cell = ParagraphStyle("cell", fontName="DVSerif", fontSize=font_size, leading=font_size + 1.8)
    cellb = ParagraphStyle("cellb", fontName="DVSerif-Bold", fontSize=font_size, leading=font_size + 1.8)
    hdr = ParagraphStyle("hdr", fontName="DVSans-Bold", fontSize=font_size, leading=font_size + 1.6,
                         textColor=colors.white)
    data = [[Paragraph(h, hdr) for h in headers]]
    for row in rows:
        data.append([Paragraph(esc(str(v)), cellb if j == 0 else cell) for j, v in enumerate(row)])
    tbl = Table(data, colWidths=[w * cm for w in widths], repeatRows=1)
    cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("GRID", (0, 0), (-1, -1), 0.35, GRID),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
        ("TOPPADDING", (0, 0), (-1, -1), 2.6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.6),
    ]
    tbl.setStyle(TableStyle(cmds))
    return tbl


def build_checklist_pdf():
    path = OUT / "Submission_checklist_and_journal_options.pdf"
    h1 = ST["h1"]
    body = S("cb", fontSize=9.4, leading=13.2, alignment=TA_JUSTIFY, spaceAfter=6)
    story = [Rule(16.2 * cm, 0.7, NAVY, 0, 6)]
    story.append(Paragraph("SUBMISSION NOTES", ST["kicker"]))
    story.append(Paragraph("IJCM checklist, journal alternatives and data-gap notes", ST["title"]))
    story.append(Paragraph("Prepared 29 December 2026. Verify current journal instructions immediately before submission.",
                           S("sub", fontSize=9, leading=12, textColor=GREY, spaceAfter=8)))

    story.append(Paragraph("A. IJCM submission checklist", h1))
    checklist = [
        ("Title page", "Template ready; author names, affiliations, ORCIDs and corresponding details are placeholders.", "Needs author input"),
        ("Blinded main manuscript", "No author identifiers; separate title page prepared for double-anonymous review.", "Ready after placeholders removed"),
        ("Structured abstract", "248 words including section labels (limit 250).", "Ready"),
        ("Keywords", "8 alphabetical keywords (required 5\u20138).", "Ready"),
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
    story.append(make_table(("Item", "Status", "Action"), checklist, (3.8, 9.0, 3.5), 8.1))
    story.append(PageBreak())

    story.append(Paragraph("B. Journal options", h1))
    story.append(Paragraph(
        "IJCM remains the preferred target because it is the official journal of the Indian Association of "
        "Preventive and Social Medicine, is indexed in PubMed, Scopus and Web of Science, and reaches the "
        "district and academic public-health audience for whom this paper is intended. The alternatives below "
        "are fallbacks; fees and limits must be rechecked on the journal websites.", body))
    jrows = [
        ("Indian Journal of Community Medicine (IJCM)",
         "Best fit: community medicine, public health, district health systems and policy in India. Double-anonymous peer review.",
         "Original Article; main text around 3,000 words; structured abstract 250 words; 5\u20138 keywords; up to 5 tables/figures (as checked December 2026).",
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
    story.append(make_table(("Journal", "Fit", "Format", "Cost / access"), jrows, (3.5, 4.5, 4.8, 3.5), 7.9))
    story.append(Paragraph(
        "Fees, word limits, abstract limits and indexing claims above were checked from journal websites and "
        "DOAJ/journal summaries on 29 December 2026. Always confirm against the current Instructions for Authors.",
        S("jnote", fontSize=8.0, leading=10.5, textColor=GREY, spaceBefore=5, spaceAfter=4)))
    story.append(PageBreak())

    story.append(Paragraph("C. Points to confirm before submission", h1))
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
        story.append(Paragraph(f"<b>{i}.</b> {esc(n)}", S("num", fontSize=9.3, leading=13, alignment=TA_JUSTIFY,
                                                          leftIndent=12, firstLineIndent=-12, spaceAfter=4)))

    story.append(Paragraph("D. Principal evidence gaps", h1))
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
    story.append(make_table(("Domain", "Gap"), gaps, (3.0, 13.3), 8.4))
    return simple_doc(path, "Submission checklist and journal options - " + content.TITLE, "", story)


if __name__ == "__main__":
    p1 = build_manuscript_pdf()
    p2 = build_title_page_pdf()
    p3 = build_cover_letter_pdf()
    p4 = build_checklist_pdf()
    for p in (p1, p2, p3, p4):
        print("Saved", p)
