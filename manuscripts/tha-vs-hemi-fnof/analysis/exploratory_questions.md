# Exploratory alternative research questions (THA vs HA, femoral neck fracture, n = 42)

> **Multiplicity warning.** About 40 comparisons were screened without any correction for multiplicity (the tables print 110 p values in all because pooled, within-group, adjusted and rank-based variants overlap; 15 are headline comparisons used in the summary). At alpha 0.05 about two nominal p < 0.05 are expected by chance among 40 independent tests, and more among the overlapping rows printed here, so any single p < 0.05 below is hypothesis-generating, not evidence. Null results are reported in full. Sample is 21 THA versus 21 HA, age 55-70, non-randomised, with strong baseline imbalance (comorbidity, activity, cognition), so adjusted contrasts are fragile.

Methods: Welch t test (with Mann-Whitney p shown in the estimate cell) for two-group comparisons; Fisher exact (conditional OR) and Fisher-Freeman-Halton for tables; OLS with HC3 standard errors and t-based inference for adjusted models; Spearman/Pearson with Fisher-z CIs (Spearman SE 1.06/sqrt(n-3)); Firth penalised logistic as sensitivity. Cells with n < 5 are flagged and given no SD or CI; cells with n < 2 are suppressed. Estimates are first-named group minus second-named unless stated. Only aggregate values appear. Coding is copied from `patient_level.py`.

## Sanity check against the published analysis

| Quantity | Reproduced | Published | Status |
|---|---|---|---|
| HHS 6 mo THA mean | 82.48 | 82.5 | OK |
| HHS 6 mo THA SD | 1.69 | 1.7 | OK |
| HHS 6 mo HA mean | 78.57 | 78.6 | OK |
| HHS 6 mo HA SD | 2.60 | 2.6 | OK |
| Operative time THA | 81.43 | 81.4 | OK |
| Operative time HA | 68.57 | 68.6 | OK |
| Blood loss THA | 373.57 | 374 | OK |
| Blood loss HA | 300.48 | 300 | OK |
| Comorbidity THA (n) | 8.00 | 8 | OK |
| Comorbidity HA (n) | 16.00 | 16 | OK |
| High activity THA (n) | 15.00 | 15 | OK |
| High activity HA (n) | 8.00 | 8 | OK |
| Intact cognition THA (n) | 20.00 | 20 | OK |
| Intact cognition HA (n) | 15.00 | 15 | OK |

All quantities reproduce, so the coding matches the published analysis.

## A. What drove the choice of operation?

| Test | n | Estimate (95% CI) | p | Plain reading |
|---|---|---|---|---|
| Multivariable logistic (plain): Any comorbidity | 42 | OR 0.15 (0.03 to 0.80) | 0.027 | Nominal signal, lower odds of THA; exploratory and uncorrected |
| Multivariable logistic (plain): High pre-injury activity | 42 | OR 3.38 (0.66 to 17.34) | 0.144 | Weak hint (higher odds of THA); compatible with no effect |
| Multivariable logistic (plain): Intact cognition | 42 | OR 4.45 (0.39 to 51.48) | 0.232 | No clear evidence of an effect; CI wide |
| Multivariable logistic (plain): Age (per year) | 42 | OR 0.99 (0.84 to 1.16) | 0.865 | No clear evidence of an effect; CI wide |
| Multivariable logistic (plain): Female sex | 42 | OR 4.07 (0.78 to 21.32) | 0.097 | Weak hint (higher odds of THA); compatible with no effect |
| Plain logistic c-statistic (apparent) | 42 | 0.81 (0.68 to 0.94) | NA | Apparent discrimination, not optimism-corrected |
| Multivariable logistic (Firth, sensitivity): Any comorbidity | 42 | OR 0.21 (0.04 to 0.97) | 0.046 | Nominal signal, lower odds of THA; exploratory and uncorrected |
| Multivariable logistic (Firth, sensitivity): High pre-injury activity | 42 | OR 2.87 (0.60 to 13.78) | 0.187 | No clear evidence of an effect; CI wide |
| Multivariable logistic (Firth, sensitivity): Intact cognition | 42 | OR 2.95 (0.34 to 25.36) | 0.324 | No clear evidence of an effect; CI wide |
| Multivariable logistic (Firth, sensitivity): Age (per year) | 42 | OR 0.99 (0.85 to 1.15) | 0.866 | No clear evidence of an effect; CI wide |
| Multivariable logistic (Firth, sensitivity): Female sex | 42 | OR 3.13 (0.68 to 14.54) | 0.144 | Weak hint (higher odds of THA); compatible with no effect |
| Firth c-statistic (apparent) | 42 | 0.82 (0.69 to 0.95) | NA | Apparent discrimination, not optimism-corrected |
| Univariable exact: Any comorbidity (THA vs HA) | 21 / 21 | OR 0.20 (0.04 to 0.86); 8/21 vs 16/21 | 0.028 | Nominal signal, more frequent in HA; exploratory and uncorrected |
| Univariable exact: High pre-injury activity (THA vs HA) | 21 / 21 | OR 3.92 (0.95 to 18.18); 15/21 vs 8/21 | 0.062 | Weak hint (more frequent in THA); compatible with no effect |
| Univariable exact: Intact cognition (THA vs HA) | 21 / 21 | OR 7.65 (0.80 to 385.93); 20/21 vs 15/21 | 0.093 | Weak hint (more frequent in THA); compatible with no effect |
| Univariable exact: Female sex (THA vs HA) | 21 / 21 | OR 2.16 (0.54 to 9.23); 14/21 vs 10/21 | 0.350 | No clear evidence of an effect; CI wide |
| Univariable exact: walking without support before injury | 21 / 21 | OR 6.01 (0.59 to 310.05); 20/21 vs 16/21 | 0.184 | No clear evidence of an effect; CI wide |
| Occupation vs group (Fisher-Freeman-Halton exact) | 21 / 21 | Employed: 1/0; Housewife: 10/7; Labourer: 5/1; Retired: 5/13 (THA/HA) | 0.042 | Nominal signal, occupation mix differs; exploratory and uncorrected |

