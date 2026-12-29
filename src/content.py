# -*- coding: utf-8 -*-
"""Structured content for the Ghazipur health-burden manuscript."""

TITLE = ("The double burden of disease in Ghazipur district, Uttar Pradesh: a multi-source "
         "analysis of survey, surveillance and health-system data, 2005-2024")

RUNNING_TITLE = "Disease burden in Ghazipur, Uttar Pradesh"

AUTHORS = ["[Author 1 full name]", "[Author 2 full name]"]
AFFILIATIONS = ["[Department, Institution, City, State, PIN, India]",
                "[Department, Institution, City, State, PIN, India]"]
CORRESPONDING = {
    "name": "[Corresponding author full name]",
    "address": "[Department, Institution, full postal address, India]",
    "email": "[email address]",
    "phone": "[phone number]",
    "orcid": "[ORCID iD]",
}

ABSTRACT = {'Background': 'Ghazipur, a predominantly rural district of eastern Uttar Pradesh with about 4.3 million people, '
               'faces a dual burden of infectious, maternal, nutritional and non-communicable diseases. We '
               'synthesised district health-burden data for 2005-2024.',
 'Methods': 'Descriptive secondary analysis of NFHS-3 (Uttar Pradesh baseline) to NFHS-6 (Ghazipur), NCVBDC '
            'malaria (2000-2024) and state dengue data, tuberculosis notifications (2022-2024), NHM monitoring '
            '(2021-22), National Health Profile 2023, NSS rounds 75 and 80, IFPRI modelled estimates and '
            'non-governmental reports. Rates used projected populations.',
 'Results': 'Institutional births rose from 20.6% to 89.1% and full immunisation from 23.0% to 70.0% (NFHS-3 to '
            'NFHS-6). Modern contraceptive use rose from 29.3% to 51.2%, then fell to 37.3%. Stunting declined '
            'from 41.4% to 39.3% to 22.7%; NFHS-6 wasting (9.7%) and severe wasting (1.1%) were under half NFHS-5 '
            'values. Anaemia affected 71.6% of children and 45.7% of women in NFHS-5 but was not reported in '
            'NFHS-6. In NFHS-6, high blood sugar affected 15.2% of women and 18.5% of men, and elevated blood '
            'pressure 18.1% and 27.1%. Malaria fell from 112 cases in 2015 to 0-1 yearly in 2021-2024. '
            'Tuberculosis notifications rose from 4,099 in 2022 to 6,160 in 2024; 174 leprosy cases were detected '
            'in 2021-22. District dengue incidence was unavailable. Specialist vacancies were high and cancer '
            'screening minimal.',
 'Conclusions': 'Ghazipur has made major gains in maternal and child service coverage and malaria control, but '
                'undernutrition, anaemia, tuberculosis and cardiometabolic risk remain substantial. Abrupt NFHS-6 '
                'changes and missing district surveillance limit interpretation. Integrated surveillance and '
                'stronger primary care are needed.'}

KEYWORDS = ["Anaemia", "Dengue", "Health system", "India", "Malaria",
            "Non-communicable diseases", "Nutrition", "Tuberculosis"]

