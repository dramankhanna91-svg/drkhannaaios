# R12 Patient-level verification: independent recomputation and statistical review

Scope: `private/master_chart_deidentified.csv` (42 rows) re-parsed and re-analysed from scratch, without importing `analysis/patient_level.py`. Compared with `analysis/results_patient_level.md` and with every study statistic in `manuscript/out/manuscript.md` (Abstract, Results, Tables 1 to 3, Discussion, Conclusion). Environment: Python 3.11.18, NumPy 2.4.6, pandas 3.1.1, SciPy 1.17.1, statsmodels 0.15.0. This report contains aggregates only; no patient rows are reproduced and the data file was not copied.

## 1. Summary

- **Arithmetic:** about 273 manuscript values (Tables 174, Results text 44, Abstract 33, Discussion and Conclusion 22, repeats included) and about 470 values in `results_patient_level.md` were recomputed. **Every count, mean, SD, range, difference, confidence interval, p value and standardised difference reproduces at the stated precision**, with one exception of method (item D1).
- **Six discrepancies between the text and the chart or the analysis** (section 3). The two that change wording are the confidence-interval basis for the adjusted difference (upper limit 4.8, not 4.7) and the claim that every limb-length discrepancy was a lengthening (the chart records a direction for three of five).
- **Analysis choices are defensible and the main result is robust.** No conclusion is contradicted by the data. Three statements are slightly stronger than the numbers allow (section 4.6).
- **Data quality:** the manuscript's description of the scores as unusually uniform is fair but not sufficient. The longitudinal regularity is more striking than the SD and is not mentioned (section 5).

## 2. Parsing: how each odd value was handled

| Field | Raw forms found | Handling |
| --- | --- | --- |
| Surgical procedure | THA 21, Bipolar 20, Unipolar 1 | THA versus HA (bipolar or unipolar). Rows 1 to 21 are all THA and rows 22 to 42 all HA. |
| Operative time | 31 distinct strings: "1 hr 10 min", "1 hour 15 min", "1hour 11 min", "1 houir 20 min", "1 hour", "58 min", "52 min" | Strict pattern: optional integer followed by a word beginning with "h", optional integer followed by "min"; the whole string must match. Hours x 60 plus minutes. "1 houir 20 min" = 80, "1hour 11 min" = 71, "1 hour" = 60 (two patients), "58 min" = 58, "52 min" = 52. All 42 parsed; none ambiguous. |
| Blood loss | Integers, 240 to 730 | Read as mL. |
| Limb length | "0" (8), "0 cm" (29), "2 cm Lengthening" (2), "2.5 cm Lengthening" (1), "0.5cm" (1), "1.5 cm" (1) | Number and direction parsed separately. A direction is written for only three of the five non-zero entries. "0.5cm" and "1.5 cm" carry none; I did not assume lengthening. |
| Co-morbidities | "None" 18; HTN, "HTn", DM, "HTN+DM", "HTN+Dm+LPD", "HTN+DM+CKD", "DM+HTN+CKD", "CV Stroke + HTN", "CV Stroke+HTN", "p/h/o TB Chest" | Read with pandas NA conversion switched off, so "None" stays a string. Upper-cased, spaces removed, split on "+". Any comorbidity = not "None". Hypertension or diabetes = token present. "LPD" is undefined in the chart. One HA patient has past tuberculosis as the only entry (see D4). |
| Socio-economic class | Low 35, "low" 1, Middle 6 | Case-folded. |
| Ambulation | "Walk without support" 35, "walk without support" 1; "walk with support" 2, "...of cane" 3, "...of walker" 1 | Unaided = contains "without". |
| Activity | High 23, Low 17, "low" 2 | Case-folded. |
| Dislocation | No 40, "NO" 1, "YES" 1 | Case-folded. |
| Functional Results | Good 25, Fair 15, "fair" 1, "far" 1 | "far" read as fair. Not used for any analysis; compared with the score in section 5.4. |
| Mode of injury | "Fall down" 41, RTA 1 | Fall versus road traffic accident. The chart does not record the energy of the fall. |
| Infection, cement syndrome, loosening, erosion, revision | "Clean" or "No" in all 42 | Zero events. |
| Age, BMI, HHS | Numeric; all HHS values integers | Read as numbers. |

