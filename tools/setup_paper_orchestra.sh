#!/usr/bin/env bash
# Create the PaperOrchestra virtual environment and install its dependencies.
set -euo pipefail
cd "$(dirname "$0")/paper-orchestra"
if command -v uv >/dev/null 2>&1; then
  uv venv --python 3.11 .venv
  uv pip install --python .venv/bin/python -r requirements.txt scipy python-docx
else
  python3 -m venv .venv
  .venv/bin/pip install -r requirements.txt scipy python-docx
fi
.venv/bin/python paper_writing_cli.py --help >/dev/null && echo "PaperOrchestra is ready."
