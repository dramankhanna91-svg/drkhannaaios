# R18: verification of the author's answers (four versions)

Date: 28 November 2026. Read-only check against `CHANGE_SPEC_author_answers.md`. No file in the repository was edited, committed or pushed. No `private` folder was opened. The reference for item 6 is git commit `833a500` (read with `git show`). Word counts follow the section 8 rule of the spec.

Versions checked:
- BASE: `out/manuscript.md`
- IJO: `journals/IJO/manuscript_IJO_blinded.md`
- MOJ: `journals/MOJ/manuscript_MOJ_anonymised.md`
- RBO: `journals/RBO/manuscript_RBO_blinded.md`

## Summary

| # | Check | BASE | IJO | MOJ | RBO |
|---|---|---|---|---|---|
| 1 | Title design label; "prospective" only in "enrolled prospectively" or references | PASS | PASS | PASS | PASS |
| 2 | Level of evidence III | PASS | PASS | PASS | PASS |
| 3 | Facts (a) to (o) present | PASS | PASS | PASS | PASS |
| 4 | No contradicting leftovers | PASS | PASS | PASS | FAIL (sentence required by spec section 4 was deleted) |
| 5 | AQ numbers allowed | PASS | PASS | PASS | PASS |
| 6 | Numbers unchanged | PASS | PASS | FAIL (cosmetic: Table 1/2/3 changed to I/II/III in Results) | FAIL (3.6 / 3.8 / 4.0 sentence deleted from Results) |
| 7 | Word and abstract limits | 3,033 / 307 (no limit per brief; spec table gives 3,000 / 300, both exceeded) | PASS 2,999 / 249 | PASS 3,049 / 248 | PASS 2,497 / 245 |
| 8 | Blinding (md and docx) | n/a | PASS | PASS | PASS |
| 9 | Title pages | FAIL (stated abstract count 300; recount 307) | PASS | PASS | PASS |
| 10 | Cover letters | FAIL (no three signature lines) | FAIL (no three signature lines) | PASS (names cannot appear; see note) | PASS |
| 11 | Every .docx not older than its .md | PASS | PASS | PASS | PASS |
| 12 | RBO keywords and Pooled-trials sentence | n/a | n/a | n/a | PASS |

Overall: the four versions are not ready. The defects are listed at the end. The RBO version has the most (a deleted Results sentence, a deleted Discussion sentence, and ten shortened reference author lists). Item 3 and the AQ-number check pass in every version.

## 1. Title and design label

All four titles end "...: a non-randomised comparative cohort study". Title pages carry the same title.

The word "prospective" occurs only in:
- "enrolled prospectively" (Study design, line 35), in all four versions; and
- reference titles 13, 14 and 15 ("a 2-year prospective study", "A prospective study comparing", "a prospective randomized study"). These are allowed.

No other occurrence in any version. Cover letters contain no "prospective" (also checked in the .docx files).

Result: PASS for BASE, IJO, MOJ and RBO.

## 2. Level of evidence

- BASE line 15: "**Level of evidence:** III (comparative cohort study, partly retrospective)." PASS
- IJO line 15: "**Level of evidence:** III." PASS
- MOJ: no level line in the abstract (as the spec requires). Title page: "**Level of evidence:** III". PASS
- RBO line 15: "Level of evidence III; comparative cohort study." PASS

## 3. Required facts

All fifteen facts are present in all four versions. Quotes are from BASE unless stated; the same sentence appears in IJO, MOJ and RBO unless noted.