- Note: Events per variable is about 4 (21 THA, 5 predictors); expect unstable ORs. Comorbidity, activity and cognition are strongly correlated with one another and with surgeon choice, so the model describes allocation, not causes. Cell n < 5 in occupation (Employed n = 1).

## B. Does age modify the THA-HA difference in six-month HHS?

| Test | n | Estimate (95% CI) | p | Plain reading |
|---|---|---|---|---|
| THA - HA six-month HHS within age 55-64 | 8 / 6 | +3.2 (-0.4 to +6.8); means 83.0 (1.2) vs 79.8 (3.4); MWU p=0.064 | 0.074 | Weak hint (higher in THA); compatible with no effect |
| THA - HA six-month HHS within age 65-70 | 13 / 15 | +4.1 (+2.5 to +5.7); means 82.2 (1.9) vs 78.1 (2.1); MWU p<0.001 | <0.001 | Nominal signal, higher in THA; exploratory and uncorrected |
| Interaction group x age band (>=65), OLS HC3 | 42 | +0.92 (-2.69 to +4.53) | 0.609 | No clear evidence of an effect; CI wide |
| Interaction group x age (per year, centred), OLS HC3 | 42 | +0.21 (-0.08 to +0.51) | 0.151 | No clear evidence of an effect; CI wide |
| Age main effect on HHS in HA (slope per year) | 21 | -0.28 (-0.53 to -0.04) (at THA = 0) | 0.025 | Nominal signal, older age lower HHS in HA; exploratory and uncorrected |

- Note: Age-band cells by group: THA 55-64 n=8, THA 65-70 n=13, HA 55-64 n=6, HA 65-70 n=15.

## C. Sex: outcomes within group and sex x group interaction

| Test | n | Estimate (95% CI) | p | Plain reading |
|---|---|---|---|---|
| Female - male six-month HHS, within THA | 14 / 7 | -0.4 (-1.8 to +1.0); means 82.4 (1.9) vs 82.7 (1.1); MWU p=0.757 | 0.600 | No clear evidence of an effect; CI wide |
| Female - male operative time (min), within THA | 14 / 7 | -2.8 (-11.3 to +5.8); means 80.5 (10.0) vs 83.3 (7.9); MWU p=0.390 | 0.498 | No clear evidence of an effect; CI wide |
| Female - male blood loss (mL), within THA | 14 / 7 | +62 (-16 to +141); means 394.3 (133.8) vs 332.1 (22.3); MWU p=0.431 | 0.112 | Weak hint (higher in women); compatible with no effect |
| Female - male six-month HHS, within HA | 10 / 11 | +1.6 (-0.7 to +3.9); means 79.4 (1.7) vs 77.8 (3.1); MWU p=0.079 | 0.162 | No clear evidence of an effect; CI wide |
| Female - male operative time (min), within HA | 10 / 11 | +0.8 (-6.7 to +8.3); means 69.0 (6.5) vs 68.2 (9.7); MWU p=0.972 | 0.821 | No clear evidence of an effect; CI wide |
| Female - male blood loss (mL), within HA | 10 / 11 | -13 (-71 to +44); means 293.5 (22.6) vs 306.8 (83.7); MWU p=0.502 | 0.621 | No clear evidence of an effect; CI wide |
| Interaction group x female sex on six-month HHS, OLS HC3 | 42 | -1.94 (-4.64 to +0.76) | 0.154 | No clear evidence of an effect; CI wide |

