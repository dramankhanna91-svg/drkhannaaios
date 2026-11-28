# R13 patient-level number audit

Manuscript: `manuscript/out/manuscript.md`. Truth: `analysis/results_patient_level.md` (and `.json` for detail). Checked against rounding rules in the audit brief.

## MISMATCH and NO SOURCE rows

| Location | Value in manuscript | Value in statistics output or recomputed | OK / MISMATCH / NO SOURCE | Note |
|---|---|---|---|---|
| Table 2, "Stem loosening, n" | THA 0, HA 0 | Not in `results_patient_level.md` or `.json` | NO SOURCE | No stem-loosening variable in the output. Either add the variable to `patient_level.py` or remove the row. |
| Table 2, "Re-operation, n" | THA 0, HA 0 | Not in the output | NO SOURCE | No re-operation variable in the output. |
| Table 2, "Acetabular erosion, n" | THA –, HA 0 | Not in the output | NO SOURCE | No acetabular-erosion variable in the output. |
| Results, Complications: "no deep surgical-site infection, stem loosening or re-operation was recorded in either group, and no acetabular erosion in the HA group" | Zero events for stem loosening, re-operation, acetabular erosion | Only "Infection" (0 vs 0, coded clean) is in the output | NO SOURCE | Same gap as the three Table 2 rows. Deep infection is OK (see row C4). |
| Abstract, Results: "No deep infection or re-operation was recorded" | Re-operation 0 | Not in the output | NO SOURCE | Same gap as the Table 2 re-operation row. |
| Results, Complications: "One patient had serous wound discharge on the third day" | 1 patient, day 3 | Not in the output (the infection variable is coded clean/not clean, and serous discharge is not separately coded) | NO SOURCE | The count and day cannot be traced. Add a variable or a source note. |

## All checks

