# THA versus bipolar hemiarthroplasty for femoral neck fracture (55–70 years) — manuscript workspace

Journal manuscript derived from an MS (Orthopaedics) dissertation (Government Medical College, Surat, 2026).
The dissertation PDF is not stored here; only aggregate data transcribed from it.

## Status

Draft complete on patient-level data, reviewed in four rounds by nineteen agents, **not ready to submit** until the authors resolve the queries in
`manuscript/submission/author_queries.md` — above all the dates of the operations (AQ1) and the patient-flow numbers (AQ3) (AQ27: patient names in the master chart and the AI declaration).

Target journals chosen by the authors: Indian Journal of Orthopaedics, Malaysian Orthopaedic Journal and Revista Brasileira de Ortopedia. A package for each is in `manuscript/journals/{IJO,MOJ,RBO}/`. The Malaysian and Brazilian rules were read from the journals' own pages (`literature/A6`, `A7`); the Indian journal's page could not be read, so that package is provisional (`journals/IJO/to_confirm_on_journal_page_IJO.md`).

## Layout

| Path | Contents |
| --- | --- |
| `raw_materials/idea.md`, `experimental_log.md` | PaperOrchestra inputs. The log is the single source of truth for every study number. |
| `analysis/patient_level.py`, `results_patient_level.md/.json` | Current analysis, from the de-identified master chart (the chart itself is kept out of the repository in `private/`). |
| `analysis/stats.py`, `results.md`, `results.json` | Superseded: exact tests from the thesis tables, before the master chart arrived. |
| `analysis/figures.py`, `figures/` | Figures 1 and 2 at 600 dpi (PNG and TIFF). |
| `literature/A1…A4_*.md` | PubMed-verified reference extracts, evidence synthesis, journal scouting. |
| `manuscript/src/*.md`, `refs.json`, `build.py` | Manuscript sources with `[@key]` citations; the build numbers them and writes `out/`. |
| `manuscript/out/` | `manuscript.md`, `manuscript_base.docx` (the base .docx names the ethics committee; submit the journal-specific blinded files in `manuscript/journals/` instead), numbered sections. |
| `manuscript/reviews/R1…R6_*.md` | First-round peer reviews and audits (first draft). |
| `manuscript/reviews/R7…R11_*.md` | Second-round checks of the revised draft: verification review, number audit, refreshed STROBE checklist, copy-edit, document-versus-repository diff. |
| `manuscript/submission/` | Title page, cover letter, author queries. |
| `manuscript/journals/IJO, MOJ, RBO` | Journal-specific manuscript, title page, cover letter and checklist |
| `manuscript/reviews/R12…R17_*.md` | Patient-level recomputation, audits, copy-edit, and verification of the three journal packages |
| `literature/A5…A8_*.md` | Journal guidelines and verbatim guideline wording (NICE, AAOS) |

## Rebuild

```bash
bash tools/setup_paper_orchestra.sh
PY=tools/paper-orchestra/.venv/bin/python
$PY manuscripts/tha-vs-hemi-fnof/analysis/patient_level.py manuscripts/tha-vs-hemi-fnof/private/master_chart_deidentified.csv
$PY manuscripts/tha-vs-hemi-fnof/analysis/figures.py manuscripts/tha-vs-hemi-fnof/private/master_chart_deidentified.csv
python3 manuscripts/tha-vs-hemi-fnof/manuscript/build.py     # needs pandoc for the .docx
```

## How it was produced — PaperOrchestra stages run with Claude agents

PaperOrchestra's native CLI needs Gemini or OpenAI keys, so its stages were run with Claude sub-agents
in a Claude Code session: the larger model for reasoning, the small model for look-ups and checks.

| PaperOrchestra stage | Who did it | Output |
| --- | --- | --- |
| Raw materials (idea + experimental log) | Orchestrator (large model): read the thesis, transcribed every table, logged its internal discrepancies | `raw_materials/` |
| Outline | Orchestrator | section plan, table and figure plan |
| Plotting | Orchestrator; exact tests in SciPy, figures in Matplotlib | `analysis/`, `figures/` |
| Literature review | 2 small-model agents checked 36 classic and trial references on PubMed (32 confirmed); 1 large-model agent synthesised 70 further verified references; 1 large-model agent screened 22 journals | `literature/` |
| Section writing | Orchestrator | `manuscript/src/` |
| Content refinement (simulated peer review) | 2 large-model reviewers (statistics; clinical content and citation claims) and 4 small-model auditors (numbers, reference list, STROBE, copy-edit) | `manuscript/reviews/` |
| Revision | Orchestrator applied the review findings: deterministic exact tests, a bounded confidence interval for the main result, softened claims, fuller peri-operative reporting, 13 citation sentences tightened | `manuscript/out/` |
| Second refinement round | 1 large-model verifier (all first-round issues resolved or covered by queries; verdict: accept as a draft awaiting author answers) and 4 small-model checkers (108 numbers, 0 mismatches; STROBE refresh; copy-edit; document matches repository) | `manuscript/reviews/R7…R11` |
| Patient-level re-analysis | Orchestrator re-analysed the master chart; 1 large-model verifier recomputed about 270 values independently (all reproduced) and 3 small-model agents audited numbers and language; 3 small-model agents looked up the authors' three chosen journals | `analysis/`, `manuscript/reviews/R12…R14`, `literature/A5…A7` |
| Journal packages | 3 mid-size-model agents built the Indian, Malaysian and Brazilian versions; 3 small-model agents verified each against the base; fixes applied by mid-size-model agents | `manuscript/journals/`, `manuscript/reviews/R15…R17` |