Notes on the existing script (`analysis/patient_level.py`), which was read but not run or imported: its minute and limb-length parsers do not validate their input (an unparseable string would silently become 0), the limb-length parser discards the direction word, and it relies on pandas turning "None" into an empty string. None of these produced a wrong number on this file.

## 3. Comparison of numbers

### 3.1 Against `analysis/results_patient_level.md`

All values agree: nine continuous rows (means, SDs, medians, quartiles, ranges, Welch differences and intervals, Welch and Mann-Whitney p values, Hedges g), 21 binary rows (counts, percentages, Newcombe intervals, Fisher p values, standardised differences), five categorical tables with exact p values, three regression rows, the bipolar-only analysis, the mixed-model interaction terms and the listed counts. My Fisher and Fisher-Freeman-Halton p values come from my own enumeration and agree with SciPy's 2 x 2 routine to nine decimals.

One point of method, not arithmetic: the three regression rows use heteroscedasticity-consistent (HC3) standard errors with **normal** quantiles, the statsmodels default. The "unadjusted" row therefore shows p = 1.8e-08 and 2.55 to 5.26, where the Welch test gives p = 1.7e-06 and 2.53 to 5.28. The manuscript correctly quotes the Welch figures for the unadjusted difference, but quotes the normal-based interval for the adjusted one (D1).

### 3.2 Against the manuscript

Recomputed values (unrounded) behind the main statements:

| Quantity | THA | HA | Difference (95% CI) | p | Manuscript |
| --- | --- | --- | --- | --- | --- |
| Age, years | 64.76 (5.03) | 65.62 (5.03) | SMD 0.171 | 0.584 | agrees |
| BMI, kg/m2 | 24.57 (2.84) | 26.01 (3.59) | SMD 0.446 | 0.156 | agrees |
| Operative time, min | 81.43 (9.23), range 69 to 101 | 68.57 (8.13), range 52 to 85 | 12.86 (7.43 to 18.29) | 2.4e-05 | agrees |
| Blood loss, mean (SD), mL | 373.6 (112.6) | 300.5 (61.5) | 73.1 (15.98 to 130.21) | 0.0138 | agrees |
| Blood loss, median (IQR), mL | 330 (320 to 380) | 290 (275 to 310) | | Mann-Whitney 6.1e-05 | agrees |
| HHS 2 weeks | 76.57 (1.89) | 73.00 (2.14) | 3.57 (2.31 to 4.83) | 1.2e-06 | agrees |
| HHS 1 month | 78.62 (1.83) | 74.86 (2.43) | 3.76 (2.42 to 5.11) | 1.8e-06 | agrees |
| HHS 3 months | 80.86 (1.80) | 76.86 (2.31) | 4.00 (2.71 to 5.29) | 2.5e-07 | agrees |
| HHS 6 months | 82.48 (1.69) | 78.57 (2.60) | 3.90 (2.53 to 5.28) | 1.7e-06 | agrees |
| Gain, 2 weeks to 6 months | 5.90 (1.14) | 5.57 (1.03) | 0.33 (-0.34 to 1.01) | 0.325 | agrees |
| HHS 80 or more at 6 months | 20 (95.2%) | 5 (23.8%) | 71.4 points (43.6 to 85.2) | 3.4e-06 | agrees |
| Katz index A | 21 | 19 (90.5%) | | 0.488 | agrees |
| Dislocation | 0 | 1 | -4.8 (-22.7 to 11.2) | 1.00 | agrees |
| Limb-length discrepancy, any | 1 | 4 | -14.3 (-35.6 to 6.9) | 0.343 | agrees |
| General anaesthesia | 0 | 2 | | | agrees |
| Adjusted 6-month difference | | | 3.22; see D1 | <0.001 | upper limit differs |

