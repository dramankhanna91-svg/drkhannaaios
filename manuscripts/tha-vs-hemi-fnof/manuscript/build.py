"""Assemble the manuscript: number the citations, build the reference list, write .md and .docx.

Sources live in manuscript/src/*.md and cite as [@key] or [@key1; @key2]; reference details live in
manuscript/refs.json (every entry verified against PubMed or the publisher's DOI record).

Run: python3 manuscripts/tha-vs-hemi-fnof/manuscript/build.py [--keep-queries]
Outputs (manuscript/out/): manuscript.md, sections/*.md (numbered, one per section), and with pandoc
manuscript_blinded.docx. By default the bold [AQ..] author-query markers stay in the text; they must
be resolved and removed before submission.
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "src")
OUT = os.path.join(HERE, "out")
os.makedirs(os.path.join(OUT, "sections"), exist_ok=True)

refs = json.load(open(os.path.join(HERE, "refs.json")))
order = []
CITE = re.compile(r"\s*\[@([^\]]+)\]")


def compress(nums):
    nums = sorted(set(nums))
    out, i = [], 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        out.append(str(nums[i]) if j == i else (f"{nums[i]},{nums[j]}" if j == i + 1 else f"{nums[i]}–{nums[j]}"))
        i = j + 1
    return ",".join(out)


def number(match):
    keys = [k.strip().lstrip("@") for k in match.group(1).split(";")]
    nums = []
    for k in keys:
        if k not in refs:
            sys.exit(f"Unknown citation key: {k}")
        if k not in order:
            order.append(k)
        nums.append(order.index(k) + 1)
    return f" [{compress(nums)}]"


files = sorted(f for f in os.listdir(SRC) if f.endswith(".md"))
body, tables = [], []
for f in files:
    text = open(os.path.join(SRC, f)).read().strip()
    text = CITE.sub(number, text)
    (tables if f.startswith("08") else body).append((f, text))

ref_lines = ["## References", ""]
for i, k in enumerate(order, 1):
    ref_lines.append(f"{i}. {refs[k]['vancouver']}")
uncited = [k for k in refs if k not in order]
ref_text = "\n".join(ref_lines)

parts = [t for _, t in body] + [ref_text] + [t for _, t in tables]
full = "\n\n".join(parts) + "\n"
open(os.path.join(OUT, "manuscript.md"), "w").write(full)
for f, t in body + tables:
    open(os.path.join(OUT, "sections", f), "w").write(t + "\n")
open(os.path.join(OUT, "sections", "07_references.md"), "w").write(ref_text + "\n")

main_text = "\n".join(t for f, t in body if f[:2] in ("02", "03", "04", "05", "06"))
main_text = main_text.split("## Declarations")[0]
strip = lambda s: re.sub(r"\*\*\[AQ[^\]]*\]\*\*|\[[\d,–]+\]|[#*|]", " ", s)
abstract = next(t for f, t in body if f.startswith("01"))
abstract = abstract.split("### Abstract")[-1].split("**Keywords")[0]
print(f"references cited: {len(order)}; uncited in refs.json: {uncited}")
print(f"main text words: {len(strip(main_text).split())}; abstract words: {len(strip(abstract).split())}")
print(f"open author queries in text: {sorted(set(re.findall(r'AQ\d+', full)), key=lambda s: int(s[2:]))}")

try:
    subprocess.run(["pandoc", os.path.join(OUT, "manuscript.md"), "-o",
                    os.path.join(OUT, "manuscript_blinded.docx"),
                    "--from", "markdown+pipe_tables+superscript", "--resource-path", HERE], check=True)
    print("wrote manuscript_blinded.docx")
except (FileNotFoundError, subprocess.CalledProcessError) as exc:
    print("pandoc step skipped:", exc)