- Note: Cells: HA M n=11, HA F n=10, THA M n=7, THA F n=14.

## D. BMI, operative time and blood loss

| Test | n | Estimate (95% CI) | p | Plain reading |
|---|---|---|---|---|
| BMI vs operative time, spearman (pooled) | 42 | -0.28 (-0.55 to 0.04) | 0.069 | Weak hint (negative); compatible with no effect |
| BMI vs operative time, spearman (THA) | 21 | -0.12 (-0.54 to 0.36) | 0.619 | No clear evidence of an effect; CI wide |
| BMI vs operative time, spearman (HA) | 21 | -0.44 (-0.75 to 0.01) | 0.044 | Nominal signal, negative; exploratory and uncorrected |
| BMI vs blood loss, spearman (pooled) | 42 | -0.23 (-0.51 to 0.10) | 0.142 | Weak hint (negative); compatible with no effect |
| BMI vs blood loss, spearman (THA) | 21 | -0.24 (-0.62 to 0.24) | 0.300 | No clear evidence of an effect; CI wide |
| BMI vs blood loss, spearman (HA) | 21 | -0.05 (-0.49 to 0.41) | 0.829 | No clear evidence of an effect; CI wide |
| OLS operative time (min per kg/m2) ~ BMI + group: `bmi` | 42 | -0.81 (-1.68 to +0.07) | 0.070 | Weak hint (negative direction); compatible with no effect |
| OLS blood loss (mL per kg/m2) ~ BMI + group: `bmi` | 42 | -1.8 (-8.2 to +4.7) | 0.584 | No clear evidence of an effect; CI wide |
| BMI>=25 minus <25, operative time (min), pooled | 23 / 19 | -4.5 (-11.1 to +2.0); means 73.0 (11.7) vs 77.5 (9.3); MWU p=0.149 | 0.171 | No clear evidence of an effect; CI wide |
| OLS operative time (min) ~ BMI>=25 + group: `bmi25` | 42 | -3.9 (-9.5 to +1.7) | 0.168 | No clear evidence of an effect; CI wide |
| BMI>=25 minus <25, blood loss (mL), pooled | 23 / 19 | -1 (-60 to +58); means 336.7 (115.0) vs 337.4 (72.4); MWU p=0.368 | 0.983 | No clear evidence of an effect; CI wide |
| OLS blood loss (mL) ~ BMI>=25 + group: `bmi25` | 42 | +3 (-57 to +63) | 0.923 | No clear evidence of an effect; CI wide |

- Note: BMI>=25 cells: THA 11/21, HA 12/21 (n with BMI>=25 / group size).

## E. Recovery trajectory

| Test | n | Estimate (95% CI) | p | Plain reading |
|---|---|---|---|---|
| Gain 2 wk to 1 mo, mean (SD) | 21 / 21 | THA 2.0 (0.7); HA 1.9 (0.7) | NA | Descriptive |
| THA - HA gain 2 wk to 1 mo | 21 / 21 | +0.19 (-0.22 to +0.60); means 2.0 (0.7) vs 1.9 (0.7); MWU p=0.496 | 0.357 | No clear evidence of an effect; CI wide |
| Gain 1 to 3 mo, mean (SD) | 21 / 21 | THA 2.2 (1.0); HA 2.0 (0.6) | NA | Descriptive |
| THA - HA gain 1 to 3 mo | 21 / 21 | +0.24 (-0.28 to +0.76); means 2.2 (1.0) vs 2.0 (0.6); MWU p=0.467 | 0.361 | No clear evidence of an effect; CI wide |
| Gain 3 to 6 mo, mean (SD) | 21 / 21 | THA 1.6 (0.5); HA 1.7 (0.9) | NA | Descriptive |
| THA - HA gain 3 to 6 mo | 21 / 21 | -0.10 (-0.55 to +0.36); means 1.6 (0.5) vs 1.7 (0.9); MWU p=0.889 | 0.675 | No clear evidence of an effect; CI wide |
| Gain total 2 wk to 6 mo, mean (SD) | 21 / 21 | THA 5.9 (1.1); HA 5.6 (1.0) | NA | Descriptive |
| THA - HA gain total 2 wk to 6 mo | 21 / 21 | +0.33 (-0.34 to +1.01); means 5.9 (1.1) vs 5.6 (1.0); MWU p=0.348 | 0.325 | No clear evidence of an effect; CI wide |
| Share of total gain achieved by 1 month, THA (ratio of means, bootstrap CI) | 21 | 35% (31% to 39%) | NA | Descriptive |
| Share of total gain achieved by 1 month, HA (ratio of means, bootstrap CI) | 21 | 33% (29% to 37%) | NA | Descriptive |
| Difference in share by 1 month, THA - HA (bootstrap) | 21 / 21 | +1 pts (-5 to +8) | 0.689 | No clear evidence of an effect; CI wide |
| Share of total gain achieved by 3 months, THA (ratio of means, bootstrap CI) | 21 | 73% (69% to 76%) | NA | Descriptive |
| Share of total gain achieved by 3 months, HA (ratio of means, bootstrap CI) | 21 | 69% (63% to 75%) | NA | Descriptive |
| Difference in share by 3 months, THA - HA (bootstrap) | 21 / 21 | +3 pts (-3 to +10) | 0.353 | No clear evidence of an effect; CI wide |
| Group x visit interaction, mixed model likelihood-ratio test (df 3) | 42 patients x 4 visits | chi2 = 2.9 | 0.415 | No clear evidence of an effect; CI wide |

