# -*- coding: utf-8 -*-
"""Build the supplementary workbook for the Ghazipur health-burden manuscript."""
from pathlib import Path
import sys

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.properties import PageSetupProperties

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import content  # noqa: E402

OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)

NAVY = "1F3A5F"
LIGHT = "E8EDF3"
WHITE = "FFFFFF"
THIN = Side(style="thin", color="BFC7D2")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
TITLE_FONT = Font(name="Calibri", size=14, bold=True, color=NAVY)
SUB_FONT = Font(name="Calibri", size=9.5, italic=True, color="555555")
HDR_FONT = Font(name="Calibri", size=10, bold=True, color=WHITE)
BODY_FONT = Font(name="Calibri", size=10, color="222222")
BOLD_FONT = Font(name="Calibri", size=10, bold=True, color="222222")
NOTE_FONT = Font(name="Calibri", size=9, italic=True, color="555555")

WRAP_TOP = Alignment(wrap_text=True, vertical="top")
WRAP_CENTER = Alignment(wrap_text=True, vertical="center", horizontal="center")


def title_block(ws, title, subtitle, ncols):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=ncols)
    c = ws.cell(row=1, column=1, value=title)
    c.font = TITLE_FONT
    c.alignment = Alignment(vertical="center")
    ws.row_dimensions[1].height = 24
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=ncols)
    c = ws.cell(row=2, column=1, value=subtitle)
    c.font = SUB_FONT
    c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.row_dimensions[2].height = 30


def header_row(ws, row, headers):
    for j, h in enumerate(headers, 1):
        c = ws.cell(row=row, column=j, value=h)
        c.font = HDR_FONT
        c.fill = PatternFill("solid", fgColor=NAVY)
        c.alignment = WRAP_CENTER
        c.border = BORDER
    ws.row_dimensions[row].height = 28


def data_row(ws, row, values, bold=False, fill=None):
    for j, v in enumerate(values, 1):
        c = ws.cell(row=row, column=j, value=v)
        c.font = BOLD_FONT if bold else BODY_FONT
        c.alignment = WRAP_TOP
        c.border = BORDER
        if fill:
            c.fill = PatternFill("solid", fgColor=fill)


def note_rows(ws, start_row, ncols, lines):
    r = start_row
    for line in lines:
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=ncols)
        c = ws.cell(row=r, column=1, value=line)
        c.font = NOTE_FONT
        c.alignment = Alignment(wrap_text=True, vertical="top")
        ws.row_dimensions[r].height = 26 if len(line) < 150 else 38
        r += 1
    return r


def set_widths(ws, widths):
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w


def add_table_sheet(wb, sheet_name, title, subtitle, headers, rows, widths,
                    notes=None, freeze="A4", number_formats=None):
    ws = wb.create_sheet(sheet_name)
    title_block(ws, title, subtitle, len(headers))
    header_row(ws, 3, headers)
    r = 4
    for row in rows:
        data_row(ws, r, row)
        if number_formats:
            for j, fmt in number_formats.items():
                if row[j - 1] is not None and isinstance(row[j - 1], (int, float)):
                    ws.cell(row=r, column=j).number_format = fmt
        r += 1
    if notes:
        r = note_rows(ws, r + 1, len(headers), notes)
    set_widths(ws, widths)
    if freeze:
        ws.freeze_panes = freeze
    ws.sheet_view.showGridLines = False
    return ws


wb = Workbook()
wb.remove(wb.active)

# ---------------------------------------------------------------------------
# README
# ---------------------------------------------------------------------------
ws = wb.create_sheet("README")
title_block(ws, "Supplementary Material",
            "The double burden of disease in Ghazipur district, Uttar Pradesh: a multi-source analysis of survey, surveillance and health-system data, 2005-2024",
            2)
lines = [
    ("Manuscript", content.TITLE),
    ("Corresponding author", content.CORRESPONDING["name"] + " (placeholder)"),
    ("Workbook contents", "This workbook contains all extracted aggregate data, source documentation and calculations underlying the manuscript's figures and tables."),
    ("Sheet guide", "S1_NFHS_trends - comparable NFHS estimates for Ghazipur (NFHS-4 to NFHS-6) and the NFHS-3 Uttar Pradesh baseline."),
    ("", "S2_NFHS3_original - original NFHS-3 Uttar Pradesh estimates shown separately because age bases and definitions differ."),
    ("", "S3_Malaria - annual reported malaria cases, 2000-2024, and 2021-2024 rates."),
    ("", "S4_TB_leprosy - tuberculosis notifications and leprosy case detection."),
    ("", "S5_Dengue_UP - Uttar Pradesh dengue cases and deaths, 2021-2026."),
    ("", "S6_Health_system - health-system capacity, human resources, NCD screening and financing, 2021-22."),
    ("", "S7_NSS_context - Uttar Pradesh health utilisation and expenditure, NSS 75th and 80th rounds."),
    ("", "S8_IFPRI_modelled - modelled district nutrition and NCD headcounts for 2020."),
    ("", "S9_Contextual_sources - NGO and media reports used only as qualitative context."),
    ("", "S10_Source_register - source-by-source register with period, geography, use and caveats."),
    ("Ethics", "Secondary analysis of publicly available, de-identified aggregate data; no individual-level records were accessed."),
    ("Version", "Prepared 29 December 2026. Values are as published; calculated rates are labelled."),
]
r = 4
for k, v in lines:
    c1 = ws.cell(row=r, column=1, value=k)
    c1.font = BOLD_FONT
    c1.alignment = WRAP_TOP
    c1.border = BORDER
    c2 = ws.cell(row=r, column=2, value=v)
    c2.font = BODY_FONT
    c2.alignment = WRAP_TOP
    c2.border = BORDER
    ws.row_dimensions[r].height = 30 if len(v) > 95 else 19
    r += 1
