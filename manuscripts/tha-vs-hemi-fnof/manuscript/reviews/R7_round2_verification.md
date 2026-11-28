# R7 — Round-two verification of the revised manuscript

Reviewer role: second-round check that the revision answers R1 (methods, statistics) and R2 (clinical content, citations). This is a verification, not a new review.
Date: 2026-11-28.

## 0. What was checked, and against which version

- **Version reviewed:** `manuscript/out/manuscript.md`, which is the build of commit 235fadb (07:43). A rebuild of the 235fadb sources reproduces it byte for byte.
- **Sources have moved since.** While this check ran, commit 7a743c3 ("Apply round-two copy-edit corrections") changed `manuscript/src/*.md`. `out/manuscript.md` and the .docx files were not rebuilt. Where that commit already alters a sentence quoted below, the line says "src now".
- **Statistics.** `analysis/stats.py` was re-run in a scratch copy with the project interpreter (Python 3.11.18, SciPy 1.17.1). Its `results.md` and `results.json` are identical to the stored files. The script contains no random numbers. The six-month bound was re-derived with separate code.
- **Citations.** Every bracketed citation in the Introduction, Methods and Discussion was read against the numbered list, `refs.json` and extracts A1 to A3. Four claims rest on abstract wording that is not in the extract files; these were checked on PubMed (section 4.3).
- **Author queries.** Every AQ number in the manuscript was matched to `manuscript/submission/author_queries.md`.

## 1. Verdict

**Accept as a draft awaiting author answers, after the small text fixes in section 6.** No further review round is needed.

Both reviewers' major points are answered in substance. The inference is now honest: no p value is attached to the mean difference, the main outcome is no longer called pre-specified, the tests are exact and reproducible, and causal wording has gone. All 29 citation numbers point to the intended paper.

One fix is required before the draft is circulated: the revision names two oral antibiotics that are not in the data sheet (fix 1). The rest are wording repairs. Net change in length is about two words.

---

## 2. R1 major issues (methods and statistics)

| Issue | Status | Revised text that answers it | Comment |
|---|---|---|---|
| **M1** p value attached to the mean difference; no interval | **Resolved** | Abstract: "a difference of 4.5 points (widest 95% CI compatible with the banded scores, 2.5 to 6.5)". Results: "The distribution of score bands differed between the groups (p < 0.001). On the widest spread of scores compatible with the tables, the 95% CI for the difference is 2.5 to 6.5 points." Results: "These tests are sensitive to where the band limits fall." | "Statistically robust" is gone. The bound is in `stats.py` and reproduces. Two wording points remain (section 5a; fixes 3 and 4). |
| **M2** "pre-specified primary" | **Resolved** | "The protocol did not name a primary outcome **[AQ17]**; we took the six-month HHS as the main comparison. All other comparisons are exploratory and unadjusted for multiplicity." | Abstract, Outcome measures and Table 3 all say "main outcome". The data sheet shows only that the *thesis* names none; the protocol has not been seen (fix 8). |
| **M3** Methods did not match `stats.py`; Monte Carlo tests | **Resolved** | "Patient-level data were not available for this analysis; all tests were computed from the frequency tables of the dissertation **[AQ6]**." "…had been tabulated in ordered bands, which were compared with an exact permutation form of the Mann–Whitney U test, using mid-ranks for ties. These p values test a shift in band distribution, not a difference in means." | `stats.py` now enumerates every table. Corrected values are in place: BMI 0.044, cognition 0.18, three-month HHS 0.073, occupation 0.069. |
| **M4** Completers only; 21/21 unexplained | **Partly resolved (acceptable for a draft)** | "The analysis was restricted to patients who completed the six-month visit **[AQ3: number enrolled, and number lost or died in each group]**." Limitations: "…the number lost or dead is not reported **[AQ3]**; complication rates are therefore minimum estimates." Complications: "Among patients who completed follow-up, no deep surgical-site infection…" | The flow diagram was not added. It cannot be drawn without AQ3, and AQ3 asks for it. AQ18 covers the equal groups. |
| **M5** Causal and overclaiming language (a to l) | **Resolved** | "was associated with more blood loss"; "The difference was smaller than the 10-point threshold used in a trial in this age group"; "This contrast probably reflects dichotomisation"; "If the same holds for THA stems, fixation would have favoured our HA group. This is uncertain"; "The study was too small to compare the frequency of complications (Table 2)." | Item (i) introduced a new contradiction in the reviewed version (section 4.1, N2); src now reads "Fracture type was balanced." Item (l): a Table 2 footnote replaces the suggested row; acceptable. |
| **M6** Confounding not adequately described | **Resolved, one loose end** | "Baseline balance was also summarised with standardised differences; values above 0.2 were taken to indicate imbalance." "BMI categories were distributed differently (p = 0.044), without a consistent direction". New Bias subsection. "A constant difference from the first visit is what a difference between the patients, not the implants, would produce." "Finally, the score was recorded by the treating team, who knew which operation had been performed." | Table 1 has the standardised-difference column and the occupation row; all values match `results.md`. Loose end: the occupation row carries no query although the thesis is inconsistent on occupation (section 4.5). |

