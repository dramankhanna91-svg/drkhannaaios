"""Statistical re-analysis of the aggregate tables reported in the dissertation.

Only the frequency tables and group means printed in the thesis are available
(the patient-level master chart was not part of the PDF). Therefore:

* categorical variables  -> Fisher's exact test (2x2) or Fisher-Freeman-Halton
  exact test (r x 2);
* ordered / grouped continuous variables (operative time, blood loss, Harris
  Hip Score bands) -> exact permutation form of the Mann-Whitney U test on the
  banded data (mid-ranks for ties);
* both exact tests are computed by FULL ENUMERATION of every 2 x k table with
  the observed margins (multivariate hypergeometric probabilities), so the
  results are exact and deterministic - no simulation, no random seed;
* baseline balance -> standardised differences for binary variables;
* group means are quoted exactly as reported; no standard deviations are
  invented. For the six-month Harris Hip Score the band counts and the reported
  mean bound the standard deviation, which gives the widest possible 95% CI.

Run:  tools/paper-orchestra/.venv/bin/python manuscripts/tha-vs-hemi-fnof/analysis/stats.py
Writes analysis/results.json and analysis/results.md next to this file.
"""

import json
import os
from itertools import product
from math import comb

import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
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


def tables(a, b):
    """Yield (first-row counts, probability) for every 2 x k table with the observed margins."""
    col = [x + y for x, y in zip(a, b)]
    n1, total = sum(a), sum(a) + sum(b)
    denom = comb(total, n1)
    for row in product(*[range(c + 1) for c in col[:-1]]):
        last = n1 - sum(row)
        if 0 <= last <= col[-1]:
            row = row + (last,)
            prob = 1.0
            for x, c in zip(row, col):
                prob *= comb(c, x)
            yield row, prob / denom


def exact_rank_p(a, b):
    """Exact two-sided permutation p for the Mann-Whitney statistic on banded data (mid-ranks)."""
    col = [x + y for x, y in zip(a, b)]
    midrank, start = [], 0
    for c in col:
        midrank.append(start + (c + 1) / 2)
        start += c
    n1, total = sum(a), sum(col)
    expect = n1 * (total + 1) / 2
    stat = lambda row: abs(sum(x * r for x, r in zip(row, midrank)) - expect)
    obs = stat(a)
    return sum(pr for row, pr in tables(a, b) if stat(row) >= obs - 1e-9)


def exact_ffh_p(a, b):
    """Fisher-Freeman-Halton exact p for a 2 x k table (tables no more probable than observed)."""
    probs = {row: pr for row, pr in tables(a, b)}
    obs = probs[tuple(a)]
    return sum(pr for pr in probs.values() if pr <= obs * (1 + 1e-9))


def std_diff(x1, x2, n=N):
    p1, p2 = x1 / n, x2 / n
    pooled = np.sqrt((p1 * (1 - p1) + p2 * (1 - p2)) / 2)
    return abs(p1 - p2) / pooled if pooled else 0.0


def max_sd(counts, bands, mean, n=N):
    """Largest sample SD compatible with integer scores in the given bands and the reported mean
    (rounded to one decimal). Dynamic programme over (sum -> largest sum of squares)."""
    best = {0: 0}
    for k, (lo, hi) in zip(counts, bands):
        for _ in range(k):
            nxt = {}
            for s_, q in best.items():
                for v in range(lo, hi + 1):
                    key, val = s_ + v, q + v * v
                    if val > nxt.get(key, -1):
                        nxt[key] = val
            best = nxt
    out = 0.0
    for s_, q in best.items():
        if round(s_ / n, 1) == mean:
            out = max(out, np.sqrt((q - s_ * s_ / n) / (n - 1)))
    return out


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
        "standardised_difference": round(float(std_diff(a, b)), 2),
    }

for label, (a, b) in RXC.items():
    p = exact_ffh_p(a, b)
    results["rxc"][label] = {"THA": a, "HA": b, "exact_p": float(f"{p:.2g}")}