| # | Location | Value in manuscript | Value in statistics output or recomputed | OK / MISMATCH / NO SOURCE | Note |
|---|---|---|---|---|---|
| A1 | Abstract, Methods: "42 patients ... THA (n = 21) or cemented HA (n = 21; 20 bipolar, one unipolar)" | 42; 21; 21; 20; 1 | 42 (21/21); Implants HA Bipolar 20, Unipolar 1 | OK | |
| A2 | Abstract: "comorbidity (38% vs 76%; p = 0.028)" | 38%, 76%, 0.028 | 8/21 = 38.1%; 16/21 = 76.2%; p 0.028 | OK | |
| A3 | Abstract: "highly active ... (71% vs 38%; p = 0.062)" | 71%, 38%, 0.062 | 15/21 = 71.4%; 8/21 = 38.1%; p 0.062 | OK | |
| A4 | Abstract: "Mean HHS at six months 82.5 (SD 1.7) after THA" | 82.5 (1.7) | 82.48 (1.69) | OK | |
| A5 | Abstract: "78.6 (SD 2.6) after HA" | 78.6 (2.6) | 78.57 (2.60) | OK | |
| A6 | Abstract: "3.9 points (95% CI 2.5 to 5.3; p < 0.001)" | 3.9; 2.5; 5.3; <0.001 | 3.9 (2.53 to 5.28); p 1.7e-06 | OK | |
| A7 | Abstract: "After adjustment ... 3.2 points (95% CI 1.7 to 4.7)" | 3.2 (1.7 to 4.7) | 3.22 (1.74 to 4.7) | OK | |
| A8 | Abstract: "already 3.6 points at two weeks" | 3.6 | 3.57 | OK | |
| A9 | Abstract: "THA took 13 minutes longer (95% CI 7 to 18)" | 13; 7 to 18 | 12.86 (7.43 to 18.29) | OK | |
| A10 | Abstract: "73 mL more blood loss (95% CI 16 to 130)" | 73; 16 to 130 | 73.1 (15.98 to 130.21) | OK | |
| A11 | Abstract: "One HA dislocated" | 1 | Dislocation HA 1 | OK | |
| R1 | Results, Baseline: "mean age was 65.2 years (SD 5.0; range 55 to 70)" | 65.2; 5.0; 55 to 70 | 65.19 (4.98); range 55-70 | OK | |
| R2 | Results: "28 patients (67%) were aged 65 to 70 years" | 28; 67% | 28/42 = 66.7% | OK | |
| R3 | Results: "Twenty-four patients (57%) were women" | 24; 57% | 14 + 10 = 24; 24/42 = 57.1% | OK | |
| R4 | Results: "low-energy fall in 41 patients (98%)" | 41; 98% | 20 + 21 = 41; 97.6% | OK | |
| R5 | Results: "37 fractures (88%) were displaced" | 37; 88% | 18 + 19 = 37; 88.1% | OK | |
| R6 | Results: "more women (67% vs 48%)" | 67%; 48% | 14/21 = 66.7%; 10/21 = 47.6% | OK | |
| R7 | Results: "8 of 21 THA (38%) and 16 of 21 HA (76%; p = 0.028)" | 8; 16; 38%; 76%; 0.028 | 8; 16; p 0.028 | OK | |
| R8 | Results: "15 THA patients (71%) and 8 HA patients (38%; p = 0.062)" | 15; 8; 71%; 38%; 0.062 | 15; 8; p 0.062 | OK | |
| R9 | Results: "intact in 20 THA (95%) and 15 HA (71%; p = 0.093)" | 20; 15; 95%; 71%; 0.093 | 20 (95.2%); 15 (71.4%); p 0.093 | OK | |
| R10 | Results: "four HA patients had moderate impairment" | 4 | Cognition Moderate HA 4 | OK | |
| O1 | Results, Operative: "81.4 minutes (SD 9.2) for THA and 68.6 minutes (SD 8.1) for HA" | 81.4 (9.2); 68.6 (8.1) | 81.43 (9.23); 68.57 (8.13) | OK | |
| O2 | Results: "difference of 12.9 minutes (95% CI 7.4 to 18.3; p < 0.001)" | 12.9; 7.4; 18.3; <0.001 | 12.86 (7.43 to 18.29); p 2.4e-05 | OK | |
| O3 | Results: "374 mL (SD 113) for THA and 300 mL (SD 61) for HA" | 374 (113); 300 (61) | 373.57 (112.64); 300.48 (61.48) | OK | |
| O4 | Results: "difference of 73 mL (95% CI 16 to 130; p = 0.014)" | 73; 16; 130; 0.014 | 73.1 (15.98 to 130.21); p 0.014 | OK | |
| O5 | Results: "medians were 330 mL and 290 mL (p < 0.001)" | 330; 290; <0.001 | Median 330 and 290; Mann-Whitney p 6.1e-05 | OK | |
| F1 | Results, Functional: "higher in the THA group at every visit" | Direction | Diff positive at 2 wk, 1 mo, 3 mo, 6 mo | OK | |
| F2 | Results: "difference was 3.6 points at two weeks, 3.8 at one month and 4.0 at three months" | 3.6; 3.8; 4.0 | 3.57; 3.76; 4.00 | OK | |
| F3 | Results: "adjustment ... 3.2 points (95% CI 1.7 to 4.7; p < 0.001)" | 3.2; 1.7; 4.7; <0.001 | 3.22 (1.74 to 4.7); p 1.9e-05 | OK | |
| F4 | Results: "rose by 5.9 points (SD 1.1) after THA and 5.6 points (SD 1.0) after HA" | 5.9 (1.1); 5.6 (1.0) | 5.9 (1.14); 5.57 (1.03) | OK | |
| F5 | Results: "difference of 0.3 points (95% CI −0.3 to 1.0; p = 0.32)" | 0.3; −0.3 to 1.0; 0.32 | 0.33 (−0.34 to 1.01); p 0.32 | OK | |
| F6 | Results: "20 of 21 THA patients (95%) and 5 of 21 HA patients (24%) had a good result" | 20; 95%; 5; 24% | HHS ≥80 at 6 m: THA 20 (95.2%), HA 5 (23.8%) | OK | |
| F7 | Results: "difference was 71 percentage points (95% CI 44 to 85; p < 0.001)" | 71; 44; 85; <0.001 | 71.4 (43.6 to 85.2); p 3.4e-06 | OK | |
| F8 | Results: "all 21 THA ... 19 of 21 HA (90%) were Katz index A ... two HA patients were index B (p = 0.49)" | 21; 19; 90%; 2; 0.49 | Katz A THA 21, HA 19 (90.5%); B HA 2; p 0.49 | OK | |
| C1 | Results, Complications: "One HA patient had a dislocation; there was none after THA" | 1; 0 | Dislocation HA 1, THA 0 | OK | |
| C2 | Results: "limb-length discrepancy ... one THA patient (2 cm) and four HA patients (0.5 to 2.5 cm)" | 1; 2 cm; 4; 0.5 to 2.5 cm | THA [2.0]; HA [0.5, 1.5, 2.0, 2.5]; any LLD 1 and 4 | OK | |
| C3 | Results: "Lengthening was 1 cm or more in one THA and three HA patients" | 1; 3 | Lengthening ≥1 cm THA 1, HA 3 | OK | |
| C4 | Results and Table 2: "Deep surgical-site infection, n: 0 / 0" | 0; 0 | Variable "Infection" (clean coded) THA 0, HA 0, p 1.0 | OK | The output names the variable "Infection" and does not define "deep". Confirm the mapping. |
| T1-1 | Table 1: Age, mean (SD) | 64.8 (5.0); 65.6 (5.0); SMD 0.17; p 0.58 | 64.76 (5.03); 65.62 (5.02); 0.17; 0.58 | OK | |
| T1-2 | Table 1: Female sex | 14 (67); 10 (48); SMD 0.39; p 0.35 | 14 (66.7); 10 (47.6); 0.39; 0.35 | OK | |
| T1-3 | Table 1: BMI, mean (SD) | 24.6 (2.8); 26.0 (3.6); SMD 0.45; p 0.16 | 24.57 (2.83); 26.01 (3.59); 0.45; 0.16 | OK | SMD 0.45 is above the 0.2 threshold in Methods. Results do not mention BMI imbalance. Text issue, not a number mismatch. |
| T1-4 | Table 1: Low socio-economic class | 17 (81); 19 (90); SMD 0.27; p 0.66 | 17 (81.0); 19 (90.5); 0.27; 0.66 | OK | SMD 0.27 is above 0.2. Results call "age and fracture type" balanced and do not discuss this row. |
| T1-5 | Table 1: Low-energy fall | 20 (95); 21 (100); SMD 0.32; p 1.00 | 20 (95.2); 21; 0.32; 1.0 | OK | |
| T1-6 | Table 1: Any systemic comorbidity | 8 (38); 16 (76); SMD 0.83; p 0.028 | 8; 16; 0.83; 0.028 | OK | |
| T1-7 | Table 1: Hypertension | 6 (29); 13 (62); SMD 0.71; p 0.062 | 6 (28.6); 13 (61.9); 0.71; 0.062 | OK | |
| T1-8 | Table 1: Diabetes mellitus | 3 (14); 8 (38); SMD 0.56; p 0.16 | 3 (14.3); 8 (38.1); 0.56; 0.16 | OK | |
| T1-9 | Table 1: Walking without support | 20 (95); 16 (76); SMD 0.57; p 0.18 | 20; 16 (76.2); 0.57; 0.18 | OK | |
| T1-10 | Table 1: High pre-injury activity | 15 (71); 8 (38); SMD 0.71; p 0.062 | 15; 8; 0.71; 0.062 | OK | |
| T1-11 | Table 1: Intact cognition | 20 (95); 15 (71); SMD 0.67; p 0.093 | 20; 15; 0.67; 0.093 | OK | |
| T1-12 | Table 1: Displaced fracture | 18 (86); 19 (90); SMD 0.15; p 1.00 | 18 (85.7); 19 (90.5); 0.15; 1.0 | OK | |
| T1-13 | Table 1: Occupation, retired / housewife / labourer / employed | THA 5/10/5/1; HA 13/7/1/0; p 0.042 | THA Retired 5, Housewife 10, Labourer 5, Employed 1; HA Retired 13, Housewife 7, Labourer 1, Employed 0; exact p 0.042. Row sums 21 each. | OK | |
| T1-14 | Table 1, footnote: cognition "mild (one THA, two HA) or moderate (four HA)" | 1 THA mild; 2 HA mild; 4 HA moderate | Mild THA 1, HA 2; Moderate HA 4; sums 21 | OK | |
| T2-1 | Table 2: Operative time, mean (SD); difference (95% CI); p | 81.4 (9.2); 68.6 (8.1); 12.9 (7.4 to 18.3); <0.001 | As O1 and O2 | OK | |
| T2-2 | Table 2: Operative time, range | 69–101; 52–85 | 69-101; 52-85 | OK | |
| T2-3 | Table 2: Blood loss, mean (SD); difference (95% CI); p | 374 (113); 300 (61); 73 (16 to 130); 0.014 | As O3 and O4 | OK | |
| T2-4 | Table 2: Blood loss, median (IQR); p | 330 (320–380); 290 (275–310); <0.001 | 330 (320-380); 290 (275-310); p 6.1e-05 | OK | |
| T2-5 | Table 2: Dislocation, n (%); difference (95% CI); p | 0 (0); 1 (5); −5 (−23 to 11); 1.00 | 0; 1 (4.8); −4.8 (−22.7 to 11.2); 1.0 | OK | |
| T2-6 | Table 2: Limb-length discrepancy, n (%); difference (95% CI); p | 1 (5); 4 (19); −14 (−36 to 7); 0.34 | 1 (4.8); 4 (19.0); −14.3 (−35.6 to 6.9); 0.34 | OK | |
| T2-7 | Table 2: Deep SSI, stem loosening, re-operation, acetabular erosion | Listed in NO SOURCE rows | See NO SOURCE rows above | NO SOURCE | Deep SSI is OK (row C4). The other three rows are in the NO SOURCE table. |
| T3-1 | Table 3: 2 weeks, THA; HA; difference (95% CI); p | 76.6 (1.9); 73.0 (2.1); 3.6 (2.3 to 4.8); <0.001 | 76.57 (1.89); 73.00 (2.14); 3.57 (2.31 to 4.83); 1.2e-06 | OK | |
| T3-2 | Table 3: 1 month | 78.6 (1.8); 74.9 (2.4); 3.8 (2.4 to 5.1); <0.001 | 78.62 (1.83); 74.86 (2.43); 3.76 (2.42 to 5.11); 1.8e-06 | OK | |
| T3-3 | Table 3: 3 months | 80.9 (1.8); 76.9 (2.3); 4.0 (2.7 to 5.3); <0.001 | 80.86 (1.80); 76.86 (2.31); 4.00 (2.71 to 5.29); 2.5e-07 | OK | |
| T3-4 | Table 3: 6 months | 82.5 (1.7); 78.6 (2.6); 3.9 (2.5 to 5.3); <0.001 | 82.48 (1.69); 78.57 (2.60); 3.90 (2.53 to 5.28); 1.7e-06 | OK | |
| T3-5 | Table 3: Gain, 2 weeks to 6 months | 5.9 (1.1); 5.6 (1.0); 0.3 (−0.3 to 1.0); 0.32 | 5.9 (1.14); 5.57 (1.03); 0.33 (−0.34 to 1.01); 0.32 | OK | |
| D1 | Discussion, paragraph 1: "by 3.9 points at six months" | 3.9 | 3.9 | OK | |
| D2 | Discussion: "THA took 13 minutes longer ... about 70 mL more blood loss" | 13; about 70 | 12.9; 73.1 | OK | "About 70 mL" for 73.1 is acceptable per brief. |
| D3 | Discussion, Clinical importance: "upper limit of its confidence interval is 5.3 points" | 5.3 | 5.28 | OK | |
| D4 | Discussion: "good results differed ... 95% against 24%" | 95%; 24% | 95.2%; 23.8% | OK | |
| D5 | Discussion: "Their SD was about 2 points" | ~2 | SD 1.69 (THA), 2.60 (HA) | OK | Rounded description. Acceptable. |
| D6 | Discussion, Alternative explanations: "3.6 points at two weeks ... 5.9 and 5.6 points" | 3.6; 5.9; 5.6 | 3.57; 5.9; 5.57 | OK | |
| D7 | Discussion: "reduced the difference from 3.9 to 3.2 points" | 3.9; 3.2 | 3.90; 3.22 | OK | |
| D8 | Discussion, Strengths: "adjustment for four variables in 42 patients" | 4; 42 | Model covariates: comorbidity, activity, age, sex (4); n 42 | OK | |
| D9 | Discussion, Safety: "No THA dislocated" | 0 | Dislocation THA 0 | OK | |
| D10 | Discussion, Safety: "exact two-sided 95% confidence interval for zero events in 21 patients extends to 16%" | 16% | Recomputed Clopper-Pearson upper for 0/21 = 16.1% | OK | Recomputed, not in the output file. |
| D11 | Discussion, Implications: "scores 3.9 points lower in patients who were on average less fit" | 3.9 | 3.90 | OK | |
| D12 | Discussion, Limitations: "21 patients cannot exclude them" | 21 | n = 21 per group | OK | |
| D13 | Discussion, Implications and Strengths: "Two-thirds of patients were aged 65 to 70 years" | About two-thirds | 28/42 = 66.7% | OK | |
| M1 | Methods, Participants: "analysed cohort comprised 42 patients: 21 treated with THA and 21 with HA" | 42; 21; 21 | 42 (21/21) | OK | |
| M2 | Methods, Surgical technique: "spinal anaesthesia in 40 patients and general anaesthesia in two, both in the HA group" | 40; 2; both HA | Spinal implied 40 (42 − 2); General anaesthesia THA 0, HA 2 | OK | Anaesthesia split is consistent with the output. |
| M3 | Methods, Surgical technique: "bipolar in 20 patients and unipolar in one" | 20; 1 | Implants HA Bipolar 20, Unipolar 1 | OK | |
| K1 | Conclusion: "Harris Hip Score 3.9 points higher ... 13 minutes longer ... about 70 mL" | 3.9; 13; about 70 | 3.90; 12.9; 73.1 | OK | |
| G1 | Figure 2 legend: "lower limit of a good result (80 points)" | 80 | HHS ≥80 is the good-result cut-off used in F6 | OK | |
| N1 | Results, Complications: "One patient had serous wound discharge on the third day" | 1; day 3 | None | NO SOURCE | See NO SOURCE table. |
| N2 | Table 2: "Stem loosening, n" | 0; 0 | None | NO SOURCE | See NO SOURCE table. |
| N3 | Table 2: "Re-operation, n" | 0; 0 | None | NO SOURCE | See NO SOURCE table. |
| N4 | Abstract and Results: "no deep infection or re-operation was recorded"; "no ... stem loosening or re-operation was recorded in either group" | 0 | None | NO SOURCE | See NO SOURCE table. |
| N5 | Table 2 and Results: "Acetabular erosion, n – / 0"; "no acetabular erosion in the HA group" | 0 (HA) | None | NO SOURCE | See NO SOURCE table. |