## 3. R2 major issues (clinical content and citations)

| Issue | Status | Revised text that answers it | Comment |
|---|---|---|---|
| **M1** Clinical-importance argument | **Resolved** | "A randomised trial restricted to patients aged 55 to 70 years, comparing THA with fixation, pre-specified a between-group difference of 10 points as clinically important [3]. After elective THA, the minimal clinically important improvement in a patient's own score was 16 to 18 points [25]; that is a change within a patient and only an indirect guide." | "Accepted thresholds", "the only randomised trial" and "functioned about as well" are all gone. Abstract and Conclusion cite only the 10-point threshold. |
| **M2** Time-course evidence for selection not used; Burgers used as corroboration | **Resolved** | "A 2012 meta-analysis of eight trials, which predates the HEALTH trial, reported…[22]. A later meta-analysis of 25 trials found no difference within six months, and a difference only between one and five years [23]." "The difference was already 4.1 points at two weeks, and both groups then gained a similar amount, 5.8 and 5.4 points." | The duplicate Tang sentence under "Clinical importance" was removed. |
| **M3** Face validity of early scores | **Resolved (as far as text can)** | "Early scores were higher, and the gain to six months smaller, than in comparable Indian studies [14,15]; we cannot exclude generous scoring at the early visits **[AQ22]**." | AQ20 asks for assessor and score version; AQ22 asks for a check against the master chart. Note the tension: the selection argument leans on the two-week scores that this sentence questions. A marker for AQ24 after "would produce." would flag it (fix 11). |
| **M4** Peri-operative care under-reported | **Resolved, with one new error** | "Cefoperazone–sulbactam 1 g was given intravenously before the skin incision." "…intravenous ceftriaxone–sulbactam 1.5 g twice daily for five to seven days, with amikacin for up to five days." "Subcutaneous enoxaparin 60 mg was given once daily from the first post-operative day until discharge, at about day five **[AQ25…]**." "Skin traction of 2 to 5 kg was applied before surgery." | Limitation added. Wound discharge is described neutrally and "no deep infection" is used throughout. **New error:** the oral agents are named without support in the data sheet (N1, fix 1). |
| **M5** Deferred weight bearing | **Resolved by query** | "…according to the intra-operative stability of the implant **[AQ19: numbers by group]**." Limitations: "…weight bearing was deferred in some patients **[AQ19]**." | Nothing more can be written without data. |
| **M6** Implants, fixation, surgeons | **Partly resolved (acceptable)** | "…**[AQ5: confirm all 21 were cemented; stem, head and cementing technique; use of tranexamic acid]**." | The Singh and Dorr sentence was deleted, as R2 allowed. Surgeons are in AQ20 and radiographic outcomes in AQ23. Liner type and cup screws are in the AQ5 list only. |
| **M7** Citation fidelity | **Resolved except [19]** | [25] and [3]: see M1. [24]: "If the same holds for THA stems…This is uncertain". [29]: "revision favoured THA only in trials with more than five years of follow-up". [12]: "In a retrospective series of patients over 70 years…(6.1% against 2.0%)". [26]: "…national hip fracture database for England, Wales and Northern Ireland: among patients eligible for THA…". [9,10]: each guideline now has its own sentence. | Hansson was **deliberately dropped: acceptable.** No sentence now depends on it, and it concerned mortality, not function. **[19] is only partly resolved:** "Asia-Pacific categories, which use lower cut-off values than the international classification [19]" no longer says "recommended", but the cited consultation does not define these categories (fix 6). |
| **M8** Garden II fractures; time to surgery | **Partly resolved (query only)** | None in the text. AQ21 in the query list asks both questions. | The Table 1 row "Garden type II / III / IV" was replaced by "Displaced fracture", so the five undisplaced fractures are less visible than before. Add a marker in the Results (fix 10). No extra words. |

