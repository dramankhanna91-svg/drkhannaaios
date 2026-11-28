# R6 copy-edit and format check

Manuscript: /home/user/drkhannaaios/manuscripts/tha-vs-hemi-fnof/manuscript/out/manuscript.md
Requirement sheets: /home/user/drkhannaaios/manuscripts/tha-vs-hemi-fnof/literature/A4_journal_scout.md (sections 4A Cureus, 4B JCOT)

The manuscript was not edited. Line numbers refer to the manuscript file. Counts were made with a Python script (kept in the session scratchpad). Author queries (**[AQn]**) were excluded from all counts.

## 1. Word counts

| Item | Count | Limit | Status |
|---|---|---|---|
| Abstract, words (Background to Level of evidence, including section labels; keywords excluded) | 270 | 300 (JCOT) | Met |
| Abstract, characters including spaces (same text) | 1,612 | 3,500 (Cureus) | Met |
| Keywords | 6 | 5 to 10 (Cureus) | Met |
| Introduction | 374 | | |
| Materials and Methods (all subsections) | 710 | | |
| Results (all subsections) | 444 | | |
| Discussion (all subsections) | 935 | | |
| Conclusion | 85 | | |
| Main text, Introduction to Conclusion, headings/tables/references/declarations excluded | 2,548 | 3,000 (JCOT) | Met |

Method note: citation markers such as [4,5] are counted as words. Headings, table rows, figure legends, references and declarations are excluded. The JCOT society-site version of the limit is 2,000 to 3,000 words; under that version the main text would exceed the limit (see section 7).

## 2. Abbreviations

| Term | Abstract | Main text | Status |
|---|---|---|---|
| THA | Defined (line 7) | Defined at line 23; defined again at line 37 | Defined twice in main text |
| HA | Defined (line 7) | Defined at line 23; defined again at line 37 | Defined twice in main text |
| HHS | Defined (line 9) | Defined at line 57 (first main-text use) | OK |
| BMI | Not used | Defined at line 43; footnoted in Table 1 | OK |
| CI | Not used | Used at line 81 ("95% CI 49 to 88"); never defined. Line 63 says "95% confidence intervals" in full | Undefined |
| STROBE | Not used | Line 33: "The report follows the STROBE statement" | Undefined |
| THA, HA in Tables 2 and 3 | | No footnote in either table | Not explained in table footnotes |
| HEALTH | | Line 23: trial name, not expanded | Acceptable (trial name) |

Quotes and fixes:
- Line 37: "21 treated with total hip arthroplasty (THA) and 21 with bipolar hemiarthroplasty (HA)" → "21 treated with THA and 21 with bipolar HA"
- Line 33: "The report follows the STROBE statement for cohort studies [16]." → "The report follows the Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement for cohort studies [16]."
- Line 63: "Differences in proportions are given with Newcombe 95% confidence intervals." → "... with Newcombe 95% confidence intervals (CI)."
- Tables 2 and 3: add a footnote "THA, total hip arthroplasty; HA, bipolar hemiarthroplasty."

Use after definition: no arbitrary switching between "HA" and "hemiarthroplasty" in the main text. The only full-word uses after definition are generic ("hemiarthroplasty", lines 23 and 111). Acceptable.

## 3. Spelling, terms and style

British spelling is consistent in the main text (randomised, anaesthesia, dichotomisation, centre). Reference titles keep their original spelling (e.g. "randomized" in refs 3, 6, 15); leave them as published.

| Check | Finding | Action |
|---|---|---|
| Re-operation / reoperation | "re-operation" throughout (abstract, lines 21, 59, 87, Table 2) | Consistent |
| Post-operative / postoperative | "post-operative" throughout (lines 51, 53) | Consistent |
| Pre-injury / pre-operative | "pre-injury" (lines 39, 43, 71); "Pre-operative" (line 41) | Consistent |
| Follow-up | "follow-up" throughout | Consistent |
| Limb-length term | Line 59 and Table 2: "limb-length discrepancy". Line 87: "Limb lengthening was recorded in one THA patient (2 cm) and four HA patients" | Change line 87 to "Limb-length discrepancy was recorded..." |
| Surgeon wording | Line 9: "chosen by the treating surgeons"; line 39: "chosen by the treating surgical team" | Use "treating surgical team" in both |
| Versus / vs | Title and running title use "versus"; abstract uses "vs" four times (line 11) | Choose one; "versus" in prose is the safer choice |
| Units | Line 49: "6.5-mm cancellous screws" | "6.5 mm cancellous screws" |
| Units and spacing elsewhere | "83 minutes", "396 mL", "1 cm", "2 cm", "min" in Table 2 | Consistent |
| Superscript markup | Table 1 footnote: "kg/m^2^"; "^a^", "^b^", "^c^", "^d^" appear as raw carets in table cells and footnotes | Convert to true superscripts (kg/m²) |
| p values | "p = 0.028", "p < 0.001" in text; Table 2 uses "<0.001" under a "p value" heading | Consistent |
| Numbers | Words for one to nine in prose ("two weeks", "six months", "five to seven days"); numerals for 10 and above; table cells use numerals ("6 months (primary outcome)", Table 3) | Acceptable; keep the Table 3 row label as "six months" if the journal style requires words |
| Percentages | "38% vs 76%" in abstract; "(95%)" in text; "(%)" in tables | Consistent |