Table 1 counts, percentages, p values and standardised differences all agree: female 14 and 10 (p 0.350, SMD 0.392); low class 17 and 19 (0.663, 0.275); fall 20 and 21 (1.00, 0.316); any comorbidity 8 and 16 (0.0278, 0.834); hypertension 6 and 13 (0.0616, 0.711); diabetes 3 and 8 (0.159, 0.563); walking unaided 20 and 16 (0.184, 0.566); high activity 15 and 8 (0.0616, 0.711); intact cognition 20 and 15 (0.0931, 0.674), mild 1 and 2, moderate 0 and 4; displaced 18 and 19 (1.00, 0.147); occupation 5/10/5/1 and 13/7/1/0 (exact p 0.0422). Overall: mean age 65.19 (SD 4.98), range 55 to 70; 28 aged 65 to 70 (66.7%); 24 women (57.1%); 41 falls (97.6%); 37 displaced (88.1%). Limb-length values: THA 2 cm; HA 0.5, 1.5, 2 and 2.5 cm; 1 cm or more in one THA and three HA. Exact upper 95% limit for 0 of 21 is 16.1%.

Rounding that is correct but looks inconsistent in print (no change needed): 78.6 - 74.9 = 3.7 against the stated 3.8 (unrounded 3.762); 81.4 - 68.6 = 12.8 against 12.9 (12.857); 374 - 300 = 74 against 73 (73.095).

### 3.3 Discrepancies

| No. | Location | Manuscript | Finding | Correct value or action |
| --- | --- | --- | --- | --- |
| D1 | Abstract; Results, Functional outcome | Adjusted difference 3.2 points (95% CI 1.7 to 4.7) | The interval uses normal quantiles. Every other interval in the paper uses the t distribution. With HC3 and t on 36 degrees of freedom it is 1.69 to 4.75. | **3.2 (95% CI 1.7 to 4.8)**; p = 0.00014, still < 0.001. Name the estimator (HC3) in Methods. |
| D2 | Results, Complications | "in every case lengthening of the operated limb" and "Lengthening was 1 cm or more in one THA and three HA patients" | The chart records "Lengthening" for three entries only (THA 2 cm; HA 2 cm and 2.5 cm). The HA entries of 0.5 cm and 1.5 cm have no direction. | Direction known in three of five. Reword (section 6) and ask the authors. |
| D3 | Results; Table 1 | "low-energy fall" | The chart says "Fall down". Energy is not recorded. | Use "fall" unless the dissertation documents the energy. |
| D4 | Abstract; Results; Table 1 | Systemic comorbidity 16 of 21 HA (76%), p = 0.028 | The 16 include one patient whose only entry is a past history of chest tuberculosis. Without that patient: 15 of 21 (71%), p = 0.062, SMD 0.71. | Authors to decide. If counted, say so in the Table 1 footnote. The only baseline p value below 0.05 depends on this one classification. The adjusted difference is 3.3 (1.8 to 4.8) with the alternative coding. |
| D5 | Table 2 footnote; Results | "Mann-Whitney U test for medians"; "The medians were 330 mL and 290 mL (p < 0.001)" | The Mann-Whitney test compares distributions, not medians. | Reword (section 6). |
| D6 | Methods, Statistical analysis | "Two sensitivity analyses were performed" | The script also ran a bipolar-only analysis, an extended adjustment, a mixed model, a threshold of 81 and BMI categories. | "Two sensitivity analyses are reported." |

Also noted: Methods state that BMI "was grouped in Asia-Pacific categories", but no BMI category appears anywhere in the Results or tables (the categories were computed: exact p = 0.24). The sentence describes an analysis that is not reported and can be cut.

## 4. Statistical review of the analysis choices

### 4.1 Welch's t test on integer scores, n = 21 per group

Acceptable. The six-month scores take 6 distinct values in the THA group and 10 in the HA group, and the THA distribution fails a Shapiro-Wilk test at every visit (p 0.0006 to 0.02) because of one low value. The result does not depend on the test: Student p = 1.0e-06; Mann-Whitney p = 1.3e-05; permutation test (200,000 resamples) p < 0.0001; bootstrap 95% CI 2.6 to 5.1; Levene p = 0.20. The same holds at the three earlier visits.