### Deliberate omissions: judgement

| Omitted | Judgement |
|---|---|
| Hansson register reference | Acceptable (see M7). |
| Swab-calibration detail | Acceptable. The method is stated in one sentence and "Drain output was not included" was added. |
| Katz index not recorded before injury | Acceptable. The Katz result is reported without interpretation (p = 0.49). |
| Posterior precautions for six months | Acceptable. The sentence was removed from the Methods; the precautions applied to both groups. |
| Participant flow diagram | Acceptable until AQ3 is answered. |
| Reference for the 24-hour prophylaxis standard | Acceptable under the 30-reference cap. "Differ from current guidance" stands uncited in the limitations. |

## 3a. Minor issues that are not resolved

R1:

- **m7 (definitions).** Still queries only (AQ9, AQ21). The manuscript marker reads "[AQ9: definitions and method of measuring limb length]", but AQ9 in the query list does not ask for the definition of infection or loosening. Add it there.
- **m9(iii).** Surgeon, time to surgery and ASA grade are not named as limitations. They are in AQ20 and AQ21. Acceptable.
- **m12 (Garden II).** Not acknowledged in the text (see R2 M8).
- **m13 (level of evidence).** "II (prospective comparative study)" is consistent across abstract, title page and query list. The scheme is not named. Acceptable.

R2:

- **Minor 4, 5, 6.** Declined; acceptable (table above).
- **Minor 10.** "Same combination" is used. The 14-day difference in Prasad et al. is not mentioned; the sentence is still accurate.
- **Minor 13.** As R1 m13.

---

## 4. New errors and inconsistencies

### 4.1 Contradictions and unsupported statements introduced by the revision

| No. | Location | Problem |
|---|---|---|
| **N1** | Methods, Post-operative care | "Oral amoxicillin–clavulanate and linezolid followed until suture removal at two weeks." The data sheet says only "then oral antibiotics until suture removal". The agents were added in commit 235fadb and repeated in AQ25. If the thesis names them, add them to the data sheet. If not, remove them. Still present in src. |
| **N2** | Results, Baseline | "Socio-economic class and fracture type were balanced." Table 1 gives a standardised difference of 0.27 for socio-economic class, and the Methods define imbalance as above 0.2. **Already corrected in src** ("Fracture type was balanced."). The built output still carries the error. |
| **N3** | Discussion, first paragraph | "…so these differences cannot be attributed to the type of arthroplasty." "These differences" includes operating time and blood loss. Two paragraphs later the text says those outcomes "are less open to patient selection", and that the time difference "would probably have been larger". Abstract and Conclusion limit the statement to the score. |
| **N4** | Discussion, Clinical importance | "widest plausible confidence interval". The Methods say "widest possible", which is the correct term. |
| **N5** | Discussion, Alternative explanations | "…21 patients in each group cannot exclude them." The complications in question are those of uncemented stems. Only the THA group had uncemented stems. |
| **N6** | Methods, Outcome measures | "As defined in the study proforma, a score of 70 or less was poor". Both grading versions in the data sheet say "<70 poor". The gap at 70 was closed silently and the result is attributed to the proforma. No patient is affected at six months. |
| **N7** | Methods, Statistical analysis | "The protocol did not name a primary outcome". The data sheet supports this for the thesis only. AQ17 asks what the protocol says. |
| **N8** | Limitations | "…both were departmental routine". Not in the data sheet, and no query marker. "Prophylaxis" is also an inference. |
| **N9** | Implications | "Where theatre time, blood and implant funds are limited, these costs of THA deserve weight." Implant cost was not recorded and no source is cited. "These costs" can only mean time and bleeding. |

