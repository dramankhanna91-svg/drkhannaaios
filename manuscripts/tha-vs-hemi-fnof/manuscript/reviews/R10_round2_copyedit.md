# R10 round 2: copy-edit of the revised manuscript

Source: /home/user/drkhannaaios/manuscripts/tha-vs-hemi-fnof/manuscript/out/manuscript.md

Scope: whole manuscript read. Science and numbers were not changed. Bold [AQn] markers ignored. Table arithmetic and the cross-checks between abstract, text and tables were checked and agree.

## Corrections, most important first

1. Abstract, Results. CI is used before it is defined.
   - Current: `(widest 95% CI compatible with the banded scores, 2.5 to 6.5)`
   - Fix: `(widest 95% confidence interval [CI] compatible with the banded scores, 2.5 to 6.5)`

2. Table 3, column headers for THA and HA (the 81–85 band). Query for the author.
   - Current: `81–85`
   - Fix: `81 or more`
   - Reason: Methods define a good result as 81 to 90 and Results use "81 or more". No patient scored above 85, so the column is effectively "81 or more".

3. Results, Baseline. Conflicts with the Methods threshold. Query for the author.
   - Current: `Socio-economic class and fracture type were balanced.`
   - Issue: Table 1 gives a standardised difference of 0.27 for socio-economic class. Methods say values above 0.2 indicate imbalance.
   - Fix: author to choose. Either "were similar" with the 0.27 stated, or amend the threshold statement.

4. Table 2, Dislocation row. Cell format does not match the "n (%)" header.
   - Current: `| Dislocation, n (%) | 0 | 1 (5) | 1.00 |`
   - Fix: `| Dislocation, n (%) | 0 (0) | 1 (5) | 1.00 |`

5. Tables 1 and 2. The dash "–" (not applicable) is used but not explained in the footnotes.
   - Fix: add "– not applicable." to the Table 1 footnote and to the Table 2 footnote.

6. Mixed "vs" and "against" for comparisons.
   - Introduction: `(6.1% against 2.0%)` -> `(6.1% vs 2.0%)`
   - Discussion: `95% against 19%` -> `95% vs 19%`
   - Discussion: `nine against one [27]` -> `nine vs one [27]`

7. Heading level. The abstract heading is one level lower than the other top-level sections.
   - Current: `### Abstract`
   - Fix: `## Abstract`

8. Sentences over 35 words (AQ markers removed before counting).
   - Introduction, NICE sentence (43 words). Split:
     - Current: `...with a displaced intracapsular fracture; one criterion is walking independently out of doors with no more than a stick [10]`
     - Fix: `...with a displaced intracapsular fracture [10]. One criterion is walking independently out of doors with no more than a stick.` (Check the citation placement against AQ12.)
   - Abstract, Methods (41 words). Split:
     - Current: `...cemented bipolar HA (n = 21) through a posterior approach.`
     - Fix: `...cemented bipolar HA (n = 21). Both groups were operated on through a posterior approach.`
   - Conclusion (44 words). Split:
     - Current: `...than cemented bipolar HA, with 14 minutes more operating time and about 90 mL more blood loss.`
     - Fix: `...than cemented bipolar HA. It involved 14 minutes more operating time and about 90 mL more blood loss.`
   - Results, Complications (36 words). Split:
     - Current: `...four HA patients (0.5 to 2.5 cm) (difference −14 percentage points; 95% CI −36 to 7).`
     - Fix: `...four HA patients (0.5 to 2.5 cm). All were lengthening of the operated limb; the difference was −14 percentage points (95% CI −36 to 7).`
   - Discussion, Alternative explanations (36 words). Split:
     - Current: `This is uncertain: in a randomised trial of THA ... nine against one [27].`
     - Fix: `This is uncertain. In a randomised trial of THA for fracture, ... nine vs one [27].`
   - Borderline, not required: Methods, Pre-operative assessment (36 words).

9. Ambiguous sentence, Statistical analysis.
   - Current: `...compatible with the band counts and reported means, which gives the widest possible 95% CI for the difference in means.`
   - Fix: `...compatible with the band counts; using it gives the widest possible 95% CI for the difference in means.`
   - Reason: "reported means" does not describe what the sentence does, and "which" has no clear referent.

10. Signposting, Alternative explanations. The paragraph announces three features but the second and third do not start clearly.
    - Current: `All THA stems were uncemented ...` -> Fix: `Second, fixation: all THA stems were uncemented ...`
    - Current: `Finally, the score was recorded by the treating team ...` -> Fix: `Third, assessment: the score was recorded by the treating team ...`

11. Clarity, Alternative explanations.
    - Current: `A constant difference from the first visit is what a difference between the patients, not the implants, would produce.`
    - Fix: `A constant difference from the first visit is what a between-patient difference, rather than an effect of the implant, would produce.`

12. Word choice, Results, Baseline.
    - Current: `was equally common (52% vs 57%)`
    - Fix: `was similarly common (52% vs 57%)`

13. Unexplained grade, Results, Functional outcome. Query for the author to confirm the definition.
    - Current: `two HA patients were index B`
    - Fix: `two HA patients were index B (independent in five of six activities)`

14. Harris Hip Score and HHS (information only; no paragraph mixes the two forms, so no error).
    - The full term appears after the Methods definition in: Discussion opening paragraph; Comparison paragraph (two places); Alternative explanations paragraph 2; Strengths and limitations paragraph 2; Conclusion; Table 3 caption; Figure 1 and Figure 2 legends.
    - Author may decide whether to keep these.

15. Empty sections (information only). Acknowledgements and Author contributions contain only AQ markers. Text is needed before submission.

## Clean

- Abbreviations: each of THA, HA, HHS, BMI, AAOS, NICE, STROBE is defined before first use in the main text and used after it. No term is defined twice in the main text. Only CI has a problem (item 1).
- Citations: numbers run 1 to 29 in order of first appearance with no gaps. All 29 references are cited. No citation follows a full stop. Ranges use en dashes ([13–15], [6–8]).
- Tables and figures: cited in order (Table 1, Table 2, Table 3, Figure 1, Figure 2). Symbols *, †, ‡, § are all explained in the Table 1 footnote with no orphans.
- Spelling: randomised, anaesthesia, centre (no instances in running text), re-operation, post-operative, pre-operative, pre-injury, follow-up, peri-prosthetic, standardised are consistent. Reference-list titles keep their original US spelling ("randomized", "center", "standardized") and should stay as published.
- Numbers and style: p-value format consistent (p = 0.028, p < 0.001). Minus signs are used in negative numbers. Units have spaces. Table ranges use en dashes. Running text uses "six months" and tables use numerals, as allowed.
- Stray material: no double spaces, doubled words, placeholders or leftover markdown apart from the AQ markers.
