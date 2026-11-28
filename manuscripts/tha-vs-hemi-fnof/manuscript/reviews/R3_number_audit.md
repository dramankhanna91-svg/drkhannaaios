# R3 number audit: THA vs bipolar HA, femoral neck fracture, age 55 to 70

Sources of truth: `raw_materials/experimental_log.md` (data sheet) and `analysis/results.md` (p-values and CIs).
Manuscript checked: `manuscript/out/manuscript.md`, Abstract, Methods, Results, first Discussion paragraph, Conclusion, Tables 1 to 3.

Scope notes:
- Table cells are grouped one row per table row (THA and HA counts, percentages and p value together). The Note column gives the individual checks.
- Excluded: citation-supported numbers from other papers (Introduction, Discussion comparisons), analysis conventions (p < 0.05 threshold, 95% CI level), and the HHS instrument's 0 to 100 range.
- Recomputed percentages use nearest-whole-number rounding of count/denominator.

| Location | Value in manuscript | Value in data sheet or recomputed | OK or MISMATCH | Note |
|---|---|---|---|---|
| Results, Baseline: "28 patients (67%) were aged 65 to 70 years" | 28 (67%) | Data sheet: 65–70 y = 28 (66%). Recomputed: 28/42 = 66.7% → 67% | MISMATCH | Manuscript value is arithmetically correct. The data sheet's 66% looks truncated (its own 7, 7, 28 counts give 17%, 17%, 67%). Correct the data sheet to 67%. |
| Abstract: "Level of evidence: III, prospective comparative study" | III | Not in data sheet or results.md | NO SOURCE | Design classification, not a measured value. Confirm against the journal's evidence scheme; prospective comparative studies are usually Level II under the JBJS scheme. |
| Methods, Statistical analysis: "Python 3.11 and SciPy 1.17" | 3.11; 1.17 | Not in data sheet or results.md | NO SOURCE | Software versions, not study data. Confirm against the environment used to run analysis/stats.py. |
| Abstract: "42 patients aged 55 to 70 years" | 42; 55–70 | 42 analysed; inclusion 55–70 (§1) | OK | |
| Abstract: "uncemented THA (n = 21) or cemented bipolar HA (n = 21)" | 21; 21 | 21; 21 (§1, §2) | OK | |
| Abstract: "38% vs 76%" (comorbidities) | 38%; 76% | 8/21 = 38.1%; 16/21 = 76.2% | OK | |
| Abstract: "p = 0.028" (comorbidities) | 0.028 | 0.028 (§2; results.md) | OK | |
| Abstract: "71% vs 38%" (high activity) | 71%; 38% | 15/21 = 71.4%; 8/21 = 38.1% | OK | |
| Abstract: "p = 0.062" (high activity) | 0.062 | 0.062 (results.md) | OK | |
| Abstract: "Mean HHS at six months was 82.3 after THA" | 82.3 | 82.3 (§4, Table 3) | OK | |
| Abstract: "77.8 after HA" | 77.8 | 77.8 (§4, Table 3) | OK | |
| Abstract: "difference 4.5 points" | 4.5 | 82.3 − 77.8 = 4.5 | OK | |
| Abstract: "p < 0.001" (HHS at six months) | <0.001 | Exact p < 0.001; MWU 1e-06 (results.md) | OK | |
| Abstract: "THA took longer (83 vs 69 minutes)" | 83; 69 | 83; 69 (§3) | OK | |
| Abstract: "more blood loss (396 vs 305 mL)" | 396; 305 | 396; 305 (§3) | OK | |
| Abstract: "(both p < 0.001)" | <0.001 | 0.00022 (op time and blood loss, results.md) | OK | |
| Abstract: "One HA dislocated" | 1 | 1/21 (§6) | OK | |
| Abstract: "no infection or re-operation in either group" | 0; 0 | 0; 0 (§6) | OK | |
| Methods: "between September 2023 and January 2026" | Sept 2023 – Jan 2026 | Sept 2023 – Jan 2026 (§1, Methods/Results/Summary) | OK | §1 also flags the Introduction's different period (Nov 2023 – Dec 2025); the manuscript Introduction does not state one. See observations below. |
| Methods: "protocol No. 1214/24" | 1214/24 | 1214/24 (§1) | OK | |
| Methods: "approval No. GMCS/STU/RRC-1/Approval/18465/25" | GMCS/STU/RRC-1/Approval/18465/25 | Same (§1) | OK | |
| Methods: "42 patients: 21 treated with THA and 21 with HA" | 42; 21; 21 | 42; 21; 21 (§1, §2) | OK | |
| Methods: "spinal anaesthesia in 40 patients and general anaesthesia in two" | 40; 2 | 40/42; 2/42 (§1) | OK | Not broken down by group in data sheet. |
| Methods: "divided 1 cm above the lesser trochanter" | 1 cm | 1 cm (§1) | OK | |
| Methods: "about 45° of inclination" | 45° | Reamed at ~45° (§1) | OK | |
| Methods: "15° of anteversion" | 15° | 15° (§1) | OK | |
| Methods: "6.5-mm cancellous screws" | 6.5 mm | 6.5-mm (§1) | OK | |
| Methods: "intravenous antibiotics for five to seven days" | 5–7 days | 5–7 days (§1) | OK | |
| Methods: "subcutaneous enoxaparin from the first post-operative day" | day 1 | Enoxaparin from day 1 (§1) | OK | |
| Methods: "deferred for three weeks" | 3 weeks | 3 weeks (§1) | OK | |
| Methods: "Posterior hip precautions were advised for six months" | 6 months | 6 months (§1) | OK | |
| Methods: "reviewed at two weeks, one month, three months and six months" | 4 visits | 2 weeks, 1, 3, 6 months (§1) | OK | |
| Methods: "good result (81 or more)... below 70 poor, 71 to 80 fair, 81 to 90 good, 91 to 100 excellent" | 81; 70; 71–80; 81–90; 91–100 | Annexure version maps onto Table 15 bands (§1, §4) | OK | Thesis Results text uses 80–89 good; the data sheet chose the Annexure version. Manuscript is consistent with the Results and Table 3. |
| Methods: "scores were tabulated in five-point bands" | 5-point | Bands <71, 71–75, 76–80, 81–85 (§4) | OK | |
| Results, Baseline: "Forty-two patients were analysed, 21 in each group" | 42; 21; 21 | 42; 21; 21 (§2) | OK | |
| Results, Baseline: "mean age was 65.2 years" | 65.2 | 65.2 (§2) | OK | |
| Results, Baseline: "(range 55 to 70)" | 55–70 | 55–70 (§2) | OK | |
| Results, Baseline: "Twenty-four patients (57%) were women" | 24; 57% | 24 women; 24/42 = 57.1% (§2) | OK | |
| Results, Baseline: "low-energy fall in 41 patients (98%)" | 41; 98% | 20 + 21 = 41; 41/42 = 97.6% → 98% (§2, Table 1) | OK | |
| Results, Baseline: "37 fractures (88%) were displaced (Garden III or IV)" | 37; 88% | THA 9 + 9 = 18; HA 10 + 9 = 19; total 37; 37/42 = 88.1% (§2, Table 1) | OK | |
| Results, Baseline: "8 of 21 THA patients (38%)" and "16 of 21 HA patients (76%)" | 8; 38%; 16; 76% | 8/21 = 38.1%; 16/21 = 76.2% (§2) | OK | |
| Results, Baseline: "p = 0.028" (comorbidity) | 0.028 | 0.028 (results.md) | OK | |
| Results, Baseline: "15 THA patients (71%) and 8 HA patients (38%; p = 0.062)" | 15; 71%; 8; 38%; 0.062 | 15/21 = 71.4%; 8/21 = 38.1%; 0.062 (§2, results.md) | OK | |
| Results, Baseline: "BMI category also differed between the groups (p = 0.043)" | 0.043 | 0.043 (results.md) | OK | |
| Results, Operative: "mean operative time was 83 minutes (range 65 to 101) for THA" | 83; 65–101 | 83 (65–101) (§3) | OK | |
| Results, Operative: "69 minutes (range 52 to 85) for HA (p < 0.001)" | 69; 52–85; <0.001 | 69 (52–85); 0.00022 (§3) | OK | |
| Results, Operative: "Mean estimated blood loss was 396 mL for THA and 305 mL for HA (p < 0.001)" | 396; 305; <0.001 | 396; 305; 0.00022 (§3) | OK | |
| Results, Operative: "Blood loss exceeded 400 mL in four THA patients and one HA patient" | 4; 1 | THA over 400 = 4; HA over 400 = 1 (§3, Table 2) | OK | |
| Results, Functional: "mean HHS was higher in the THA group at every visit" | 4 visits | Table 3: THA > HA at all four visits | OK | |
| Results, Functional: "At six months it was 82.3 after THA and 77.8 after HA, a difference of 4.5 points (p < 0.001)" | 82.3; 77.8; 4.5; <0.001 | 82.3; 77.8; 4.5; <0.001 (§4) | OK | |
| Results, Functional: "difference was 4.1 points at two weeks (p < 0.001)" | 4.1; <0.001 | 76.5 − 72.4 = 4.1; <0.001 (§4) | OK | |
| Results, Functional: "4.3 points at one month (p = 0.048)" | 4.3; 0.048 | 78.6 − 74.3 = 4.3; 0.048 (§4) | OK | |
| Results, Functional: "3.6 points at three months (p = 0.074)" | 3.6; 0.074 | 80.1 − 76.5 = 3.6; 0.074 (§4) | OK | |
| Results, Functional: "mean score rose by 5.8 points after THA" | 5.8 | 82.3 − 76.5 = 5.8 | OK | |
| Results, Functional: "5.4 points after HA" | 5.4 | 77.8 − 72.4 = 5.4 | OK | |
| Results, Functional: "20 of 21 THA patients (95%) ... had a good result" | 20; 21; 95% | 20/21 = 95.2% (§4) | OK | |
| Results, Functional: "4 of 21 HA patients (19%)" | 4; 21; 19% | 4/21 = 19.0% (§4) | OK | |
| Results, Functional: "a difference of 76 percentage points (95% CI 49 to 88; p < 0.001)" | 76; 49; 88; <0.001 | 76.2 (48.6 to 88.2); p = 7.2e-07 (results.md) | OK | |
| Results, Functional: "No patient in either group had an excellent or a poor result" | 0 | 0 excellent; 0 poor (§4) | OK | |
| Results, Functional: "all 21 THA patients ... independent in all six Katz activities" | 21 | 21/21 index A (§5) | OK | |
| Results, Functional: "19 of 21 HA patients (90%)" | 19; 21; 90% | 19/21 = 90.5% → 90% (§5) | OK | |
| Results, Functional: "the other two HA patients were index B (p = 0.49)" | 2; 0.49 | 21 − 19 = 2; p = 0.49 (§5) | OK | |
| Results, Complications: "One HA patient had a dislocation... there was none after THA" | 1; 0 | 1/21; 0/21 (§6) | OK | |
| Results, Complications: "one THA patient (2 cm) and four HA patients (0.5 to 2.5 cm) (p = 0.34)" | 1; 2 cm; 4; 0.5–2.5 cm; 0.34 | 1 (2 cm); 4 (0.5, 1.5, 2, 2.5 cm); 0.34 (§6, results.md) | OK | |
| Results, Complications: "serous wound discharge on the third day" | 1; day 3 | 1 patient, day 3 (§6) | OK | Data sheet says "serous wound soakage"; wording only, no number issue. Group not stated (author query, not a number mismatch). |
| Results, Complications: "no surgical-site infection, stem loosening, acetabular erosion or re-operation in either group" | 0 | 0 (§6) | OK | |
| Results, Complications: "during six months of follow-up" | 6 months | 6 months (§6) | OK | |
| Discussion, para 1: "higher after uncemented THA ... at every visit, by 4.5 points at six months" | 4.5 | 4.5 (§4) | OK | |
| Discussion, para 1: "THA took 14 minutes longer" | 14 | 83 − 69 = 14 (§3) | OK | |
| Discussion, para 1: "about 90 mL more blood loss" | about 90 | 396 − 305 = 91 (§3) | OK | |
| Conclusion: "Harris Hip Score 4.5 points higher at six months" | 4.5 | 4.5 (§4) | OK | |
| Conclusion: "14 minutes more operating time" | 14 | 14 (§3) | OK | |
| Conclusion: "about 90 mL more blood loss" | about 90 | 91 (§3) | OK | |
| Table 1: Female sex, 14 (67) vs 10 (48), p = 0.35 | 14; 67%; 10; 48%; 0.35 | 14/21 = 66.7%; 10/21 = 47.6%; 0.35 (§2, results.md) | OK | |
| Table 1: Low socio-economic class, 17 (81) vs 19 (90), p = 0.66 | 17; 81%; 19; 90%; 0.66 | 17/21 = 81.0%; 19/21 = 90.5% → 90%; 0.66 | OK | |
| Table 1: Low-energy fall, 20 (95) vs 21 (100), p = 1.00 | 20; 95%; 21; 100%; 1.00 | 20/21 = 95.2%; 21/21; 1.00 | OK | |
| Table 1: Any systemic comorbidity, 8 (38) vs 16 (76), p = 0.028 | 8; 38%; 16; 76%; 0.028 | 38.1%; 76.2%; 0.028 | OK | |
| Table 1: Hypertension, 6 (29) vs 13 (62), p = 0.062 | 6; 29%; 13; 62%; 0.062 | 6/21 = 28.6% → 29%; 13/21 = 61.9% → 62%; 0.062 | OK | |
| Table 1: Diabetes mellitus, 3 (14) vs 8 (38), p = 0.16 | 3; 14%; 8; 38%; 0.16 | 14.3%; 38.1%; 0.16 | OK | |
| Table 1: Walking without support, 20 (95) vs 16 (76), p = 0.18 | 20; 95%; 16; 76%; 0.18 | 95.2%; 76.2%; 0.18 | OK | |
| Table 1: High pre-injury activity, 15 (71) vs 8 (38), p = 0.062 | 15; 71%; 8; 38%; 0.062 | 71.4%; 38.1%; 0.062 | OK | |
| Table 1: Cognition intact/mild/moderate, 20/1/0 vs 16/4/1, p = 0.20 | rows sum to 21 each; 0.20 | 21; 21; 0.2 (results.md) | OK | |
| Table 1: BMI normal/overweight/obese I/obese II, 8/2/10/1 vs 2/7/8/4, p = 0.043 | rows sum to 21 each; 0.043 | 21; 21; 0.043 (results.md) | OK | |
| Table 1: Garden II/III/IV, 3/9/9 vs 2/10/9, p = 1.00 | rows sum to 21 each; 1.00 | 21; 21; 1.0 (§2, results.md) | OK | |
| Table 1 footnote: BMI Asian cut-offs (18.5–22.9; 23.0–24.9; 25.0–29.9; 30 or more) | as listed | Same (§1) | OK | |
| Table 2: Operative time, THA 83 (65–101) | 83; 65–101 | 83 (65–101) (§3) | OK | |
| Table 2: Operative time, HA 69 (52–85) | 69; 52–85 | 69 (52–85) (§3) | OK | |
| Table 2: Operative time bands, THA 0/7/10/4 | sum 21 | 0/7/10/4, sum 21 (§3) | OK | |
| Table 2: Operative time bands, HA 4/14/3/0 | sum 21 | 4/14/3/0, sum 21 (§3) | OK | |
| Table 2: Operative time p < 0.001 | <0.001 | 0.00022 (results.md) | OK | |
| Table 2: Blood loss, THA 396 (730) | 396; max 730 | 396; max 730 (§3) | OK | |
| Table 2: Blood loss, HA 305 (550) | 305; max 550 | 305; max 550 (§3) | OK | |
| Table 2: Blood loss bands, THA 1/16/4 (201–300 / 301–400 / over 400) | sum 21; over 400 = 4 | 1/16/(2+0+1+1 = 4), sum 21 (§3) | OK | |
| Table 2: Blood loss bands, HA 13/7/1 | sum 21; over 400 = 1 | 13/7/(0+1+0+0 = 1), sum 21 (§3) | OK | |
| Table 2: Blood loss p < 0.001 | <0.001 | 0.00022 (results.md) | OK | |
| Table 2: Dislocation, THA 0; HA 1 (5), p = 1.00 | 0; 1; 5%; 1.00 | 0/21; 1/21 = 4.8% → 5%; 1.00 | OK | |
| Table 2: Limb-length discrepancy, THA 1 (5), HA 4 (19), p = 0.34 | 1; 5%; 4; 19%; 0.34 | 4.8% → 5%; 19.0%; 0.34 | OK | |
| Table 2: Surgical-site infection, 0 / 0 | 0; 0 | 0; 0 (§6) | OK | |
| Table 2: Stem loosening, 0 / 0 | 0; 0 | 0; 0 (§6) | OK | |
| Table 2: Acetabular erosion, – / 0 | HA 0 | HA 0 (§6) | OK | |
| Table 2: Re-operation, 0 / 0 | 0; 0 | 0; 0 (§6) | OK | |
| Table 3: 2 weeks, means 76.5 / 72.4, difference 4.1, p < 0.001; bands THA 0/5/16/0, HA 2/16/3/0 | as listed; each band row sums to 21 | Same; 76.5 − 72.4 = 4.1; sums 21 (§4) | OK | |
| Table 3: 1 month, means 78.6 / 74.3, difference 4.3, p = 0.048; bands THA 0/6/14/1, HA 1/12/7/1 | as listed; each band row sums to 21 | Same; 78.6 − 74.3 = 4.3; sums 21 (§4) | OK | |
| Table 3: 3 months, means 80.1 / 76.5, difference 3.6, p = 0.074; bands THA 0/3/11/7, HA 0/3/17/1 | as listed; each band row sums to 21 | Same; 80.1 − 76.5 = 3.6; sums 21 (§4) | OK | |
| Table 3: 6 months, means 82.3 / 77.8, difference 4.5, p < 0.001; bands THA 0/0/1/20, HA 0/1/16/4 | as listed; each band row sums to 21; 20 and 4 match "good" counts in Results | Same; 82.3 − 77.8 = 4.5; sums 21 (§4) | OK | |

