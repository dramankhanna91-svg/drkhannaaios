# Experimental log — single source of truth for every number in the manuscript

Source: MS (Orthopaedics) dissertation, "Comparison of hemireplacement arthroplasty versus total hip
arthroplasty for fracture neck femur (intracapsular) in elderly patients (55 years to 70 years)",
Department of Orthopaedics, Government Medical College and New Civil Hospital, Surat (VNSGU, 2026).
Only aggregate tables were available (the master chart was not in the PDF). Statistical tests were
re-computed from those tables by `analysis/stats.py` (see `analysis/results.md`).

Abbreviations: THA = total hip arthroplasty (uncemented); HA = bipolar hemiarthroplasty (cemented);
HHS = Harris Hip Score.

## 0. Update: the master chart now supersedes the thesis tables

The authors supplied the patient-level master chart (42 patients) and the ethics-committee letter.
Every study number in the manuscript now comes from `analysis/results_patient_level.md`, produced by
`analysis/patient_level.py` from a de-identified copy of the chart (names removed; kept out of git in
`private/`). Sections 2 to 6 below record what the THESIS printed and are kept only for comparison.

Ethics letter (seen): Research Review Committee-1, No. GMCS/STU/RRC-1/Approval/18465/25, letter dated
13-08-2025; protocol No. 1214/24 dated 26-07-2024; approved at the meeting of 24-09-2024. The chart has
no dates of admission or surgery, so whether enrolment followed approval is still unanswered.

Differences between the master chart and the thesis:

| Item | Thesis | Master chart (used) |
|---|---|---|
| HHS 2 weeks, THA / HA | 76.5 / 72.4 | 76.6 / 73.0 |
| HHS 1 month | 78.6 / 74.3 | 78.6 / 74.9 |
| HHS 3 months | 80.1 / 76.5 | 80.9 / 76.9 |
| HHS 6 months | 82.3 / 77.8 (difference 4.5) | 82.5 / 78.6 (difference 3.9) |
| Operative time, min | 83 / 69; fastest THA 65 | 81.4 / 68.6; fastest THA 69 |
| Blood loss, mL | 396 / 305 | 374 / 300 |
| Cognition, HA (intact / mild / moderate) | 16 / 4 / 1 | 15 / 2 / 4 |
| BMI category, HA (normal / overweight / obese I / obese II) | 2 / 7 / 8 / 4 | 4 / 5 / 8 / 4 |
| Occupation, THA (retired / housewife) | 6 / 9 | 5 / 10 |
| Hemiarthroplasty type | "almost all" bipolar | 20 bipolar, 1 unipolar |
| General anaesthesia | 2 (group not stated) | 2, both HA |
| "Functional result" label | HA: 20 fair, 1 good | chart labels are inconsistent with the scores for five HA patients; the analysis uses the scores (HHS 80 or more: THA 20, HA 5) |

Unchanged and confirmed by the chart: sex, socio-economic class, mechanism, comorbidities, walking status,
activity level, Garden type, limb lengthening (THA 2 cm; HA 0.5, 1.5, 2, 2.5 cm), one HA dislocation,
Katz index (two HA patients index B), no infection, loosening, erosion or revision recorded.

## 1. Design facts (as stated in the thesis)

- Setting: Department of Orthopaedics, New Civil Hospital / Government Medical College, Surat, Gujarat, India.
- Design: prospective comparative study, two parallel groups, NOT randomised. The thesis does not state how
  the procedure was chosen; baseline data show the THA group was fitter (see section 2).
- Study period: "September 2023 to January 2026" (Methods, Results, Summary) — but "November 2023 to
  December 2025" in the Introduction. [AUTHOR QUERY]
- Sample: 42 patients, 21 THA and 21 HA. No sample-size calculation reported.
- Inclusion: age 55–70 years; intracapsular fracture neck of femur; consent.
- Exclusion: unfit for surgery; ipsilateral limb fracture, acetabular fracture, spine injury; patients lost
  to follow-up (number not stated). [AUTHOR QUERY]
