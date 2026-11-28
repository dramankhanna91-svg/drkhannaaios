"""Journal figures (600 dpi PNG + TIFF) from the aggregate data.

Run: tools/paper-orchestra/.venv/bin/python manuscripts/tha-vs-hemi-fnof/analysis/figures.py
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures")
os.makedirs(OUT, exist_ok=True)

INK, MUTED, GRID = "#191919", "#666666", "#e3e3e3"
C_THA, C_HA = "#1f5fa8", "#b85c1e"          # validated pair (CVD-safe); markers/dashes differ too
SEQ = ["#cce3fd", "#84b9f3", "#2370cd", "#0e3d7e"]   # one-hue sequential, light -> dark

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": MUTED,
    "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED,
    "axes.spines.top": False, "axes.spines.right": False, "pdf.fonttype": 42,
})

VISITS = ["2 weeks", "1 month", "3 months", "6 months"]
THA = [76.5, 78.6, 80.1, 82.3]
HA = [72.4, 74.3, 76.5, 77.8]


def save(fig, name):
    for ext, kw in (("png", {}), ("tiff", {"pil_kwargs": {"compression": "tiff_lzw"}})):
        fig.savefig(os.path.join(OUT, f"{name}.{ext}"), dpi=600, bbox_inches="tight",
                    facecolor="white", **kw)
    plt.close(fig)


# ---------------------------------------------------------------- Figure 1
fig, ax = plt.subplots(figsize=(5.2, 3.6))
x = np.arange(4)
ax.axhline(81, color=MUTED, lw=0.8, ls=(0, (2, 3)), zorder=1)
ax.text(-0.22, 81.25, "'Good' result: HHS ≥ 81", color=MUTED, fontsize=7.5, va="bottom")
ax.plot(x, THA, color=C_THA, lw=2, marker="o", ms=6.5, mec="white", mew=1.2, zorder=3)
ax.plot(x, HA, color=C_HA, lw=2, ls=(0, (5, 2)), marker="s", ms=6, mec="white", mew=1.2, zorder=3)
for xi, v in zip(x, THA):
    ax.text(xi, v + 0.75, f"{v:.1f}", ha="center", va="bottom", color=INK, fontsize=8)
for xi, v in zip(x, HA):
    ax.text(xi, v - 0.8, f"{v:.1f}", ha="center", va="top", color=INK, fontsize=8)
ax.text(3.12, THA[-1], "Total hip\narthroplasty", color=INK, va="center", fontsize=8.5)
ax.text(3.12, HA[-1], "Bipolar\nhemiarthroplasty", color=INK, va="center", fontsize=8.5)
ax.set_xticks(x, VISITS)
ax.set_xlim(-0.3, 3.95)
ax.set_ylim(68, 86)
ax.set_yticks(range(68, 87, 4))
ax.set_ylabel("Mean Harris Hip Score (points)")
ax.set_xlabel("Time after surgery")
ax.grid(axis="y", color=GRID, lw=0.6)
ax.set_axisbelow(True)
ax.tick_params(length=0)
save(fig, "Figure1_HHS_over_time")

# ---------------------------------------------------------------- Figure 2
BANDS = ["< 71", "71–75", "76–80", "81–85"]
DATA = {  # visit: (THA counts, HA counts)
    "2 weeks": ([0, 5, 16, 0], [2, 16, 3, 0]),
    "1 month": ([0, 6, 14, 1], [1, 12, 7, 1]),
    "3 months": ([0, 3, 11, 7], [0, 3, 17, 1]),
    "6 months": ([0, 0, 1, 20], [0, 1, 16, 4]),
}
fig, ax = plt.subplots(figsize=(6.3, 3.9))
ypos, ylabels, y = [], [], 0.0
for visit in VISITS:
    for grp, counts in zip(("THA", "HA"), DATA[visit]):
        left = 0
        for k, n in enumerate(counts):
            if n == 0:
                continue
            ax.barh(y, n, left=left, height=0.62, color=SEQ[k], edgecolor="white", linewidth=1.4)
            ax.text(left + n / 2, y, str(n), ha="center", va="center", fontsize=8,
                    color="white" if k >= 2 else INK)
            left += n
        ypos.append(y)
        ylabels.append(grp)
        y += 0.78
    ax.text(-3.4, y - 0.78 - 0.39, visit, ha="right", va="center", fontsize=9, color=INK)
    y += 0.42
ax.set_yticks(ypos, ylabels)
ax.invert_yaxis()
ax.set_xlim(0, 21)
ax.set_xticks([0, 7, 14, 21])
ax.set_xlabel("Number of patients (n = 21 per group)")
ax.spines["left"].set_visible(False)
ax.tick_params(length=0)
handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in SEQ]
ax.legend(handles, BANDS, title="Harris Hip Score band", ncol=4, frameon=False, loc="lower center",
          bbox_to_anchor=(0.5, 1.0), fontsize=8, title_fontsize=8.5, handlelength=1.2, columnspacing=1.4)
save(fig, "Figure2_HHS_band_distribution")
print(sorted(os.listdir(OUT)))