for label, (bins, a, b, means) in ORDINAL.items():
    xa, xb = expand(a), expand(b)
    u = stats.mannwhitneyu(xa, xb, alternative="two-sided", method="asymptotic")
    results["ordinal"][label] = {
        "bins": bins, "THA": a, "HA": b,
        "reported_mean_THA": means[0], "reported_mean_HA": means[1],
        "reported_mean_difference": round(means[0] - means[1], 1),
        "mann_whitney_U": float(u.statistic),
        "asymptotic_p": float(f"{u.pvalue:.2g}"),
        "exact_p": float(f"{exact_rank_p(a, b):.2g}"),
    }

# Widest 95% CI for the six-month difference in mean Harris Hip Score
HHS_BANDS = [(0, 70), (71, 75), (76, 80), (81, 85)]
bins6, tha6, ha6, (m_tha, m_ha) = ORDINAL["HHS at 6 months"]
sd_tha, sd_ha = max_sd(tha6, HHS_BANDS, m_tha), max_sd(ha6, HHS_BANDS, m_ha)
se = np.sqrt(sd_tha ** 2 / N + sd_ha ** 2 / N)
df = se ** 4 / ((sd_tha ** 2 / N) ** 2 / (N - 1) + (sd_ha ** 2 / N) ** 2 / (N - 1))
tq = stats.t.ppf(0.975, df)
diff6 = m_tha - m_ha
results["hhs_6_month_bound"] = {
    "max_sd_THA": round(float(sd_tha), 2), "max_sd_HA": round(float(sd_ha), 2),
    "welch_df": round(float(df), 1),
    "widest_ci95": [round(float(diff6 - tq * se), 1), round(float(diff6 + tq * se), 1)],
}
results["zero_events_in_21_upper_95"] = round(float(1 - 0.025 ** (1 / N)) * 100, 1)  # Clopper-Pearson
results["bmi_as_ordinal_exact_p"] = float(f"{exact_rank_p(*RXC['BMI category (normal / overweight / obese I / obese II)']):.2g}")

with open(os.path.join(HERE, "results.json"), "w") as fh:
    json.dump(results, fh, indent=2)

lines = ["# Statistical re-analysis (aggregate data, n = 21 per group)\n",
         "## Binary variables (Fisher's exact test; Newcombe 95% CI for the difference THA - HA)\n",
         "| Variable | THA | HA | Difference, % (95% CI) | p | Std. diff. |", "|---|---|---|---|---|---|"]
for k, v in results["binary"].items():
    lines.append(f"| {k} | {v['THA']} | {v['HA']} | {v['risk_difference_pct']} ({v['ci95_pct'][0]} to {v['ci95_pct'][1]}) | {v['fisher_p']} | {v['standardised_difference']} |")
lines += ["\n## Multi-category variables (Fisher-Freeman-Halton exact test)\n",
          "| Variable | THA | HA | p |", "|---|---|---|---|"]
for k, v in results["rxc"].items():
    lines.append(f"| {k} | {v['THA']} | {v['HA']} | {v['exact_p']} |")
lines += ["\n## Grouped ordinal variables (exact permutation Mann-Whitney test on the reported bands)\n",
          "| Variable | Bands | THA n | HA n | Mean THA | Mean HA | Diff | Exact p | Asymptotic p |",
          "|---|---|---|---|---|---|---|---|---|"]
for k, v in results["ordinal"].items():
    lines.append(f"| {k} | {' / '.join(v['bins'])} | {v['THA']} | {v['HA']} | {v['reported_mean_THA']} | "
                 f"{v['reported_mean_HA']} | {v['reported_mean_difference']} | {v['exact_p']} | {v['asymptotic_p']} |")
b6 = results["hhs_6_month_bound"]
lines += ["\n## Bounds\n",
          f"- Largest SD compatible with the six-month bands and means: THA {b6['max_sd_THA']}, HA {b6['max_sd_HA']}.",
          f"- Widest 95% CI (Welch) for the six-month difference in mean HHS: {b6['widest_ci95'][0]} to {b6['widest_ci95'][1]} points.",
          f"- Exact two-sided 95% upper limit for 0 events in 21 patients: {results['zero_events_in_21_upper_95']}%.",
          f"- BMI treated as an ordered variable: exact p = {results['bmi_as_ordinal_exact_p']}."]
with open(os.path.join(HERE, "results.md"), "w") as fh:
    fh.write("\n".join(lines) + "\n")
print("\n".join(lines))