- Ethics: Research Review Committee-1 / Ethics Committee, Government Medical College, Surat. Protocol
  GMCS/ONLINE RRC ID-Protocol No. 1214/24 dated 26-07-2024; discussed and approved in the meeting of
  24-09-2024; letter No. GMCS/STU/RRC-1/Approval/18465/25 dated 13-08-2025. NOTE: recruitment is reported
  from September 2023, i.e. before the approval meeting. [AUTHOR QUERY — critical]
- Trial registration (CTRI): not mentioned.
- Pre-operative work-up: pelvis AP radiograph, Garden classification, Singh index, Dorr type, templating,
  routine bloods, anaesthetic assessment; skin traction 2–5 kg.
- Cognition: Short Portable Mental Status Questionnaire (SPMSQ). Socio-economic class: modified
  Kuppuswamy scale. BMI: Asian-Indian cut-offs (normal 18.5–22.9, overweight 23–24.9, obese I 25–29.9,
  obese II >=30).
- Anaesthesia: spinal in 40/42, general in 2/42 (not broken down by group). Antibiotic prophylaxis:
  cefoperazone-sulbactam 1 g IV before incision (thesis: "1gm cefo-sulbactam").
- Surgery: lateral decubitus, posterior (Moore/southern) approach in all; myocapsular flap of short
  external rotators and posterior capsule raised and repaired trans-osseously to the greater trochanter
  at closure. Neck cut 1 cm above lesser trochanter.
  - THA: uncemented in all 21. Hemispherical porous-coated press-fit acetabular shell (reamed at ~45°
    inclination, 15° anteversion) with supplementary 6.5-mm cancellous screws, polyethylene liner
    (lipped liner posterosuperiorly when used); hydroxyapatite-coated uncemented femoral stem.
    Implant brand in thesis: "BIORADS" (probably Biorad Medisys). [AUTHOR QUERY]
  - HA: cemented bipolar prosthesis ("almost all patients" in one place, "all" in another). [AUTHOR QUERY]
  - Closed suction drain, removed when output <50 mL/day (usually day 2–3).
- Blood loss: suction canister volume minus irrigation + visual gauze estimation
  (10x10 cm: 3/6/12 mL at 25/50/100 % saturation; 30x30 cm: 25/50/100 mL).
- Post-operative: IV ceftriaxone-sulbactam 1.5 g twice daily 5–7 days (+ amikacin 500 mg three times daily up to 5 days),
  then oral amoxicillin-clavulanate 625 mg three times daily and linezolid 600 mg once daily until suture
  removal (thesis p. 91; total course stated as 12-15 days); enoxaparin 0.6 mL (60 mg) SC daily from day 1 until
  discharge; quadriceps exercises same evening, high sitting day 1; weight bearing individualised
  (full weight bearing with walker from day 1, or delayed 3 weeks, depending on intra-operative fixation);
  posterior hip precautions for 6 months; discharge about day 5 after two dry dressings.
- Follow-up: 2 weeks (suture removal), 1 month, 3 months, 6 months; HHS at every visit; Katz ADL index at
  6 months; radiographs at each visit (cup inclination target 30–50°, stem alignment, loosening,
  subsidence, acetabular erosion, heterotopic ossification).
- HHS grading used in thesis: two inconsistent versions — "<70 poor, 71–79 fair, 80–89 good, 90–100
  excellent" (Results) and "<70 poor, 71–80 fair, 81–90 good, 91–100 excellent" (Annexure). Table 15 bands
  are <71, 71–75, 76–80, 81–85, so the Annexure version (good = 81–90) is the one that maps onto the data.

## 2. Baseline characteristics (THA n = 21 vs HA n = 21)

Overall: mean age 65.2 years (range 55–70); 55–59 y: 7 (17 %), 60–64 y: 7 (17 %), 65–70 y: 28 (67 %; the thesis prints 66).
Age by group not reported (thesis comparison table gives mean 65 in each group). 24 women (57 %), 18 men.

