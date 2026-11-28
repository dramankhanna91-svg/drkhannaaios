# tools/

## paper-orchestra

A copy of Google's [PaperOrchestra](https://github.com/google-research/paper-orchestra)
(Apache-2.0; upstream commit in `paper-orchestra/UPSTREAM_COMMIT`), a multi-agent pipeline that turns
raw research material into a manuscript: outline → literature review → section writing → content
refinement (simulated peer review) → plotting.

Local addition: `paper-orchestra/templates/clinical_imrad/` — an IMRaD template and writing
guidelines for clinical journals (upstream ships only CVPR/ICLR templates).

### Set up

```bash
bash tools/setup_paper_orchestra.sh        # creates tools/paper-orchestra/.venv and installs dependencies
```

### Run the native pipeline

The native CLI calls Gemini or OpenAI models and Semantic Scholar, so it needs API keys in
`tools/paper-orchestra/.env` (`GEMINI_API_KEY` or `OPENAI_API_KEY`, plus `SEMANTIC_SCHOLAR_API_KEY`).
It has no Claude backend.

```bash
cd tools/paper-orchestra
.venv/bin/python paper_writing_cli.py \
  --raw_materials_dir ../../manuscripts/tha-vs-hemi-fnof/raw_materials \
  --idea_filename idea.md \
  --latex_template_dir templates/clinical_imrad \
  --output_dir ./paper_output_tha_vs_hemi
```

### Run the same stages with Claude agents

The manuscript in `manuscripts/tha-vs-hemi-fnof/` was produced by running PaperOrchestra's stages with
Claude sub-agents inside a Claude Code session instead of the native CLI — see
`manuscripts/tha-vs-hemi-fnof/README.md` for the stage-by-stage record.