set_widths(ws, [24, 118])
ws.sheet_view.showGridLines = False

# ---------------------------------------------------------------------------
# S1 NFHS trends
# ---------------------------------------------------------------------------
nfhs_rows = [
    ("Sample", "Households surveyed (n)", "—", 890, 966, "—", "NFHS-6 district sample size not extracted from compendium."),
    ("Sample", "Women surveyed (n)", "—", 1223, 1363, "—", "NFHS-4 and NFHS-5 district fact sheets."),
    ("Sample", "Men surveyed (n)", "—", 165, 203, "—", "NFHS-4 and NFHS-5 district fact sheets."),
    ("Maternity", "Institutional births (%)", 20.6, 75.3, 88.3, 89.1, "NFHS-3 value is the comparable estimate re-reported in the NFHS-4 Uttar Pradesh state fact sheet; original NFHS-3 fact sheet value is 22.0%."),
    ("Maternity", "Institutional births in public facility (%)", "—", "—", 71.1, 59.9, "NFHS-4 public-facility value not extracted."),
    ("Maternity", "Caesarean births (%)", "—", 4.8, 10.9, 16.8, "NFHS-6: 43.1% in private facilities and 7.0% in public facilities."),
    ("Maternity", "Antenatal care: 4 or more visits (%)", "—", 19.2, 29.2, 39.8, "Women aged 15-49 who had a live birth in the 5 years before the survey."),
    ("Maternity", "First-trimester antenatal registration (%)", "—", 30.0, 58.1, 68.0, "Definition as reported in district fact sheets."),
    ("Maternity", "Iron-folic acid tablets for 100+ days (%)", "—", 9.6, 10.6, 22.8, "Definition as reported in district fact sheets."),
    ("Maternity", "Postnatal care within 2 days (%)", "—", 39.1, 71.5, 68.2, "Definition as reported in district fact sheets."),
    ("Immunisation", "Full immunisation, children aged 12-23 months (%)", 23.0, 40.2, 60.8, 70.0, "NFHS-3 value is the comparable estimate re-reported in the NFHS-4 Uttar Pradesh state fact sheet; original NFHS-3 fact sheet value is 22.9%."),
    ("Family planning", "Any contraceptive method, currently married women (%)", 43.6, 35.6, 62.9, 62.1, "NFHS-3 value from NFHS-4 state fact sheet (comparable)."),
    ("Family planning", "Any modern contraceptive method (%)", 29.3, 27.8, 51.2, 37.3, "Apparent NFHS-6 fall mirrors the Uttar Pradesh state pattern; likely instrument/classification effect."),
    ("Family planning", "Traditional contraceptive method (%)", "—", "—", 11.7, 24.8, "NFHS-4 traditional-method value not extracted."),
    ("Family planning", "Unmet need for family planning (%)", "—", 20.2, 13.4, 11.8, "Definition as reported in district fact sheets."),
    ("Child nutrition", "Stunting, children under 5 years (%)", 56.8, 41.4, 39.3, 22.7, "NFHS-3 value is the under-5 estimate re-reported in the NFHS-4 state fact sheet; original NFHS-3 fact sheet under-3 value is 46.0%."),
    ("Child nutrition", "Wasting, children under 5 years (%)", 14.8, 17.7, 25.7, 9.7, "NFHS-3 value is the under-5 estimate re-reported in the NFHS-4 state fact sheet; original under-3 value is 13.5%."),
    ("Child nutrition", "Severe wasting, children under 5 years (%)", 5.1, 7.6, 13.9, 1.1, "NFHS-6 values are unusually low relative to NFHS-5 and state patterns; interpret cautiously."),
    ("Child nutrition", "Underweight, children under 5 years (%)", 42.4, 31.7, 38.3, 18.9, "NFHS-3 value is the under-5 estimate re-reported in the NFHS-4 state fact sheet; original under-3 value is 47.3%."),
    ("Child nutrition", "Overweight, children under 5 years (%)", "—", "—", 3.6, 2.1, "NFHS-4 value not extracted."),
    ("Anaemia", "Anaemia, children aged 6-59 months (%)", 73.9, 68.6, 71.6, "NR", "NFHS-3 value is the comparable estimate re-reported in the NFHS-4 state fact sheet; original NFHS-3 fact sheet value for ages 6-35 months is 85.1%. NFHS-6 fact sheet did not report anaemia."),
    ("Anaemia", "Anaemia, women aged 15-49 years (%)", 49.9, 61.9, 45.7, "NR", "NFHS-3 value from NFHS-4 state fact sheet (all women); original NFHS-3 fact sheet value for ever-married women is 50.8%."),
    ("Anaemia", "Anaemia, pregnant women (%)", "—", "—", 29.8, "NR", "NFHS-6 did not report anaemia."),
    ("Anaemia", "Anaemia, non-pregnant women (%)", "—", "—", 46.2, "NR", "NFHS-6 did not report anaemia."),
    ("Women's nutrition", "Women aged 15-49 with BMI <18.5 kg/m2 (%)", "—", 27.4, 19.4, 19.8, "NFHS-3 original fact sheet value for ever-married women was 34.1%."),
    ("Women's nutrition", "Women aged 15-49 overweight or obese (%)", "—", 13.4, 14.3, 25.4, "NFHS-3 original fact sheet value for ever-married women was 11.1%."),
    ("NCD risk factors", "High or very high blood sugar or diabetes treatment, women (%)", "—", "—", 8.7, 15.2, "Both NFHS-5 and NFHS-6 measured random blood glucose in adults aged 15 years and over."),
    ("NCD risk factors", "High or very high blood sugar or diabetes treatment, men (%)", "—", "—", 13.3, 18.5, "Both NFHS-5 and NFHS-6 measured random blood glucose in adults aged 15 years and over."),
    ("NCD risk factors", "Elevated blood pressure or treatment, women (%)", "—", "—", 14.2, 18.1, "Both NFHS-5 and NFHS-6 measured blood pressure in adults aged 15 years and over."),
    ("NCD risk factors", "Elevated blood pressure or treatment, men (%)", "—", "—", 20.3, 27.1, "Both NFHS-5 and NFHS-6 measured blood pressure in adults aged 15 years and over."),
    ("NCD risk factors", "Any tobacco use, women (%)", "—", "—", 4.4, 7.8, "Self-reported."),
    ("NCD risk factors", "Any tobacco use, men (%)", "—", "—", 37.7, 40.1, "Self-reported."),
    ("NCD risk factors", "Alcohol use, women (%)", "—", "—", 0.2, 0.4, "Self-reported."),
    ("NCD risk factors", "Alcohol use, men (%)", "—", "—", 10.5, 20.7, "Self-reported."),
    ("Cancer screening", "Ever screened for cervical cancer (%)", "—", 15.1, 1.3, "NR", "NFHS-4: women 15-49; NFHS-5: women 30-49. Definitions/age groups differ; not a trend. NFHS-6 not reported."),
    ("Cancer screening", "Ever examined for breast cancer (%)", "—", 6.7, 0.1, "NR", "NFHS-4: women 15-49; NFHS-5: women 30-49. Definitions/age groups differ; not a trend. NFHS-6 not reported."),
    ("Cancer screening", "Ever examined for oral cancer (%)", "—", 5.8, 0.2, "NR", "NFHS-4: women 15-49; NFHS-5: women 30-49. Definitions/age groups differ; not a trend. NFHS-6 not reported."),
    ("Household", "Household health insurance coverage (%)", "—", 8.8, 10.6, 32.8, "Definition and scheme mix may vary across rounds."),
    ("Household", "Population living in households with an improved sanitation facility (%)", "—", 19.8, 64.1, "—", "NFHS-4 value re-reported in NFHS-5 (population living in households); NFHS-6 value not extracted."),
    ("Household", "Households using clean fuel for cooking (%)", "—", 17.0, 39.3, "—", "NFHS-6 value not extracted."),
    ("Household", "Population living in households with electricity (%)", "—", 70.5, 91.8, "—", "NFHS-4 value re-reported in NFHS-5 (population living in households); NFHS-6 value not extracted."),
]
add_table_sheet(
    wb, "S1_NFHS_trends",
    "Table S1. National Family Health Survey indicators for Ghazipur district, NFHS-4 to NFHS-6, with NFHS-3 Uttar Pradesh baseline",
    "NFHS-3 had no Ghazipur district fact sheet. Values in the NFHS-3 column are comparable estimates re-reported in the NFHS-4 Uttar Pradesh state fact sheet, except any contraceptive method and any modern method, which are also from that fact sheet. NFHS-4 to NFHS-6 values are Ghazipur district estimates. '—' = not extracted or not available; 'NR' = not reported.",
    ["Domain", "Indicator", "NFHS-3 UP 2005-06", "NFHS-4 Ghazipur 2015-16", "NFHS-5 Ghazipur 2019-21", "NFHS-6 Ghazipur 2023-24", "Notes and comparability"],
    nfhs_rows,
    [19, 46, 15, 16, 16, 16, 58],
    ["Sources: NFHS-3 Uttar Pradesh fact sheet (2005-06); NFHS-4 Uttar Pradesh state and Ghazipur district fact sheets (2015-16); NFHS-5 Ghazipur district fact sheet (2019-21); NFHS-6 Uttar Pradesh district compendium (2023-24).",
     "NFHS-4/5 district sample sizes are small and fact sheets do not report confidence intervals. Changes across rounds are described as patterns, not statistically significant trends.",
     "Both NFHS-5 and NFHS-6 measured biomarkers in adults aged 15 years and over; NFHS-6 anaemia and cancer screening were not reported.",
     "Caution: NFHS-6 stunting, underweight, severe wasting and modern contraceptive use differ abruptly from NFHS-5 and, for underweight/wasting, from Uttar Pradesh state patterns; see manuscript Discussion."],
    number_formats={3: "0.0", 4: "0.0", 5: "0.0", 6: "0.0"},
)