SECTIONS = [('Introduction',
  ["India's health transition has produced a double burden: gains in maternal and child survival and infectious "
   'disease control coexist with persistent undernutrition, anaemia and rising non-communicable diseases '
   "(NCDs).{{1,2}} This is particularly relevant in Uttar Pradesh, India's most populous state, where district "
   'differences in health need and capacity are large. District planning depends on local estimates, yet these come '
   'from separate survey, surveillance and programme systems using different populations, definitions and periods.',
   'Ghazipur is a large, predominantly rural district in eastern Uttar Pradesh, with a projected population of about '
   '4.3 million and a public health system consisting of district hospitals, Community Health Centres (CHCs), Primary '
   'Health Centres (PHCs), Urban PHCs and Sub Centres. The National Family Health Survey (NFHS) provides repeated '
   'district estimates of maternal and child health, nutrition and NCD risk factors from NFHS-4 (2015-16) onwards, but '
   'NFHS-3 (2005-06) was not designed to yield district fact sheets. NFHS measures prevalence and service coverage, '
   'not disease incidence, and successive rounds have changed indicators and age ranges. Conversely, programme data '
   'record cases, notifications, tests and service outputs, but under-reporting and incomplete private-sector '
   "participation are common. Neither source alone describes the district's burden.",
   'Triangulating these sources can clarify what is known, what is improving and where evidence is too weak for '
   'confident inference. We therefore described health and disease burden in Ghazipur from 2005 to 2024, covering '
   'maternal and child health, nutrition and anaemia, NCD risk factors, infectious disease case detection and '
   'health-system readiness, with expenditure and non-governmental evidence as context.']),
 ('Materials and methods',
  ['Study design and setting',
   'We conducted a descriptive, multi-source secondary analysis of aggregate data for Ghazipur district, Uttar '
   'Pradesh, without accessing individual-level records. We used the most recent data for each source and retained '
   'earlier rounds for meaningful comparisons. This was a narrative synthesis, not a systematic review or '
   'meta-analysis.',
   'Data sources',
   'NFHS data were obtained from the NFHS-3 Uttar Pradesh fact sheet (2005-06), NFHS-4 Uttar Pradesh state and '
   'Ghazipur district fact sheets (2015-16), the NFHS-5 Ghazipur district fact sheet (2019-21) and the NFHS-6 Uttar '
   'Pradesh district compendium (2023-24).{{1,3-6}} NFHS-4 surveyed 890 households, 1,223 women and 165 men in Ghazipur; '
   'NFHS-5 surveyed 966 households, 1,363 women and 203 men.{{4,5}} NFHS-3 had no district fact sheet and used '
   'different age bases (under-3 for child nutrition and anaemia; ever-married adults for some adult indicators).{{1}} '
   'We therefore used the NFHS-3 under-5 estimates re-reported in the NFHS-4 state fact sheet for stunting, wasting, '
   'severe wasting, underweight, institutional births, immunisation, modern contraceptive use and anaemia; original '
   'NFHS-3 values are shown separately in Supplementary Table S2. NFHS-6 did not report anaemia or cancer screening. '
   'Both NFHS-5 and NFHS-6 measured blood pressure and random blood glucose in adults aged 15 years and above.{{5,6}}',
   'Infectious disease data came from the National Vector Borne Disease Control Programme (NCVBDC) district malaria '
   'series (2000-2024) and 2024 annual report, and the NCVBDC national dengue table (2021-2026), which reports only '
   'state-level counts.{{7-9}} Tuberculosis (TB) notifications for 2022-2024 came from a Lok Sabha answer based on '
   'Ni-kshay; 2021-22 programme, leprosy and health-system figures came from the Population Research Centre, Institute '
   'of Economic Growth (PRC-IEG) monitoring report of the National Health Mission (NHM) Programme Implementation Plan '
   'for Ghazipur (field visit November 2022).{{10,11}} The National Health Profile 2023 supplied fluorosis and '
   'medical-college information, and National Sample Survey (NSS) rounds 75 (2017-18) and 80 (2025) supplied Uttar '
   'Pradesh health-utilisation and expenditure data.{{12-14}}',
   'Independent and contextual sources included the International Food Policy Research Institute (IFPRI) District '
   'Nutrition Profile, which provides modelled headcounts from NFHS-4 and NFHS-5, and reports from Jan Sewa '
   "Prashikshan Sansthan (JSPS) and the People's Vigilance Committee on Human Rights (PVCHR).{{15-17}} A media report "
   'of a September-October 2026 mega health camp was used only as context for unmet demand.{{18}}',
   'Data management and analysis',
   'We extracted indicators and checked them against source documents. Rates used NCVBDC district population '
   'denominators (4.272 million in 2021, 4.376 million in 2022 and 4.296 million in 2023 and 2024).{{7,8}} TB and '
   'leprosy rates are approximate because they depend on projected populations. We did not calculate confidence '
   'intervals because district fact sheets do not report them, and avoided formal tests across rounds. Changes are '
   'described as patterns, not statistically significant differences.',
   'We assessed comparability qualitatively, considering age bases, definitions, reference periods, sample size and '
   'whether a source measured prevalence, coverage, notifications or modelled burden. When NFHS-6 changed sharply and '
   'differed from the state pattern, we flagged the result for verification.',
   'Ethics statement',
   'This study analysed publicly available, de-identified aggregate data and did not involve human participants or '
   'individual records. Under the ICMR National Ethical Guidelines, institutional ethics committee review was not '
   'required for this secondary analysis.']),
 ('Results',
  ['Maternal and child health, and family planning',
   'Between the NFHS-3 state baseline and NFHS-6, institutional births rose from 20.6% to 75.3%, 88.3% and 89.1%, and '
   'full immunisation among children aged 12-23 months from 23.0% to 40.2%, 60.8% and 70.0% (Figure 1).{{1,3-6}} Four or '
   'more antenatal visits rose from 19.2% to 29.2% and 39.8%; first-trimester registration from 30.0% to 58.1% and '
   '68.0%; iron-folic acid use for 100+ days from 9.6% to 10.6% and 22.8%; and postnatal care within two days from '
   '39.1% to 71.5% and 68.2%. However, public-facility births fell from 71.1% to 59.9% between NFHS-5 and NFHS-6, '
   'caesarean births rose from 10.9% to 16.8%, and 43.1% of private-facility births were caesarean versus 7.0% of '
   'public-facility births.',
   'Any contraceptive use rose from 35.6% in NFHS-4 to 62.9% and 62.1% in NFHS-5 and NFHS-6, while unmet need fell '
   'from 20.2% to 13.4% and 11.8%. Modern use rose from 27.8% to 51.2% then fell to 37.3%; traditional use rose from '
   '11.7% to 24.8%. This NFHS-6 shift mirrors Uttar Pradesh (modern 44.5% to 33.2%; traditional 17.9% to 29.1%), '
   'suggesting a systematic instrument or classification effect rather than a district-specific behavioural '
   'change.{{5,6}}',
   'Nutrition and anaemia',
   'Stunting was 41.4% in NFHS-4, 39.3% in NFHS-5 and 22.7% in NFHS-6; wasting 17.7%, 25.7% and 9.7%; severe wasting '
   '7.6%, 13.9% and 1.1%; and underweight 31.7%, 38.3% and 18.9% (Figure 2). NFHS-5 was already worse than NFHS-4 for '
   'wasting, severe wasting and underweight; NFHS-6 then fell to half or less of NFHS-5 values. This is difficult to '
   'reconcile with the state trend: in Uttar Pradesh, NFHS-6 stunting fell from 39.7% to 31.5%, but wasting rose from '
   "17.3% to 19.2% and underweight from 32.1% to 34.5%.{{6}} Ghazipur's NFHS-6 underweight estimate (18.9%) therefore "
   'should not be accepted as a real change without verification.',
   'Anaemia remained highly prevalent: in NFHS-5, 71.6% of children aged 6-59 months and 45.7% of women aged 15-49 '
   'were anaemic, including 46.2% of non-pregnant and 29.8% of pregnant women; child anaemia rose from 68.6% and '
   "women's anaemia fell from 61.9% in NFHS-4 (Figure 2). NFHS-6 did not report anaemia. Original NFHS-3 values (85.1% "
   'of children aged 6-35 months; 50.8% of ever-married women) were higher than comparable under-5 (73.9%) and '
   "all-women (49.9%) estimates.{{1,3}} Women's underweight fell from 27.4% to 19.4% and 19.8%, while overweight or "
   'obesity rose from 13.4% to 14.3% and 25.4%.',
   'Non-communicable diseases',
   'NFHS-5 and NFHS-6 both show high cardiometabolic risk (Figure 3). High or very high '
   'random blood sugar, or diabetes treatment, rose from 8.7% to 15.2% in women and 13.3% to 18.5% in men. Elevated '
   'blood pressure or treatment rose from 14.2% to 18.1% in women and 20.3% to 27.1% in men; overweight or obesity in '
   'women rose from 14.3% to 25.4%. Tobacco use rose from 4.4% to 7.8% in women and 37.7% to 40.1% in men; alcohol use '
   'was 0.4% and 20.7% in NFHS-6 versus 0.2% and 10.5% in NFHS-5.{{5,6}} These are cross-sectional prevalence '
   'differences, not incidence.',
   'Cancer screening was very low. In NFHS-5, among women aged 30-49, 1.3% had ever had cervical cancer screening, '
   '0.1% a breast examination and 0.2% an oral cavity examination.{{5}} NFHS-4 reported 15.1%, 6.7% and 5.8% for '
   'ever-examination among women aged 15-49, but age groups and questions differ, so the rounds are not a trend.{{4}} '
   'NFHS-6 did not report screening. IFPRI modelled 177,494 stunted children, 290,495 anaemic children, 96,576 women '
   'with diabetes and 156,937 with hypertension in 2020; these are model-based, not measured, estimates.{{15}}',
   'Infectious disease burden',
   'Reported malaria peaked at 112 cases in 2015, fell to 14 in 2019 and 2 in 2020, and was 1, 0, 1 and 1 in '
   '2021-2024; the single 2024 case was imported Plasmodium vivax infection (Figure 4A). No malaria deaths were '
   'reported in 2021-2024. The annual blood examination rate rose from 0.76% in 2021 to 2.16% in 2022, 4.62% in 2023 '
   'and 6.77% in 2024 (Figure 4B), indicating expanded testing alongside near-zero case detection. Reported incidence '
   'was below 0.05 per 100,000 in each year.{{7,8}}',
   'TB notifications rose from 4,099 in 2022 to 4,867 in 2023 and 6,160 in 2024, approximately 94, 113 and 143 per '
   '100,000 (Figure 4C).{{11}} The 2021-22 NHM monitoring report recorded 3,341 notifications (3,077 public, 264 '
   'private), public and private treatment success of 87% and 81%, 111 multidrug-resistant public-sector patients, HIV '
   'status known for 3,351 of 3,460 (97%) and 1,296 patients recorded for universal drug-susceptibility testing.{{10}} '
   'As 2021-22 is a financial-year programme figure and 2022-2024 are calendar-year Ni-kshay notifications, the series '
   'is not continuous; the rise may reflect better notification and private-sector reporting as well as incidence. In '
   '2021-22, 174 new leprosy cases were detected (approximately 4.1 per 100,000), with no grade-2 disability and '
   'uninterrupted multidrug therapy; no district time series was available.{{10}}',
   'District-level dengue incidence was unavailable. Uttar Pradesh reported 29,750 cases and 29 deaths in 2021, 19,821 '
   'and 33 in 2022, 35,402 and 36 in 2023, 15,868 and 9 in 2024, 9,206 and 3 in 2025, and 206 cases with no deaths to '
   "30 April 2026.{{9}} These confirm continuing transmission but cannot estimate Ghazipur's incidence. No district "
   'HIV prevalence or incidence estimate was found; 97% HIV-status recording among TB patients is a programme '
   'indicator, not a population estimate.',
   'Health system readiness, financing and independent evidence',
   'In 2021-22, Ghazipur had 2 district hospitals, 18 CHCs (14 CHCs and 4 block PHCs), 58 PHCs, 2 Urban PHCs and 393 '
   'Sub Centres, with 1 Special Newborn Care Unit, 1 Nutritional Rehabilitation Centre, no District Early Intervention '
   'Centre, 1 operational blood bank and no operational blood storage unit (Table 1).{{10}} Against rural population '
   'norms (Sub Centre 3,000-5,000; PHC 20,000-30,000; CHC 80,000-120,000),{{19}} 393 Sub Centres, 58 PHCs and 18 CHCs '
   'for 4.3 million people indicate a substantial shortfall, although catchments, urban share and functionality vary. '
   'Only 1 of 7 planned First Referral Units was operational; 75 of 393 Sub Centres conducted more than three deliveries '
   'per month and 12 of 58 PHCs more than ten.{{10}}',
   'Human resources were acutely constrained. Vacancy rates were 100% for radiologists, 92.9% for '
   'obstetricians/gynaecologists, 78.6% for anaesthetists and surgeons, 35.7% for paediatricians, 41.6% for auxiliary '
   'nurse midwives, 41.3% for community health officers, 33.1% for pharmacists, 32.0% for staff nurses and 26.9% for '
   'medical officers. There were 98 MBBS medical officers against 134 sanctioned posts (about 2.3 per 100,000 using '
   "the 2024 projected population; the report's 2.7 used the 2011 census). None of the 32 sanctioned Rashtriya Bal "
   'Swasthya Karyakram teams was fully staffed, 10 blocks had no dedicated team and only 6 vehicles were available.{{10}}',
   'NCD screening was limited: 51,195 Community-Based Assessment Checklists were completed; 48,095 people were '
   'screened for hypertension, 48,093 for diabetes and 48,081 for oral cancer, while breast and cervical screening '
   'were not done. Screening ran through 132 Sub Centre, 38 PHC and 1 Urban PHC Health and Wellness Centres. Of Rs '
   '5,969.83 lakh NHM funds, 85.65% was utilised; the NCD pool used 56.7%, mental health 3%, and elderly-care and '
   'rabies programmes recorded no expenditure.{{10}} The National Health Profile 2023 recorded two fluoride-affected '
   'habitations and an autonomous state medical college with 100 MBBS seats and 330 attached beds.{{12}}',
   'NSS data provide state context. In 2025, Uttar Pradesh had a 15-day perceived morbidity of 8.6%, 22 '
   'hospitalisations per 1,000 persons (excluding childbirth) and a 27.2% public-sector share of hospitalised cases. '
   'Average total (medical plus non-medical) expenditure was Rs 46,172 per hospitalisation; out-of-pocket medical '
   'expenditure averaged Rs 38,879 (public Rs 12,878, private Rs 48,536).{{14}} Between 2017-18 and 2025 the public '
   'share was similar (27.1% and 27.2%) and hospitalisation remained near 22-23 per 1,000, although definitions, '
   'recall periods and prices differ.{{13,14}} Household health insurance in Ghazipur rose from 8.8% to 10.6% to '
   '32.8% across NFHS-4 to NFHS-6. Population coverage of improved sanitation and electricity, and household use of '
   'clean cooking fuel, also improved between NFHS-4 and NFHS-5 (19.8% to 64.1%, 70.5% to 91.8% and 17.0% to 39.3%; '
   'NFHS-4 values re-reported in NFHS-5).{{4,5}}',
   'Independent sources added context, not incidence. JSPS, a Bhitari-based organisation active since 1992, reported a '
   'January 2026 camp with the district health department serving over 200 people with blood pressure, diabetes and '
   "eye screening and free medicines.{{16}} PVCHR's 2019 report documented a Varanasi camp and human-rights work but "
   'no robust Ghazipur data.{{17}} A September-October 2026 mega camp reportedly served over 35,200 patients, did '
   '35,828 tests and 346 surgeries, with four specialties accounting for about 60% of visits.{{18}} These signal '
   'demand but are not surveillance data.']),
 ('Discussion',
  ['This synthesis shows a district in transition. Maternal and child service coverage and malaria control have '
   'improved, but undernutrition, anaemia, TB and cardiometabolic risk remain important, and the public health system '
   'has serious gaps in specialist staffing, child development services and NCD screening.',
   'Gains in institutional births, immunisation and antenatal care are consistent with national and state trends and '
   'expanded maternity-benefit and primary-care programmes. Yet NFHS-6 suggests a shift in where births occur: '
   'public-facility deliveries fell and caesarean births rose, mostly in private facilities. This matters for equity '
   'and cost: NSS data show much higher out-of-pocket spending for private than public hospitalisation in Uttar '
   'Pradesh, while the public share remains below the national average.{{14}} Insurance expansion may help, but '
   'coverage alone does not ensure quality public services or remove informal costs.',
   'The most important caution concerns NFHS-6. The halving of child undernutrition, severe wasting of 1.1% and the '
   'shift from modern to traditional contraception are too abrupt to read as real change; state underweight and '
   'wasting moved in the opposite direction to Ghazipur. Rises in glucose, blood pressure and alcohol use were also '
   'large, but state blood pressure fell while state glucose rose, so these too need verification rather than being '
   'read as incidence. The state contraceptive shift suggests a classification or instrument effect. Possible '
   'explanations for the other differences include sampling variability, changed anthropometric measurement or '
   'processing, and measurement or treatment differences. Unit-level NFHS-6 data with sampling errors and a '
   'measurement audit are needed. Until then, NFHS-5 is the more credible benchmark for child undernutrition and '
   'anaemia, and NFHS-6 should carry explicit caveats.',
   'The NCD findings deserve attention despite these caveats. In NFHS-6, about one in seven women and one in five men '
   'had high blood sugar, and about one in six women and one in four men elevated blood pressure. The 2021-22 NCD screening '
   'effort reached about 48,000 people for hypertension and diabetes, but breast and cervical screening were not '
   'performed and the NCD pool used 56.7% of funds. Specialist vacancies compound the problem. Task-sharing at '
   'Wellness Centres, telemedicine, mobile units and uninterrupted drug supply are realistic short-term responses; '
   'more specialists and district cancer screening are needed in the medium term.',
   'The infectious disease picture is mixed. Malaria is close to elimination, although the imported 2024 case and low '
   '2021 blood examination rate show that surveillance must be maintained. TB notifications rose by half between 2022 '
   'and 2024, encouraging for case detection but not equated with incidence. Programme data show higher public-sector '
   'treatment success than the private sector (87% vs 81%), a substantial multidrug-resistant caseload and near-complete '
   'HIV-status recording. Leprosy remains present at a low level. Dengue is the largest gap: state data confirm '
   'recurring epidemics, but district counts are absent, preventing targeted vector control. The district also lacks a '
   'District Early Intervention Centre and has one Nutritional Rehabilitation Centre.',
   'The health system is not sized for this double burden. Shortfalls in CHCs and PHCs, the near-absence of '
   'specialists, incomplete RBSK teams and reliance on one blood bank limit response capacity. The medical college '
   '(100 MBBS seats, 330 attached beds) is an asset but does not substitute for functional primary care. Incomplete '
   'use of the NCD pool (56.7%) and minimal mental health (3%) and elderly-care (nil) spending suggest that allocation '
   'alone is not the binding constraint; managerial capacity, staffing and service organisation are.',
   'This study has several limitations. It used aggregate data and could not compute confidence intervals or adjust '
   'for individual characteristics. NFHS-3 lacked a Ghazipur estimate, and NFHS-4 and NFHS-5 district samples were '
   'small. Definitions, recall periods and some age bases changed across rounds, limiting strict comparability. TB notifications, malaria '
   'cases and leprosy detections depend on testing and reporting intensity and are not true incidence. The PRC-IEG '
   'report covers 2021-22 and contains internal inconsistencies (for example, infant deaths and stillbirths differ '
   'between sections), so we used only corroborated indicators. NSS and NFHS state estimates are not district '
   'estimates, and district dengue, HIV and repeated leprosy data were unavailable. Finally, our search was targeted, '
   'not systematic; NGO and media reports were contextual.',
   'Ghazipur needs a district health intelligence system that reconciles NFHS, HMIS, Ni-kshay, IDSP, NHM and hospital '
   'data, reports uncertainty and audits quality. Priorities include completing RBSK teams, sustaining malaria and TB '
   'surveillance, adding district dengue and leprosy reporting, scaling NCD screening and filling specialist posts '
   'through recruitment, telemedicine and public-private arrangements. Research should re-analyse NFHS-6 unit-level '
   'data, validate anthropometric and biomarker measurement and evaluate whether insurance reduces out-of-pocket '
   'spending.']),
 ('Conclusion',
  ["Ghazipur's double burden is real but unevenly documented. The district has made large gains in maternal and child "
   'service coverage and nearly eliminated malaria, yet undernutrition, anaemia, TB and cardiometabolic risk remain '
   'high, and the public health system is thinly staffed and unevenly equipped. Abrupt NFHS-6 changes and missing '
   'district surveillance for dengue and other conditions are major evidence gaps. Planning should use NFHS-5 as the '
   'current benchmark for nutrition and anaemia, treat NFHS-6 cautiously, and invest in integrated surveillance and '
   'primary care.'])]