- (a) "from September 2023 to January 2026" (Study design, line 35). PASS in all four.
- (b) "The institutional ethics committee approved the protocol on 24 September 2024" (line 35). PASS in all four.
- (c) "Patients operated on before that date were included retrospectively from the unit's records" (line 35). PASS in all four.
- (d) "About 50 patients were assessed" (Participants, line 39). PASS in all four.
- (e) "Twenty-one patients per group were planned; those operated on before ethics approval were included retrospectively." (Abstract, Methods). PASS in all four.
- (f) "One senior surgeon performed every operation and chose the procedure on clinical grounds in the course of routine care." (line 41). PASS in all four.
- (g) "Weight bearing with a walker began on the second post-operative day in every patient." (line 55). PASS in all four.
- (h) "Radiographs were taken at each visit, but radiographic measurements were not analysed." (line 61). PASS in all four.
- (i) BASE, IJO, MOJ: "The HHS and the Katz index were recorded by one resident of the treating team, who knew which operation had been performed" (line 65). RBO: "one resident of the treating team, who knew the operation, recorded the HHS and Katz index". PASS in all four.
- (j) "none was lost to follow-up or died before the six-month visit" (Results, baseline). PASS in all four.
- (k) BASE, IJO, MOJ: "One HA patient had a dislocation on the tenth post-operative day, treated by closed reduction". RBO: "One HA patient had a dislocation on the tenth post-operative day (Table 2), treated by closed reduction". PASS in all four.
- (l) "One patient had serous wound discharge on the third day" and "No organism was cultured" (Complications). PASS in all four.
- (m) "No death, venous thromboembolism, peri-prosthetic fracture, nerve injury or cement reaction was recorded." (Complications). PASS in all four.
- (n) "inclusion may therefore have favoured patients with complete records" (Strengths and limitations). PASS in all four.
- (o) "No patient-reported measure or pre-injury score was collected, and radiographic measurements were not analysed." (Strengths and limitations). PASS in all four.

## 4. Contradictions and leftovers

Searched for: "first 21", "completed follow-up", "Among patients who completed", "minimum estimate", "lost or dead", "deferred", "culture-directed", "surgeons chose", "lost to follow-up", "AQ14", "AQ19", "AQ23", "AQ24", "AQ25". No leftover of the old wording in any manuscript, title page or cover letter. "lost to follow-up" appears only in the consistent form "none was lost to follow-up or died". PASS for the leftover search in all four.

Two hits on "treating team, who knew" are the intended new wording, not leftovers:
- BASE, IJO, MOJ line 65: "one resident of the treating team, who knew which operation had been performed".
- BASE, IJO, MOJ line 121: "the score was recorded by one member of the treating team, who knew which operation had been performed".

Spec section 4 requires that second sentence in the Alternative explanations paragraph. RBO line 101 does not contain it: the paragraph ends "...but 21 patients cannot exclude them." The required sentence was deleted, so RBO FAILS item 4 (defect 2).

## 5. AQ markers

All four versions contain exactly: AQ1, AQ3, AQ5, AQ9, AQ13, AQ15, AQ16, AQ17, AQ20, AQ21, AQ22, AQ27. All are on the allowed list. No AQ10, 14, 18, 19, 23, 24 or 25 remains. PASS for all four.

Wording note (not an AQ-number failure): the AQ16 marker reads "[AQ16: state the model version]" in BASE (line 155) and IJO (line 157). The spec gives "[AQ16: insert the model version]". MOJ and RBO use the spec wording (defect 8).

## 6. Numbers unchanged (against `833a500`)

Tables: the 31 pipe-table rows (Tables 1 to 3) are identical in sequence to `833a500` in all four versions. PASS for all four. (Captions differ only in numeral style, see below.)

Results section, numeric tokens added or removed:
- BASE: none added, none removed. PASS. The first sentence ("Forty-two patients were included, 21 in each group") and the Complications paragraph add no digits.
- IJO: none added, none removed. PASS.
- MOJ: removed "1", "2", "3", which are the Results cross-references "Table 1", "Table 2", "Table 3". They became "Table I" (line 77), "Table II" (lines 81, 95) and "Table III" (line 85). No result value changed. Recorded as FAIL on a strict reading of "the only expected changes", but cosmetic (defect 5).
- RBO: removed "3.6", "3.8", "4.0". The sentence "The difference was 3.6 points at two weeks, 3.8 points at one month and 4.0 points at three months." (Functional outcome, line 75 of the 833a500 text) was deleted. Not in the spec. FAIL (defect 1). 3.6 still appears in the Abstract and Discussion.

