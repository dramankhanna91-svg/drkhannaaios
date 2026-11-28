"""Journal figures (600 dpi PNG + TIFF) from the de-identified master chart.

Run: tools/paper-orchestra/.venv/bin/python manuscripts/tha-vs-hemi-fnof/analysis/figures.py \
        manuscripts/tha-vs-hemi-fnof/private/master_chart_deidentified.csv
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures")
os.makedirs(OUT, exist_ok=True)
INK, MUTED, GRID = "#191919", "#666666", "#e3e3e3"
C_THA, C_HA = "#1f5fa8", "#b85c1e"          # validated pair (CVD-safe); markers/dashes differ too
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": MUTED,
    "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED,
    "axes.spines.top": False, "axes.spines.right": False, "pdf.fonttype": 42,
})
raw = pd.read_csv(sys.argv[1], dtype=str)
raw.columns = [c.strip() for c in raw.columns]
tha = raw["Surgical procedure"].str.strip().str.upper().eq("THA")
COLS = ["HHS on post-op 14 days", "HHS on 1 month follow up", "HHS on 3 months follow up", "HHS on 6 months follow up"]
VISITS = ["2 weeks", "1 month", "3 months", "6 months"]
hhs = raw[COLS].astype(float)


def save(fig, name):
    for ext, kw in (("png", {}), ("tiff", {"pil_kwargs": {"compression": "tiff_lzw"}})):
        fig.savefig(os.path.join(OUT, f"{name}.{ext}"), dpi=600, bbox_inches="tight", facecolor="white", **kw)
    plt.close(fig)


def mean_ci(v):
    v = np.asarray(v, float)
    half = stats.t.ppf(0.975, len(v) - 1) * v.std(ddof=1) / np.sqrt(len(v))
    return v.mean(), half


# Figure 1: mean (95% CI) at each visit
fig, ax = plt.subplots(figsize=(5.2, 3.6))
x = np.arange(4)
for mask, colour, marker, ls, dx, label, va in ((tha, C_THA, "o", "-", -0.04, "Total hip\narthroplasty", 1),
                                                (~tha, C_HA, "s", (0, (5, 2)), 0.04, "Hemiarthroplasty", -1)):
    m, h = zip(*[mean_ci(hhs.loc[mask, c]) for c in COLS])
    ax.errorbar(x + dx, m, yerr=h, color=colour, lw=2, ls=ls, marker=marker, ms=6, mec="white", mew=1.2,
                capsize=3, elinewidth=1.1, zorder=3)
    for xi, mi, hi in zip(x, m, h):
        ax.text(xi + dx, mi + va * (hi + 0.45), f"{mi:.1f}", ha="center", va="bottom" if va > 0 else "top",
                color=INK, fontsize=8)
    ax.text(3.2, m[-1], label, color=INK, va="center", fontsize=8.5)
ax.set_xticks(x, VISITS)
ax.set_xlim(-0.3, 4.05)
ax.set_ylim(70, 86)
ax.set_yticks(range(70, 87, 4))
ax.set_ylabel("Harris Hip Score, mean (95% CI)")
ax.set_xlabel("Time after surgery")
ax.grid(axis="y", color=GRID, lw=0.6)
ax.set_axisbelow(True)
ax.tick_params(length=0)
save(fig, "Figure1_HHS_over_time")

# Figure 2: every patient's six-month score
fig, ax = plt.subplots(figsize=(4.6, 3.8))
rng = np.random.default_rng(7)
ax.axhline(80, color=MUTED, lw=0.8, ls=(0, (2, 3)), zorder=1)
ax.text(1.47, 80.25, "good result: 80 or more", color=MUTED, fontsize=7.5, ha="right", va="bottom")
for pos, mask, colour, marker in ((0, tha, C_THA, "o"), (1, ~tha, C_HA, "s")):
    v = hhs.loc[mask, COLS[-1]].to_numpy()
    # spread identical scores sideways so that every patient is visible
    offs = np.zeros(len(v))
    for val in np.unique(v):
        idx = np.where(v == val)[0]
        offs[idx] = (np.arange(len(idx)) - (len(idx) - 1) / 2) * 0.055
    ax.scatter(pos + offs, v, s=26, color=colour, marker=marker, edgecolor="white", linewidth=0.8, zorder=3)
    m, h = mean_ci(v)
    ax.errorbar(pos + 0.36, m, yerr=h, color=INK, marker="_", ms=12, mew=1.6, capsize=3, elinewidth=1.2, zorder=4)
    ax.text(pos + 0.42, m, f"{m:.1f}", va="center", fontsize=8, color=INK)
ax.set_xticks([0, 1], ["Total hip arthroplasty\n(n = 21)", "Hemiarthroplasty\n(n = 21)"])
ax.set_xlim(-0.5, 1.6)
ax.set_ylim(72, 86)
ax.set_yticks(range(72, 87, 2))
ax.set_ylabel("Harris Hip Score at six months")
ax.grid(axis="y", color=GRID, lw=0.6)
ax.set_axisbelow(True)
ax.tick_params(length=0)
save(fig, "Figure2_HHS_six_months_individual")
old = os.path.join(OUT, "Figure2_HHS_band_distribution")
for ext in ("png", "tiff"):
    if os.path.exists(f"{old}.{ext}"):
        os.remove(f"{old}.{ext}")
print(sorted(os.listdir(OUT)))
