# R16: verification of the RBO package against the base manuscript

Read-only check. No project file was edited. Scripts and a scratch copy of the simulated fixes are in `/tmp/claude-0/-home-user-drkhannaaios/88bc5490-99db-50d9-b5f4-b4142545657c/scratchpad/` (chk1.py to chk5.py, sim_fixed.md). No folder named private was opened.

Files compared: base `manuscript/out/manuscript.md`; package `manuscript/journals/RBO/manuscript_RBO_blinded.md` (and its .docx via pandoc), `title_page_RBO.md`, `cover_letter_RBO.md`, `submission_checklist_RBO.md`; requirements `literature/A7_guidelines_RBO.md`.

## Summary

| # | Check | Result |
|---|---|---|
| 1 | Word limits | PASS |
| 2 | Numbers and tables | PASS |
| 3 | Essential content | FAIL (item l missing) |
| 4 | New or changed claims | FAIL |
| 5 | Citations | PASS |
| 6 | Reference format | PASS (entry 6 borderline) |
| 7 | Blinding | PASS |
| 8 | Structure | PASS (AI declaration content incomplete) |
| 9 | Title page and cover letter | PASS |
| 10 | Language | FAIL (fixes below) |

## 1. Word limits

- Main text, Introduction to Declarations, headings, bracketed citations and **[AQ]** markers removed: **2,493** words (base 3,000). Limit 2,500: PASS. Raw count including citations and markers: 2,602.
- Abstract: **245** words without the Keywords line (matches the title page). 260 if the Keywords line is counted. Headings Objective, Methods, Results, Conclusion present. "Level of evidence II; prospective comparative study." present.
- Keywords: 6, alphabetical: "arthroplasty, replacement, hip; femoral neck fractures; hemiarthroplasty; prospective studies; recovery of function; treatment outcome".

## 2. Numbers

- Base Results contains 106 numeric tokens (73 distinct). All appear in package Results or Tables. 3.6, 3.8 and 4.0 appear only in Table 3.
- Tables 1 to 3 compared cell by cell (15, 12 and 7 rows): **no differences**.
- Study figures (3.9, 2.5 to 5.3, 3.2, 1.7 to 4.8, 3.6, 5.9, 5.6, 13 minutes, 70 and 73 mL, 95%, 24%, 16%, 36 of 42) match the base. Every numeric token in the package abstract, Discussion and Conclusion also appears in the base.

## 3. Essential content

| Item | Present? | Exact package quote |
|---|---|---|
| a | Yes | "The operating surgeon chose the procedure on clinical grounds in the course of routine care"; "the first 21 patients treated with THA and the first 21 treated with HA who completed the six-month visit" |
| b | Yes | "approved the protocol on 24 September 2024" |
| c | Yes | "Allocation and outcome assessment were not blinded: the treating team, who knew the operation, recorded the HHS and Katz index" |
| d | Yes | "A randomised trial in patients aged 55 to 70 years pre-specified 10 points as clinically important [3]." |
| e | Yes | "16 to 18 points [24]; that is a change within a patient and only an indirect guide." |
| f | Yes | "This reflects dichotomisation: scores in both groups were tightly clustered" |
| g | Yes | "with an SD of about 2 points against 13 to 16 points in a randomised trial [11]. No patient's score fell between visits, and 36 of 42 patients gained 5 to 7 points" |
| h | Yes | "The difference was already 3.6 points at two weeks, and both groups then gained a similar amount, 5.9 and 5.6 points." |
| i | Yes | "Adjustment reduced the difference from 3.9 to 3.2 points" |
| j | Yes | "All THA stems were uncemented and the HA stems were cemented"; "The AAOS and NICE guidelines favour cemented stems [9,10]." |
| k | Yes | "the exact two-sided 95% confidence interval for zero events in 21 patients extends to 16%" |
| l | **MISSING (altered)** | Package: "The advantage of THA in avoiding acetabular erosion and conversion appeared only in trials with more than five years of follow-up [28]." Base: "In a meta-analysis of randomised trials, revision favoured THA only in trials with more than five years of follow-up [28]." |
| m | Yes | "Only the first 21 patients in each group who completed follow-up were analysed, and the number lost or dead is not reported" |
| n | Yes | "Antibiotics were given for about two weeks and enoxaparin only until discharge; both differ from current guidance" |
| o | Yes | "They do not show that it is the better operation"; "A randomised comparison in this age group is needed" |

## 4. New or changed claims (package Discussion and Conclusion)