# ---------------------------------------------------------------------------
# S2 NFHS-3 original vs comparable
# ---------------------------------------------------------------------------
nfhs3_rows = [
    ("Child nutrition", "Stunting, under 3 years (%)", 46.0, "Original NFHS-3 fact sheet; different age base."),
    ("Child nutrition", "Stunting, under 5 years (%)", 56.8, "Comparable estimate re-reported in NFHS-4 Uttar Pradesh state fact sheet."),
    ("Child nutrition", "Wasting, under 3 years (%)", 13.5, "Original NFHS-3 fact sheet."),
    ("Child nutrition", "Wasting, under 5 years (%)", 14.8, "Comparable estimate re-reported in NFHS-4 state fact sheet."),
    ("Child nutrition", "Underweight, under 3 years (%)", 47.3, "Original NFHS-3 fact sheet."),
    ("Child nutrition", "Underweight, under 5 years (%)", 42.4, "Comparable estimate re-reported in NFHS-4 state fact sheet."),
    ("Maternity", "Institutional births (%)", 22.0, "Original NFHS-3 fact sheet (provisional). Comparable estimate re-reported in NFHS-4 state fact sheet: 20.6%."),
    ("Immunisation", "Full immunisation, children 12-23 months (%)", 22.9, "Original NFHS-3 fact sheet. Comparable estimate re-reported in NFHS-4 state fact sheet: 23.0%."),
    ("Family planning", "Any modern contraceptive method (%)", 29.3, "NFHS-3 value in original fact sheet and NFHS-4 state re-report."),
    ("Family planning", "Any contraceptive method (%)", 43.6, "NFHS-3 value in original fact sheet and NFHS-4 state re-report."),
    ("Anaemia", "Anaemia, children 6-35 months (%)", 85.1, "Original NFHS-3 fact sheet; younger age base."),
    ("Anaemia", "Anaemia, children under 5 years (%)", 73.9, "Comparable estimate re-reported in NFHS-4 state fact sheet."),
    ("Anaemia", "Anaemia, ever-married women (%)", 50.8, "Original NFHS-3 fact sheet; ever-married women, not all women 15-49."),
    ("Anaemia", "Anaemia, women 15-49 years (%)", 49.9, "Comparable estimate re-reported in NFHS-4 state fact sheet."),
    ("Women's nutrition", "Women with BMI <18.5 kg/m2, ever-married (%)", 34.1, "Original NFHS-3 fact sheet."),
    ("Women's nutrition", "Women overweight or obese, ever-married (%)", 11.1, "Original NFHS-3 fact sheet."),
    ("General", "Total fertility rate (children per woman)", 3.82, "Original NFHS-3 fact sheet."),
    ("Maternity", "Antenatal care: 3 or more visits (%)", 26.3, "Original NFHS-3 fact sheet; 3+ visits, not 4+ visits."),
    ("HIV knowledge", "Comprehensive HIV knowledge, women (%)", 40.0, "Original NFHS-3 fact sheet."),
    ("HIV knowledge", "Comprehensive HIV knowledge, men (%)", 74.3, "Original NFHS-3 fact sheet."),
]
add_table_sheet(
    wb, "S2_NFHS3_original",
    "Table S2. Original NFHS-3 Uttar Pradesh estimates and comparable re-reported estimates",
    "NFHS-3 (2005-06) provided state-level estimates only. Original values use age bases (under-3; ever-married adults) that differ from NFHS-4 to NFHS-6. Comparable under-5 and all-women values shown here were re-reported in the NFHS-4 Uttar Pradesh state fact sheet.",
    ["Domain", "Indicator", "Value (%)", "Source and age/definition note"],
    nfhs3_rows,
    [20, 52, 14, 72],
    ["Sources: NFHS-3 Uttar Pradesh fact sheet (2005-06); NFHS-4 Uttar Pradesh state fact sheet (2015-16).",
     "Original NFHS-3 values are retained for transparency and should not be compared directly with NFHS-4 to NFHS-6 values without the age/definition caveat."],
    number_formats={3: "0.00"},
)