DECLARATIONS = {
    "Acknowledgments": "None.",
    "Conflicts of interest": "None declared.",
    "Funding": "None declared.",
    "Data availability": ("This study used publicly available aggregate data. The extracted data, "
                          "including all values used in the tables and figures, are provided in the "
                          "Supplementary Material."),
    "Author contributions": ("[Author 1] conceptualised the study, extracted and analysed the data and "
                             "drafted the manuscript. [Author 2] critically revised the manuscript for "
                             "scientific content. All authors approved the final version."),
    "Ethics": ("Secondary analysis of publicly available, de-identified aggregate data; institutional "
               "ethics committee review was not required."),
}

TABLE1_TITLE = ("Table 1. Public-sector health-system capacity, human resources and programme "
                "performance in Ghazipur district, 2021-22")

TABLE1_ROWS = [
    ("Infrastructure and services", [
        ("District hospitals", "2"),
        ("Community Health Centres (CHCs)", "18 (14 CHCs + 4 block PHCs)"),
        ("Primary Health Centres (PHCs)", "58"),
        ("Urban Primary Health Centres", "2"),
        ("Sub Centres", "393"),
        ("First Referral Units (planned/operational)", "7 / 1"),
        ("Special Newborn Care Units / Nutritional Rehabilitation Centres", "1 / 1"),
        ("District Early Intervention Centre", "0"),
        ("Blood bank (planned/operational)", "1 / 1"),
        ("Blood storage unit (planned/operational)", "1 / 0"),
        ("Tuberculosis units / Designated Microscopy Centres", "19 / 37"),
        ("CBNAAT / TruNat sites / drug-resistant TB centre", "2 / 4 / 1"),
    ]),
    ("Human resources (vacant posts, %)", [
        ("Radiologist", "100.0"),
        ("Obstetrician/gynaecologist", "92.9"),
        ("Anaesthetist / Surgeon", "78.6 / 78.6"),
        ("Paediatrician", "35.7"),
        ("ANM / CHO / Staff nurse", "41.6 / 41.3 / 32.0"),
        ("Pharmacist / Medical officer (MBBS)", "33.1 / 26.9"),
        ("MBBS medical officers in place (sanctioned 134)", "98"),
        ("RBSK teams: sanctioned / fully staffed / blocks without dedicated team", "32 / 0 / 10"),
        ("ASHA workers: in place / required", "3,511 / 3,623"),
    ]),
    ("NCD screening, 2021-22", [
        ("Community-Based Assessment Checklists completed", "51,195"),
        ("Screened for hypertension / diabetes / oral cancer", "48,095 / 48,093 / 48,081"),
        ("Breast or cervical cancer screening", "Not done"),
        ("Health and Wellness Centres providing screening (SC/PHC/UPHC)", "132 / 38 / 1"),
    ]),
    ("Communicable disease programme", [
        ("TB patients notified, 2021-22 (public + private)", "3,341 (3,077 + 264)"),
        ("TB treatment success, public / private", "87% / 81%"),
        ("MDR-TB patients, public / private", "111 / 0"),
        ("TB patients with known HIV status", "3,351 / 3,460 (97%)"),
        ("Eligible TB patients with UDST testing recorded", "1,296"),
        ("New leprosy cases / grade-2 disability", "174 / 0"),
        ("IDSP outbreaks investigated, 2020-21 / 2021-22", "8 / 10"),
    ]),
    ("Financing, FY 2021-22", [
        ("NHM funds available / utilised (Rs lakh)", "5,969.83 / 5,113.16 (85.65%)"),
        ("NCD programme pool utilisation", "56.7%"),
        ("National Mental Health Programme utilisation", "3%"),
        ("NPHCE / National Rabies Control Programme expenditure", "Nil recorded / Nil recorded"),
    ]),
]

