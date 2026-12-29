# Submission package: Ghazipur health and disease burden manuscript

**Title:** The double burden of disease in Ghazipur district, Uttar Pradesh: a multi-source analysis of survey, surveillance and health-system data, 2005–2024  
**Target journal:** Indian Journal of Community Medicine (IJCM), Original Article  
**Prepared:** 29 December 2026  
**Status:** Submission-ready **after** author details, ethics confirmation and a similarity check.

## Files

| File | Purpose |
|---|---|
| `Ghazipur_health_burden_manuscript.pdf` | Typeset, blinded main manuscript (15 pages): structured abstract, main text, declarations, references, Table 1, figure legends and Figures 1–4. |
| `Ghazipur_health_burden_manuscript.docx` | Editable blinded manuscript. Author metadata is blank; headings use Word Heading 1/2 styles. |
| `Ghazipur_title_page.pdf` / `.docx` | Separate title page with author, affiliation and corresponding-author placeholders for double-anonymous review. |
| `Cover_letter_IJCM.pdf` / `.docx` | Cover letter addressed to the IJCM Editor-in-Chief; contains author placeholders. |
| `Submission_checklist_and_journal_options.pdf` / `.docx` | IJCM checklist, alternative-journal comparison (JFMPC, JHPN), pre-submission confirmations and evidence gaps. |
| `Ghazipur_health_burden_supplement.xlsx` | Supplementary workbook: README plus Tables S1–S10 (NFHS trends, NFHS-3 originals, malaria, TB/leprosy, dengue, health system, NSS, IFPRI, contextual sources, source register). |

Main figure files are in `../figures/`:

- Figure 1: `fig1_service_coverage_trends.png` / `.svg`
- Figure 2: `fig2_nutrition_anaemia.png` / `.svg`
- Figure 3: `fig3_ncd_risk_factors.png` / `.svg`
- Figure 4: `fig4_malaria_tb_composite.png` / `.svg`
- Supplementary figures: `fig4_malaria_trends.*`, `fig5_tb_notifications.*`, `fig6_health_system_readiness.*`

PNG files are 320 dpi; SVG files are vector copies.

## Manuscript metrics (verified)

| Item | Value | IJCM limit / requirement |
|---|---|---|
| Structured abstract | 248 words including labels | ≤250 words |
| Main text | 2,974 words (Introduction–Conclusion; excludes abstract, references, tables, legends) | ~3,000 words |
| Keywords | 8, alphabetical | 5–8 |
| Display items | 4 figures + 1 table | ≤5 |
| References | 19, Vancouver style | Verify current style |
| Supplementary tables | 10 (S1–S10) | Separate file |
| Authorship | 2 placeholder authors | Replace before submission |

## Repository and local originality check

- **GitHub repository:** <https://github.com/Ajeet-iitk/ghazipur-health-burden> (public working draft; raw third-party source files under `data/` are not committed).
- **Local source-overlap check:** 2 of 3,598 unique 8-word sequences (0.1%) matched a 25-document corpus of consulted sources; both matches were factual NFHS sample-size descriptions. See `ORIGINALITY_CHECK.md`. This is not a substitute for a journal similarity report.

## Required before submission

1. **Author details:** replace every bracketed placeholder in `src/content.py` and rebuild (`python src/build_manuscript.py`, `python src/build_pdf.py`, `python src/build_submission_docs.py`, `python src/build_supplement.py`) — or edit the DOCX/PDF files directly. Required: full names, degrees, affiliations, department, city, State, PIN, email, telephone, ORCID iDs and final authorship order.
2. **Ethics/IRB:** confirm with the corresponding author's institution whether an exemption/waiver letter is needed for secondary analysis of aggregate public data. The current ethics statement says review was not required.
3. **Similarity check:** run plagiarism/similarity software and retain the report.
4. **Journal instructions:** re-check IJCM's current word limit, abstract limit, figure format, APC (DOAJ lists INR 5,000; no waiver listed), licence and submission checklist immediately before submission.
5. **Consent and declarations:** all authors must confirm the conflict-of-interest, funding and author-contribution statements.

## Core caveats to preserve in any revision

- NFHS-3 had no Ghazipur district fact sheet; analysis uses NFHS-3 Uttar Pradesh state values (original and comparable re-reported estimates).
- NFHS-6 shows abrupt district changes in stunting, underweight, contraceptive method mix and biomarkers; the manuscript treats these as comparability/data-quality concerns, not established population change. NFHS-6 did not report anaemia or cancer screening for Ghazipur.
- NFHS-4/5 district samples are small; fact sheets provide no confidence intervals.
- Malaria, TB, leprosy and dengue figures are reported/detected counts, not true incidence. TB 2021-22 is a financial-year NHM figure; 2022–2024 are calendar-year Ni-kshay notifications.
- No district-level dengue, HIV or repeated leprosy series was identified. State-level dengue counts are context only.
- NSS 75th/80th and IFPRI estimates are state-level or modelled context, not district measurements.
- The PRC-IEG report is a 2021-22 programme monitoring report with some internal inconsistencies.
- NGO and media reports (JSPS camp, PVCHR, Tribune mega-camp) are qualitative/contextual only.