Total: 104 rows checked (table cells grouped one row per table row), 1 mismatch, 2 NO SOURCE.

## Observations that are not number mismatches (not counted above)

1. Ethics timeline. The manuscript gives no approval date, so no number conflicts yet. The data sheet flags that recruitment is reported from September 2023, while the approval meeting was 24-09-2024 and the approval letter is dated 13-08-2025 (§1). Once AQ1 is answered with the approval date, the September 2023 start will conflict with it unless the approval date or the enrolment dates are corrected.
2. Data sheet internal inconsistency. The data sheet's study period differs between the Introduction (November 2023 to December 2025) and the Methods, Results and Summary (September 2023 to January 2026). The manuscript Introduction does not state a period, so it is consistent with the Methods.
3. HHS grading. The thesis has two grading schemes. The manuscript uses the Annexure scheme (good = 81–90), which matches Table 3 bands. The Results-text scheme (good = 80–89) is not used.
4. Thesis text versus Table 15. The thesis text gives 2-week HA "16 patients between 76–80" and 6-month HA "20 fair, 1 good"; Table 15 gives 16 in 71–75 and 4 in 81–85. The manuscript follows Table 15, as the data sheet recommends.
5. Thesis literature-comparison complication counts (major THA 1, HA 3; minor THA 1, HA 2) are not used, because they cannot be reconciled with the Results.
