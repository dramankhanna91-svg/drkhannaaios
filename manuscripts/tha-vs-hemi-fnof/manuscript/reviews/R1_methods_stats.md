# Reviewer 1 — methodology and biostatistics

Manuscript: *Uncemented total hip arthroplasty versus cemented bipolar hemiarthroplasty for intracapsular femoral neck fracture in patients aged 55 to 70 years: a prospective non-randomised comparative study*

Reviewed: `manuscript/out/manuscript.md` against `raw_materials/experimental_log.md`, `analysis/stats.py` and `analysis/results.md`. Every test was recomputed independently by full enumeration (no simulation). Existing author queries AQ1–AQ16 are not repeated as defects.

## Verdict

**Major revision.** The framing is honest and the transcription is accurate, but the paper is not yet reviewable as submitted. The three reasons that matter most:

1. **The headline inference is weaker than it reads.** The p value attached to the 4.5-point mean difference does not test a mean difference. It tests band distributions, and at six months it is numerically the same test as the 81-point dichotomy that the Discussion itself calls an artefact. There is no confidence interval for the primary outcome, and the "pre-specified primary" label has no support in the thesis.
2. **The analysed cohort is undefined.** Only completers were analysed, the number lost or dead is unknown, and equal groups of exactly 21 in a non-randomised study are unexplained. Complication rates and the "no infection, no re-operation" statements are conditional on completing follow-up.
3. **The statistical methods paragraph does not describe what was done.** Two "exact" tests are Monte Carlo approximations, one of them unseeded and not reproducible. Three reported p values change slightly. Several sentences still overclaim ("statistically robust", "caused", "nearly equivalent", "below accepted thresholds").

All three can be repaired in the text now. None needs new data, although AQ6 (master chart) would supersede most of item 1.

---

## Major issues

### M1. The primary p value is attached to the wrong quantity, and there is no interval estimate

**Text concerned**

- Abstract: "Mean HHS at six months was 82.3 after THA and 77.8 after HA (difference 4.5 points; p < 0.001)."
- Results: "At six months it was 82.3 after THA and 77.8 after HA, a difference of 4.5 points (p < 0.001). The difference was 4.1 points at two weeks (p < 0.001), 4.3 points at one month (p = 0.048) and 3.6 points at three months (p = 0.074)."
- Discussion: "A difference of 4.5 points is statistically robust in our data, but it is small."

**Problem**

The test is a rank test on four five-point bands. At six months the table is 0/0/1/20 against 0/1/16/4. The exact p is 6.8 × 10⁻⁷; Fisher's test on the 81-point dichotomy gives 7.2 × 10⁻⁷. They are the same test in practice. The small p value arises because the two means (82.3 and 77.8) straddle a band boundary, not because a 4.5-point difference is precisely estimated.

The other visits show the same sensitivity. Mean differences are almost constant (3.6 to 4.5 points), yet p ranges from < 0.001 to 0.073. At three months the exact and asymptotic p values are 0.073 and 0.106; at one month 0.048 and 0.041. P values this dependent on band edges and on method should not be interpreted individually.

**Replacement text**

Abstract:

> "Mean HHS at six months was 82.3 after THA and 77.8 after HA, a difference of 4.5 points. Scores were available only in five-point bands; the band distributions differed (p < 0.001)."

Results:

> "At six months it was 82.3 after THA and 77.8 after HA, a difference of 4.5 points. The distribution of score bands differed between the groups (p < 0.001). The difference in means was 4.1 points at two weeks, 4.3 points at one month and 3.6 points at three months. The corresponding p values for the band distributions were < 0.001, 0.048 and 0.073. These tests are sensitive to where the band limits fall and should be read with caution."

Discussion (replace the first sentence of "Clinical importance"):

> "A difference of 4.5 points is small. Its precision cannot be stated, because standard deviations were not available **[AQ6]**."

**Optional interim analysis (no new data).** The band counts and reported means bound the standard deviation. With whole-number scores, the six-month SD cannot exceed 2.4 (THA) or 3.9 (HA). The 95% CI for the mean difference (Welch) can therefore be no wider than 2.5 to 6.5 points. If the authors accept this, add to Results:

> "The band counts limit the possible spread of scores. On the widest spread compatible with the tables, the 95% CI for the six-month difference is 2.5 to 6.5 points."

and to Statistical analysis:

> "Because standard deviations were not available, we derived the largest standard deviation compatible with the band counts and reported means. This gives the widest possible 95% CI for the difference in means."

