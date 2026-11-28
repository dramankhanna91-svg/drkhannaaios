"""Statistical re-analysis of the aggregate tables reported in the dissertation.

Only the frequency tables and group means printed in the thesis are available
(the patient-level master chart was not part of the PDF). Therefore:

* categorical variables  -> Fisher's exact test (2x2) or Fisher-Freeman-Halton
  exact test (r x 2);
* ordered / grouped continuous variables (operative time, blood loss, Harris
  Hip Score bands) -> Mann-Whitney U test on the grouped ordinal data; the
  p-value quoted in the manuscript is the exact (200,000-draw Monte-Carlo
  permutation of mid-ranks) version, with the tie-corrected asymptotic value
  alongside as a cross-check;
* group means are quoted exactly as reported; no standard deviations are
  invented.

Run:  tools/paper-orchestra/.venv/bin/python manuscripts/tha-vs-hemi-fnof/analysis/stats.py
Writes analysis/results.json and analysis/results.md next to this file.
"""

import json
import os

import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
RNG = np.random.default_rng(20261128)
N = 21  # per group

# ----------------------------------------------------------------------------
# Data transcribed from the thesis tables (THA first, then HA)
# ----------------------------------------------------------------------------
BINARY = {
    # label: (THA events, HA events)
    "Female sex": (14, 10),
    "Low socio-economic class (modified Kuppuswamy)": (17, 19),
    "Low-energy fall as mechanism": (20, 21),
    "Any systemic comorbidity": (8, 16),
    "Hypertension (alone or combined)": (6, 13),
    "Diabetes mellitus (alone or combined)": (3, 8),
    "Walking without support before injury": (20, 16),
    "High pre-injury activity level": (15, 8),
    "Intact cognition (SPMSQ)": (20, 16),
    "BMI >= 25 kg/m2": (11, 12),
    "Displaced fracture (Garden III-IV)": (18, 19),
    "Limb-length discrepancy (any)": (1, 4),
    "Dislocation": (0, 1),
    "Superficial or deep infection": (0, 0),
    "Revision surgery": (0, 0),
    "HHS >= 81 at 6 months (thesis 'good' band, Table 15)": (20, 4),
    "Katz ADL index A at 6 months": (21, 19),
}

RXC = {
    "BMI category (normal / overweight / obese I / obese II)": ([8, 2, 10, 1], [2, 7, 8, 4]),
    "Garden type (II / III / IV)": ([3, 9, 9], [2, 10, 9]),
    "Cognition (intact / mild / moderate impairment)": ([20, 1, 0], [16, 4, 1]),
    "Occupation (retired / housewife / labourer / employed)": ([6, 9, 5, 1], [13, 7, 1, 0]),
}

ORDINAL = {
    # label: (bin labels, THA counts, HA counts, reported means)
    "Operative time (min)": (
        ["45-60", "61-75", "76-90", "91-105"], [0, 7, 10, 4], [4, 14, 3, 0], (83, 69)),
    "Intra-operative blood loss (mL)": (
        ["201-300", "301-400", "401-500", "501-600", "601-700", "701-800"],
        [1, 16, 2, 0, 1, 1], [13, 7, 0, 1, 0, 0], (396, 305)),
    "HHS at 2 weeks": (["<71", "71-75", "76-80", "81-85"], [0, 5, 16, 0], [2, 16, 3, 0], (76.5, 72.4)),
    "HHS at 1 month": (["<71", "71-75", "76-80", "81-85"], [0, 6, 14, 1], [1, 12, 7, 1], (78.6, 74.3)),
    "HHS at 3 months": (["<71", "71-75", "76-80", "81-85"], [0, 3, 11, 7], [0, 3, 17, 1], (80.1, 76.5)),
    "HHS at 6 months": (["<71", "71-75", "76-80", "81-85"], [0, 0, 1, 20], [0, 1, 16, 4], (82.3, 77.8)),
}


def expand(counts):
    return np.repeat(np.arange(len(counts)), counts)


def perm_p(a, b, draws=200_000):
    """Two-sided Monte-Carlo exact p-value for the Mann-Whitney statistic
    (permutation of mid-ranks, so ties are handled exactly)."""
    pooled = stats.rankdata(np.concatenate([a, b]))
    a, b = pooled[:len(a)], pooled[len(a):]
    obs = abs(a.mean() - b.mean())
    n = len(a)
    hits = 0
    for _ in range(draws):
        RNG.shuffle(pooled)
        if abs(pooled[:n].mean() - pooled[n:].mean()) >= obs - 1e-12:
            hits += 1
    return (hits + 1) / (draws + 1)