# ---------------------------------------------------------------------------
# S3 Malaria
# ---------------------------------------------------------------------------
malaria_cases = [
    (2000, 2), (2001, 2), (2002, 3), (2003, 2), (2004, 2), (2005, 0),
    (2006, 9), (2007, 8), (2008, 18), (2009, 29), (2010, 8), (2011, 36),
    (2012, 80), (2013, 64), (2014, 51), (2015, 112), (2016, 79), (2017, 68),
    (2018, 27), (2019, 14), (2020, 2), (2021, 1), (2022, 0), (2023, 1),
    (2024, 1),
]
malaria_rates = {
    2021: (4272000, 0.76, 1, 0, "—"),
    2022: (4376000, 2.16, 0, 0, "—"),
    2023: (4296000, 4.62, 1, 0, "—"),
    2024: (4296000, 6.77, 1, 0, "Imported Plasmodium vivax; full-year annual report value (district series to April 2024 showed 0)."),
}
malaria_rows = []
for yr, cases in malaria_cases:
    pop = ""
    aber = ""
    deaths = ""
    api = ""
    note = ""
    if yr in malaria_rates:
        pop, aber, cases_r, deaths, note = malaria_rates[yr]
        cases = cases_r
        api = round(cases / pop * 100000, 4) if pop else ""
    elif yr == 2024:
        pass
    malaria_rows.append((yr, cases, pop if pop != "" else "—", aber if aber != "" else "—",
                         api if api != "" else "—", deaths if deaths != "" else "—",
                         note if note else ""))
add_table_sheet(
    wb, "S3_Malaria",
    "Table S3. Reported malaria cases in Ghazipur district, 2000-2024, and testing/incidence indicators, 2021-2024",
    "Cases are reported malaria counts from the NCVBDC district-wise series. Rates for 2021-2024 were calculated using NCVBDC district population denominators and are approximate.",
    ["Year", "Reported malaria cases (n)", "Population denominator", "Annual blood examination rate (%)", "Cases per 100,000 (calculated)", "Deaths (n)", "Notes"],
    malaria_rows,
    [10, 18, 20, 20, 20, 10, 36],
    ["Source: NCVBDC district-wise malaria cases, 2000-2024 (till April); NCVBDC annual reports 2021-2024.",
     "Annual blood examination rate is the number of blood smears examined per 100 population per year. It reflects testing intensity, not incidence.",
     "Reported cases depend on care-seeking and testing; near-zero counts with a rising blood examination rate are consistent with very low transmission but do not by themselves prove absence of infection.",
     "No malaria deaths were reported in 2021-2024. The single 2024 case was imported P. vivax. The 2024 value uses the full-year 2024 annual report (1 case); the district series updated to April 2024 showed 0 for 2024."],
    number_formats={2: "0", 3: "#,##0", 4: "0.00", 5: "0.000"},
)