This bound, not the p value, is what supports the "below 10 points" statement. Add the calculation to `stats.py` so that it is reproducible. Remove it when AQ6 supplies real SDs.

### M2. "Pre-specified primary" is not supported by the source

**Text concerned**

- Statistical analysis: "The six-month HHS was the single pre-specified primary comparison; other comparisons are exploratory and were not adjusted for multiplicity."
- Abstract and Outcome measures: "The primary outcome was the Harris Hip Score (HHS) at six months."

**Problem**

The experimental log records no primary outcome in the thesis. The thesis reports HHS at four visits and a "mean of means". The six-month designation first appears in the drafting brief (`idea.md`). Calling it pre-specified is not defensible. Choosing the final visit is reasonable, but it was chosen after the data were seen.

**Replacement text**

> "The study protocol did not name a primary outcome **[AQ17]**. For this report we took the HHS at the final visit, six months, as the main comparison. All other comparisons are exploratory. No adjustment was made for multiplicity."

In the Abstract and Outcome measures, replace "The primary outcome was" with "The main outcome was". In Table 3, replace "(primary outcome)" with "(main outcome)". If AQ17 confirms a protocol-defined primary outcome, restore the original wording and cite the protocol.

### M3. The Statistical analysis paragraph does not match `stats.py`

**Text concerned**

- "Operative time, blood loss and HHS were recorded in ordered bands and were compared between groups with the exact Mann–Whitney U test"
- "Fisher's exact test, or the Fisher–Freeman–Halton exact test when there were more than two categories"

**Problems**

1. The variables were not *recorded* in bands. Means, ranges and maxima exist, so they were recorded as continuous values and *tabulated* in bands. The analysis used bands only because the analysts had no patient-level data. The Methods must say so.
2. `perm_p()` is a 200,000-draw Monte Carlo permutation test, not an exact test. It is seeded and close, but one reported value differs from the true exact value (three months: 0.074 reported, 0.073 exact).
3. `stats.fisher_exact()` on an r × c table in SciPy 1.17 defaults to an **unseeded** Monte Carlo test with 9,999 resamples. Eight repeated calls gave BMI p values from 0.038 to 0.046. The printed values are not reproducible. True exact values: BMI 0.0435, cognition 0.184, occupation 0.069, Garden 1.00.

**Corrections to reported values**

| Location | Reported | Exact |
| --- | --- | --- |
| Table 1 and Results, BMI category | 0.043 | **0.044** |
| Table 1, cognition | 0.20 | **0.18** |
| Table 3 and Results, HHS at three months | 0.074 | **0.073** |
| Experimental log, occupation | 0.067 | **0.069** |

No conclusion changes.

**Instruction for `stats.py`**

Replace both Monte Carlo routines with full enumeration of all tables with the observed margins (multivariate hypergeometric probabilities). There are at most a few thousand tables. For the rank test, sum the probabilities of tables whose mid-rank sum is at least as far from its expectation as the observed one. For Fisher–Freeman–Halton, sum the probabilities of tables no more probable than the observed one. Results are then exact and deterministic.

**Replacement paragraph (whole of "Statistical analysis")**

> "Patient-level data were not available for this analysis. All tests were computed from the frequency tables of the dissertation **[AQ6]**. Categorical variables are presented as counts and percentages. They were compared with Fisher's exact test, or the Fisher–Freeman–Halton exact test for more than two categories. Differences in proportions are given with Newcombe hybrid-score 95% confidence intervals. Operative time, blood loss and HHS had been tabulated in ordered bands. Band distributions were compared with an exact permutation form of the Mann–Whitney U test, using mid-ranks for ties. These p values test a shift in band distribution, not a difference in means. Group means are reported descriptively, without standard deviations. The protocol did not name a primary outcome **[AQ17]**; we took the six-month HHS as the main comparison. All other comparisons are exploratory, and none was adjusted for multiplicity. Each visit was analysed separately; change within patients could not be modelled. No adjustment for baseline imbalance was attempted because of the sample size. Two-sided p values are reported. Analyses were performed with Python 3.11 and SciPy 1.17."

**Are the test choices defensible?** Yes, once described correctly. A conditional permutation rank test is valid for ordered categories with heavy ties, and the exact form is preferable to the normal approximation here. The asymptotic and exact values diverge at one and three months, which confirms that choice. The limitation is information loss from banding, not the validity of the test.

### M4. "Completers only" is under-reported, and the 21/21 split is unexplained

**Text concerned**