- Note: Gain shares are ratios of group mean gains; a patient-level share is unstable when a patient's total gain is small. Bootstrap (5000 resamples within group, fixed seed); the p value is the two-sided bootstrap proportion.

## F. Limb-length discrepancy and six-month HHS

| Test | n | Estimate (95% CI) | p | Plain reading |
|---|---|---|---|---|
| Six-month HHS, discrepancy minus none, pooled | 5 / 37 | -2.6 (-6.7 to +1.4); means 78.2 (3.3) vs 80.8 (2.8); MWU p=0.095 | 0.155 | No clear evidence of an effect; CI wide |
| OLS six-month HHS ~ discrepancy + group: `lld_any` | 42 | -1.4 (-4.2 to +1.4) | 0.324 | No clear evidence of an effect; CI wide |
| Within THA: n with discrepancy / without | 1 / 20 | discrepancy mean HHS n<2 suppressed; none 82.5 (1.7) | NA | Cell n < 5: too small to interpret |
| Within HA: n with discrepancy / without | 4 / 17 | discrepancy mean HHS 77.2 (SD withheld, n<5); none 78.9 (2.5) | NA | Cell n < 5: too small to interpret |

- Note: The coding takes the first number of the discrepancy text, so direction (lengthening vs shortening) is not distinguished; only 'any recorded discrepancy' is tested. Four of five are in HA, so the pooled and group-adjusted contrasts are nearly confounded with group.

## G. Comorbidity burden