# ---------------------------------------------------------------------------
# S4 TB and leprosy
# ---------------------------------------------------------------------------
tb_rows = [
    ("Tuberculosis", "TB notifications, 2021-22 (NHM/PIP programme year)", 3341, "FY 2021-22; public 3,077 and private 264; different period/definition from Ni-kshay calendar years."),
    ("Tuberculosis", "TB notifications, 2022 (Ni-kshay)", 4099, "Calendar year 2022."),
    ("Tuberculosis", "TB notifications, 2023 (Ni-kshay)", 4867, "Calendar year 2023."),
    ("Tuberculosis", "TB notifications, 2024 (Ni-kshay)", 6160, "Calendar year 2024."),
    ("Tuberculosis", "Notification rate, 2021-22 (per 100,000)", 78.2, "Calculated using 2021 population 4.272 million; programme-year numerator."),
    ("Tuberculosis", "Notification rate, 2022 (per 100,000)", 93.7, "Calculated using 2022 population 4.376 million."),
    ("Tuberculosis", "Notification rate, 2023 (per 100,000)", 113.3, "Calculated using 2023 population 4.296 million."),
    ("Tuberculosis", "Notification rate, 2024 (per 100,000)", 143.4, "Calculated using 2024 population 4.296 million."),
    ("Tuberculosis", "Treatment success rate, public / private", "87% / 81%", "Programme year 2021-22."),
    ("Tuberculosis", "MDR-TB patients, public / private", "111 / 0", "Programme year 2021-22; 111 public-sector patients, all initiated on treatment."),
    ("Tuberculosis", "TB patients with known HIV status", "3,351 / 3,460 (97%)", "Programme year 2021-22."),
    ("Tuberculosis", "TB patients with UDST testing recorded", 1296, "Programme year 2021-22."),
    ("Leprosy", "New leprosy cases detected, 2021-22", 174, "Programme year 2021-22."),
    ("Leprosy", "New leprosy case detection rate, 2021-22 (per 100,000)", 4.07, "Calculated using 2021 population 4.272 million; approximate."),
    ("Leprosy", "New leprosy cases with grade-2 disability, 2021-22", 0, "Programme year 2021-22."),
]
add_table_sheet(
    wb, "S4_TB_leprosy",
    "Table S4. Tuberculosis notifications and leprosy case detection, Ghazipur district",
    "TB notifications for 2022-2024 are calendar-year Ni-kshay notifications. The 2021-22 value is a financial-year NHM programme implementation plan figure from the PRC-IEG monitoring report and is not strictly comparable with later calendar-year values. Leprosy data are available only for 2021-22.",
    ["Disease", "Indicator", "Value", "Notes"],
    tb_rows,
    [16, 54, 20, 68],
    ["Sources: Lok Sabha Unstarred Question No. 3665 (Ni-kshay notifications, 2022-2024); PRC-IEG monitoring report of the NHM Programme Implementation Plan, Ghazipur, 2021-22 (field visit November 2022).",
     "Notifications are counts of cases notified, not true community incidence; they depend on case-finding, testing and reporting, including private-sector participation.",
     "No district-level leprosy time series and no district-level HIV prevalence/incidence estimate were available in the reviewed sources.",
     "The PRC-IEG report contains internal inconsistencies in some reproductive and child-health counts (for example, infant deaths and stillbirths differ between sections), so only clearly corroborated indicators are used."],
    number_formats={3: "#,##0"},
)

# ---------------------------------------------------------------------------
# S5 Dengue UP
# ---------------------------------------------------------------------------
dengue_rows = [
    (2021, 29750, 29, "—"),
    (2022, 19821, 33, "—"),
    (2023, 35402, 36, "—"),
    (2024, 15868, 9, "—"),
    (2025, 9206, 3, "—"),
    (2026, 206, 0, "To 30 April 2026"),
]
add_table_sheet(
    wb, "S5_Dengue_UP",
    "Table S5. Dengue cases and deaths reported in Uttar Pradesh, 2021-2026",
    "State-level counts only. No district-level dengue time series for Ghazipur was available in the reviewed public sources. These state totals are contextual and cannot be used to estimate Ghazipur district incidence.",
    ["Year", "Cases (n)", "Deaths (n)", "Period/notes"],
    dengue_rows,
    [12, 16, 14, 40],
    ["Source: NCVBDC dengue cases and deaths in the country, 2021-2026 (till 30 April 2026).",
     "State totals may reflect reporting completeness and epidemic years; they should not be interpreted as district-specific burden."],
    number_formats={2: "#,##0", 3: "#,##0"},
)

# ---------------------------------------------------------------------------
# S6 Health system
# ---------------------------------------------------------------------------
hs_rows = []
for group, rows in content.TABLE1_ROWS:
    for indicator, value in rows:
        hs_rows.append((group, indicator, value))
ws_hs = add_table_sheet(
    wb, "S6_Health_system",
    "Table S6. Public-sector health-system capacity, human resources, NCD screening and financing, Ghazipur district, 2021-22",
    "Indicators are from the PRC-IEG monitoring report of the NHM Programme Implementation Plan for Ghazipur (field visit November 2022; reference year 2021-22). Some indicators derive from district checklists and may not be independently verified.",
    ["Domain", "Indicator", "Value"],
    hs_rows,
    [30, 62, 42],
    [content.TABLE1_FOOTNOTE.replace("{{11}}", "11").replace("{{20}}", "20")],
)
# shade domain rows lightly where group changes
prev = None
for r in range(4, 4 + len(hs_rows)):
    if hs_rows[r - 4][0] != prev:
        prev = hs_rows[r - 4][0]
        for j in range(1, 4):
            ws_hs.cell(row=r, column=j).fill = PatternFill("solid", fgColor=LIGHT)