## 4. Tables and figures

- Order of first citation: Table 1 (line 71), Table 2 (line 75), Table 3 and Figure 1 (line 79), Figure 2 (line 81). This is in numerical order. Table 2 is cited again at line 87 (fine).
- Figure 3 (legend, line 234) is never cited in the text. It is also a placeholder ([AQ11]). Cite it in the Results or delete it. Tables plus figures is 6 (3 + 3); it would be 5 without Figure 3.
- Conflict between text and Table 2: line 87 says "There was no surgical-site infection, stem loosening, acetabular erosion or re-operation in either group". Table 2 shows acetabular erosion for THA as "–" (not applicable) and 0 for HA. Fix the sentence, for example: "There was no surgical-site infection, stem loosening or re-operation in either group, and no acetabular erosion in the HA group (not applicable after THA)." The author should confirm this wording.
- Table 3 band "<71" does not match the Methods definition at line 57 ("below 70 poor"). The score of 70 falls in neither band. See section 6.
- Table 1: hypertension (p = 0.062) and high pre-injury activity (p = 0.062) carry the same p value. Not changed; the authors should confirm both values.
- Arithmetic checks passed: group totals in Tables 1 to 3 sum to 21 per group; the percentages in the text match the counts; the mean differences in Table 3 (4.1, 4.3, 3.6, 4.5) and the within-group rises (5.8, 5.4) match the means; the 14-minute and 91-mL differences in the Discussion match Table 2.
- Figure 1 legend describes the markers and the dotted 81-point line but not what the points represent beyond "mean". Add a note if error bars or n are shown.

## 5. Citations

- All 30 references are cited. First appearances run 1 to 30 in ascending order with no gaps.
- No citation follows a full stop (all markers precede the full stop).
- Ref 13 (Sonaje et al.) is titled "a 2-year prospective study", but line 95 says "Sonaje et al. randomised 42 patients". Check the design against the source and correct one or the other.
- Ref 22 is described at line 95 as "a meta-analysis of eight trials". Check the number of trials against the source.

## 6. Grammar, typos, long and unclear sentences

No doubled words were found. No missing-article errors were found in the main text.

Sentences longer than 35 words (main text):
1. Line 23 (37 words): "An early trial in fit, independent patients with a mean age of 81 years found higher Harris Hip Scores after THA at one and four years, at the cost of longer operations and more blood loss [4,5]." Suggested split: "An early trial in fit, independent patients with a mean age of 81 years found higher Harris Hip Scores after THA at one and four years. It reported longer operations and more blood loss [4,5]."
2. Line 57 (40 words): "Scores were tabulated in five-point bands, and a score of 81 or more was classed as a good result, as defined in the study proforma (below 70 poor, 71 to 80 fair, 81 to 90 good, 91 to 100 excellent)." Suggested: "Scores were tabulated in five-point bands. A score of 81 or more was classed as a good result. As defined in the study proforma, a score below 71 was poor, 71 to 80 fair, 81 to 90 good and 91 to 100 excellent." (The boundary is aligned with the Table 3 band "<71". The authors must confirm against the proforma.)
3. Line 81 (42 words): "At six months, 20 of 21 THA patients (95%) and 4 of 21 HA patients (19%) had a good result (HHS of 81 or more), a difference of 76 percentage points (95% CI 49 to 88; p < 0.001) (Figure 2) [AQ8]." Suggested split after "(HHS of 81 or more)": "The difference was 76 percentage points (95% CI 49 to 88; p < 0.001) (Figure 2)."
4. Line 97 (38 words, second sentence): "A meta-analysis of 25 trials estimated 20 minutes more operating time and 69 mL more blood loss with THA [23], and the trial of Blomfeldt et al. reported 102 against 78 minutes and 460 against 320 mL [4]." Suggested split after "[23]".
5. Line 127 (45 words): "In patients aged 55 to 70 years with an intracapsular femoral neck fracture, uncemented THA was followed by a Harris Hip Score 4.5 points higher at six months than cemented bipolar HA, with 14 minutes more operating time and about 90 mL more blood loss." Suggested split: "... than cemented bipolar HA. It also took 14 minutes longer and caused about 90 mL more blood loss."