| Characteristic | THA | HA | p |
|---|---|---|---|
| Female | 14 (66.7 %) | 10 (47.6 %) | 0.35 |
| Low socio-economic class | 17 (81.0 %) | 19 (90.5 %) | 0.66 |
| Low-energy fall | 20 (95.2 %) | 21 (100 %) | 1.00 |
| Road-traffic accident | 1 | 0 | |
| Any systemic comorbidity | 8 (38.1 %) | 16 (76.2 %) | 0.028 |
| – hypertension (alone or combined) | 6 (28.6 %) | 13 (61.9 %) | 0.062 |
| – diabetes (alone or combined) | 3 (14.3 %) | 8 (38.1 %) | 0.16 |
| – detail THA: HTN 5, DM 2, HTN+DM 1, none 13 | | | |
| – detail HA: HTN 5, DM 2, HTN+DM 3, HTN+stroke 2, HTN+DM+CKD 2, HTN+DM+chronic liver disease 1, pulmonary TB 1, none 5 | | | |
| Walking unaided before injury | 20 (95.2 %) | 16 (76.2 %) | 0.18 |
| High pre-injury activity level | 15 (71.4 %) | 8 (38.1 %) | 0.062 |
| Cognition intact / mild / moderate impairment | 20 / 1 / 0 | 16 / 4 / 1 | 0.18 |
| BMI normal / overweight / obese I / obese II | 8 / 2 / 10 / 1 | 2 / 7 / 8 / 4 | 0.044 |
| Garden II / III / IV | 3 / 9 / 9 | 2 / 10 / 9 | 1.00 |
| Occupation retired / housewife / labourer / employed | 6 / 9 / 5 / 1 | 13 / 7 / 1 / 0 | 0.069 |

Tests: Fisher's exact (2x2) or Fisher–Freeman–Halton exact (r x 2), by full enumeration.

## 3. Operative data

| Variable | THA | HA | Difference | p (exact Mann–Whitney on reported bands) |
|---|---|---|---|---|
| Operative time, mean (range), min | 83 (65–101) | 69 (52–85) | 14 | <0.001 |
| – bands 45–60 / 61–75 / 76–90 / 91–105 | 0 / 7 / 10 / 4 | 4 / 14 / 3 / 0 | | |
| Blood loss, mean (maximum), mL | 396 (max 730) | 305 (max 550) | 91 | <0.001 |
| – bands 201–300 / 301–400 / 401–500 / 501–600 / 601–700 / 701–800 | 1 / 16 / 2 / 0 / 1 / 1 | 13 / 7 / 0 / 1 / 0 / 0 | | |

No standard deviations are available. Transfusion rates, hospital stay: not reported.

## 4. Harris Hip Score

| Visit | Mean THA | Mean HA | Difference | THA bands <71 / 71–75 / 76–80 / 81–85 | HA bands | exact p | asymptotic p |
|---|---|---|---|---|---|---|---|
| 2 weeks | 76.5 | 72.4 | 4.1 | 0 / 5 / 16 / 0 | 2 / 16 / 3 / 0 | <0.001 | <0.001 |
| 1 month | 78.6 | 74.3 | 4.3 | 0 / 6 / 14 / 1 | 1 / 12 / 7 / 1 | 0.048 | 0.041 |
| 3 months | 80.1 | 76.5 | 3.6 | 0 / 3 / 11 / 7 | 0 / 3 / 17 / 1 | 0.073 | 0.11 |
| 6 months (primary) | 82.3 | 77.8 | 4.5 | 0 / 0 / 1 / 20 | 0 / 1 / 16 / 4 | <0.001 | <0.001 |

- Gain from 2 weeks to 6 months: THA +5.8, HA +5.4 points.
- Largest SD compatible with the six-month bands and means: THA 2.43, HA 3.91; widest 95 % CI (Welch)
  for the six-month difference: 2.5 to 6.5 points.
- HHS >= 81 ("good") at 6 months per Table 15: THA 20/21 (95.2 %), HA 4/21 (19.0 %); difference 76.2
  percentage points (95 % CI 48.6 to 88.2); Fisher p < 0.001. No patient in either group reached
  "excellent" (>90) and none was "poor" (<70) at 6 months.
  NOTE: the thesis text says HA "20 fair, 1 good", which contradicts its own Table 15 (4 patients in the
  81–85 band). The manuscript follows Table 15. [AUTHOR QUERY]