TABLE1_FOOTNOTE = 'Source: PRC-IEG monitoring report of the NHM Programme Implementation Plan, Ghazipur, field visit November 2022 (reference year 2021-22).{{10}} Abbreviations: ANM, auxiliary nurse midwife; ASHA, Accredited Social Health Activist; CHO, community health officer; IDSP, Integrated Disease Surveillance Programme; MDR-TB, multidrug-resistant tuberculosis; NCD, non-communicable disease; NPHCE, National Programme for Health Care of the Elderly; RBSK, Rashtriya Bal Swasthya Karyakram; UDST, universal drug-susceptibility testing. Some indicators are from the district checklist and may not be independently verified. Rural population norms used for context: SC 3,000-5,000; PHC 20,000-30,000; CHC 80,000-120,000.{{19}}'

FIGURE_LEGENDS = ['Figure 1. Maternal and child health service coverage and family planning in Ghazipur district, NFHS-3 to NFHS-6. '
 '(A) Institutional births and full immunisation among children aged 12-23 months. (B) Current contraceptive use '
 'among currently married women aged 15-49 years. NFHS-3 values are Uttar Pradesh state estimates; NFHS-4 to '
 'NFHS-6 values are Ghazipur district estimates. Sources: NFHS-3, NFHS-4, NFHS-5 and NFHS-6 fact sheets.{{1,3-6}}',
 'Figure 2. Child undernutrition and anaemia in Ghazipur district. (A) Stunting, wasting and underweight among '
 'children under 5 years, NFHS-4 to NFHS-6. (B) Anaemia among children aged 6-59 months and women aged 15-49 '
 'years, NFHS-4 and NFHS-5. NFHS-6 did not report anaemia. Sources: NFHS-4, NFHS-5 and NFHS-6 district fact '
 'sheets.{{4-6}}',
 'Figure 3. Adult cardiometabolic and behavioural risk factors in Ghazipur district, NFHS-5 (2019-21) and NFHS-6 '
 '(2023-24). Both NFHS-5 and NFHS-6 measured biomarkers in adults aged 15 years and above. Blood sugar is random '
 'capillary glucose (high or very high, or on treatment); blood pressure is elevated (>=140/90 mm Hg, or on '
 'treatment). Sources: NFHS-5 and NFHS-6 district fact sheets.{{5,6}}',
 'Figure 4. Malaria and tuberculosis in Ghazipur district. (A) Annual reported malaria cases, 2000-2024; bars for '
 '2021-2024 are highlighted. The 2024 bar uses the full-year 2024 annual report (1 case); the district series '
 'updated to April 2024 showed 0 for 2024. (B) Annual blood examination rate, 2021-2024. (C) Tuberculosis '
 'notifications, 2021-22 to 2024. Rates use projected district population (4.30-4.38 million). The 2021-22 TB '
 'figure is a financial-year NHM reporting figure; 2022-2024 are calendar-year Ni-kshay notifications and are not '
 'strictly comparable. Sources: NCVBDC district malaria series and 2024 annual report; Lok Sabha Unstarred Question '
 '3665 (2025); PRC-IEG report.{{7,8,10,11}}']