| Test | n | Estimate (95% CI) | p | Plain reading |
|---|---|---|---|---|
| blood loss (mL) ~ comorbidity count (ref 0) + group: `c1` | 42 | -19 (-103 to +65) | 0.654 | No clear evidence of an effect; CI wide |
| blood loss (mL) ~ comorbidity count (ref 0) + group: `c2` | 42 | -37 (-115 to +41) | 0.339 | No clear evidence of an effect; CI wide |
| blood loss (mL): joint test of comorbidity count (2 df) | 42 | F test, HC3; 2+ vs none -37.4 (-115.5 to +40.7) | 0.496 | No clear evidence of an effect; CI wide |
| blood loss (mL) ~ any comorbidity + group: `any_comorb_i` | 42 | -24 (-104 to +55) | 0.543 | No clear evidence of an effect; CI wide |
| blood loss (mL) ~ hypertension + group: `htn_i` | 42 | -4 (-74 to +67) | 0.920 | No clear evidence of an effect; CI wide |
| blood loss (mL) ~ diabetes + group: `dm_i` | 42 | -35 (-78 to +8) | 0.107 | Weak hint (negative direction); compatible with no effect |
| operative time (min) ~ comorbidity count (ref 0) + group: `c1` | 42 | -4.6 (-11.7 to +2.4) | 0.189 | No clear evidence of an effect; CI wide |
| operative time (min) ~ comorbidity count (ref 0) + group: `c2` | 42 | -11.0 (-17.4 to -4.5) | 0.001 | Nominal signal, 2+ conditions vs none; exploratory and uncorrected |
| operative time (min): joint test of comorbidity count (2 df) | 42 | F test, HC3; 2+ vs none -11.0 (-17.4 to -4.5) | 0.005 | Nominal signal, count matters; exploratory and uncorrected |
| operative time (min) ~ any comorbidity + group: `any_comorb_i` | 42 | -6.5 (-12.9 to -0.0) | 0.050 | Nominal signal, negative direction; exploratory and uncorrected |
| operative time (min) ~ hypertension + group: `htn_i` | 42 | -4.4 (-10.9 to +2.1) | 0.175 | No clear evidence of an effect; CI wide |
| operative time (min) ~ diabetes + group: `dm_i` | 42 | -7.7 (-13.4 to -2.0) | 0.009 | Nominal signal, negative direction; exploratory and uncorrected |
| six-month HHS ~ comorbidity count (ref 0) + group: `c1` | 42 | -0.4 (-2.1 to +1.3) | 0.670 | No clear evidence of an effect; CI wide |
| six-month HHS ~ comorbidity count (ref 0) + group: `c2` | 42 | +0.1 (-1.7 to +1.9) | 0.892 | No clear evidence of an effect; CI wide |
| six-month HHS: joint test of comorbidity count (2 df) | 42 | F test, HC3; 2+ vs none +0.1 (-1.7 to +1.9) | 0.901 | No clear evidence of an effect; CI wide |
| six-month HHS ~ any comorbidity + group: `any_comorb_i` | 42 | -0.2 (-1.6 to +1.1) | 0.739 | No clear evidence of an effect; CI wide |
| six-month HHS ~ hypertension + group: `htn_i` | 42 | +1.2 (-0.2 to +2.5) | 0.098 | Weak hint (positive direction); compatible with no effect |
| six-month HHS ~ diabetes + group: `dm_i` | 42 | -1.3 (-3.4 to +0.8) | 0.209 | No clear evidence of an effect; CI wide |
| Any minus no comorbidity, operative time (min), within THA | 8 / 13 | -1.7 (-11.9 to +8.5); means 80.4 (11.5) vs 82.1 (8.0); MWU p=0.491 | 0.720 | No clear evidence of an effect; CI wide |
| Any minus no comorbidity, blood loss (mL), within THA | 8 / 13 | -8 (-120 to +105); means 368.8 (119.1) vs 376.5 (113.3); MWU p=0.467 | 0.884 | No clear evidence of an effect; CI wide |
| Any minus no comorbidity, operative time (min), within HA | 16 / 5 | -12.6 (-18.4 to -6.9); means 65.6 (6.5) vs 78.2 (4.4); MWU p=0.002 | <0.001 | Nominal signal, higher in none; exploratory and uncorrected |
| Any minus no comorbidity, blood loss (mL), within HA | 16 / 5 | -45 (-198 to +107); means 289.7 (21.7) vs 335.0 (123.2); MWU p=0.836 | 0.458 | No clear evidence of an effect; CI wide |

- Note: Comorbidity count cells (THA/HA): 0: 13/5, 1: 7/8, 2+: 1/8. Hypertension 6/13, diabetes 3/8.

- Note: The 2+ conditions cell holds a single THA patient, so the adjusted count effect on operative time rests almost entirely on HA patients; the direction (more comorbid, shorter operation) is clinically counter-intuitive and may reflect selection of lighter procedures or timing, not physiology.

- Note: Comorbidity is strongly imbalanced between groups (more in HA), so group adjustment with 42 patients is fragile. Cells with n < 5 should not be read individually.

## H. Cognition within the HA group

| Test | n | Estimate (95% CI) | p | Plain reading |
|---|---|---|---|---|
| Six-month HHS, intact minus impaired cognition, within HA | 15 / 6 | +1.0 (-1.3 to +3.3); means 78.9 (2.8) vs 77.8 (1.9); MWU p=0.606 | 0.354 | No clear evidence of an effect; CI wide |
| Katz A at six months, intact vs impaired, within HA | 15 / 6 | OR undefined (zero cell; exact lower bound 0.51); 15/15 vs 4/6 | 0.071 | Weak hint (more frequent in intact); compatible with no effect |
| Katz B count within HA by cognition (intact / impaired) | 15 / 6 | 0 / 2 | NA | Counts only |

- Note: Impaired = mild plus moderate SPMSQ impairment. Only HA has impaired patients in meaningful number (THA impaired n = 1).

## I. Agreement of HHS and Katz ADL

| Test | n | Estimate (95% CI) | p | Plain reading |
|---|---|---|---|---|
| Six-month HHS, Katz A minus Katz B, pooled | 40 / 2 | +3.2 (CI withheld, n<5); MWU p=0.152 | 0.152 | Cell n < 5: too small to interpret |
| Katz B count by group (THA / HA) | 21 / 21 | 0 / 2 | NA | Counts only |

- Note: Only two patients are Katz B; the two measures cannot be cross-validated and SDs/CI are withheld by design (n < 5).

## J. Does the two-week HHS predict the six-month HHS?