- NOTE: the thesis text for 2 weeks says HA "16 patients between 76–80"; Table 15 says 16 in 71–75. The
  manuscript follows Table 15 (consistent with the mean of 72.4).
- Thesis "mean of means" across the four visits: THA 79.4, HA 75.25 (not used in the manuscript).

## 5. Katz ADL index at 6 months

Index A (independent in all six functions): THA 21/21, HA 19/21; index B: THA 0, HA 2. p = 0.49.

## 6. Complications to 6 months

| Event | THA | HA | p |
|---|---|---|---|
| Dislocation | 0 | 1 (4.8 %) | 1.00 |
| Limb-length discrepancy (lengthening) | 1 (2 cm) | 4 (0.5, 1.5, 2 and 2.5 cm) | 0.34 |
| Surgical-site infection | 0 | 0 | – |
| Femoral stem loosening | 0 | 0 | – |
| Acetabular erosion | n/a | 0 | – |
| Revision / re-operation | 0 | 0 | – |
| Death | not reported (completers only) | | |

- One patient (group not stated) had serous wound soakage on day 3; swab taken, culture-directed
  antibiotics, subsequent dressings dry, uneventful recovery; not classed as infection by the authors.
- Bone cement implantation syndrome, DVT/PE, intra-operative hypotension, peri-prosthetic fracture, nerve
  injury: none described in the Results (explicit zero counts are not given). [AUTHOR QUERY]
- The thesis literature-comparison table lists "major complications THA 1, HA 3; minor THA 1, HA 2"
  without definitions; these cannot be reconciled with the Results and are NOT used. [AUTHOR QUERY]

## 7. Things the data cannot support (do not claim)

- Superiority of THA as a causal effect: allocation was non-random and the THA group was fitter.
- Lower revision or acetabular erosion with THA: zero events in both groups at 6 months; follow-up too short.
- "Patient satisfaction", range of motion, pain scores, cost: not measured or not reported.
- Reduced "cement-related complications": no events reported in either group.

## Author's answers to the queries (28 November 2026)

| Query | Answer as written |
| --- | --- |
| AQ1 | As it is both retro + prospective data and study 1 st patient was enrolled in 2023 |
| AQ2 | Yes first sept 2023-jan 2026 |
| AQ3 | Around 50 were assessed and out of them 42 operated no one is excluded none and no one lost to follow up or died |
| AQ4 | Yes on baisi of clinical grounds |
| AQ5 | Yes, we only included cemented HRA |
| AQ6 | ok |
| AQ7 | ok |
| AQ8 | Yes it is right |
| AQ9 | Post op day 10, Closed reduction. Only serous no culture positive |
| AQ10 | No such |
| AQ11 | Not having data |
| AQ12 | Not needed |
| AQ13 | (blank) |
| AQ14 | No fund |
| AQ15 | Dr HESH ALPESHKUMAR DARJI (M.S. ORTHOPAEDICS), SENIOR RESIDENT, GMC SURAT, GUJARAT. Dr ASMI PATEL CLINICAL PHYSIOTHERAPIST, SITA HOSPITAL, SURAT, GUJARAT. DR JIGNESH PATEL, PROFESSOR (M.S. ORTHOPAEDICS) GMC SURAT, GUJARAT. |
| AQ16 | YES |
| AQ17 | YES |
| AQ18 | TARGET PER GROUP |
| AQ19 | NO ON POST OP DAY 2. NONE WERE DEFFEREED |
| AQ20 | MY SELF RECORDED SCORE. OPERATED BY DR JIGNESH PATEL PROFESSOR, MS ORTHOPAEDICS. FOR BOTH |
| AQ21 | YES AVAILABLE |
| AQ22 | ?? |
| AQ23 | Not analysed |
| AQ24 | no |
| AQ25 | The routine doses and yesthis drugs |

The form returned was the first version (25 queries), so AQ26 and AQ27 were not answered. On AQ8 the manuscript keeps the 80–89 band for a good result: the master chart's own grading column gives the same counts (20 of 21 and 5 of 21).