- Participants: "Patients who did not complete six months of follow-up were not analysed **[AQ3]**. The analysed cohort comprised 42 patients"
- Limitations: "The sample was small, was not based on a power calculation, and included only patients who completed follow-up."
- Abstract: "There was no infection or re-operation in either group."
- Complications: "There was no surgical-site infection, stem loosening, acetabular erosion or re-operation in either group during six months of follow-up"

**Problem**

Exclusion after enrolment is a post-baseline selection, not an eligibility criterion. Patients who die, dislocate, become infected or are re-operated elsewhere are the ones most likely to be lost. Every outcome is therefore conditional on survival and attendance, and complication counts are minimum estimates. One clause in the limitations is not enough. STROBE items 13 and 14 require numbers at each stage. A non-randomised study that ends with exactly 21 patients per arm also needs an explanation (quota, alternation, matching or post hoc trimming).

**Replacement and additions**

Participants (replace the sentence):

> "The analysis was restricted to patients who completed the six-month visit. **[AQ3: n]** patients were enrolled; **[n]** in the THA group and **[n]** in the HA group were lost or died before six months and were not analysed. Enrolment was **[AQ18: consecutive / stopped when 21 patients in each group had completed follow-up]**."

Add a participant flow diagram (new Figure 1; renumber the others) with AQ3 placeholders: assessed, eligible, operated by group, lost, died, analysed.

Abstract, Methods (add after "(n = 21)"):

> "Only patients who completed six months of follow-up were analysed."

Abstract, Results (replace):

> "One HA dislocated. No deep infection or re-operation was recorded among patients who completed follow-up."

Limitations (replace the clause with):

> "Only patients who completed six months of follow-up were analysed, and the number lost or dead is not reported **[AQ3]**. Patients with early failure or death may be under-represented. Complication rates are therefore minimum estimates, and the direction of any bias in the functional comparison is unknown."

### M5. Residual causal and overclaiming language

| # | Location | Current text | Replacement |
| --- | --- | --- | --- |
| a | Abstract, Results | "THA took longer (83 vs 69 minutes) and caused more blood loss (396 vs 305 mL) (both p < 0.001)." | "THA took longer (83 vs 69 minutes) and was associated with more blood loss (396 vs 305 mL) (both p < 0.001)." |
| b | Abstract, Results | "The THA group had fewer comorbidities (38% vs 76%; p = 0.028)" | "Fewer THA patients had a comorbidity (38% vs 76%; p = 0.028)" |
| c | Abstract, Conclusion; main Conclusion | "The difference was below accepted thresholds of clinical importance" / "The difference in function was below accepted thresholds of clinical importance" | "The difference was smaller than the 10-point threshold used in a trial in this age group" |
| d | Discussion, Clinical importance | "On either benchmark, the average patient in our HA group functioned about as well as the average patient in our THA group." | "Against either benchmark, the difference in mean scores is small. The two benchmarks are not equivalent: one is a between-group difference, the other a change within patients." |
| e | Discussion, Comparison | "The size of the difference matches the randomised literature closely." | "The size of the difference is similar to that in randomised trials." |
| f | Discussion, Clinical importance | "This contrast is largely an effect of dichotomisation." | "This contrast probably reflects dichotomisation." |
| g | Discussion, Alternative explanations | "This would have biased our comparison against THA, not towards it." | "This would be expected to bias our comparison against THA, not towards it." |
| h | Implications | "Cemented bipolar HA was quicker, caused less bleeding and gave nearly equivalent early function in patients who were, on average, less fit." | "Cemented bipolar HA was quicker and was associated with less bleeding. Early function was only slightly lower, in patients who were on average less fit." |
| i | Results, Baseline | "The groups were similar in sex, socio-economic class and fracture type, but the THA group was fitter (Table 1)." | "Socio-economic class and fracture type were balanced. The THA group included more women (67% vs 48%) and was fitter (Table 1)." |
| j | Results, Complications | "Complications were infrequent and did not differ significantly between the groups (Table 2)." | "Complications are listed in Table 2. The study was too small to compare their frequency." |
| k | Discussion, first paragraph | "Complications were few in both groups." | "One dislocation and five cases of limb lengthening were recorded." |
| l | Results, Complications; Table 2 | "There was no surgical-site infection…" with a culture-treated wound discharge reported in the previous sentence | "No deep surgical-site infection, stem loosening, acetabular erosion or re-operation was recorded…" Add a Table 2 row "Wound discharge treated with antibiotics, n" **[AQ9]**. A wound treated with culture-directed antibiotics may meet the CDC definition of superficial infection. |

