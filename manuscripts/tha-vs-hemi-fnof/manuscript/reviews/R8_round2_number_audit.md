# R8 round-2 number audit: THA versus bipolar hemiarthroplasty (55 to 70 years)

Scope: every number describing this study in `manuscript/out/manuscript.md` (Abstract, Methods, Results, first Discussion paragraph, Discussion sentences with this study's own numbers, Conclusion, Tables 1 to 3 with footnotes). Truth sources: `raw_materials/experimental_log.md` (counts, means, bands, p-values as logged) and `analysis/results.md` (p-values, 95% CIs, standardised differences, SD bound). Arithmetic recomputed in Python (percentages, differences, band sums, standardised differences for Table 1). Numbers from other papers (sentences ending in a bracketed citation) and `**[AQn]**` markers are excluded.

Convention: one row per number or claim. A table row (Tables 1 to 3) covers all the cells on that line.

## Mismatches and no-source rows

| # | Location (section / table + short quote) | Value in manuscript | Value in data sheet or recomputed | Status | Note |
|---|---|---|---|---|---|
| NS1 | Methods, Statistical analysis: "values above 0.2 were taken to indicate imbalance" | 0.2 | Not in the data sheet or in `analysis/results.md`; `analysis/stats.py` does not record a threshold | NO SOURCE | Analysis threshold, not a study count. Confirm it was the rule applied when Table 1 was read. |
| NS2 | Methods, Statistical analysis: "Analyses were performed with Python 3.11 and SciPy 1.17" | 3.11; 1.17 | Not in the data sheet. `analysis/stats.py` imports `scipy.stats` but records no version | NO SOURCE | Software versions. Confirm against the environment that produced `analysis/results.md`. |
| NS3 | Abstract, "Level of evidence: II (prospective comparative study)" | II | Data sheet gives the design as a prospective comparative study, non-randomised, with no level stated | NO SOURCE | Classification, not a count. Confirm the level the target journal requires. |

No MISMATCH rows were found. Every count, percentage, mean, difference, p-value, CI, standardised difference and band count that the manuscript states agrees with the data sheet or with `analysis/results.md` to the stated rounding.

## All other rows

| # | Location (section / table + short quote) | Value in manuscript | Value in data sheet or recomputed | Status | Note |
|---|---|---|---|---|---|
| A1 | Abstract, Methods: "42 patients aged 55 to 70 years" | 42; 55–70 | 42; 55–70 | OK | |
| A2 | Abstract, Methods: "uncemented THA (n = 21) or cemented bipolar HA (n = 21)" | 21 and 21 | 21 and 21 | OK | |
| A3 | Abstract, Results: "38% vs 76%; p = 0.028" (comorbidity) | 38%, 76%, 0.028 | 8/21 = 38.1%; 16/21 = 76.2%; p 0.028 | OK | |
| A4 | Abstract, Results: "71% vs 38%; p = 0.062" (high activity) | 71%, 38%, 0.062 | 15/21 = 71.4%; 8/21 = 38.1%; p 0.062 | OK | |
| A5 | Abstract, Results: "82.3 after THA and 77.8 after HA, a difference of 4.5 points" | 82.3; 77.8; 4.5 | 82.3; 77.8; 82.3 − 77.8 = 4.5 | OK | |
| A6 | Abstract, Results: "widest 95% CI ... 2.5 to 6.5" | 2.5 to 6.5 | Widest Welch CI 2.5 to 6.5 (`results.md`) | OK | |
| A7 | Abstract, Results: "THA took longer (83 vs 69 minutes)" | 83; 69 | 83; 69; p < 0.001 | OK | |
| A8 | Abstract, Results: "(396 vs 305 mL) (both p < 0.001)" | 396; 305; p < 0.001 | 396; 305; p 6.8e-05 | OK | |
| A9 | Abstract, Results: "One HA dislocated" | 1 | 1/21 HA | OK | |
| A10 | Abstract, Results: "Limb lengthening of 1 cm or more ... one THA and three HA" | 1; 3 | THA 2 cm = 1; HA 0.5, 1.5, 2, 2.5 cm, so ≥1 cm = 3 | OK | |
| A11 | Abstract, Results: "No deep infection or re-operation was recorded" | 0; 0 | Surgical-site infection 0/0; revision 0/0 | OK | The data sheet and `results.md` count "surgical-site infection" (`results.md`: "superficial or deep"). "Deep" is narrower than the source label. Zero either way. Consider matching the label. |
| A12 | Abstract, Conclusion: "smaller than the 10-point threshold used in a trial" | 10 | Another study's threshold (cited as [3] in the Discussion); not a count from this study | OK | Not this study's number. Consistent with the Discussion (4.5 < 10). |
| M1 | Methods, Study design: "between September 2023 and January 2026" | Sept 2023 to Jan 2026 | Same in data sheet Methods ("September 2023 to January 2026") | OK | FLAG (not a transcription error). The data sheet marks this as a critical author query. Enrolment starts in Sept 2023, but the protocol is dated 26-07-2024, the approval meeting 24-09-2024 and the approval letter 13-08-2025. Enrolment appears to precede approval. The data sheet's Introduction gives Nov 2023 to Dec 2025, a second version. Resolve with AQ1 before submission. |
| M2 | Methods, Study design: "protocol No. 1214/24; approval No. GMCS/STU/RRC-1/Approval/18465/25" | 1214/24; 18465/25 | Protocol No. 1214/24; letter No. GMCS/STU/RRC-1/Approval/18465/25 | OK | |
| M3 | Methods, Participants: "42 patients: 21 treated with THA and 21 with bipolar HA" | 42; 21; 21 | 42; 21; 21 | OK | |
| M4 | Methods, Participants: "aged 55 to 70 years" | 55–70 | 55–70 | OK | |
| M5 | Methods, Surgical technique: "spinal anaesthesia in 40 patients and general anaesthesia in two" | 40; 2 | Spinal 40/42; general 2/42 | OK | |
| M6 | Methods, Surgical technique: "Cefoperazone–sulbactam 1 g" | 1 g | 1 g (log: "1gm") | OK | |
| M7 | Methods, Pre-operative: "Skin traction of 2 to 5 kg" | 2–5 kg | 2–5 kg | OK | |
| M8 | Methods, Pre-operative: "Asia-Pacific categories" (BMI) | Categories (no numbers in text) | Log: "Asian-Indian cut-offs" | OK | Numbers match (see T1-11 and T1-14). Label differs; the log calls them Asian-Indian cut-offs. Choose the label and cite it. |
| M9 | Methods, Post-operative: "ceftriaxone–sulbactam 1.5 g twice daily for five to seven days" | 1.5 g; 5–7 days | 1.5 g twice daily, 5–7 days | OK | |
| M10 | Methods, Post-operative: "with amikacin for up to five days" | 5 days | Up to 5 days (log: amikacin 500 mg) | OK | The amikacin dose is in the log but not in the manuscript. Not a mismatch. |
| M11 | Methods, Post-operative: "until suture removal at two weeks" | 2 weeks | Suture removal at 2 weeks | OK | |
| M12 | Methods, Post-operative: "enoxaparin 60 mg ... from the first post-operative day until discharge, at about day five" | 60 mg; day 1; day 5 | 0.6 mL (60 mg) daily from day 1 until discharge; discharge about day 5 | OK | |
| M13 | Methods, Post-operative: "deferred for three weeks" | 3 weeks | Delayed 3 weeks | OK | |
| M14 | Methods, Outcome measures: "two weeks, one month, three months and six months" | 2 wk, 1, 3, 6 months | 2 wk, 1, 3, 6 months | OK | |
| M15 | Methods, Outcome measures: "70 or less was poor, 71 to 80 fair, 81 to 90 good and 91 to 100 excellent" | ≤70; 71–80; 81–90; 91–100 | Annexure version: <70, 71–80, 81–90, 91–100 | OK | The Results version of the thesis differs (fair 71–79, good 80–89, excellent 90–100). The manuscript follows the Annexure, which matches the bands. |
| M16 | Methods, Outcome measures: "conventional grading (80 to 89 good)" | 80–89 | 80–89 is the thesis Results version | OK | Band numbers match the data sheet. The word "conventional" is not sourced in the data sheet. |
| M17 | Methods, Outcome measures: "Scores were tabulated in five-point bands" | 5-point | Bands <71, 71–75, 76–80, 81–85 | OK | |
| M18 | Methods, Outcome measures: "Katz index ... at six months" | 6 months | 6 months | OK | |
| M21 | Methods, Statistical analysis: "Newcombe 95% confidence intervals" | 95% | 95% (`results.md`) | OK | |
| R1 | Results, Baseline: "Forty-two patients were analysed, 21 in each group" | 42; 21 | 42; 21 and 21 | OK | |
| R2 | Results, Baseline: "mean age was 65.2 years (range 55 to 70)" | 65.2; 55–70 | Mean 65.2 (range 55–70) | OK | |
| R3 | Results, Baseline: "28 patients (67%) were aged 65 to 70 years" | 28; 67% | 28/42 = 66.7% → 67% | OK | |
| R4 | Results, Baseline: "Twenty-four patients (57%) were women" | 24; 57% | 24/42 = 57.1% | OK | |
| R5 | Results, Baseline: "low-energy fall in 41 patients (98%)" | 41; 98% | THA 20 + HA 21 = 41; 41/42 = 97.6% → 98% | OK | |
| R6 | Results, Baseline: "37 fractures (88%) were displaced (Garden III or IV)" | 37; 88% | THA 18 + HA 19 = 37; 37/42 = 88.1% | OK | |
| R7 | Results, Baseline: "more women (67% vs 48%)" | 67%; 48% | 14/21 = 66.7%; 10/21 = 47.6% | OK | |
| R8 | Results, Baseline: "8 of 21 THA patients (38%) and 16 of 21 HA patients (76%; p = 0.028)" | 8; 16; 38%; 76%; 0.028 | 8; 16; 38.1%; 76.2%; p 0.028 | OK | |
| R9 | Results, Baseline: "15 THA patients (71%) and 8 HA patients (38%; p = 0.062)" | 15; 8; 71%; 38%; 0.062 | 15; 8; 71.4%; 38.1%; p 0.062 | OK | |
| R10 | Results, Baseline: "BMI categories ... (p = 0.044)" | p 0.044 | Fisher–Freeman–Halton p 0.044 | OK | |
| R11 | Results, Baseline: "a BMI of 25 kg/m² or more ... (52% vs 57%)" | 52%; 57% | THA obese I 10 + II 1 = 11 (52.4%); HA 8 + 4 = 12 (57.1%) | OK | |
| R12 | Results, Operative: "83 minutes (range 65 to 101) for THA and 69 minutes (range 52 to 85) for HA (p < 0.001)" | 83; 65–101; 69; 52–85; <0.001 | 83 (65–101); 69 (52–85); p 0.00018 | OK | |
| R13 | Results, Operative: "396 mL for THA and 305 mL for HA (p < 0.001)" | 396; 305; <0.001 | 396; 305; p 6.8e-05 | OK | |
| R14 | Results, Functional: "At six months it was 82.3 after THA and 77.8 after HA, a difference of 4.5 points" | 82.3; 77.8; 4.5 | 82.3; 77.8; 4.5 | OK | |
| R15 | Results, Functional: "the 95% CI for the difference is 2.5 to 6.5 points" | 2.5 to 6.5 | 2.5 to 6.5 (`results.md`) | OK | |
| R16 | Results, Functional: "distribution of score bands differed ... (p < 0.001)" | p < 0.001 | Six-month band p 6.8e-07 | OK | |
| R17 | Results, Functional: "difference in means was 4.1 points at two weeks, 4.3 points at one month and 3.6 points at three months" | 4.1; 4.3; 3.6 | 76.5−72.4 = 4.1; 78.6−74.3 = 4.3; 80.1−76.5 = 3.6 | OK | |
| R18 | Results, Functional: "p values for the band distributions were < 0.001, 0.048 and 0.073" | <0.001; 0.048; 0.073 | Exact p: <0.001; 0.048; 0.073 | OK | |
| R19 | Results, Functional: "mean score rose by 5.8 points after THA and 5.4 points after HA" | 5.8; 5.4 | 82.3−76.5 = 5.8; 77.8−72.4 = 5.4 | OK | |
| R20 | Results, Functional: "20 of 21 THA patients (95%) and 4 of 21 HA patients (19%) had a good result, an HHS of 81 or more" | 20; 95%; 4; 19% | 20/21 = 95.2%; 4/21 = 19.0%; band 81–85 | OK | |
| R21 | Results, Functional: "difference was 76 percentage points (95% CI 49 to 88; p < 0.001)" | 76; 49; 88; <0.001 | 76.2 (48.6 to 88.2); p 7.2e-07 | OK | |
| R22 | Results, Functional: "all 21 THA patients and 19 of 21 HA patients (90%) were Katz index A ... two HA patients were index B (p = 0.49)" | 21; 19; 90%; 2; 0.49 | THA A 21/21; HA A 19/21 (90.5%); HA B 2; p 0.49 | OK | |
| R23 | Results, Complications: "One HA patient had a dislocation" | 1 | 1/21 HA | OK | |
| R24 | Results, Complications: "none after THA (difference −5 percentage points; 95% CI −23 to 11)" | 0; −5; −23 to 11 | 0/21 THA; −4.8 (−22.7 to 11.2) | OK | |
| R25 | Results, Complications: "one THA patient (2 cm) and four HA patients (0.5 to 2.5 cm) (difference −14 percentage points; 95% CI −36 to 7)" | 1 (2 cm); 4 (0.5–2.5 cm); −14; −36 to 7 | THA 2 cm = 1; HA 0.5, 1.5, 2, 2.5 = 4; −14.3 (−35.6 to 6.9) | OK | |
| R26 | Results, Complications: "Lengthening was 1 cm or more in one THA and three HA patients" | 1; 3 | THA 1; HA 1.5, 2, 2.5 cm = 3 | OK | |
| R27 | Results, Complications: "serous wound discharge on the third day" | 1 patient; day 3 | 1 patient, day 3 | OK | Group not stated in the log (AQ9). |
| R28 | Results, Complications: "no deep surgical-site infection, stem loosening or re-operation ... either group ... no acetabular erosion in the HA group" | 0; 0; 0; 0 | SSI 0/0; stem loosening 0/0; revision 0/0; acetabular erosion HA 0 | OK | See A11 on "deep". |
| D1 | Discussion, para 1: "Harris Hip Score was higher ... by 4.5 points at six months" | 4.5 | 4.5 | OK | |
| D2 | Discussion, para 1: "THA took 14 minutes longer" | 14 | 83 − 69 = 14 | OK | |
| D3 | Discussion, para 1: "about 90 mL more blood loss" | about 90 | 396 − 305 = 91 | OK | Rounded to "about 90". Consistent with the Conclusion. |
| D4 | Discussion, Clinical importance: "A difference of 4.5 points" | 4.5 | 4.5 | OK | |
| D5 | Discussion, Clinical importance: "upper limit of its widest plausible confidence interval is 6.5 points" | 6.5 | 6.5 | OK | |
| D6 | Discussion, Clinical importance: "95% against 19%" | 95%; 19% | 95.2%; 19.0% | OK | |
| D7 | Discussion, Alternative explanations: "already 4.1 points at two weeks ... 5.8 and 5.4 points" | 4.1; 5.8; 5.4 | 4.1; 5.8; 5.4 | OK | |
| D8 | Discussion, Safety: "exact two-sided 95% confidence interval for zero events in 21 patients extends to 16%" | 16% | 16.1% (`results.md`) | OK | |
| D9 | Discussion, Safety: "No THA dislocated" | 0 | 0/21 | OK | |
| D10 | Discussion, Implications: "scores 4.5 points lower" | 4.5 | 4.5 | OK | |
| D11 | Discussion, Implications: "21 patients in each group cannot exclude them" | 21 | 21 per group | OK | |
| D12 | Limitations: "Two-thirds of patients were aged 65 to 70 years" | two-thirds | 28/42 = 66.7% | OK | |
| D13 | Limitations: "Antibiotic prophylaxis lasted about two weeks and enoxaparin only until discharge" | about 2 weeks; until discharge | Oral antibiotics until suture removal at 2 weeks; enoxaparin daily until discharge | OK | Inferred from the log. The log does not say "prophylaxis" ends at suture removal, so the wording is an inference. |
| C1 | Conclusion: "patients aged 55 to 70 years" | 55–70 | 55–70 | OK | |
| C2 | Conclusion: "Harris Hip Score 4.5 points higher at six months" | 4.5 | 4.5 | OK | |
| C3 | Conclusion: "14 minutes more operating time and about 90 mL more blood loss" | 14; about 90 | 14; 91 | OK | |
| C4 | Conclusion: "smaller than the 10-point threshold used in a trial" | 10 | Another study's threshold (see A12) | OK | Not this study's number. |
| T1-1 | Table 1, Female sex: 14 (67) \| 10 (48) \| 0.39 \| 0.35 | 67; 48; 0.39; 0.35 | 66.7; 47.6; SMD 0.39 (`results.md`); p 0.35 | OK | SMD shown unsigned. `results.md` signs it THA − HA. |
| T1-2 | Table 1, Low SES: 17 (81) \| 19 (90) \| 0.27 \| 0.66 | 81; 90; 0.27; 0.66 | 81.0; 90.5 (rounds to 90); SMD 0.27; p 0.66 | OK | Unsigned, as above. |
| T1-3 | Table 1, Low-energy fall: 20 (95) \| 21 (100) \| 0.32 \| 1.00 | 95; 100; 0.32; 1.00 | 95.2; 100; SMD 0.32; p 1.0 | OK | |
| T1-4 | Table 1, Any systemic comorbidity: 8 (38) \| 16 (76) \| 0.83 \| 0.028 | 38; 76; 0.83; 0.028 | 38.1; 76.2; SMD 0.83; p 0.028 | OK | |
| T1-5 | Table 1, Hypertension: 6 (29) \| 13 (62) \| 0.71 \| 0.062 | 29; 62; 0.71; 0.062 | 28.6; 61.9; SMD 0.71; p 0.062 | OK | |
| T1-6 | Table 1, Diabetes: 3 (14) \| 8 (38) \| 0.56 \| 0.16 | 14; 38; 0.56; 0.16 | 14.3; 38.1; SMD 0.56; p 0.16 | OK | |
| T1-7 | Table 1, Walking without support: 20 (95) \| 16 (76) \| 0.57 \| 0.18 | 95; 76; 0.57; 0.18 | 95.2; 76.2; SMD 0.57; p 0.18 | OK | |
| T1-8 | Table 1, High pre-injury activity: 15 (71) \| 8 (38) \| 0.71 \| 0.062 | 71; 38; 0.71; 0.062 | 71.4; 38.1; SMD 0.71; p 0.062 | OK | |
| T1-9 | Table 1, Intact cognition: 20 (95) \| 16 (76) \| 0.57 \| 0.18 | 95; 76; 0.57; 0.18 | 95.2; 76.2; SMD 0.57; p 0.18 | OK | |
| T1-10 | Table 1, Displaced fracture: 18 (86) \| 19 (90) \| 0.15 \| 1.00 | 86; 90; 0.15; 1.00 | 85.7; 90.5; SMD 0.15; p 1.0 | OK | |
| T1-11 | Table 1, BMI: 8 / 2 / 10 / 1 \| 2 / 7 / 8 / 4 \| p 0.044 | Counts; p 0.044 | Counts match the log (each column sums to 21); p 0.044 | OK | Counts only. The BMI ≥25 percentages (52%, 57%) are in the Results text (R11). |
| T1-12 | Table 1, Occupation: 6 / 9 / 5 / 1 \| 13 / 7 / 1 / 0 \| p 0.069 | Counts; p 0.069 | Counts match the log (each column sums to 21); p 0.069 | OK | |
| T1-13 | Table 1 footnote ‡: "mild (one THA, four HA) or moderate (one HA) impairment" | 1; 4; 1 | THA mild 1, moderate 0; HA mild 4, moderate 1 | OK | |
| T1-14 | Table 1 footnote §: "normal 18.5–22.9, overweight 23.0–24.9, obese I 25.0–29.9, obese II 30 or more" | Cut-offs | Log: 18.5–22.9; 23–24.9; 25–29.9; ≥30 | OK | Values match. Label differs (see M8). |
| T2-1 | Table 2, Operative time, mean (range): 83 (65–101) \| 69 (52–85) \| <0.001 | 83; 65–101; 69; 52–85; <0.001 | 83 (65–101); 69 (52–85); p 0.00018 | OK | |
| T2-2 | Table 2, Operative time bands: 0 / 7 / 10 / 4 \| 4 / 14 / 3 / 0 | Counts | Counts match; each column sums to 21 | OK | |
| T2-3 | Table 2, Blood loss, mean (maximum): 396 (730) \| 305 (550) \| <0.001 | 396; 730; 305; 550 | 396 (max 730); 305 (max 550); p 6.8e-05 | OK | |
| T2-4 | Table 2, Blood loss bands: 1 / 16 / 4 \| 13 / 7 / 1 | Counts | Log bands: over 400 mL = 2+0+1+1 = 4 (THA) and 0+1+0+0 = 1 (HA); each column sums to 21 | OK | Grouped from the log's 100 mL bands. |
| T2-5 | Table 2, Dislocation: 0 \| 1 (5) \| 1.00 | 0; 1; 5%; 1.00 | 0/21; 1/21 = 4.8%; p 1.00 | OK | |
| T2-6 | Table 2, Limb-length discrepancy: 1 (5) \| 4 (19) \| 0.34 | 1; 5%; 4; 19%; 0.34 | 1/21 = 4.8%; 4/21 = 19.0%; p 0.34 | OK | |
| T2-7 | Table 2, Deep surgical-site infection: 0 \| 0 | 0; 0 | SSI 0/21 and 0/21 | OK | Label says "deep" (see A11). |
| T2-8 | Table 2, Stem loosening: 0 \| 0 | 0; 0 | 0; 0 | OK | |
| T2-9 | Table 2, Acetabular erosion: – \| 0 | 0 (HA) | 0 (HA); THA not applicable | OK | |
| T2-10 | Table 2, Re-operation: 0 \| 0 | 0; 0 | 0; 0 | OK | |
| T2-11 | Table 2 footnote: "One further patient had wound discharge treated with antibiotics" | 1 | 1 patient (group not stated) | OK | Group is open (AQ9). |
| T3-1 | Table 3, 2 weeks: 76.5 \| 72.4 \| 4.1 \| 0/5/16/0 \| 2/16/3/0 \| <0.001 | 76.5; 72.4; 4.1; bands; <0.001 | Means and difference match; bands sum to 21 per group; exact p <0.001 | OK | |
| T3-2 | Table 3, 1 month: 78.6 \| 74.3 \| 4.3 \| 0/6/14/1 \| 1/12/7/1 \| 0.048 | 78.6; 74.3; 4.3; bands; 0.048 | Means and difference match; bands sum to 21; exact p 0.048 | OK | |
| T3-3 | Table 3, 3 months: 80.1 \| 76.5 \| 3.6 \| 0/3/11/7 \| 0/3/17/1 \| 0.073 | 80.1; 76.5; 3.6; bands; 0.073 | Means and difference match; bands sum to 21; exact p 0.073 | OK | |
| T3-4 | Table 3, 6 months: 82.3 \| 77.8 \| 4.5 \| 0/0/1/20 \| 0/1/16/4 \| <0.001 | 82.3; 77.8; 4.5; bands; <0.001 | Means and difference match; bands sum to 21; exact p 6.8e-07 | OK | |

## Summary

- N checked: 108 rows (3 NO SOURCE, 105 OK, 0 MISMATCH). Each row is one number or one claim; table rows cover every cell on that line.
- M mismatches: 0.
- Flags for the authors (not transcription errors): M1 (study start date precedes the ethics approval dates in the log; the log marks this a critical query); A11, T2-7 and R28 (the word "deep" for surgical-site infection; the log and `results.md` count all SSI); M8 (label "Asia-Pacific" versus the log's "Asian-Indian" cut-offs; numbers match).
- Word counts (computed from the manuscript with a Python script; square-bracket citations and `**[AQn]**` markers removed; headings excluded from the main text):
  - Abstract, Background to Conclusion: 290 words including the bold labels; 286 excluding them. Level of evidence line excluded.
  - Main text, Introduction heading to the end of the Conclusion paragraph: 2,929 words (headings, tables, figure legends, references and Declarations excluded).