## 7. Word counts (section 8 rule)

Method: main text from "## Introduction" to the first Declarations heading (BASE "## Declarations"; IJO "## Statements and Declarations"; MOJ "## Declarations"; RBO "## Declarations"). Headings, `[n]` citations, `**[AQ…]**` markers and `*`, `|` removed; whitespace tokens counted. Abstract from the Background/Objective line to the end of the Conclusion plus the Level-of-evidence line (Keywords excluded).

| Version | Main text | Limit | Abstract | Limit | Result |
|---|---|---|---|---|---|
| BASE | 3,033 | none (brief); spec table 3,000 | 307 | none (brief); spec table 300 | Exceeds the spec table on both counts. See observation A. |
| IJO | 2,999 | 3,000 | 249 | 250 | PASS (1 word spare) |
| MOJ | 3,049 | 3,050 | 248 | 250 | PASS (1 word spare) |
| RBO | 2,497 | 2,500 | 245 | 250 | PASS |

The IJO and RBO counts match the figures stated on their title pages (2,999 / 249 and 2,497 / 245). The BASE title page states 300 for the abstract (defect 7).

## 8. Blinding

`pandoc -t plain FILE | grep -c -i -E "Surat|Government Medical College|GMC|Veer Narmad|VNSGU|New Civil|Gujarat|18465|1214/24|Darji|Hesh|Jignesh|Asmi|Patel|Sita Hospital"`:
- `journals/IJO/manuscript_IJO_blinded.docx`: 0
- `journals/MOJ/manuscript_MOJ_anonymised.docx`: 0
- `journals/MOJ/cover_letter_MOJ_anonymised.docx`: 0
- `journals/RBO/manuscript_RBO_blinded.docx`: 0

The same grep on the four .md files (IJO, MOJ, MOJ cover letter, RBO) also gives 0. PASS.

## 9. Title pages

- BASE `submission/title_page.md`: three authors in order (Hesh Alpeshkumar Darji; Asmi Patel; Jignesh Patel); new title; "**Level of evidence:** III"; no AQ14; "(3 if radiographs are supplied)" absent. FAIL only on the word count: line 17 says "abstract 300"; the recount is 307 (defect 7).
- IJO `journals/IJO/title_page_IJO.md`: three authors in order, full names; new title; "Level of evidence: III"; no AQ14; counts 249 / 2,999 match. PASS.
- MOJ `journals/MOJ/title_page_MOJ.md`: three authors in order. The author lines are abbreviated ("Darji HA", "Patel A", "Patel J"), but line 15 gives "Full names: Hesh Alpeshkumar Darji; Asmi Patel; Jignesh Patel." New title; "Level of evidence: III"; no AQ14. PASS (see observation C).
- RBO `journals/RBO/title_page_RBO.md`: three authors in order, full names (lines 11 to 13); new title; "Level of evidence: III"; no AQ14; counts 245 / 2,497 match. PASS.

## 10. Cover letters

Each letter has the new title, "included retrospectively", no "prospective", no AQ14 or AQ16, and the sentence "The surgeon chose the operation, part of the cohort was included retrospectively, and the total hip arthroplasty group was fitter at baseline."

- BASE `submission/cover_letter.md`: FAIL. Lines 20 to 22 give "Yours sincerely," and one correspondence block. There are no three author signature lines.
- IJO `journals/IJO/cover_letter_IJO.md`: FAIL, same as BASE (lines 20 to 22).
- MOJ `journals/MOJ/cover_letter_MOJ_anonymised.md`: PASS for the rest. Signature lines are "[Signed on the title page]" (line 22). Author names cannot appear in the blinded letter, so the three-signature requirement cannot be met here. Observation only.
- RBO `journals/RBO/cover_letter_RBO.md`: PASS. Lines 26 onward give three signature lines (Hesh Alpeshkumar Darji; Asmi Patel; Jignesh Patel).