# ---------------------------------------------------------------------------
# S7 NSS context
# ---------------------------------------------------------------------------
nss_rows = [
    ("NSS 75th round", "2017-18", "Uttar Pradesh", "15-day perceived morbidity prevalence (%)", 7.4, "—"),
    ("NSS 75th round", "2017-18", "Uttar Pradesh", "Hospitalisation rate (per 1,000 persons)", 23, "—"),
    ("NSS 75th round", "2017-18", "Uttar Pradesh", "Public-sector share of hospitalisations (%)", 27.1, "—"),
    ("NSS 75th round", "2017-18", "Uttar Pradesh", "Average medical expenditure per hospitalisation, public (Rs)", 7765, "—"),
    ("NSS 75th round", "2017-18", "Uttar Pradesh", "Average medical expenditure per hospitalisation, private (Rs)", 33071, "—"),
    ("NSS 75th round", "2017-18", "Uttar Pradesh", "Average medical expenditure per hospitalisation, total (Rs)", 26089, "—"),
    ("NSS 80th round", "2025", "Uttar Pradesh", "15-day perceived morbidity prevalence (%)", 8.6, "—"),
    ("NSS 80th round", "2025", "Uttar Pradesh", "Hospitalisation rate (per 1,000 persons)", 22, "—"),
    ("NSS 80th round", "2025", "Uttar Pradesh", "Public-sector share of hospitalisations (%)", 27.2, "Private 71.1%; charitable 1.5%."),
    ("NSS 80th round", "2025", "Uttar Pradesh", "Average total expenditure per hospitalisation (Rs)", 46172, "Medical Rs 43,006; non-medical Rs 3,166."),
    ("NSS 80th round", "2025", "Uttar Pradesh", "Average out-of-pocket medical expenditure per hospitalisation, total (Rs)", 38879, "Public Rs 12,878; private Rs 48,536."),
    ("NSS 80th round", "2025", "Uttar Pradesh", "Average out-of-pocket medical expenditure per hospitalisation, public (Rs)", 12878, "—"),
    ("NSS 80th round", "2025", "Uttar Pradesh", "Average out-of-pocket medical expenditure per hospitalisation, private (Rs)", 48536, "—"),
    ("NSS 80th round", "2025", "India", "15-day perceived morbidity prevalence (%)", 13.1, "—"),
    ("NSS 80th round", "2025", "India", "Hospitalisation rate (per 1,000 persons)", 29, "—"),
    ("NSS 80th round", "2025", "India", "Public-sector share of hospitalisations (%)", 36.7, "—"),
]
add_table_sheet(
    wb, "S7_NSS_context",
    "Table S7. Health utilisation and expenditure context from National Sample Survey rounds 75 and 80",
    "Values are for Uttar Pradesh (and India where stated), not Ghazipur district. The 2017-18 and 2025 estimates differ in survey period, recall, definitions and prices and should not be interpreted as a simple real-cost trend.",
    ["Survey round", "Period", "Geography", "Indicator", "Value", "Notes"],
    nss_rows,
    [17, 11, 15, 58, 14, 40],
    ["Sources: NSS 75th Round (July 2017-June 2018), Report No. 586; NSS 80th Round (January-December 2025), Report No. 596.",
     "NSS 75th round values refer to average medical expenditure; NSS 80th round values refer to average total expenditure (medical plus non-medical) and out-of-pocket medical expenditure as reported.",
     "State-level NSS values are contextual only and should not be used as district estimates."],
    number_formats={5: "#,##0.0"},
)

# ---------------------------------------------------------------------------
# S8 IFPRI modelled burden
# ---------------------------------------------------------------------------
ifpri_rows = [
    ("Children under 5 years", "Projected under-5 population", 451523, "Modelled/population estimate for 2020."),
    ("Children under 5 years", "Stunted children", 177494, "Modelled headcount; based on NFHS-4 and NFHS-5."),
    ("Children under 5 years", "Wasted children", 115906, "Modelled headcount."),
    ("Children under 5 years", "Severely wasted children", 62852, "Modelled headcount."),
    ("Children under 5 years", "Underweight children", 172798, "Modelled headcount."),
    ("Children under 5 years", "Anaemic children", 290495, "Modelled headcount."),
    ("Births", "Low birth weight", 49400, "Modelled headcount."),
    ("Women aged 15-49 years", "Projected women aged 15-49", 1107528, "Modelled/population estimate for 2020."),
    ("Women aged 15-49 years", "Underweight women", 214528, "Modelled headcount."),
    ("Women aged 15-49 years", "Overweight or obese women", 158598, "Modelled headcount."),
    ("Women aged 15-49 years", "Women with hypertension", 156937, "Modelled headcount."),
    ("Women aged 15-49 years", "Women with diabetes", 96576, "Modelled headcount."),
    ("Women aged 15-49 years", "Non-pregnant women with anaemia", 512010, "Modelled headcount."),
    ("Women aged 15-49 years", "Pregnant women with anaemia", 31160, "Modelled headcount."),
]
add_table_sheet(
    wb, "S8_IFPRI_modelled",
    "Table S8. Modelled district nutrition and NCD burden for Ghazipur, 2020",
    "Headcounts are modelled estimates from the IFPRI District Nutrition Profile for Ghazipur, based on NFHS-4 and NFHS-5. They are not primary measurements or incidence estimates and are reported only to indicate likely scale.",
    ["Population group", "Indicator", "Estimated headcount (n)", "Notes"],
    ifpri_rows,
    [24, 50, 22, 52],
    ["Source: Singh N, Nguyen PH, Pant A, et al. District Nutrition Profile: Ghazipur, Uttar Pradesh. New Delhi: International Food Policy Research Institute; 2022.",
     "Modelled estimates should not be cited as observed prevalence or incidence and should not be compared directly with survey estimates without accounting for model assumptions."],
    number_formats={3: "#,##0"},
)