Other grammar and clarity points:
- Line 53: "Quadriceps exercises began on the evening of surgery and sitting on the first post-operative day." → "Quadriceps exercises began on the evening of surgery, and sitting out began on the first post-operative day." (Missing verb.)
- Line 97: "The operative cost of THA in our series is also typical." → "The extra operating time and blood loss with THA in our series are also typical." ("Cost" reads as financial cost, which is not measured.)
- Line 101: "We found no threshold derived in patients with a hip fracture." → "We found no threshold for clinically important difference derived in patients with hip fracture."
- Line 111: "We saw no such complications, but 21 patients cannot show that they do not occur." → "We saw no such complications, but 21 patients in each group cannot show that such complications do not occur."
- Abstract line 13: "...and the THA group was fitter at baseline, so it cannot be attributed to the implant." → "...so the difference cannot be attributed to the implant alone." ("It" has no clear referent; the Discussion, line 91, uses "alone".)
- Line 57: the phrase "as defined in the study proforma" is misplaced; fixed in item 2 above.

Headings: the Conclusion heading is singular, "Conclusion" (Cureus lists "Conclusions"). Check the house style of the chosen journal.

## 7. Compliance summary

| Requirement | Cureus (4A) | JCOT (4B) |
|---|---|---|
| Article type | Original Article: cannot tell (not stated in file) | Full Length Article: cannot tell (not stated) |
| Main-text word limit | None found; 2,548 words: cannot tell | 3,000 words (ScienceDirect version): met (2,548). Society-site version 2,000 to 3,000: cannot tell, and 2,548 exceeds 2,000 |
| Abstract length | 3,500 characters: met (1,612) | 300 words: met (270) |
| Abstract structure | Subheadings allowed; Background, Methods, Results, Conclusion used: met | Structured; Background, Methods, Results, Conclusion used: met (exact headings unconfirmed) |
| Keywords | 5 to 10, each 3 to 4 words or fewer: met (6) | MeSH terms; number not found: cannot tell. "young elderly" is not a MeSH term; check |
| Title | Title case, one sentence: not met (sentence case) | Not specified |
| Section headings | Introduction, Materials and Methods, Results, Discussion, Conclusions: not met ("Conclusion" used) | Clearly defined, numbered sections: not met (sections unnumbered) |
| References | 30 or fewer for free publication: met (30, at the limit) | 50 or fewer: met (30) |
| Reference style | Numbered in square brackets: met | Not captured: cannot tell |
| Tables plus figures | No limit found: cannot tell (6) | 10 or fewer combined: met (6) |
| Figures | PNG/JPEG/TIFF, 900 px minimum width: cannot tell. Figure 3 has no file: not met yet | Elsevier format: cannot tell |
| Authors | 10 or fewer: cannot tell (no author list in file) | 8 or fewer: cannot tell |
| Ethics approval | Approval before research starts: cannot tell; at risk (see below) | Approval before study start: cannot tell; at risk (see below) |
| Informed consent statement | Present: met | Present: met |
| Trial registration | Cannot tell (AQ13) | Cannot tell |
| Reporting checklist | STROBE not required by sheet; manuscript says it follows STROBE: cannot tell | STROBE checklist mandatory: cannot tell; checklist not in file |
| Funding and conflict of interest | Present: met (form also needed) | Present: met |
| AI-use declaration | Not required by sheet; present | Required: met (present; AQ16 to confirm) |
| Data availability | Not required by sheet; present | Not captured: cannot tell |
| Level of evidence | Not required by sheet; present | Recent practice; not confirmed as mandatory |
| Highlights, graphical abstract, cover letter | Not required by sheet | Cannot tell |
| Blinded review | Not stated | "Blinded peer review": not met as the file stands. Declarations name the university and the dissertation; these must be removed from the blinded copy |
| Thesis disclosure | Not found; present in file | Disclose in cover letter: cannot tell |

## 8. Issues outside copy-editing (flagged, not changed)

- Ethics timing: enrolment began in September 2023 (line 33). Protocol No. 1214/24 and approval No. GMCS/STU/RRC-1/Approval/18465/25 (2025 suffix) suggest approval may postdate enrolment. Both journals require approval before the study starts. Confirm the approval date (AQ1) before submission.
- Trial registration: the design allocates treatment by surgical choice. Determine whether a CTRI registration applies (AQ13).
- Figure 3 is a placeholder requiring patient consent (AQ11).