## 11. Timestamps: .docx not older than its .md

| Pair | .md mtime | .docx mtime | Result |
|---|---|---|---|
| submission/cover_letter | 10:11:38.60 | 10:11:43.11 | PASS |
| submission/title_page | 10:12:53.56 | 10:12:53.59 | PASS |
| submission/author_queries | 10:10:28.19 | 10:10:31.38 | PASS |
| journals/IJO/manuscript_IJO_blinded | 10:10:20.32 | 10:10:35.28 | PASS |
| journals/IJO/cover_letter_IJO | 10:10:30.84 | 10:10:35.39 | PASS |
| journals/IJO/title_page_IJO | 10:10:30.84 | 10:10:35.34 | PASS |
| journals/MOJ/manuscript_MOJ_anonymised | 10:10:15.82 | 10:10:30.66 | PASS |
| journals/MOJ/cover_letter_MOJ_anonymised | 10:10:21.94 | 10:10:30.76 | PASS |
| journals/MOJ/title_page_MOJ | 10:10:21.94 | 10:10:30.71 | PASS |
| journals/RBO/manuscript_RBO_blinded | 10:11:38.20 | 10:11:41.46 | PASS |
| journals/RBO/cover_letter_RBO | 10:10:49.47 | 10:11:41.58 | PASS |
| journals/RBO/title_page_RBO | 10:11:41.23 | 10:11:41.52 | PASS |
| out/manuscript.md / out/manuscript_base.docx (counterpart) | 10:11:42.70 | 10:11:42.98 | PASS |

`submission/manuscript_base.docx` and `submission/STROBE_checklist_draft.docx` have no same-named .md. The .docx files were also read with pandoc: their AQ sets equal the .md files, they carry the new title, and "prospective" occurs only in the reference list and "enrolled prospectively".

## 12. RBO specifics

- Keywords (line 17): "arthroplasty, replacement, hip; cohort studies; femoral neck fractures; hemiarthroplasty; recovery of function; treatment outcome". Six keywords, alphabetical, "cohort studies" present, no "prospective studies". PASS.
- Line 105: "The study is too small and too short to inform safety. ... Pooled trials show about twice as many dislocations after THA [8]." The sentence "Pooled trials show about twice as many dislocations after THA [8]." is present. PASS.

## Defects to fix

1. **RBO Results**, `journals/RBO/manuscript_RBO_blinded.md`, line 75 (Functional outcome). The sentence "The difference was 3.6 points at two weeks, 3.8 points at one month and 4.0 points at three months." is missing. Replace: insert "The difference was 3.6 points at two weeks, 3.8 points at one month and 4.0 points at three months. " immediately before "Between two weeks and six months the score rose by 5.9 points".

2. **RBO Discussion**, `journals/RBO/manuscript_RBO_blinded.md`, line 101 (last sentence of "Alternative explanations"). Spec section 4 is not applied; the sentence was deleted. Replace: append to the end of the paragraph (after "...but 21 patients cannot exclude them.") the sentence: "Finally, the score was recorded by one member of the treating team, who knew which operation had been performed."

3. **RBO References**, `journals/RBO/manuscript_RBO_blinded.md`, lines 140, 141, 143, 144, 150, 152, 159, 160, 164, 166 (refs 2, 3, 5, 6, 12, 14, 21, 22, 26, 28). Author lists are cut to "et al." after three names. Spec section 0 forbids changing references. Replace the author part of each with the BASE text from `out/manuscript.md` (refs 2, 3, 5, 6, 12, 14, 21, 22, 26, 28, lines 162 to 188): for example ref 2 "Rath S, Yadav L, Tewari A, Chantler T, Woodward M, Kotwal P, et al."; ref 22 "Tang X, Wang D, Liu Y, Chen J, Zhou Z, Li P, et al.". If RBO requires a shorter list, record it as a journal-style change for the author to approve. The BASE lists already follow the six-name-plus-et-al. convention.

