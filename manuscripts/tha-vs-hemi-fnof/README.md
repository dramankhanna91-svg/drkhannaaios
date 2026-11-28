# THA versus bipolar hemiarthroplasty for femoral neck fracture (55–70 years) — manuscript workspace

Journal manuscript derived from an MS (Orthopaedics) dissertation (Government Medical College, Surat, 2026).
The dissertation PDF is not stored here; only aggregate data transcribed from it.

## Status

Draft complete, reviewed by six agents, **not ready to submit** until the authors resolve the queries in
`manuscript/submission/author_queries.md` — above all the ethics-approval date (AQ1), how the operation
was chosen (AQ4) and the patient-level master chart (AQ6).

## Layout

| Path | Contents |
| --- | --- |
| `raw_materials/idea.md`, `experimental_log.md` | PaperOrchestra inputs. The log is the single source of truth for every study number. |
| `analysis/stats.py`, `results.md`, `results.json` | Exact tests recomputed from the aggregate tables. |
| `analysis/figures.py`, `figures/` | Figures 1 and 2 at 600 dpi (PNG and TIFF). |
| `literature/A1…A4_*.md` | PubMed-verified reference extracts, evidence synthesis, journal scouting. |
| `manuscript/src/*.md`, `refs.json`, `build.py` | Manuscript sources with `[@key]` citations; the build numbers them and writes `out/`. |
| `manuscript/out/` | `manuscript.md`, `manuscript_blinded.docx`, numbered sections. |
| `manuscript/reviews/R1…R6_*.md` | Peer-review and audit reports, STROBE checklist. |
| `manuscript/submission/` | Title page, cover letter, author queries. |

## Rebuild

```bash
bash tools/setup_paper_orchestra.sh
PY=tools/paper-orchestra/.venv/bin/python
$PY manuscripts/tha-vs-hemi-fnof/analysis/stats.py
$PY manuscripts/tha-vs-hemi-fnof/analysis/figures.py
python3 manuscripts/tha-vs-hemi-fnof/manuscript/build.py     # needs pandoc for the .docx
```

## How it was produced — PaperOrchestra stages run with Claude agents

PaperOrchestra's native CLI needs Gemini or OpenAI keys, so its stages were run with Claude sub-agents
in a Claude Code session: the larger model for reasoning, the small model for look-ups and checks.

| PaperOrchestra stage | Who did it | Output |
| --- | --- | --- |
| Raw materials (idea + experimental log) | Orchestrator (large model): read the thesis, transcribed every table, logged 12 internal discrepancies | `raw_materials/` |
| Outline | Orchestrator | section plan, table and figure plan |
| Plotting | Orchestrator; exact tests in SciPy, figures in Matplotlib | `analysis/`, `figures/` |
| Literature review | 2 small-model agents verified 36 classic and trial references on PubMed; 1 large-model agent synthesised 70 further verified references; 1 large-model agent screened 22 journals | `literature/` |
| Section writing | Orchestrator | `manuscript/src/` |
| Content refinement (simulated peer review) | 2 large-model reviewers (statistics; clinical content and citation claims) and 4 small-model auditors (numbers, reference list, STROBE, copy-edit) | `manuscript/reviews/` |
| Revision | Orchestrator applied the review findings | `manuscript/out/` |