Pre-existing, not caused by the revision, but not traceable to the data sheet:

- Table 1 footnote: "the remaining patients were middle class". The data sheet gives only the count in the low class.
- Participants: "No formal sample-size calculation was performed." The data sheet says none was *reported*.
- Abstract and Discussion state as fact that the surgeons chose the procedure and that the treating team recorded the score. Both rest on AQ4 and AQ20.
- The file is called "blinded", but the Methods and Declarations name the college and university.

### 4.2 Citation numbers after renumbering

All 29 numbers are correct. The build assigns numbers from citation keys, `refs.json` holds 29 entries, none is uncited, and no citation exceeds [29]. Hansson is gone from text, list and `refs.json`.

| No. | Paper | Cited for | Check |
|---|---|---|---|
| 1 | Cooper 1992 | 1.66 to 6.26 million; Asia | OK (A1) |
| 2 | Rath 2017 | Delhi, aged 50 or more, mean 66.5 years | OK (A3) |
| 3 | Bartels 2022 | 51% against 4%; 10-point threshold; THA against fixation | OK (A3) |
| 4, 5 | Blomfeldt 2007; Hedbeck 2011 | Mean age 81; higher scores at one and four years; longer surgery, more blood loss | OK (A2). "Active, lucid" comes from the abstract's opening sentence (PubMed). |
| 6 | HEALTH 2019 | 1,495 patients; 7.9% and 8.3%; modest functional advantage | OK (A2) |
| 7 | Ekhtiari 2020 | 16 trials; no difference in function to three years; no difference in dislocation | OK (A3) |
| 8 | Lewis 2022 (Cochrane) | "Small and not clinically appreciable"; dislocation about twice (RR 1.96) | OK (A3) |
| 9, 10 | AAOS summary; NICE CG124 | Functional benefit at risk of complications; "considered", stick criterion; cemented stems and implants | Matches the extracts, which are only partly verified. AQ12 is kept in both places. |
| 11 | Chammout 2019 (HOPE) | Mean age 86 | OK (A2) |
| 12 | Macheras 2024 | Over 70 years; 6.1% against 2.0% | OK (A3); see section 5c |
| 13 | Sonaje 2018 | 42 randomised; modified scores 88.0 and 83.9 at two years; not significant | OK (A3: 88.00 and 83.85, p = 0.067) |
| 14 | Chatterji 2022 | Indian study over 60 years; lower early scores | OK (A3) |
| 15 | Prasad 2025 | Same combination; 40 randomised; higher at three months, not at six or twelve | OK (PubMed; not in the extract files) |
| 16–21 | STROBE; Garden; Pfeiffer; WHO consultation; Harris; Katz | Methods | OK except 19 (R2 M7; fix 6). Garden has no PubMed record; noted in the query list. |
| 22 | Burgers 2012 | Eight trials; 81 against 77; predates HEALTH | OK (A3) |
| 23 | Tang 2020 | 25 trials; no difference within six months; 20 minutes; 69 mL | OK (A3) |
| 24 | He 2023 | Cement adds about eight minutes; 4.6 points at six months | OK (A3: 7.87 minutes; 4.6, 3.3 to 5.8) |
| 25 | Singh 2016 | 16 to 18 points, within-patient improvement | OK (A3: 15.9 to 18) |
| 26 | Perry 2016 | England, Wales and Northern Ireland; selection among eligible patients | OK (A3 and PubMed) |
| 27 | Chammout 2017 | Similar function; stopped early; nine against one | OK (A3); see section 5c |
| 28 | Enocson 2009 | Cohort; posterior against anterolateral approach | OK (A3) |
| 29 | Migliorini 2020 | Revision favours THA only beyond five years | OK (A3) |