# ---------------------------------------------------------------------------
# S9 Contextual sources
# ---------------------------------------------------------------------------
ctx_rows = [
    ("Jan Sewa Prashikshan Sansthan (JSPS)", "Non-governmental organisation based in Bhitari, Ghazipur; active since 1992.", "16 January 2026 health camp in Bhitari, organised with the district health department.", "More than 200 people served; blood pressure, diabetes and eye screening; free medicines; focus on women's health and child nutrition.", "Qualitative context only; not a disease surveillance dataset; no denominator or case definition."),
    ("People's Vigilance Committee on Human Rights (PVCHR)", "Varanasi-based human-rights organisation with work in the Ghazipur division.", "Annual Report 2019.", "Documented a health camp in Varanasi and broader human-rights work.", "No robust Ghazipur-specific quantitative disease data identified in the reviewed report."),
    ("Tribune India media report", "Media report on a six-day free mega health camp in Ghazipur, 26 September-1 October 2026.", "Camp service counts reported by media.", "More than 35,200 patients; 35,828 laboratory tests; 346 surgeries; general medicine, orthopaedics, ophthalmology and neurology about 60% of outpatient visits.", "Media report, not official surveillance data; used only as contextual evidence of unmet demand."),
]
add_table_sheet(
    wb, "S9_Contextual_sources",
    "Table S9. Non-governmental and media sources used as qualitative context",
    "These sources were used only to illustrate outreach activity and unmet demand. They were not used to estimate disease prevalence, incidence or health-system capacity.",
    ["Source", "Who/what", "Document or event", "Reported activity", "Use and limitations"],
    ctx_rows,
    [28, 42, 40, 56, 46],
)