- **New:** "The advantage of THA in avoiding acetabular erosion and conversion appeared only in trials with more than five years of follow-up [28]." The base says revision, not erosion or conversion, was tested in the trials; erosion avoidance is called only a "theoretical advantage". This is a new superiority-type claim.
- **Changed:** "Two small Indian randomised studies found no significant difference at two years [13] or, with the same implants as ours, at six and twelve months [15]." Base: Prasad "compared the same combination as we did" and "Scores were higher after THA at three months but not significantly different at six or twelve months." The package drops the three-month difference and says "same implants" (ours included one unipolar HA).
- **Shifted wording:** base "In a meta-analysis of randomised trials of hemiarthroplasty" becomes "In hemiarthroplasty trials"; base "The AAOS guideline recommends cemented femoral stems" becomes "favour".
- **New, Declarations (not Discussion):** "was used to analyse the study data". The base does not say this.
- Causal or superiority terms: "better" appears only in the negated "They do not show that it is the better operation". No "superior", "proved", "caused" or "significantly improved" appears.

## 5. Citations

All of 1 to 28 cited. First appearances ascend 1 to 28. 28 reference entries, same order as base.

## 6. Reference format

- Title, journal, year, volume, issue, pages and DOI are unchanged in all 28 entries. Only author lists differ.
- Entries that end "et al." in the base (2, 3, 5, 6, 12, 14, 21, 22, 26, 28) now list three names then "et al.". Entry 6 lists "HEALTH Investigators; Bhandari M, Einhorn TA, et al.": the group plus two individuals. It passes only if the group counts as one author; confirm.
- Entries with six or fewer authors (for example 11, 16) are unchanged and complete.

## 7. Blinding

Search terms: Surat, Government Medical College, GMC, Veer Narmad, VNSGU, New Civil, Darji, Patel, Menon, Gujarat, 18465, 1214/24. **Zero hits** in manuscript_RBO_blinded.md and in the pandoc plain text of the .docx. The docx comments, footnotes and custom-properties parts are empty of identifiers, and core.xml title and creator are blank.

Not on the list, for information: Methods line 35 "a government tertiary-care teaching hospital in western India" and Limitations "at a single public teaching hospital" describe the setting.

## 8. Structure

- "## Declaration of Generative AI Use" sits immediately before "## References". PASS.
- No Funding paragraph in the manuscript; funding appears on the title page only. PASS.
- Tables follow References; figure legends follow tables. PASS.
- AQ markers, identical in .md and .docx: AQ1, AQ3, AQ4, AQ5, AQ9, AQ10, AQ13, AQ14, AQ15, AQ16, AQ17, AQ19, AQ20, AQ21, AQ22, AQ23, AQ24, AQ25. AQ1 and AQ3 present. None of AQ2, AQ6, AQ7, AQ8, AQ12, AQ18 appears.
- AI declaration gaps against the A7 template (item 5g): no tool version, no month and year, no statement that no identifiable patient data were entered into any AI tool. It also states AI "was used to analyse the study data", which the base does not say.

## 9. Title page and cover letter

- Title page: ORCID and e-mail placeholders on all six author lines. Counts stated: abstract 245, main text 2,493, tables 3, figures 2, references 28; all match. Funding: "Funding: None" present.
- Cover letter: signature lines for all six co-authors. Dissertation origin stated: "derived from a postgraduate (MS Orthopaedics) dissertation of the first author, submitted to Veer Narmad South Gujarat University in 2026."

## 10. Language (Methods and Discussion)

1. Methods, Pre-operative assessment: "...from the history **[AQ21: definitions]**, cognition was assessed..." is a comma splice. Fix: replace ", cognition was assessed" with ". Cognition was assessed". No words added.
2. Methods, Surgical technique: "general anaesthesia in two, both in the HA group" is ambiguous. Fix: "general anaesthesia in two, both HA." (3 words fewer).
3. Methods, Post-operative care, factual error: "intravenous ceftriaxone–sulbactam and amikacin for five to seven days". Base: "intravenous ceftriaxone–sulbactam 1.5 g twice daily for five to seven days, with amikacin for up to five days." Fix: "intravenous ceftriaxone–sulbactam for five to seven days, and amikacin for up to five days,".
4. Methods, Post-operative care: "Enoxaparin 60 mg was given daily until discharge" drops "from the first post-operative day" (base line 55). Fix: restore that phrase (5 words).
5. Discussion, Comparison: "with the same implants as ours" becomes "with the same combination as ours". To restore the three-month finding, add "after a three-month difference" after "at six and twelve months [15]" (4 words).
6. Discussion, Alternative explanations: "The same selection is seen in a national hip fracture database [25]." is abrupt. Fix: "A national hip fracture database shows the same selection [25]." (2 words fewer).
7. Discussion, Safety: "[7], and the posterior approach, which we used throughout," is a run-on. Fix: "[7]. The posterior approach, which we used throughout," (1 word fewer).
8. Discussion, Safety (check 3l and 4): replace the erosion sentence with "In a meta-analysis of randomised trials, revision favoured THA only in trials with more than five years of follow-up [28]." (2 words fewer).

Word count after fixes 1 to 8, simulated on a scratch copy: **2,499** (limit 2,500). This leaves 1 word of margin.

## Other items for the author

- Remove every bracketed AQ note before upload. Several contain the study dates and the dissertation.
- Complete the AI declaration: tool name and version, month and year, and the patient-data statement from the RBO template.