def newcombe_diff_ci(x1, n1, x2, n2, z=1.959964):
    """Newcombe hybrid-score 95% CI for a difference of two proportions."""
    def wilson(x, n):
        p = x / n
        den = 1 + z * z / n
        centre = (p + z * z / (2 * n)) / den
        half = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
        return centre - half, centre + half
    p1, p2 = x1 / n1, x2 / n2
    l1, u1 = wilson(x1, n1)
    l2, u2 = wilson(x2, n2)
    d = p1 - p2
    return d, d - np.sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2), d + np.sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)


results = {"binary": {}, "rxc": {}, "ordinal": {}}

for label, (a, b) in BINARY.items():
    table = [[a, N - a], [b, N - b]]
    if a == b and a in (0, N):
        p = 1.0
    else:
        p = stats.fisher_exact(table).pvalue
    d, lo, hi = newcombe_diff_ci(a, N, b, N)
    results["binary"][label] = {
        "THA": f"{a}/{N} ({100 * a / N:.1f}%)", "HA": f"{b}/{N} ({100 * b / N:.1f}%)",
        "risk_difference_pct": round(100 * d, 1),
        "ci95_pct": [round(100 * lo, 1), round(100 * hi, 1)],
        "fisher_p": float(f"{p:.2g}"),
    }

for label, (a, b) in RXC.items():
    table = np.array([a, b])
    table = table[:, table.sum(axis=0) > 0]
    p = stats.fisher_exact(table).pvalue  # Fisher-Freeman-Halton for r x c
    results["rxc"][label] = {"THA": a, "HA": b, "exact_p": float(f"{p:.2g}")}

for label, (bins, a, b, means) in ORDINAL.items():
    xa, xb = expand(a), expand(b)
    u = stats.mannwhitneyu(xa, xb, alternative="two-sided", method="asymptotic")
    results["ordinal"][label] = {
        "bins": bins, "THA": a, "HA": b,
        "reported_mean_THA": means[0], "reported_mean_HA": means[1],
        "reported_mean_difference": round(means[0] - means[1], 1),
        "mann_whitney_U": float(u.statistic),
        "mann_whitney_p": float(f"{u.pvalue:.2g}"),
        "permutation_p": float(f"{perm_p(xa, xb):.2g}"),
    }

with open(os.path.join(HERE, "results.json"), "w") as fh:
    json.dump(results, fh, indent=2)

lines = ["# Statistical re-analysis (aggregate data, n = 21 per group)\n",
         "## Binary variables (Fisher's exact test; Newcombe 95% CI for the difference THA - HA)\n",
         "| Variable | THA | HA | Difference, % (95% CI) | p |", "|---|---|---|---|---|"]
for k, v in results["binary"].items():
    lines.append(f"| {k} | {v['THA']} | {v['HA']} | {v['risk_difference_pct']} ({v['ci95_pct'][0]} to {v['ci95_pct'][1]}) | {v['fisher_p']} |")
lines += ["\n## Multi-category variables (Fisher-Freeman-Halton exact test)\n",
          "| Variable | THA | HA | p |", "|---|---|---|---|"]
for k, v in results["rxc"].items():
    lines.append(f"| {k} | {v['THA']} | {v['HA']} | {v['exact_p']} |")
lines += ["\n## Grouped ordinal variables (Mann-Whitney U on the reported bands)\n",
          "| Variable | Bands | THA n | HA n | Mean THA | Mean HA | Diff | MWU p | Permutation p |",
          "|---|---|---|---|---|---|---|---|---|"]
for k, v in results["ordinal"].items():
    lines.append(f"| {k} | {' / '.join(v['bins'])} | {v['THA']} | {v['HA']} | {v['reported_mean_THA']} | "
                 f"{v['reported_mean_HA']} | {v['reported_mean_difference']} | {v['mann_whitney_p']} | {v['permutation_p']} |")
with open(os.path.join(HERE, "results.md"), "w") as fh:
    fh.write("\n".join(lines) + "\n")
print("\n".join(lines))
