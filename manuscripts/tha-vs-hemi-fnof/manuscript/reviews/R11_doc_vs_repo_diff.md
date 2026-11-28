# R11: Claude Doc vs repository manuscript

## How the export was obtained

- Export call: `mcp__Claude_Docs__export`, container `project/c88ea87c-e848-45a2-9a20-f7c54353092d`, file `36db7a96-1d6b`, format `markdown`. It succeeded on the first try.
- The result was too large to return inline and was saved by the harness as JSON. The base64 payload (`data.bytes_b64`, 36,852 bytes) was decoded with python3 to `/tmp/doc_manuscript.md`.
- Export notes from the service: two pictures were replaced by text placeholders, and the date, mention and ref chips were kept as text.
- Repository file: `manuscripts/tha-vs-hemi-fnof/manuscript/out/manuscript.md` (35,191 bytes).

## Method

- Both texts were normalised: markdown headings, bold and escape markers, table separator rows, image lines and HTML entities were removed, and whitespace was collapsed.
- The comparison ran block by block (one block per non-empty line) using difflib, so it did not depend on sentence splitting.
- Counts were cross-checked for AQ markers, bracketed citations, numbers and table rows.

## Counts

- Repository blocks: 149. Document blocks: 160.
- Blocks that match exactly: all repository blocks except the heading "Figure legends", which corresponds to the document heading "Figures".
- Real differences: 0 (see the known differences below).
- Bracketed citations: 36 in both texts.
- Table rows (pipe-delimited): 29 in both texts. All table cells match exactly.
- Numbers: the document has 17 extra number tokens, all from the "Before you submit" section.
- AQ markers: the document has 41 and the repository has 37. The 4 extra are the `[AQ]` label and AQ1, AQ4 and AQ6, all in the "Before you submit" section.
- The reference lines match exactly. A grep for "doi" finds 27 lines in both texts.

## Known differences (expected, not transcription errors)

| Section | Repository text | Document text | What differs |
|---|---|---|---|
| Top of document | (none) | "Before you submit" section: AQ queries 1, 4 and 6, journal limits, and "Delete this section before exporting the manuscript." | Document-only section, as expected |
| Figures heading | "Figure legends" | "Figures" | Heading wording only |
| Figure images | (no image lines in the repository text) | Two `[image: ...]` placeholders, one per figure | Embedded images, as expected |

## Real differences

None. The document and the repository manuscript text match.

## Notes

- The "Before you submit" section is not part of the manuscript text. It should be deleted before the manuscript is exported or submitted, as the document itself says.
- The three AQ queries in that section (ethics date, how the operation was chosen, and patient-level data) remain open in the text, so the matching manuscript text in both files is still under query.