REFERENCES = ['International Institute for Population Sciences (IIPS) and Macro International. National Family Health '
 'Survey (NFHS-3), 2005-06: Uttar Pradesh [fact sheet]. Mumbai: IIPS; 2007.',
 'Indian Council of Medical Research, Public Health Foundation of India, Institute for Health Metrics and '
 "Evaluation. India: Health of the Nation's States - The India State-Level Disease Burden Initiative. New "
 'Delhi: ICMR; 2017.',
 'International Institute for Population Sciences (IIPS). National Family Health Survey (NFHS-4), 2015-16: '
 'Uttar Pradesh state fact sheet. Mumbai: IIPS; 2017. Available from: '
 'https://rchiips.org/nfhs/pdf/NFHS4/UP_FactSheet.pdf',
 'International Institute for Population Sciences (IIPS). National Family Health Survey (NFHS-4), 2015-16: '
 'District Fact Sheet Ghazipur, Uttar Pradesh. Mumbai: IIPS; 2017. Available from: '
 'https://rchiips.org/nfhs/NFHS-4Reports/UttarPradesh/Ghazipur.pdf',
 'International Institute for Population Sciences (IIPS) and ICF. National Family Health Survey (NFHS-5), '
 '2019-21: District Fact Sheet Ghazipur, Uttar Pradesh. Mumbai: IIPS; 2021. Available from: '
 'https://rchiips.org/nfhs/NFHS-5_FCTS/UP/Ghazipur.pdf',
 'International Institute for Population Sciences (IIPS) and ICF. National Family Health Survey (NFHS-6), '
 '2023-24: Uttar Pradesh district compendium. Mumbai: IIPS; 2026. Available from: '
 'https://nhm.gov.in/New-Update-2025-26/NFHS-6-factsheet.pdf',
 'Directorate of National Vector Borne Disease Control Programme. District-wise malaria cases, 2000-2024 (till '
 'April) [Internet]. Delhi: NVBDCP; 2024 [cited 2026 Dec 29]. Available from: https://ncvbdc.mohfw.gov.in/',
 'Directorate of National Vector Borne Disease Control Programme. Districtwise Annual Report 2024 [Internet]. '
 'Delhi: NVBDCP; 2025 [cited 2026 Dec 29]. Available from: https://ncvbdc.mohfw.gov.in/',
 'Directorate of National Vector Borne Disease Control Programme. Dengue cases and deaths in the country, '
 '2021-2026 (till 30 April 2026) [Internet]. Delhi: NVBDCP; 2026 [cited 2026 Dec 29]. Available from: '
 'https://ncvbdc.mohfw.gov.in/',
 'Population Research Centre, Institute of Economic Growth. Monitoring of National Health Mission Programme '
 'Implementation Plan, District Ghazipur, Uttar Pradesh, 2021-22. New Delhi: IEG; November 2022. Available '
 'from: https://iegindia.org/wp-content/uploads/2026/04/Ghazipur.pdf',
 'Lok Sabha, Ministry of Health and Family Welfare, Government of India. Unstarred Question No. 3665: cases of '
 'TB in Uttar Pradesh, answered 21 March 2025 [Internet]. New Delhi: Lok Sabha; 2025 [cited 2026 Dec 29]. '
 'Available from: https://sansad.in/getFile/loksabhaquestions/annex/184/AU3665_XF1Oeo.pdf?source=pqals',
 'Central Bureau of Health Intelligence, Ministry of Health and Family Welfare. National Health Profile 2023. '
 'New Delhi: CBHI; 2023.',
 'Ministry of Statistics and Programme Implementation. Key Indicators of Social Consumption in India: Health, '
 'NSS 75th Round (July 2017-June 2018), Report No. 586. New Delhi: MoSPI; 2019.',
 'Ministry of Statistics and Programme Implementation. Household Social Consumption: Health, NSS 80th Round '
 '(January-December 2025), Report No. 596. New Delhi: MoSPI; 2026.',
 'Singh N, Nguyen PH, Pant A, Christopher A, Jangid M, Singh SK, et al. District Nutrition Profile: Ghazipur, '
 'Uttar Pradesh. New Delhi: International Food Policy Research Institute; 2022.',
 'Jan Sewa Prashikshan Sansthan. Free health camp serves 200 villagers [Internet]. Bhitari, Ghazipur: JSPS; '
 '2026 [cited 2026 Dec 29]. Available from: '
 'https://jspsindia.org.in/news-detail.php?slug=free-health-camp-serves-200-villagers',
 "People's Vigilance Committee on Human Rights. Annual Report 2019. Varanasi: PVCHR; 2019.",
 'Tribune India. Six-day free mega health camp brings doctors from across India to Ghazipur, serving over '
 '35,200 patients and completing 346 surgeries [Internet]. 2026 [cited 2026 Dec 29]. Available from: '
 'https://www.tribuneindia.com/news/free-healthcare/six-day-free-mega-health-camp-brings-doctors-from-across-india-to-ghazipur-serving-over-35200-patients-and-completing-346-surgeries',
 'Ministry of Health and Family Welfare, Government of India. Rural Health Statistics 2021-22 [Internet]. New '
 'Delhi: MoHFW; 2022 [cited 2026 Dec 29]. Available from: https://hmis.mohfw.gov.in/downloadfile?filepath=publications/Rural-Health-Statistics/RHS%202021-22.pdf']