# ---------------------------------------------------------------------------
# S10 Source register
# ---------------------------------------------------------------------------
source_rows = [
    (1, "NFHS-3 Uttar Pradesh fact sheet", "IIPS and Macro International", "2005-06", "Uttar Pradesh state", "Original NFHS-3 baseline; under-3 and ever-married adult indicators; also source of comparable estimates re-reported in NFHS-4 state fact sheet", "No Ghazipur district fact sheet; provisional; age bases differ from later rounds", "https://main.mohfw.gov.in/sites/default/files/NFHS-3%20Uttar%20Pradesh.pdf"),
    (2, "India: Health of the Nation's States", "ICMR, PHFI and IHME", "2017", "India / states", "Burden-of-disease framing", "Not district-specific for Ghazipur", "—"),
    (3, "NFHS-4 Uttar Pradesh state fact sheet", "IIPS", "2015-16", "Uttar Pradesh state", "Comparable NFHS-3 under-5 and all-women estimates", "State-level; re-reported estimates may differ from original fact sheet", "https://rchiips.org/nfhs/pdf/NFHS4/UP_FactSheet.pdf"),
    (4, "NFHS-4 Ghazipur district fact sheet", "IIPS", "2015-16", "Ghazipur district", "District maternal, child, nutrition, NCD and household indicators", "890 households, 1,223 women, 165 men; small sample; no confidence intervals in fact sheet", "https://rchiips.org/nfhs/NFHS-4Reports/UttarPradesh/Ghazipur.pdf"),
    (5, "NFHS-5 Ghazipur district fact sheet", "IIPS and ICF", "2019-21", "Ghazipur district", "District maternal, child, nutrition, anaemia, NCD and household indicators", "966 households, 1,363 women, 203 men; small sample; no confidence intervals in fact sheet", "https://rchiips.org/nfhs/NFHS-5_FCTS/UP/Ghazipur.pdf"),
    (6, "NFHS-6 Uttar Pradesh district compendium", "IIPS and ICF", "2023-24", "Uttar Pradesh districts including Ghazipur", "District maternal, child, nutrition, NCD and household indicators", "Anaemia and cancer screening not reported; biomarker age range 15+ (same as NFHS-5); abrupt changes versus NFHS-5; district sampling design differs", "https://nhm.gov.in/New-Update-2025-26/NFHS-6-factsheet.pdf"),
    (7, "NCVBDC district-wise malaria cases, 2000-2024 (till April)", "NCVBDC", "2000-2024", "Ghazipur district", "Annual reported malaria cases", "Case counts depend on testing and reporting; no ABER for all years", "https://ncvbdc.mohfw.gov.in/"),
    (8, "NCVBDC annual malaria report 2024", "NCVBDC", "2024", "Ghazipur district", "2024 case details, population, ABER, API", "Annual report; imported P. vivax case", "https://ncvbdc.mohfw.gov.in/"),
    (9, "NCVBDC dengue cases and deaths, 2021-2026", "NCVBDC", "2021-2026 (to 30 April)", "Uttar Pradesh state", "State dengue cases and deaths", "No district-level series; state totals only", "https://ncvbdc.mohfw.gov.in/"),
    (10, "PRC-IEG NHM PIP monitoring report, Ghazipur", "Population Research Centre, Institute of Economic Growth", "2021-22 (visit November 2022)", "Ghazipur district", "Health-system capacity, HR, TB, leprosy, NCD screening, financing, maternal-child programme indicators", "Programme monitoring report, not disease surveillance; internal inconsistencies in some counts; some checklist data not independently verified", "https://iegindia.org/wp-content/uploads/2026/04/Ghazipur.pdf"),
    (11, "Lok Sabha Unstarred Question No. 3665", "Ministry of Health and Family Welfare", "Answered 21 March 2025", "Ghazipur district", "TB notifications 2022-2024 (Ni-kshay)", "Notification counts, not incidence; calendar-year Ni-kshay data", "https://sansad.in/getFile/loksabhaquestions/annex/184/AU3665_XF1Oeo.pdf?source=pqals"),
    (12, "National Health Profile 2023", "Central Bureau of Health Intelligence", "2023", "India / districts", "Fluoride-affected habitations, NPPCF districts, medical college seats and beds", "Administrative data; not disease incidence", "—"),
    (13, "NSS 75th Round, Report No. 586", "MoSPI", "July 2017-June 2018", "Uttar Pradesh state", "Health utilisation and expenditure context", "State-level; recall and definitions differ from NSS 80th round", "—"),
    (14, "NSS 80th Round, Report No. 596", "MoSPI", "January-December 2025", "Uttar Pradesh and India", "Health utilisation and expenditure context", "State/national only; not district estimates; changes partly reflect prices and survey methods", "—"),
    (15, "District Nutrition Profile: Ghazipur", "IFPRI", "2022 (2020 estimates)", "Ghazipur district", "Modelled nutrition and NCD headcounts", "Model-based, not primary measurement or incidence", "—"),
    (16, "JSPS health camp report", "Jan Sewa Prashikshan Sansthan", "16 January 2026", "Bhitari, Ghazipur", "Qualitative evidence of NGO outreach", "Single camp report; no denominator; not surveillance", "https://jspsindia.org.in/news-detail.php?slug=free-health-camp-serves-200-villagers"),
    (17, "PVCHR Annual Report 2019", "People's Vigilance Committee on Human Rights", "2019", "Varanasi / Ghazipur division", "Qualitative human-rights and health outreach context", "No robust Ghazipur-specific quantitative data", "—"),
    (18, "Tribune India mega health camp report", "Tribune India", "September-October 2026", "Ghazipur district", "Qualitative evidence of unmet demand", "Media report; service counts not surveillance data", "https://www.tribuneindia.com/news/free-healthcare/six-day-free-mega-health-camp-brings-doctors-from-across-india-to-ghazipur-serving-over-35200-patients-and-completing-346-surgeries"),
    (19, "Rural Health Statistics 2021-22", "Ministry of Health and Family Welfare", "2021-22", "India / states", "Rural population norms used in national health statistics", "Normative context; not a measure of functional readiness", "https://hmis.mohfw.gov.in/downloadfile?filepath=publications/Rural-Health-Statistics/RHS%202021-22.pdf"),
]
add_table_sheet(
    wb, "S10_Source_register",
    "Table S10. Data-source register",
    "Sources used in the manuscript, with period, geography, purpose and principal caveats.",
    ["#", "Source", "Publisher/author", "Period", "Geography", "Use in manuscript", "Principal caveat", "URL or identifier"],
    source_rows,
    [5, 34, 30, 16, 24, 40, 52, 52],
    ["All web sources accessed 29 December 2026 unless otherwise stated.",
     "District-level dengue, HIV and repeated leprosy series were not available in the reviewed public sources.",
     "News reports and NGO material were used only as contextual evidence, not for quantitative burden estimation."],
    freeze="A4",
)

# ---------------------------------------------------------------------------
# Print setup and workbook polish
# ---------------------------------------------------------------------------
TAB_COLORS = {
    "README": "1F3A5F",
    "S1_NFHS_trends": "2E5E8C",
    "S2_NFHS3_original": "2E5E8C",
    "S3_Malaria": "3B7A57",
    "S4_TB_leprosy": "3B7A57",
    "S5_Dengue_UP": "3B7A57",
    "S6_Health_system": "8C5A2E",
    "S7_NSS_context": "8C5A2E",
    "S8_IFPRI_modelled": "8C5A2E",
    "S9_Contextual_sources": "6B5B8C",
    "S10_Source_register": "6B5B8C",
}

for ws in wb.worksheets:
    ws.sheet_properties.tabColor = TAB_COLORS.get(ws.title, NAVY)
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
    ws.print_options.horizontalCentered = True
    ws.page_margins.left = 0.3
    ws.page_margins.right = 0.3
    ws.page_margins.top = 0.45
    ws.page_margins.bottom = 0.5
    ws.page_margins.header = 0.2
    ws.page_margins.footer = 0.2
    ws.oddHeader.right.text = "Ghazipur supplementary material"
    ws.oddHeader.right.size = 8
    ws.oddHeader.right.color = "777777"
    ws.oddFooter.center.text = ws.title
    ws.oddFooter.center.size = 8
    ws.oddFooter.center.color = "555555"
    ws.oddFooter.right.text = "Page &P of &N"
    ws.oddFooter.right.size = 8
    ws.oddFooter.right.color = "555555"
    if ws.title != "README":
        ws.print_title_rows = "3:3"

# README layout tweaks
ws = wb["README"]
ws.column_dimensions["A"].width = 24
ws.column_dimensions["B"].width = 105
for r in range(4, ws.max_row + 1):
    v = ws.cell(r, 2).value or ""
    ws.row_dimensions[r].height = 19 if len(v) <= 95 else (32 if len(v) <= 190 else 45)

# Save
out_path = OUT / "Ghazipur_health_burden_supplement.xlsx"
wb.save(out_path)
print("Saved", out_path)