### 4.2 Mean and median for blood loss, with two p values

The outcome is strongly skewed (skewness 2.3 and 3.3). Three values exceed 500 mL: two THA (650 and 730 mL) and one HA (550 mL). They drive the mean difference and its SD.

| Summary | Difference THA minus HA | p |
| --- | --- | --- |
| Means, Welch | 73 mL (16 to 130) | 0.014 |
| Means, three values over 500 mL removed | 52 mL (31 to 74) | < 0.001 |
| Log scale | ratio of geometric means 1.22 | 0.003 |
| Medians | 40 mL | |
| Hodges-Lehmann shift | 50 mL | Mann-Whitney < 0.001 |

A reviewer will ask which test is primary. Reporting both is acceptable if one is designated; I would designate the Mann-Whitney test (or the log scale) and keep the mean difference for comparison with the pooled estimate of 69 mL. "About 70 mL" is the mean and is the upper end of the plausible typical difference (40 to 73 mL). The direction is robust. The quartiles use linear interpolation (NumPy default); the SPSS definition gives 310 to 390 and 272.5 to 310.

### 4.3 Adjusted model: four covariates, 42 patients

The estimate is stable and the diagnostics are unremarkable.

| Analysis | THA minus HA (95% CI, HC3, t) |
| --- | --- |
| Unadjusted (Welch) | 3.90 (2.53 to 5.28) |
| Adjusted: comorbidity, activity, age, sex | 3.22 (1.69 to 4.75) |
| Same, model-based SE | 3.22 (1.70 to 4.74) |
| Unipolar patient dropped: unadjusted; adjusted | 3.73 (2.35 to 5.10); 3.21 (1.68 to 4.73) |
| Lowest-scoring THA patient (77) dropped: unadjusted; adjusted | 4.18 (2.90 to 5.46); 3.70 (2.55 to 4.85) |
| Plus walking unaided and intact cognition | 3.07 (1.44 to 4.69) |
| Hypertension and diabetes in place of any comorbidity | 3.51 (1.94 to 5.09) |
| Comorbidity and activity only | 3.56 (1.89 to 5.23) |
| Nine covariates | 2.97 (1.40 to 4.54) |
| All 512 subsets of nine covariates | estimates 2.90 to 4.01; lowest lower limit 1.21; none includes 0 |
| Leave one patient out (adjusted) | 3.02 to 3.70 |
| Overlap-weighted (propensity on the four covariates) | 3.30 (1.87 to 4.73) |

- Residuals: Shapiro-Wilk p = 0.86; Breusch-Pagan p = 0.48; residual SD 1.75 (THA) and 2.13 (HA). Three studentised residuals exceed 2, none exceeds 3.
- Leverage: maximum 0.24, below 2p/n = 0.29. Maximum Cook's distance 0.28. Variance inflation factors at most 1.4.
- The most influential observation is the single low THA score; removing it raises the estimate.
- No covariate is individually significant (comorbidity -0.65, p = 0.34; activity +0.38, p = 0.58; age -0.17 per year, p = 0.056; female +0.87, p = 0.22). The fall from 3.9 to 3.2 is 0.7 points against a standard error of 0.75.
- Seven observations per parameter is thin but tolerable for linear regression. The real limit is overlap: only one THA patient lacked intact cognition and only one did not walk unaided, so those two factors cannot be adjusted for. In the HA group, patients with a comorbidity scored higher (78.9, n = 16) than those without (77.6, n = 5), so comorbidity does not behave as an adverse prognostic factor in these data.

Verdict: a reasonable sensitivity analysis, correctly described as unable to remove confounding. Use t-based limits (D1).

### 4.4 "The gain was similar in the two groups"

Supported, within about one point. Difference in gain 0.33 (95% CI -0.34 to 1.01); 90% CI -0.23 to 0.90; two one-sided tests against a margin of 1 point give p = 0.027. Group-by-visit interaction terms are 0.19, 0.43 and 0.33 (p = 0.49, 0.12, 0.23). Adjusted for the two-week score, the six-month difference is 0.53 (-0.36 to 1.42).

