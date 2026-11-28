# R15: verification of the MOJ submission package

Scope: base `manuscript/out/manuscript.md`; package `manuscript/journals/MOJ/` (manuscript, cover letter, title page, checklist, .docx files); requirements `literature/A6_guidelines_MOJ.md`. No package file was edited. Counts came from `scratchpad/verify_moj.py` (python3 -I) and pandoc output in the scratchpad.

## Summary

| # | Check | Result |
|---|---|---|
| 1 | Numbers unchanged (Results + tables) | PASS |
| 2 | Abstract: word count, headings, numbers | FAIL (number support; word count depends on counting rule) |
| 3 | Main-text word count | PASS (base 3000; package 2998) |
| 4 | Text integrity, main text | PASS (only expected changes) |
| 5 | Anonymisation, md and docx | PASS |
| 6 | Citations and references | PASS |
| 7 | Keywords, table labels, AI statement | PASS for the package text; FAIL against A6 (AI use not in Methods) |
| 8 | Author-query markers | PASS |
| 9 | .docx and tables | PASS for three tables; the literal grep count is 8 |
| 10 | Title page counts | PASS with caveat (abstract 247 counts only excluding keywords and level of evidence) |
| 11 | Checklist against A6 | FAIL (two rows contradict A6) |

## Check 1: numbers

- Base Results plus tables: 285 numeric tokens, 133 distinct. Package Results plus tables: 285 tokens, 133 distinct.
- Missing in package: none. Added in package: none. Count difference per token: none.
- Table cells: 0 differences after Table 1/2/3 to I/II/III normalisation.

## Check 2: abstract

- Headings present: Background, Methods, Results, Conclusion, Level of evidence, Keywords.
- Word count: 267 with all lines; 254 excluding the Keywords line; 247 excluding Keywords and Level of evidence. The title page's 247 uses the last rule. A 250-word limit is met only under that rule.
- Abstract numbers and support:
  - "42 patients" (line 9): not as a digit in Results or tables. Results line 77 reads "Forty-two patients were analysed". Supported in words only.
  - "13 minutes longer" (line 11): Results line 83 gives "a difference of 12.9 minutes". The value differs (13 vs 12.9).
  - "10-point threshold" (line 13): appears in Discussion line 113 ("pre-specified a between-group difference of 10 points") and Conclusion line 139, not in Results or tables.
  - "20 bipolar" (line 9): the value 20 appears in Methods line 51 ("bipolar in 20 patients"). The 20s in Results are other counts (e.g. "20 of 21 THA patients").
  - All other abstract numbers match Results or Table values (82.5, 78.6, 3.9, 3.2, 3.6, 95% CI bounds, 73 mL, p < 0.001, 21, 55, 70, 1.7, 2.6, 4.8).

## Check 3: main text

- Base, Introduction to end of Conclusion paragraph, headings, citations and AQ markers excluded: 3000 words.
- Package: 2998 words. The difference of 2 is the ethics sentence in Methods (line 35).

## Check 4: text integrity

Main-text changes only: line 35 (ethics sentence, expected); lines 79, 83, 87, 97 ("Table 1/2/3" to "Table I/II/III", expected). No other changes in the main text.
Outside the main text, for information: abstract rewritten (lines 9, 11, 13); "India" removed from keywords (line 17); ethics sentence (line 143); "Previous presentation" and old AI paragraph removed; AI sentence moved into Acknowledgements (line 153).

## Check 5: anonymisation

- manuscript_MOJ_anonymised.md: no hits for any listed term.
- cover_letter_MOJ_anonymised.md: no hits.
- manuscript_MOJ_anonymised.docx (pandoc plain text): no hits. Cover-letter .docx: no hits.
- docProps/core.xml: creator and title empty.

## Check 6: citations and references

- First-appearance order: 1, 2, ..., 28, ascending, all 28 present.
- Reference list: 28 entries, identical to base.