## Scope notes (not checked)

- Numbers from other published papers (sentences with bracketed citations): the Introduction trial and registry figures, the Sonaje and Prasad sample sizes and scores, the 10-point threshold, the 13 to 16 SD in trial [11], the 16 to 18 point MCID, the 20 minutes and 69 mL pooled estimates, the eight-minute cementing figure, and the 4.6 point stem difference.
- Protocol, ethics and registration numbers, dates (including the 24 September 2024 approval), drug doses, skin traction, software versions and scale cut-offs (90/80/70).
- Level of evidence "II", reference numbers, and the **[AQ]** markers.
- Enrolment and loss to follow-up, which the output does not contain (flagged by AQ3 in the manuscript).

## Other observations

- Results say "Age and fracture type were balanced", but the BMI (SMD 0.45) and socio-economic class (SMD 0.27) rows in Table 1 exceed the 0.2 threshold stated in Methods. This is a wording issue, not a number mismatch.
- The output (`results_patient_level.md`) has the 6-month CI of the HHS difference as 2.53 to 5.28, the adjusted model as 1.74 to 4.7, and the blood loss CI as 15.98 to 130.21. All rounded correctly in the manuscript.

## Totals

- N checked: 87 rows (including the NO SOURCE rows N1 to N5 and T2-7, which point to the top table).
- M mismatches: 0.
- NO SOURCE: 6 items in the top table (stem loosening, re-operation in Table 2, re-operation in the Abstract and Results, zero events for stem loosening and re-operation in the Results, acetabular erosion, and serous wound discharge).
- Abstract word count (Abstract heading to the Level of evidence line, excluding headings, bracketed citations and AQ markers): **302**.
- Main text word count (Introduction heading to the end of the Conclusion paragraph, excluding headings, bracketed citations and AQ markers): **2998**.
- Counting script: `/tmp/claude-0/-home-user-drkhannaaios/88bc5490-99db-50d9-b5f4-b4142545657c/scratchpad/wc/count.py`.