| Test | n | Estimate (95% CI) | p | Plain reading |
|---|---|---|---|---|
| HHS 2 wk vs 6 mo, pearson (pooled) | 42 | 0.93 (0.87 to 0.96) | <0.001 | Nominal signal, positive; exploratory and uncorrected |
| HHS 2 wk vs 6 mo, spearman (pooled) | 42 | 0.93 (0.87 to 0.96) | <0.001 | Nominal signal, positive; exploratory and uncorrected |
| HHS 2 wk vs 6 mo, pearson (THA) | 21 | 0.80 (0.57 to 0.92) | <0.001 | Nominal signal, positive; exploratory and uncorrected |
| HHS 2 wk vs 6 mo, spearman (THA) | 21 | 0.69 (0.35 to 0.87) | <0.001 | Nominal signal, positive; exploratory and uncorrected |
| HHS 2 wk vs 6 mo, pearson (HA) | 21 | 0.92 (0.82 to 0.97) | <0.001 | Nominal signal, positive; exploratory and uncorrected |
| HHS 2 wk vs 6 mo, spearman (HA) | 21 | 0.90 (0.75 to 0.96) | <0.001 | Nominal signal, positive; exploratory and uncorrected |
| Slope of 6-mo HHS on 2-wk HHS, pooled | 42 | +1.01 (+0.86 to +1.16); R2 = 0.86 | <0.001 | Nominal signal, higher early score, higher late score; exploratory and uncorrected |
| Slope of 6-mo HHS on 2-wk HHS, THA | 21 | +0.72 (+0.22 to +1.23); R2 = 0.65 | 0.008 | Nominal signal, higher early score, higher late score; exploratory and uncorrected |
| Slope of 6-mo HHS on 2-wk HHS, HA | 21 | +1.12 (+0.87 to +1.37); R2 = 0.85 | <0.001 | Nominal signal, higher early score, higher late score; exploratory and uncorrected |
| Slope of 6-mo HHS on 2-wk HHS, adjusted for group | 42 | +0.95 (+0.75 to +1.14); R2 = 0.87 | <0.001 | Nominal signal, 2-week score adds information beyond group; exploratory and uncorrected |
| SD of total gain (2 wk to 6 mo) | 42 | pooled 1.08; THA 1.14; HA 1.03; pooled mean 5.7 | NA | Descriptive |
| Distribution of total gain, pooled (gain value: count) | 42 | 3: 1; 4: 2; 5: 16; 6: 14; 7: 6; 8: 3 | NA | Counts only |

- Note: Six-month scores span a narrow band (SD about 2 within group), so low variance limits any correlation. Two-week and six-month scores are mechanically linked to the gain.

## K. Socio-economic class and occupation

| Test | n | Estimate (95% CI) | p | Plain reading |
|---|---|---|---|---|
| Low SES by group (THA / HA) | 21 / 21 | 17 / 19 | NA | Counts only |
| Six-month HHS, low minus not-low SES, pooled | 36 / 6 | +0.0 (-2.3 to +2.3); means 80.5 (3.1) vs 80.5 (2.2); MWU p=0.785 | 0.979 | No clear evidence of an effect; CI wide |
| OLS six-month HHS ~ low SES + group: `low_ses_i` | 42 | +0.8 (-1.8 to +3.4) | 0.534 | No clear evidence of an effect; CI wide |
| OLS six-month HHS ~ occupation (ref Retired) + group: `occ_h` | 42 | +1.1 (-0.3 to +2.6) | 0.129 | Weak hint (housewife vs retired); compatible with no effect |
| OLS six-month HHS ~ occupation (ref Retired) + group: `occ_w` | 42 | +3.1 (+0.5 to +5.6) | 0.018 | Nominal signal, working vs retired; exploratory and uncorrected |
| Occupation joint test (2 df) | 42 | F test, HC3 | 0.056 | Weak hint (occupation matters); compatible with no effect |

- Note: Occupation cells: Retired n=18, Housewife n=17, Labourer n=6, Employed n=1. Employed (n = 1) was merged with labourers (n = 6) for modelling; occupation is also nearly aliased with sex (housewife), and 36/42 are low SES so the not-low cell is small.

## L. Fracture displacement

