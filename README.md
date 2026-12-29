# Ghazipur health and disease burden: research manuscript package

Working repository for an original, data-accurate research paper on health and disease burden in
Ghazipur district, Uttar Pradesh, India, covering NFHS-3 (2005-06) to NFHS-6 (2023-24), programme
surveillance and health-system data.

## Status

**Working draft, not yet submitted.** Before journal submission:

- author names, affiliations, ORCID iDs and corresponding-author details are still placeholders;
- institutional ethics/exemption confirmation is pending;
- a journal similarity check (e.g. Turnitin/iThenticate) has not yet been run;
- all authors must confirm the declarations and permission to submit.

The target journal is the *Indian Journal of Community Medicine* (IJCM), Original Article.
The package has **not** been submitted to any journal.

## Contents

| Path | Description |
|---|---|
| `output/Ghazipur_health_burden_manuscript.pdf` | Typeset blinded manuscript (15 pages) |
| `output/Ghazipur_health_burden_manuscript.docx` | Editable blinded manuscript |
| `output/Ghazipur_title_page.pdf` / `.docx` | Title page with author placeholders |
| `output/Cover_letter_IJCM.pdf` / `.docx` | Cover letter template |
| `output/Submission_checklist_and_journal_options.pdf` / `.docx` | IJCM checklist, journal alternatives, evidence gaps |
| `output/Ghazipur_health_burden_supplement.xlsx` | Supplementary workbook: README + Tables S1-S10 |
| `output/SUBMISSION_PACKAGE.md` | Submission status, metrics, required actions and caveats |
| `output/ORIGINALITY_CHECK.md` | Local source-overlap check and its limitations |
| `figures/` | Main and supplementary figures (PNG at 320 dpi and SVG) |
| `src/` | Python source used to generate the figures, manuscript, PDFs, submission documents and workbook |

Raw downloaded source PDFs (`data/`) are not committed to this repository because of their size
and because third-party documents remain subject to their publishers' terms. Source URLs and
identifiers, where available, are listed in Table S10 of the supplementary workbook and in the manuscript
references.

## Verified manuscript metrics

| Item | Value |
|---|---|
| Structured abstract | 248 words including section labels (IJCM limit 250) |
| Main text | 2,974 words, Introduction to Conclusion (target around 3,000) |
| Keywords | 8, alphabetical |
| Display items | 4 figures + 1 table (limit 5) |
| References | 19, Vancouver style |
| Supplementary tables | 10 (S1-S10) |

## Rebuilding

Python 3 and the packages `python-docx`, `matplotlib`, `openpyxl`, `reportlab`, `pypdf` and
`pypdfium2` are required. With the downloaded source files restored under `data/`:

```bash
python src/make_figures.py
python src/build_manuscript.py
python src/build_pdf.py
python src/build_submission_docs.py
python src/build_supplement.py
```

`src/content.py` holds the manuscript text, abstract, table, legends and references. The Microsoft
Word COM export is unreliable on the build machine; the PDFs are generated with ReportLab, and
DOCX files are provided for editing.

## Key caveats

- **NFHS-3:** no Ghazipur district fact sheet exists; NFHS-3 Uttar Pradesh state values are used as
  the baseline. Comparable values re-reported in the NFHS-4 state fact sheet are used for trend
  comparisons, and original NFHS-3 age bases are shown separately in Table S2.
- **NFHS-6:** shows abrupt district changes in stunting, underweight, contraceptive method mix and
  biomarkers that differ from state patterns. These are treated as comparability or data-quality
  concerns, not established population change. NFHS-6 did not report anaemia or cancer screening.
- **NFHS-4/5/6:** district samples are small and fact sheets give no confidence intervals.
- **Biomarkers:** both NFHS-5 and NFHS-6 measured blood pressure and random blood glucose in adults
  aged 15 years and above. No age-composition explanation is used for the changes.
- **TB, malaria, leprosy and dengue:** reported or notified counts, not true incidence. TB 2021-22 is
  a financial-year NHM figure; 2022-2024 are calendar-year Ni-kshay notifications. For malaria 2024,
  the full-year annual report value (1 case) differs from the district series updated to April 2024
  (0 cases).
- **NSS and IFPRI:** Uttar Pradesh state-level or modelled context, not district measurements.
- **PRC-IEG report:** 2021-22 programme monitoring report with some internal inconsistencies; only
  corroborated indicators are used.
- **NGO and media material:** JSPS, PVCHR and Tribune India reports are qualitative context only.

## Local originality check

A local 8-word-sequence comparison against 25 consulted sources found 2 matching 8-grams out of
3,598 (0.1%), both factual sample-size descriptions. See `output/ORIGINALITY_CHECK.md`. This does
not replace a journal similarity report.

## Contact

Corresponding-author details are placeholders and will be added before submission.