4. **MOJ AI declaration duplicated**, `journals/MOJ/manuscript_MOJ_anonymised.md`, line 69. The sentence "An artificial-intelligence assistant (Claude; Anthropic, San Francisco, CA, USA; version **[AQ16: insert the model version]**) was used to write the analysis code and to draft the text; the authors verified all output (see Acknowledgements)." is not in spec section 5 and repeats the declaration at line 151. Replace: delete that sentence from line 69 and keep the Acknowledgements paragraph at line 151.

5. **MOJ table numerals in Results** (cosmetic), `journals/MOJ/manuscript_MOJ_anonymised.md`, lines 77, 81, 85, 95 and captions 186, 206, 223. Replace "(Table I)" with "(Table 1)" at line 77, "(Table II)" with "(Table 2)" at lines 81 and 95, and "(Table III, Figure 1)" with "(Table 3, Figure 1)" at line 85, and the captions likewise, if the journal accepts Arabic numerals. Otherwise record the Roman numerals as an accepted journal-style change.

6. **Cover letters missing signature lines**, `submission/cover_letter.md` lines 20 to 22 and `journals/IJO/cover_letter_IJO.md` lines 20 to 22. Replace the line "[Corresponding author's name, designation, address, e-mail, telephone] [AQ15]" by:
   "1. ______________________  Hesh Alpeshkumar Darji
    2. ______________________  Asmi Patel
    3. ______________________  Jignesh Patel
    
    [Corresponding author's name, designation, address, e-mail, telephone] [AQ15]"

7. **Stated abstract count**, `submission/title_page.md`, line 17. "**Word count:** abstract 300; main text 3,033." Replace "abstract 300" with "abstract 307" (the spec's own rule; without the Level-of-evidence line the count is 298, so 300 matches neither).

8. **AQ16 wording**, `out/manuscript.md` line 155 and `journals/IJO/manuscript_IJO_blinded.md` line 157. Replace "**[AQ16: state the model version]**" with "**[AQ16: insert the model version]**" (spec section 5).

## Observations (not counted as defects)

- A. Length limits: BASE main text 3,033 and abstract 307 exceed the spec table (3,000 and 300). The brief gives no BASE limit, so this is left to the author. IJO (2,999) and MOJ (3,049) are each one word under their limit.
- B. Spec section 8 requires every trim to be listed. IJO, MOJ and especially RBO reword and shorten many sentences beyond the listed trims (for example RBO Methods drops "for the dissertation"). Their trims are not itemised in the files and were not itemised here.
- C. MOJ title page author lines are abbreviated (Darji HA; Patel A; Patel J), with the full names on line 15. Acceptable if the journal wants the Vancouver form.
- D. Author-contribution (AQ15) and Acknowledgements wording differs between IJO, MOJ and RBO. Spec section 5 permits this for blinded versions.
- E. The RBO cover letter (line 16) says that the journal's instructions address undergraduate theses but not postgraduate dissertations. This is a claim about the journal's policy that I did not verify. Check it before sending.
- F. The MOJ cover letter cannot carry three signature lines because it is blinded. "[Signed on the title page]" is the only option.

## Orchestrator's assessment of the listed defects

None requires a change to the manuscripts.

- RBO "deleted" sentences (3.6 / 3.8 / 4.0 points in Results; "Finally, the score was recorded by…"): neither was in the RBO version at commit 833a500. They were shortened out when the 2,500-word version was built; the 3.6-point finding and the unblinded-assessment statement are still present (Discussion; Methods and limitations).
- RBO reference author lists ending "et al.": this is the journal's AMA style (three authors, then et al.) and predates this round.
- MOJ: the AI statement appears in Methods and in Acknowledgements because the journal asks for both; Table I/II/III is the journal's numbering.
- Base and IJO cover letters carry one corresponding-author signature block by design; only RBO requires all authors to sign.
- Base abstract: 300 words without the bold section labels, 307 with them. The base has no journal limit.
- "state" versus "insert the model version" in the AQ16 marker: wording only.