The inference drawn from it is weaker than the wording. The first score was taken two weeks after surgery, so a difference at that visit cannot separate patient selection from an immediate effect of the implant. No pre-injury or pre-operative score exists. "Is what ... would produce" should be softened (section 6).

### 4.5 Multiplicity

Acceptable as declared: one main comparison, the rest labelled exploratory. Across the 12 outcome tests in Tables 2 and 3, a Holm correction changes one result only: the Welch test for mean blood loss (0.014 becomes 0.069). The Mann-Whitney test for blood loss, operative time and all four score comparisons remain below 0.001. The main outcome was chosen after the data were seen; the manuscript says so.

### 4.6 Conclusions against the numbers

No conclusion is contradicted. Three statements need tightening:

1. "so measured differences between the patients explain part of it": the attenuation is within one standard error and varies from 2.9 to 4.0 with the covariate set. "May explain" is the supportable wording.
2. "A constant difference from the first visit is what a difference between the patients ... would produce": see 4.4.
3. "in every case lengthening": not supported for two of five (D2).

The headline statements (3.9 points; 13 minutes; more bleeding; below 10 points; present at two weeks; THA group fitter) all hold under every sensitivity analysis above.

### 4.7 Is "Statistical analysis" accurate and complete?

Accurate, with these gaps:

- The robust estimator (HC3) and the basis of its interval are not stated (D1).
- More sensitivity analyses were run than the two reported (D6).
- The BMI grouping in Methods has no counterpart in Results.
- Not stated: two-sided tests at the 5% level; the quartile definition; the formula for the standardised difference (pooled SD of the two groups; for proportions, the binomial variances); that the Mann-Whitney p value is the tie-corrected normal approximation.
- A threshold of 0.2 for imbalance is lenient (0.1 is usual). With 21 per group the standard error of a standardised difference is about 0.3, so the threshold matters little, but a reviewer may ask.

Software versions are correct.

## 5. Data-quality observations

Stated as facts, without inference about cause.

### 5.1 Distribution of the Harris Hip Score

| | 2 weeks | 1 month | 3 months | 6 months |
| --- | --- | --- | --- | --- |
| THA: SD; range; distinct values | 1.89; 71 to 79; 7 | 1.83; 73 to 81; 7 | 1.80; 75 to 83; 5 | 1.69; 77 to 85; 6 |
| HA: SD; range; distinct values | 2.14; 70 to 79; 8 | 2.43; 70 to 81; 10 | 2.31; 72 to 83; 9 | 2.60; 73 to 85; 10 |

- All 168 scores lie between 70 and 85. No patient scored below 70 at two weeks, although Methods state that weight bearing was deferred for three weeks in some patients.
- In the THA group the minimum and the maximum each rise by exactly 2 points at every visit.
- **No score fell between any two consecutive visits** (0 of 126 intervals). Three intervals show no change, all in the HA group; 39 of 42 patients rose at every visit.
- 120 of 126 between-visit changes were 1, 2 or 3 points; the largest was 4. In the HA group, 18 of 21 patients rose by exactly 2 points from two weeks to one month, and 16 of 21 by exactly 2 from one to three months. In the THA group all 21 rose by 1 or 2 points from three to six months.
- Per-patient gain from two weeks to six months: range 3 to 8, SD 1.08; 30 of 42 gained 5 or 6 points and 36 of 42 gained 5 to 7.
- Correlations between visits are 0.93 to 0.97 overall (0.80 to 0.96 in THA; 0.92 to 0.97 in HA). After removing patient and visit effects within each group, the residual SD is 0.62 points.
- The one patient with a dislocation has a six-month score equal to the HA median, a gain of 6 points and no fall at any visit.
- With a typical SD of 13 to 16 points, 21 patients per group would give a 95% interval of about plus or minus 8 to 10 points for the difference; here it is plus or minus 1.4.

### 5.2 Digit preference