Point (c) matters most. "Accepted thresholds" implies a consensus MCID for between-group differences in fracture patients. The Discussion itself says none was found. The 16 to 18 points from Singh et al. are within-patient improvement thresholds and should not be used as a benchmark for a between-group difference in the Abstract or Conclusion.

### M6. Confounding is acknowledged but not adequately described

**Text concerned**

- Results: "BMI category also differed between the groups (p = 0.043)."
- Table 1 (p values only; occupation omitted).
- "Alternative explanations" (selection and fixation only).

**Problems and fixes**

1. **Table 1 relies on p values with 21 per group.** Add a standardised-difference column; it needs no new data. Values for the binary rows: female sex 0.39; low socio-economic class 0.27; any comorbidity 0.83; hypertension 0.71; diabetes 0.56; walking without support 0.57; high activity 0.71; intact cognition 0.57; displaced fracture 0.15. Add to Statistical analysis: "Baseline balance was summarised with standardised differences; values above 0.2 were taken to indicate imbalance." By this measure sex, walking ability and cognition are also imbalanced, which the p values hide.
2. **The BMI sentence misleads.** It sits in a paragraph arguing that the THA group was fitter, but the difference has no direction. BMI of 25 or more was equally common (52% vs 57%; p = 1.00), and an ordinal test gives p = 0.16. Replace with: "BMI categories were distributed differently (p = 0.044), without a consistent direction; BMI of 25 kg/m² or more was equally common (52% vs 57%)."
3. **Occupation is in the log but not in Table 1** (retired 6 vs 13, labourer 5 vs 1; exact p = 0.069). It bears directly on pre-injury demand. Add the row, or state why it is omitted (the thesis is internally inconsistent on it).
4. **Two alternative explanations are missing.** Add to "Alternative explanations":

> "The third is assessment. The Harris Hip Score was recorded by the treating team, who knew which operation had been performed."

> "The difference was already 4.1 points at two weeks and did not widen. An effect of the implant would be expected to emerge with rehabilitation. A constant difference from the first visit is more consistent with a difference between the patients than between the implants. No pre-operative or pre-injury score was available to test this."

5. **STROBE item 9 (bias) has no Methods text.** Add to Methods a short subsection "Bias": "Allocation and outcome assessment were not blinded. The same approach, follow-up schedule and proforma were used in both groups. No other measure was taken to limit selection or assessment bias."

---

## Minor issues

**m1. Non-standard threshold for a "good" result.** "a score of 81 or more was classed as a good result … (below 70 poor, 71 to 80 fair, 81 to 90 good, 91 to 100 excellent)". The conventional grading is 80 to 89 good. The scale as written also leaves a score of exactly 70 unclassified. With scores clustered near 80, the choice matters. Add: "This differs by one point from the conventional grading (80 to 89 good). Because scores were banded at 76 to 80, the conventional threshold could not be applied **[AQ8]**." Change "below 70 poor" to "70 or below poor" if the proforma allows.

**m2. Zero-event statement — correct, but name the method.** "the upper 95% confidence limit for zero events in 21 patients is 16%" is right for the exact (Clopper–Pearson) two-sided interval (16.1%). Replace with: "the exact two-sided 95% confidence interval for zero events in 21 patients extends to 16%".

**m3. Complications need intervals, not p values.** Add to Table 2 or the text: dislocation difference −4.8 percentage points (95% CI −22.7 to 11.2); limb-length discrepancy −14.3 (−35.6 to 6.9). These show what the study cannot exclude.

**m4. Implausible one-month mean in the THA group.** With 6, 14 and 1 patients in the 71–75, 76–80 and 81–85 bands, the highest possible mean is 78.8. The reported mean is 78.6. This requires nearly every patient to score exactly 75, 80 or 85. Between two weeks and one month the band distribution also worsens slightly (5/16/0 to 6/14/1) while the mean rises 2.1 points. Arithmetically possible, but it suggests a transcription error or strong digit preference. See AQ22.

**m5. Table 2 blood-loss bands.** The table shows three bands; the test used the six bands of the thesis. Either show all six (1/16/2/0/1/1 and 13/7/0/1/0/0) or add to the footnote: "The test used the original 100-mL bands." (With three bands the exact p is 0.00009; no change.)

**m6. Figure 1.** The y-axis starts at 68 and no dispersion is shown, so a 4-point gap fills a third of the panel. Add to the legend: "The vertical axis is truncated. Standard deviations were not available, so no error bars are shown **[AQ6]**."