### 4.3 Rewritten sentences against the sources

No rewritten sentence goes beyond its source, apart from [19].

Four statements depend on abstract wording that is not in A1 to A3. According to PubMed (records retrieved 2026-11-28):

- Prasad et al. ([doi:10.7759/cureus.90255](https://doi.org/10.7759/cureus.90255)): 40 patients randomised to uncemented THA or cemented bipolar HA. Scores were higher after THA at 14 days (21.40 against 20.05) and three months (64.55 against 59.60), with no significant difference at six and 12 months. This supports both the comparison sentence and the limitation on high early scores.
- Perry et al. ([doi:10.1136/bmj.i2021](https://doi.org/10.1136/bmj.i2021)): the setting is England, Wales and Northern Ireland. Among eligible patients, THA was less likely with higher age, worse ASA grade, worse mobility and worse cognition.
- Blomfeldt et al. ([doi:10.1302/0301-620X.89B2.18576](https://doi.org/10.1302/0301-620X.89B2.18576)): the abstract refers to "the active and lucid elderly patient"; mean age 81 years; better scores at four and 12 months.
- WHO Expert Consultation ([doi:10.1016/S0140-6736(03)15268-3](https://doi.org/10.1016/S0140-6736(03)15268-3)): the consultation retained the WHO cut-off points as international classifications and added action points at 23.0, 27.5, 32.5 and 37.5 kg/m². It did not define obesity from 25 kg/m². R2's objection to [19] therefore still applies in part.

Uncited statements that remain: "differ from current guidance" (limitations) and "implant funds" (N9).

### 4.4 Statistical statements against `analysis/results.md`

Every p value, confidence interval and standardised difference in the abstract, text and Tables 1 to 3 matches `results.md`. Checked: twelve Table 1 p values and ten standardised differences; operative time and blood loss; four HHS visits; 76 (49 to 88); Katz 0.49; dislocation −5 (−23 to 11); limb length −14 (−36 to 7); 16% for zero events in 21; 2.5 to 6.5. "Python 3.11 and SciPy 1.17" is correct.

One residual point of form: the Results and Abstract still set "p < 0.001" beside the *mean* operative time and blood loss. The Methods and the Table 2 footnote explain that these tests compare bands. R1 raised this only for the HHS, so no change is requested.

### 4.5 Author-query cross-check

Markers in the manuscript: AQ1 to AQ10, AQ12 to AQ23 and AQ25. All exist in `author_queries.md` and mean the same thing there. R2's alternative numbering (its AQ17 to AQ23) was not carried into the text.

Corrections needed in `author_queries.md` (none affects the word count):

1. **Stale note.** "The draft does not report occupation." Table 1 now reports it. The note also records that the thesis is inconsistent on occupation, so the new row needs a marker and a query (fix 12).
2. **AQ25** names "oral amoxicillin–clavulanate and linezolid" (see N1). Ask which oral agents were used.
3. **AQ9** should also ask for the definitions of infection and loosening, as its marker in the Methods implies.
4. **AQ8** should ask how a score of exactly 70 was classed (see N6).
5. **AQ11** points to "Figure 3". That legend was removed, and AQ11 has no marker in the manuscript. The title page still says "3 if radiographs are supplied", which is consistent.
6. **AQ24** has no marker in the manuscript. Add one (fix 11).
7. The "Where it appears" column is out of date for AQ3, AQ6, AQ7, AQ8, AQ9, AQ19, AQ21, AQ22, AQ23 and AQ25.

### 4.6 Other files that no longer agree with the manuscript

- **Title page:** "abstract 295; main text 2,998". These equal the build counts for 235fadb less the level-of-evidence line and the heading words (302 − 7; 3,045 − 47). After 7a743c3 the same method gives 298 and **3,015**, which is over the cap (section 7).
- **Cover letter:** "Randomised evidence…comes largely from patients in their eighties." The manuscript was softened to "Several of these trials enrolled patients in their eighties". Use the same wording in the letter.
- **`out/manuscript.md` and both .docx files** predate 7a743c3 and need a rebuild.

---

## 5. The three derived statements

### (a) "widest 95% CI … 2.5 to 6.5"

**Numbers confirmed.** With whole-number scores, the band counts and the reported means allow a standard deviation of at most 2.43 (THA) and 3.91 (HA). The Welch interval is then 4.5 ± 2.04, that is 2.46 to 6.54 (33.5 degrees of freedom). A scan of all feasible pairs of standard deviations shows that the half-width is greatest at these two maxima. A pooled-variance interval gives the same rounded limits (2.47 to 6.53).

**Description in the Methods: adequate but incomplete.** The sentence "we derived the largest standard deviation compatible with the band counts and reported means, which gives the widest possible 95% CI" omits two conditions:

1. Scores are assumed to be whole numbers.
2. The interval is a Welch interval centred on the reported difference of 4.5. The reported means are rounded to one decimal. If the interval is centred on the exact means of each feasible data set, the extreme limits are 2.43 and 6.61. "Widest possible" is therefore true to within 0.1 point.

Neither point changes any conclusion; the upper limit stays far below 10 points. Fix 3 states both conditions at a cost of four words. The alternative is to compute the rounding-aware bound in `stats.py` and report 2.4 to 6.6 in the abstract, Results, Discussion and data sheet. The Discussion should say "widest possible", not "widest plausible" (fix 4).

### (b) "Lengthening was 1 cm or more in one THA and three HA patients"

**Correct.** Data sheet: THA one patient (2 cm); HA four patients (0.5, 1.5, 2 and 2.5 cm). Three HA patients are at 1 cm or more. The abstract sentence and "four HA patients (0.5 to 2.5 cm)" agree with this.

### (c) Macheras and Chammout 2017

**Both correct.** Macheras (A3): 813 patients over 70 years; conversion for erosion in 6.13% at 70 to 75 years and 1.96% over 80 years (p = 0.009 across three age bands). "6.1% against 2.0%" is right. Src now reads "6.1% vs 2.0%".

Chammout 2017 (A3): randomised trial of stems in THA for fracture; stopped at half the planned sample; nine early hip-related complications with uncemented stems against one with cemented stems; functional scores similar. "Nine against one" is right, and the reference number [27] is right.

---

## 6. Remaining text fixes, in priority order

Current text is quoted from `out/manuscript.md`. Word changes are counted against the current sources.

**1. Methods, Post-operative care (required; −2 words)**
Current: "Oral amoxicillin–clavulanate and linezolid followed until suture removal at two weeks."
Replacement: "Oral antibiotics followed until suture removal at two weeks."
Keep the named agents only if the thesis states them and the data sheet is updated. Change AQ25 to match.

**2. Discussion, first paragraph (+2)**
Current: "The THA group was fitter before the fracture and fixation differed, so these differences cannot be attributed to the type of arthroplasty."
Replacement: "The THA group was fitter before the fracture and fixation differed, so the difference in score cannot be attributed to the type of arthroplasty."

**3. Methods, Statistical analysis (+4)**
Current: "For the six-month HHS we derived the largest standard deviation compatible with the band counts and reported means, which gives the widest possible 95% CI for the difference in means." (src now: "…reported means; using it gives the widest possible…")
Replacement: "For the six-month HHS we derived the largest standard deviation compatible with the band counts, reported means and whole-number scores. The resulting Welch interval, centred on the reported difference, is the widest possible 95% CI."

**4. Discussion, Clinical importance (0)**
Current: "A difference of 4.5 points is small, and even the upper limit of its widest plausible confidence interval is 6.5 points."
Replacement: "A difference of 4.5 points is small, and even the upper limit of its widest possible confidence interval is 6.5 points."

**5. Discussion, Alternative explanations (−1)**
Current: "We recorded no such complications, but 21 patients in each group cannot exclude them."
Replacement: "We recorded no such complications after THA, but 21 patients cannot exclude them."

**6. Methods, Pre-operative assessment (+5)**
Current: "Cognition was assessed with the Short Portable Mental Status Questionnaire [18], socio-economic class with the modified Kuppuswamy scale, and body mass index (BMI) with Asia-Pacific categories, which use lower cut-off values than the international classification [19]."
Replacement: "Cognition was assessed with the Short Portable Mental Status Questionnaire [18] and socio-economic class with the modified Kuppuswamy scale. Body mass index (BMI) was grouped in Asia-Pacific categories, which are lower than the international cut-off values retained by a WHO consultation [19]."

**7. Limitations (−2)**
Current: "Antibiotic prophylaxis lasted about two weeks and enoxaparin only until discharge; both were departmental routine and differ from current guidance."
Replacement: "Antibiotics were given for about two weeks and enoxaparin only until discharge; both differ from current guidance **[AQ25]**."

**8. Methods, Statistical analysis (0)**
Current: "The protocol did not name a primary outcome **[AQ17]**; we took the six-month HHS as the main comparison."
Replacement: "The dissertation did not name a primary outcome **[AQ17]**; we took the six-month HHS as the main comparison."

**9. Methods, Outcome measures (−2) and Implications (−2)**
Current: "As defined in the study proforma, a score of 70 or less was poor, 71 to 80 fair, 81 to 90 good and 91 to 100 excellent."
Replacement: "As defined in the study proforma, a score below 70 was poor, 71 to 80 fair, 81 to 90 good and 91 to 100 excellent."
Current: "Where theatre time, blood and implant funds are limited, these costs of THA deserve weight."
Replacement: "Where theatre time and blood are limited, these costs of THA deserve weight."

**Markers only (no words):**

**10.** Results, Baseline. After "…and 37 fractures (88%) were displaced (Garden III or IV)" add **[AQ21: reason for arthroplasty in the five undisplaced fractures]**.

**11.** Discussion, Alternative explanations. After "…would produce." add **[AQ24]**.

**12.** Table 1, occupation row. Add **[AQ21: confirm occupation counts; the thesis text and table disagree]**, and correct the note in `author_queries.md`.

**Already corrected in src (rebuild needed):** "Socio-economic class and fracture type were balanced." → "Fracture type was balanced."

Total of fixes 1 to 9: 11 words added, 9 removed; net +2. Every "current" sentence above was found verbatim in the sources at commit aae1d65 (fix 3 in its "src now" form). No replacement sentence exceeds 25 words.

## 7. Word budget

| Version | `build.py` count (headings included) | Less 47 heading words |
|---|---|---|
| Reviewed output (235fadb) | 3,045 | 2,998 |
| Current sources (7a743c3) | 3,062 | 3,015 |

The title page figure of 2,998 uses the second column. By that method the current sources are 15 words over the 3,000-word cap, before the net +2 of the fixes above. R8 reports 2,929 with a different tokeniser, so the margin depends on how the journal counts.

If the cap is to be met on the stricter count, three cuts would recover 26 words without loss of content:

- Alternative explanations: remove the signposts added in 7a743c3 ("The first is selection." "The second is fixation." "The third is assessment:" in place of "Finally,"). The opening sentence already lists the three. Saves 11.
- Introduction: "The guideline of the American Academy of Orthopaedic Surgeons (AAOS) states" → "The American Academy of Orthopaedic Surgeons (AAOS) guideline states"; the same for NICE. Saves 4.
- Strengths: "The study was prospective, used one surgical approach and one follow-up schedule in both groups, and was confined to an age band that is common in Indian practice." → "The study was prospective and was confined to an age band that is common in Indian practice." The Bias paragraph already states the rest. Saves 11.

The abstract is 305 words by the build count (298 without the level-of-evidence line), against a 300-word limit recorded in A4.