- **Scores:** none. Final digits across the 168 values are evenly spread (12 to 20 each).
- **Operative time:** recorded to the minute; 26 distinct values. Sixteen of 42 are multiples of 5 minutes (expected about 8; binomial p = 0.006): 10 of 21 in the HA group and 6 of 21 in the THA group. The full final-digit distribution does not differ from uniform (p = 0.22).
- **Blood loss:** all 42 values are multiples of 5 mL, 37 are multiples of 10 mL and 11 are multiples of 50 mL; 300 mL occurs six times. The values imply a resolution of 5 to 10 mL for a quantity that Methods describe as partly a visual estimate.
- **Age:** 10 of 42 patients are aged exactly 70, the upper limit of eligibility (4 THA, 6 HA); 4 are aged 55.
- **BMI:** 30 distinct values; 22.4 occurs five times.

### 5.3 Structure of the chart

Rows 1 to 21 are THA and rows 22 to 42 are HA. The chart is sorted by group, so it gives no information on the order of enrolment (relevant to AQ3 and AQ18).

### 5.4 Internal inconsistencies

- **"Functional Results" label against the six-month score.** The label gives Good 25 (THA 20, HA 5) and Fair 17 (THA 1, HA 16), the same margins as a threshold of 80. But four HA patients are labelled against their score: scores of 80 and 82 are labelled fair, and scores of 76 and 78 are labelled good. With the dissertation's threshold of 81, three are inconsistent. The manuscript derives its counts from the scores, which is the right source; the chart needs correcting or explaining.
- **Katz index against cognition.** Both patients with Katz index B had impaired cognition (one mild, one moderate), walked with support and had low activity before injury (impaired cognition against Katz B: Fisher p = 0.024). Of the four patients with moderate impairment, three were Katz A at six months, and one was recorded as highly active before injury. No pre-injury Katz index exists, so Katz B at six months may reflect pre-injury status.
- **Activity against ambulation.** One of the six patients who walked with support was recorded as highly active.
- **Limb length.** Direction missing in two of five entries (D2). The patient with a dislocation also has a limb-length entry without a direction.
- **Comorbidity strings.** "LPD" is undefined; one entry is a past history only (D4).
- **Complication columns** are "No" or "Clean" for all 42 patients, including bone cement implantation syndrome. The serous wound discharge described in Results is not in the chart.
- Occupation is consistent with sex (no male recorded as housewife).

### 5.5 Is the manuscript's wording fair and sufficient?

**Fair, but not sufficient.** "Their SD was about 2 points" is accurate (1.7 to 2.6 within groups). The comparator of 13 to 16 points comes from a trial in patients aged over 80, which should be said or accepted as approximate. What the manuscript omits is the regularity over time: no score ever fell, almost every change between visits was 1 to 3 points, and 36 of 42 patients gained 5 to 7 points. The limitation "we cannot exclude generous scoring at the early visits" addresses the level of the scores, not their uniformity. One added sentence would cover it (section 6, C9). The authors should also be asked for the component scores of the Harris Hip Score or the original proformas (extends AQ22).

## 6. Text corrections

Word counts refer to the main text (currently about 3,003 words excluding headings). Net effect of C1 to C12: **minus 1 word**. Tables and the Abstract are outside the cap; their changes add no net words in any case.