**m7. Measurement (STROBE items 7 and 8).** Unblinded scoring by the treating team appears only under Limitations. Move it to Outcome measures: "The HHS and Katz index were recorded by the treating team, who were aware of the procedure." Define "high pre-injury activity level", "systemic comorbidity", dislocation and limb-length discrepancy (method and threshold) **[AQ9, AQ21]**. A 0.5-cm lengthening is counted as a complication; say so or set a threshold.

**m8. Weight bearing as a co-intervention.** "Weight bearing … began on the first post-operative day or was deferred for three weeks, according to the intra-operative stability of the implant." This probably differed between an uncemented and a cemented stem and directly affects early HHS. Report it by group **[AQ19]** and add to Limitations: "Weight bearing was individualised and was not recorded by group."

**m9. Additional limitations to state.** (i) "Blood loss was a visual and volumetric estimate made by the unblinded team; haemoglobin change and transfusion were not recorded." (ii) "The four visits were analysed separately." (iii) "Surgeon, time to surgery and ASA grade were not recorded by group." (iv) "The Harris Hip Score is clinician-rated and has not been validated for hip fracture." (v) Generalisability: "The results apply to patients fit for arthroplasty who attend follow-up at a public teaching hospital."

**m10. Radiographic outcomes.** Methods state "Radiographs were taken at each visit", and the thesis lists cup inclination, subsidence and heterotopic ossification. Only loosening and erosion are reported. Report the others or state they were not analysed **[AQ23]**.

**m11. Fragile secondary p values.** Do not describe one month (p = 0.048) as significant and three months (p = 0.073) as not. The replacement text in M1 avoids this.

**m12. Garden II fractures.** Five undisplaced fractures were treated by arthroplasty, while the Introduction argues from displaced fractures. Add one sentence of justification or acknowledge it.

**m13. Level of evidence.** A prospective comparative study is usually Level II. "Level III" is a defensible downgrade given completers-only analysis and the AQ1 uncertainty, but say why, or use II if AQ1 and AQ3 resolve cleanly.

**m14. Data availability.** "The de-identified data … are available … on request" presumes the master chart exists. Tie to AQ6.

### STROBE summary (items not yet met in the text)

| Item | Status | Fix |
| --- | --- | --- |
| 5 Setting: recruitment and follow-up dates | Partial | AQ1, AQ2; give recruitment and follow-up periods separately |
| 6 Selection of participants | Not met | M4; state whether enrolment was consecutive (AQ18) |
| 7–8 Variables, measurement | Partial | m7 |
| 9 Bias | Not met | M6.5 |
| 10 Study size | Partial | Explain how 21 per group arose (AQ18) |
| 11 Quantitative variables | Not met | M3 (banding explained honestly) |
| 12 Statistical methods, missing data | Partial | M3, M4 |
| 13–14 Participants, flow, follow-up | Not met | M4, flow diagram |
| 16 Estimates with precision | Not met for main outcome | M1 |
| 21 Generalisability | Partial | m9(v) |

### Internal consistency

Abstract, text, Tables 1–3, figure legends, `figures.py` data and the experimental log agree on every count, percentage, mean and difference I checked (age, sex, mechanism, displacement, comorbidity, activity, operative time, blood loss, all four HHS visits, gains of 5.8 and 5.4, 20/21 vs 4/21, Katz, complications). Exceptions:

1. The three p values corrected in M3.
2. "No surgical-site infection" (Results, Table 2, Abstract "no infection") sits beside a wound discharge treated with culture-directed antibiotics (M5-l).
3. "Complications were few" (Discussion) against six events in 42 patients, five of them in the HA group (M5-k).
4. Table 2 presents three blood-loss bands; the p value comes from six (m5).
5. The grading scale in Methods has a gap at 70, while Table 3 uses "<71" (m1).
6. Figure 2 is cited for the six-month dichotomy but shows all visits; acceptable, no change needed.

Outside my remit, for Reviewer 2 to verify: that Bartels et al. "pre-specified 10 points as the minimal clinically important difference", since the Conclusion now rests on it.

---

## Recomputed statistics (reported vs recomputed)

All recomputed values are exact (full enumeration of tables with fixed margins); none uses simulation.