## Check 7: keywords, labels, AI statement

- Keywords: 5.
- "Table 1/2/3" leftovers: none in md or docx.
- AI statement is under Acknowledgements (line 153). The old "Use of artificial intelligence" paragraph is gone.
- A6 (section 4, AI use, quoted from A4): "Use of artificial intelligence (AI)-assisted technology must be clearly described (including the name of the model or tool, version and extension number, and manufacturer)." The package has no Methods description.

## Check 8: author-query markers

Distinct IDs: AQ1, AQ3, AQ4, AQ5, AQ9, AQ10, AQ13, AQ14, AQ15, AQ16, AQ17, AQ19, AQ20, AQ21, AQ22, AQ23, AQ24, AQ25.
AQ1 (lines 35, 143) and AQ3 (lines 39, 129) present. None of AQ2, AQ6, AQ7, AQ8, AQ12, AQ18 appears.

## Check 9: .docx

- Opens with pandoc.
- `pandoc ... -t plain | grep -c "Table"` returns 8, not 3. The 8 lines are: "Tables" heading, three captions, and four in-text mentions (Table I, II, III, and the Table II mention in the complications paragraph).
- Real table count (`<w:tbl>` in word/document.xml): 3.

## Check 10: title page

- Abstract 247: matches only the count that excludes Keywords and Level of evidence (see check 2).
- Main text 2,998: matches package count.
- Tables 3, figures 2, references 28: correct.
- Title page and cover letter state attachments that are not in the package folder: "The approval letter is attached." (title page, line 23); "An ICMJE disclosure form is attached for each author." (line 29); "the completed checklist is attached" (cover letter, line 14). The package contains no approval letter, ICMJE form or STROBE checklist.

## Check 11: checklist against A6

- Row 15 states "Done in Acknowledgements." A6 section 4 (quoted above) requires the description in Methods. This row is wrong against A6.
- Row 18 states "It states no thesis rule." A6 section 10 marks thesis-derived manuscripts "Not found" (UNVERIFIED). Stating the journal has no thesis rule is an unverified fact.
- Row 7 states "Yes (247 words meets both)". This holds only under the keywords-and-level-of-evidence exclusion (see check 2).
- Not covered by any row, though A6 states them as opened requirements: "Do not use patients' names, initials, or hospital numbers, especially in illustrative material" (figures); "The content of a table should be clearly explained so that it is comprehensive without reference to the text" (tables).
- Row 9 says "five MeSH terms". A6 says only "not more than 5 keywords"; MeSH is not stated by the journal.

## Exact fixes

1. Abstract line 11: change "THA took 13 minutes longer" to "THA took 12.9 minutes longer" (Results line 83). Discussion and Conclusion carry the same rounding; align them or state the rounding in Results.
2. Abstract line 9 "42 patients": Results line 77 says "Forty-two patients were analysed". Change it to "42 patients were analysed" so the figure appears as a digit in Results, or accept the word form and note it.
3. Abstract: decide the counting rule. If Keywords and Level of evidence are excluded, 247 is correct. If Level of evidence is included, cut 4 words (254 to 250). If Keywords are included, cut 17 words (267 to 250).
4. Abstract line 13 "10-point threshold": supported only in Discussion line 113. Accept as a Discussion-supported statement, or add the 10-point threshold to Results.
5. Checklist row 15: add an AI-use statement to Methods naming the tool, version and manufacturer (A4). Keep the Acknowledgements statement.
6. Checklist row 18: delete "It states no thesis rule."
7. Checklist row 7: change "Yes (247 words meets both)" to show the counting rule used.
8. Title page line 23, line 29; cover letter line 14: either attach the approval letter, ICMJE forms and STROBE checklist to the package, or change "is attached" to "will be attached".
9. Cover letter line 12 "about 70 mL" versus Results "73 mL": optional rounding note.
10. Checklist: add rows for the A6 items in the "Not covered" list above.