| Test | n | Estimate (95% CI) | p | Plain reading |
|---|---|---|---|---|
| Garden III-IV vs I-II by group (THA / HA) | 21 / 21 | displaced 18 / 19; undisplaced 3 / 2 | NA | Counts only; undisplaced cells may be < 5 |
| Displaced minus undisplaced operative time (min), pooled | 37 / 5 | -10.4 (-26.5 to +5.7); means 73.8 (10.0) vs 84.2 (13.2); MWU p=0.129 | 0.153 | No clear evidence of an effect; CI wide |
| OLS operative time (min) ~ displaced + group: `displaced` | 42 | -9.0 (-17.7 to -0.4) | 0.041 | Nominal signal, negative direction; exploratory and uncorrected |
| Displaced minus undisplaced blood loss (mL), pooled | 37 / 5 | -58 (-243 to +127); means 330.1 (88.2) vs 388.0 (150.6); MWU p=0.381 | 0.444 | No clear evidence of an effect; CI wide |
| OLS blood loss (mL) ~ displaced + group: `displaced` | 42 | -50 (-188 to +88) | 0.470 | No clear evidence of an effect; CI wide |
| Displaced minus undisplaced six-month HHS, pooled | 37 / 5 | -1.4 (-4.1 to +1.2); means 80.4 (3.0) vs 81.8 (2.2); MWU p=0.410 | 0.229 | No clear evidence of an effect; CI wide |
| OLS six-month HHS ~ displaced + group: `displaced` | 42 | -1.0 (-2.7 to +0.7) | 0.236 | No clear evidence of an effect; CI wide |

- Note: No Garden I patients are present; the undisplaced stratum is Garden II only (n = 5).

## M. Operative time vs blood loss

| Test | n | Estimate (95% CI) | p | Plain reading |
|---|---|---|---|---|
| Operative time vs blood loss, pearson (pooled) | 42 | 0.66 (0.44 to 0.80) | <0.001 | Nominal signal, positive; exploratory and uncorrected |
| Operative time vs blood loss, spearman (pooled) | 42 | 0.65 (0.41 to 0.80) | <0.001 | Nominal signal, positive; exploratory and uncorrected |
| Operative time vs blood loss, pearson (THA) | 21 | 0.66 (0.32 to 0.85) | 0.001 | Nominal signal, positive; exploratory and uncorrected |
| Operative time vs blood loss, spearman (THA) | 21 | 0.48 (0.04 to 0.77) | 0.027 | Nominal signal, positive; exploratory and uncorrected |
| Operative time vs blood loss, pearson (HA) | 21 | 0.46 (0.03 to 0.74) | 0.038 | Nominal signal, positive; exploratory and uncorrected |
| Operative time vs blood loss, spearman (HA) | 21 | 0.23 (-0.25 to 0.62) | 0.321 | No clear evidence of an effect; CI wide |
| OLS blood loss ~ operative time + group: `op_time` | 42 | +6.03 (+1.13 to +10.92) mL/min | 0.017 | Nominal signal, positive direction; exploratory and uncorrected |
| Blood loss per minute, mean (SD) | 21 / 21 | THA 4.6 (1.0); HA 4.4 (0.7) mL/min | NA | Descriptive |
| THA - HA blood loss per minute | 21 / 21 | +0.15 (-0.39 to +0.69) mL/min; means 4.6 (1.0) vs 4.4 (0.7); MWU p=0.811 | 0.574 | No clear evidence of an effect; CI wide |

- Note: Pooled correlation is inflated by the group difference in both variables (THA is longer and bloodier); the within-group and group-adjusted rows are the ones to trust.

## N. Other columns and extra clinically sensible screens

| Test | n | Estimate (95% CI) | p | Plain reading |
|---|---|---|---|---|
| Left minus right side, six-month HHS, pooled | 22 / 20 | -0.2 (-2.1 to +1.6); means 80.4 (2.7) vs 80.7 (3.3); MWU p=0.684 | 0.796 | No clear evidence of an effect; CI wide |
| Left minus right side, operative time (min), pooled | 22 / 20 | +0.7 (-6.1 to +7.4); means 75.3 (11.5) vs 74.7 (10.3); MWU p=0.820 | 0.843 | No clear evidence of an effect; CI wide |
| Left minus right side, blood loss (mL), pooled | 22 / 20 | +11 (-49 to +71); means 342.3 (117.5) vs 331.2 (70.5); MWU p=0.900 | 0.712 | No clear evidence of an effect; CI wide |
| Mode of injury (fall / RTA) | 42 | 41 / 1 | NA | Too few to test (RTA n = 1) |
| Anaesthesia (GA by group THA / HA; remainder regional) | 21 / 21 | 0 / 2 GA (total GA 2) | NA | Too few to test (GA n = 2) |
| Implant: unipolar hemiarthroplasty (n) | 21 HA | 1 | NA | Too few to test; published sensitivity analysis excludes it |
| Dislocation / infection (THA / HA events) | 21 / 21 | dislocation 0/1; infection 0/0 | NA | Too few events to test |
| OLS six-month HHS ~ age (per year) + group: `age` | 42 | -0.18 (-0.34 to -0.01) | 0.037 | Nominal signal, negative direction; exploratory and uncorrected |
| OLS six-month HHS ~ BMI (per kg/m2) + group: `bmi` | 42 | +0.01 (-0.15 to +0.18) | 0.895 | No clear evidence of an effect; CI wide |
| OLS six-month HHS ~ high activity + group: `high_activity_i` | 42 | +0.9 (-0.8 to +2.5) | 0.278 | No clear evidence of an effect; CI wide |
| OLS six-month HHS ~ any comorbidity + group: `any_comorb_i` | 42 | -0.2 (-1.6 to +1.1) | 0.739 | No clear evidence of an effect; CI wide |
| OLS six-month HHS ~ walking unaided + group: `unaided_i` | 42 | +0.9 (-1.2 to +3.0) | 0.378 | No clear evidence of an effect; CI wide |