| Quantity | Reported | Recomputed | Agrees |
| --- | --- | --- | --- |
| Female sex, 14 vs 10 (Fisher) | 0.35 | 0.350 | Yes |
| Low socio-economic class, 17 vs 19 | 0.66 | 0.663 | Yes |
| Low-energy fall, 20 vs 21 | 1.00 | 1.000 | Yes |
| Any comorbidity, 8 vs 16 | 0.028 | 0.0278 | Yes |
| Hypertension, 6 vs 13 | 0.062 | 0.0616 | Yes |
| Diabetes, 3 vs 8 | 0.16 | 0.159 | Yes |
| Walking without support, 20 vs 16 | 0.18 | 0.184 | Yes |
| High activity, 15 vs 8 | 0.062 | 0.0616 | Yes |
| Cognition, 3 categories (FFH) | 0.20 | **0.184 → 0.18** | **No** |
| BMI, 4 categories (FFH) | 0.043 | **0.0435 → 0.044** | **No** (rounding; Monte Carlo) |
| Garden type, 3 categories (FFH) | 1.00 | 1.000 | Yes |
| Occupation, 4 categories (FFH; log only) | 0.067 | **0.0687 → 0.069** | **No** |
| Operative time, 4 bands (exact rank test) | < 0.001 | 0.00018 | Yes |
| Blood loss, 6 bands | < 0.001 | 0.00007 | Yes |
| HHS 2 weeks | < 0.001 | 0.00008 | Yes |
| HHS 1 month | 0.048 | 0.0485 (asymptotic 0.041) | Yes |
| HHS 3 months | 0.074 | **0.0728 → 0.073** (asymptotic 0.106) | **No** |
| HHS 6 months | < 0.001 | 6.8 × 10⁻⁷ | Yes |
| HHS ≥ 81 at 6 months, 20 vs 4 (Fisher) | < 0.001 | 7.2 × 10⁻⁷ | Yes |
| Difference 20/21 − 4/21, Newcombe 95% CI | 76 (49 to 88) | 76.2 (48.6 to 88.2) | Yes |
| Katz index A, 21 vs 19 | 0.49 | 0.488 | Yes |
| Dislocation, 0 vs 1 | 1.00 | 1.000 | Yes |
| Limb-length discrepancy, 1 vs 4 | 0.34 | 0.343 | Yes |
| Upper 95% limit, 0 events in 21 | 16% | 16.1% (Clopper–Pearson, two-sided); 15.5% Wilson; 13.3% one-sided | Yes; name the method |
| Software | Python 3.11, SciPy 1.17 | Python 3.11.18, SciPy 1.17.1 | Yes |

Additional values offered for the revision (not in the manuscript): largest SD compatible with the six-month bands 2.4 (THA) and 3.9 (HA); widest 95% CI for the six-month mean difference 2.5 to 6.5 points; BMI as an ordered variable, exact p = 0.16; BMI ≥ 25 kg/m², 11 vs 12, p = 1.00.

---

## Suggested additional author queries

| No. | Query | Why |
| --- | --- | --- |
| AQ17 | Did the protocol approved by the ethics committee name a primary outcome and time point? If so, quote it. | Decides whether "pre-specified" can be used (M2). |
| AQ18 | How did exactly 21 patients per group arise? Was enrolment consecutive? Was there a target per group, alternation or matching, or were patients removed to equalise the groups? | Equal arms without randomisation will be questioned; affects design label and AQ13. Extends AQ3 and AQ4. |
| AQ19 | How many patients in each group began full weight bearing on day 1, and how many were deferred for three weeks? | Co-intervention that directly affects early HHS (m8). |
| AQ20 | Who recorded the HHS and Katz index (operating surgeon, resident, physiotherapist)? Who estimated blood loss? How many surgeons operated, of what seniority, in each group? | STROBE item 8; detection and performance bias. |
| AQ21 | Definitions used for "high pre-injury activity level" and "systemic comorbidity". Are ASA grade and time from injury to surgery available by group? | Undefined confounders; standard baseline variables. |
| AQ22 | Please check the one-month THA values against the master chart: mean 78.6 with bands 0/6/14/1. Also give the number of patients in each group scoring exactly 80 at six months. | The mean is at the upper limit of what the bands allow (m4); the second item allows the conventional 80-point grading (m1, extends AQ8). |
| AQ23 | Were cup inclination, stem subsidence and heterotopic ossification measured? Report the results or confirm they were not analysed. | Outcomes listed in the thesis methods but not reported (m10). |
| AQ24 | Was any pre-operative or recalled pre-injury Harris Hip Score recorded? | Would allow the two-week difference to be interpreted (M6.4). |

Extension to existing AQ9: state whether the wound culture grew an organism, so that the event can be classified against CDC criteria.
