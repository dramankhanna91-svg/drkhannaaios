# R17: Independent verification of the IJO submission package

Folder: /home/user/drkhannaaios/manuscripts/tha-vs-hemi-fnof/
Base: manuscript/out/manuscript.md. Package: manuscript/journals/IJO/.

Overall: FAIL on check 7 (cover letter and confirm-list wording), plus one stale figure in the confirm-list. The only edit made was the permitted item 9 correction.

## 1. Abstract: PASS

- Word count (bold labels kept, Level of evidence and Keywords lines excluded): 245 (limit 250).
- Headings: Background, Methods, Results, Conclusions, all present.
- Numbers, each traced to the package:
  - 42 patients; 21 per group: Table 1 header; Results "Forty-two patients were analysed, 21 in each group".
  - 20 bipolar, one unipolar: Methods, Surgical technique.
  - First 21 per group completing six months: Methods, Participants.
  - 38% vs 76%, p = 0.028: Table 1, "Any systemic comorbidity" row.
  - HHS at six months 82.5 (SD 1.7) and 78.6 (SD 2.6); difference 3.9 (95% CI 2.5 to 5.3; p < 0.001): Table 3, 6-month row.
  - Adjusted difference 3.2 (95% CI 1.7 to 4.8): Results, Functional outcome (text only, not tabulated).
  - Unadjusted difference 3.6 at two weeks: Table 3, 2-week row.
  - 13 minutes longer: Table 2, 12.9 minutes (rounded).
  - 73 mL more blood loss: Table 2, 73 (16 to 130).
  - One HA dislocated: Table 2, dislocation 0 vs 1.
  - 10-point threshold: Discussion, Clinical importance (trial pre-specified 10 points).
- Note: the abstract is not identical to the base abstract. The base Results include "more were highly active before injury (71% vs 38%; p = 0.062)" and its Methods say "at a teaching hospital in India". The package abstract omits both. Not a check failure, but the difference is deliberate or unintended and should be confirmed.

## 2. Main-text integrity: PASS

Range: from "## Introduction" to the end of the Conclusion paragraph (base up to "## Declarations", package up to "## Statements and Declarations"). Both sections are 122 lines.

Exactly one line differs, the Methods, Study design and setting paragraph (ethics sentence):
- Base: "(Research Review Committee-1, Government Medical College, Surat; protocol No. 1214/24; ... No. GMCS/STU/RRC-1/Approval/18465/25)"
- Package: "(committee name and approval number are given on the title page)"

## 3. Tables, figure legends, references: PASS

- References: 31 lines in both, 0 differences.
- Tables: 51 lines in both, 0 differences.
- Figure legends: 5 lines in both, 0 differences.

## 4. Blinding: PASS

Case-insensitive search for Surat, Government Medical College, GMC, Veer Narmad, VNSGU, New Civil, Darji, Patel, Menon, Gujarat, 18465, 1214/24 (plus Narmad, RRC, GMCS). No hits in manuscript_IJO_blinded.md, and no hits in pandoc plain-text output of manuscript_IJO_blinded.docx.

## 5. Statements and Declarations: PASS

Section present with all eight headings: Funding, Competing interests, Ethics approval, Consent to participate, Data availability, Author contributions, Use of artificial intelligence, Acknowledgements. Bold note "[Format to be confirmed against the journal's submission guidelines.]" is present. Ethics paragraph is blinded (refers to the title page).

## 6. Author-query markers: PASS

Markers found (ids): AQ1, 3, 4, 5, 9, 10, 13, 14, 15, 16, 17, 19, 20, 21, 22, 23, 24, 25. AQ1 and AQ3 are present. None of AQ2, AQ6, AQ7, AQ8, AQ12, AQ18 appears.

## 7. Honesty of the confirm-list and cover letter: FAIL

Passed: to_confirm_on_journal_page_IJO.md states that no IJO rule is verified and phrases the assumed values as "assumes (not verified)". No "superior", "better function" or "proves" in either document.

Failed:
1. to_confirm_on_journal_page_IJO.md, row 2: "Main text about 3,045 words". Stale; not edited because item 9 permits only the title page.
2. cover_letter_IJO.md, paragraph 2: "comes largely from patients in their eighties". Manuscript Introduction says "Several of these trials enrolled patients in their eighties". Overstated.
3. cover_letter_IJO.md, paragraph 3: "smaller than published thresholds of clinical importance". Manuscript cites one 10-point threshold from a trial and calls the 16 to 18 point figure "only an indirect guide". Overstated.
4. cover_letter_IJO.md, paragraph 3: "the completed checklist is attached". No IJO upload of a STROBE checklist exists; only manuscript/submission/STROBE_checklist_draft.docx. Stated as done when it is not.
5. cover_letter_IJO.md, paragraph 4: "All authors have approved the manuscript." AQ15 (author list and approval) is still open. Stated as fact.
6. to_confirm_on_journal_page_IJO.md, Note from the journal scout: "Recent hip papers in this journal are larger, with 78 to 402 patients". Stated as a fact about the journal from a limited set of records seen. Not a rule, but should be marked as to be confirmed.

## 8. Main-text word count: PASS

Method: exclude heading lines, bracketed numeric citations (e.g. [3], [13–15]) and bold **[AQ...]** markers; section as in check 2.
- Package: 2,998
- Base: 3,000

## 9. Permitted correction: DONE

- File: manuscript/journals/IJO/title_page_IJO.md, line 19.
- Old: "main text about 3,045 (Introduction to Conclusion ..."
- New: "main text about 2,998 (Introduction to Conclusion ..."
- Regenerated: `pandoc title_page_IJO.md -o title_page_IJO.docx`. Pandoc plain text of the new docx shows "main text about 2,998". No "3,045" remains in the .md.

## 10. Manuscript .docx: PASS

manuscript_IJO_blinded.docx passes `unzip -t` and converts with pandoc. document.xml contains 3 tables (`<w:tbl>`).

## Fixes still needed (not made)

1. to_confirm_on_journal_page_IJO.md, row 2: change "3,045" to "2,998".
2. cover_letter_IJO.md: change "comes largely from patients in their eighties" to match the manuscript ("Several of these trials").
3. cover_letter_IJO.md: change "smaller than published thresholds of clinical importance" to the single 10-point threshold the manuscript cites.
4. cover_letter_IJO.md: attach the STROBE checklist, or remove "the completed checklist is attached".
5. cover_letter_IJO.md: hold "All authors have approved the manuscript" until AQ15 is closed.
6. to_confirm_on_journal_page_IJO.md, scout note: mark the journal-size statement as to be confirmed.
7. Abstract differs from base (see check 1). Confirm which version is intended.