## Ranked summary

| Rank | Question | Signal | Key number | p | Main caveat |
|---|---|---|---|---|---|
| 1 | J. Does the two-week HHS predict the six-month HHS? - 2-week HHS vs 6-month HHS (Pearson, pooled) | yes | 0.93 (0.87 to 0.96) | <0.001 | Narrow score range; correlation partly mechanical with gain |
| 2 | G. Comorbidity burden - Comorbidity count -> operative time (adjusted joint F test) | yes | F test, HC3 | 0.005 | 2+ cell has 1 THA; counter-intuitive direction; adjustment fragile |
| 3 | M. Operative time vs blood loss - Operative time -> blood loss, per minute (adjusted for group) | yes | +6.03 (+1.13 to +10.92) mL/min | 0.017 | Mechanical link (longer surgery, more bleeding); group-adjusted slope shown |
| 4 | A. What drove the choice of operation? - Comorbidity -> receiving THA (adjusted OR) | yes | OR 0.15 (0.03 to 0.80) | 0.027 | Few events per variable; predictors collinear; describes allocation, not causes |
| 5 | N. Other columns and extra clinically sensible screens - Best of N extras: OLS six-month HHS ~ age (per year) + group: `age` | yes | -0.18 (-0.34 to -0.01) | 0.037 | Best of ~5 extras chosen by smallest p (selection bias); side/injury/anaesthesia untestable |
| 6 | D. BMI, operative time and blood loss - BMI vs operative time (Spearman, pooled) | weak | -0.28 (-0.55 to 0.04) | 0.069 | Direction is counter-intuitive (higher BMI, shorter operation); modest n |
| 7 | C. Sex: outcomes within group and sex x group interaction - Sex x group interaction on 6-month HHS | none | -1.94 (-4.64 to +0.76) | 0.154 | Small sex-by-group cells; interaction CI wide |
| 8 | L. Fracture displacement - Displacement (Garden III-IV) -> 6-month HHS (adjusted) | none | -1.0 (-2.7 to +0.7) | 0.236 | No Garden I; undisplaced = Garden II, n = 5 |
| 9 | F. Limb-length discrepancy and six-month HHS - Limb-length discrepancy -> 6-month HHS (adjusted) | none | -1.4 (-4.2 to +1.4) | 0.324 | n = 5 (4 in HA); direction not coded; nearly confounded with group |
| 10 | H. Cognition within the HA group - Cognition -> 6-month HHS within HA | none | +1.0 (-1.3 to +3.3) | 0.354 | Impaired n = 6, HA only; one group |
| 11 | E. Recovery trajectory - Group x visit trajectory difference (LRT) | none | chi2 = 2.9 | 0.415 | Ratio of means is unstable and ceiling-bound; same data as published trajectory model |
| 12 | K. Socio-economic class and occupation - Low SES -> 6-month HHS (adjusted) | none | +0.8 (-1.8 to +3.4) | 0.534 | Not-low SES n = 6; occupation aliased with sex |
| 13 | B. Does age modify the THA-HA difference in six-month HHS? - Age band x group interaction on 6-month HHS | none | +0.92 (-2.69 to +4.53) | 0.609 | Cells of 4-14 patients; interaction tests have very low power |
| 14 | I. Agreement of HHS and Katz ADL - Katz A vs B -> 6-month HHS | untestable | +3.2 (CI withheld, n<5) | 0.152 | Katz B n = 2; cannot be tested |

Signal rule: yes = headline p < 0.05, weak = 0.05 to 0.15, none = p >= 0.15, untestable = cell n < 5. A 'yes' here is nominal and uncorrected; with about 40 screened comparisons it should be treated as a lead to confirm, not a finding.