| No. | Section | Current | Corrected | Net words |
| --- | --- | --- | --- | --- |
| C1 | Abstract | "...it was 3.2 points (95% CI 1.7 to 4.7)." | "...it was 3.2 points (95% CI 1.7 to 4.8)." | 0 |
| C2 | Results, Functional outcome | "...the difference was 3.2 points (95% CI 1.7 to 4.7; p < 0.001)." | "...the difference was 3.2 points (95% CI 1.7 to 4.8; p < 0.001)." | 0 |
| C3 | Methods, Statistical analysis | "...by linear regression with robust standard errors." | "...by linear regression with HC3 robust standard errors." | +1 |
| C4 | Methods, Statistical analysis | "Two sensitivity analyses were performed." | "Two sensitivity analyses are reported." | 0 |
| C5 | Methods, Pre-operative assessment | "Body mass index (BMI) was grouped in Asia-Pacific categories, which are lower than the international cut-off values retained by a WHO consultation [19]." | Delete. No BMI category is reported. Reference 19 drops out; the build renumbers. | -22 |
| C6 | Results, Baseline | "The fracture followed a low-energy fall in 41 patients (98%)..." | "The fracture followed a fall in 41 patients (98%)..." | -1 |
| C7 | Results, Operative data | "The medians were 330 mL and 290 mL (p < 0.001)." | "The medians were 330 mL and 290 mL (Mann-Whitney p < 0.001). Three patients (two THA) lost over 500 mL." | +9 |
| C8 | Results, Complications | "A limb-length discrepancy, in every case lengthening of the operated limb, was recorded in one THA patient (2 cm) and four HA patients (0.5 to 2.5 cm). Lengthening was 1 cm or more in one THA and three HA patients." | "A limb-length discrepancy was recorded in one THA patient (2 cm, lengthening) and four HA patients (0.5 to 2.5 cm). It was 1 cm or more in one THA and three HA patients; direction was unrecorded in two HA patients." | 0 |
| C9 | Discussion, Clinical importance | "Their SD was about 2 points, against 13 to 16 points in a randomised trial [11]." | Keep, and add after it: "No score fell between visits; 36 of 42 patients gained 5 to 7 points." | +14 |
| C10 | Discussion, Alternative explanations | "A constant difference from the first visit is what a difference between the patients, rather than an effect of the implant, would produce." | "A constant difference from the first visit suggests a difference between the patients, but cannot exclude an immediate implant effect." | -3 |
| C11 | Discussion, Alternative explanations | "...so measured differences between the patients explain part of it." | "...so measured differences between the patients may explain part of it." | +1 |
| C12 | Table 1 | Row label "Low-energy fall" | "Fall" | 0 |
| C13 | Table 1 footnote | "†Alone or with other conditions." | "†Alone or with other conditions. Any comorbidity includes one HA patient with past tuberculosis only." | table |
| C14 | Table 2 footnote | "Welch's t test for means, Mann-Whitney U test for medians, Fisher's exact test for counts." | "Welch's t test for means, Mann-Whitney U test for the median row, Fisher's exact test for counts." | table |

Sum: 0 + 0 + 1 + 0 - 22 - 1 + 9 + 0 + 14 - 3 + 1 + 0 = **-1**.

If the authors decide that past tuberculosis is not a systemic comorbidity (D4), replace instead: Abstract "(38% vs 76%; p = 0.028)" with "(38% vs 71%; p = 0.062)"; Results "16 of 21 HA patients (76%; p = 0.028)" with "15 of 21 HA patients (71%; p = 0.062)"; Table 1 row with 15 (71), standardised difference 0.71, p 0.062; and quote the adjusted difference as 3.3 (95% CI 1.8 to 4.8). Word count unchanged.

Optional, if words can be found (7 words): in Limitations, after "one HA was unipolar", add "(excluding it, the difference was 3.7 points)".

## 7. New author queries arising from the chart

1. Direction of the limb-length discrepancy for the HA entries of 0.5 cm and 1.5 cm (D2).
2. Four HA rows in which the "Functional Results" label disagrees with the six-month score (5.4).
3. Whether a past history of chest tuberculosis counts as a systemic comorbidity; meaning of "LPD" (D4).
4. Whether the energy of the fall was recorded anywhere (D3).
5. Component scores of the Harris Hip Score, or the original proformas, for all four visits (5.1, extends AQ22).
6. Dates or enrolment order: the chart is sorted by group (5.3, extends AQ3 and AQ18).
7. Timing of the dislocation relative to the visits, given that the patient's score rose at every visit (extends AQ9).

## 8. Reproducibility

My script is at `/tmp/claude-0/-home-user-drkhannaaios/88bc5490-99db-50d9-b5f4-b4142545657c/scratchpad/verify_r12.py` (session scratch space, outside the repository; it prints aggregates only and takes the CSV path as its argument). It should be copied into `analysis/` if the team wants to keep an independent check. The data file was read in place and was not copied, committed or modified.
