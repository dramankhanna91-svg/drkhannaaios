"""Patient-level analysis from the de-identified master chart (42 patients).

The master chart contains patient names and is NOT stored in the repository. A de-identified copy
(names removed) lives in manuscripts/tha-vs-hemi-fnof/private/ (git-ignored). Only aggregate results
are written to analysis/results_patient_level.{json,md}.

Run: tools/paper-orchestra/.venv/bin/python manuscripts/tha-vs-hemi-fnof/analysis/patient_level.py \
        manuscripts/tha-vs-hemi-fnof/private/master_chart_deidentified.csv
"""
import json
import os
import re
import sys

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
raw = pd.read_csv(sys.argv[1], dtype=str).fillna("")
raw.columns = [c.strip() for c in raw.columns]


def minutes(text):
    t = text.lower()
    h = re.search(r"(\d+)\s*h", t)
    m = re.search(r"(\d+)\s*min", t)
    return (int(h.group(1)) * 60 if h else 0) + (int(m.group(1)) if m else 0)


def lld(text):
    m = re.search(r"[\d.]+", text)
    return float(m.group()) if m else 0.0


d = pd.DataFrame({
    "group": np.where(raw["Surgical procedure"].str.strip().str.upper() == "THA", "THA", "HA"),
    "implant": raw["Surgical procedure"].str.strip().str.title().replace({"Tha": "THA"}),
    "age": raw["Age"].astype(float),
    "female": raw["Sex"].str.strip().str.lower().eq("female"),
    "low_ses": raw["Socioeconomic class"].str.strip().str.lower().eq("low"),
    "fall": raw["Mode of injury"].str.lower().str.contains("fall"),
    "left": raw["Side"].str.strip().str.lower().eq("left"),
    "comorb_text": raw["Co-morbidities"].str.strip(),
    "occupation": raw["Occupation"].str.strip().str.title().replace({"Labour": "Labourer", "Working": "Employed"}),
    "unaided": raw["Ambulatory status before injury"].str.lower().str.contains("without"),
    "high_activity": raw["Level of Physical activity (low or high)"].str.strip().str.lower().eq("high"),
    "cognition": raw["Cognitive status (SPMSQ)"].str.strip().str.title(),
    "bmi": raw["BMI"].astype(float),
    "garden": raw["Garden's classifleation"].str.strip().str.upper(),
    "ga": raw["Type of aneasthesia"].str.strip().str.upper().eq("GA"),
    "op_time": raw["Operative time"].map(minutes),
    "blood": raw["Intra-op Blood loss (ml)"].astype(float),
    "lld_cm": raw["Limb length descrepancy (cm)"].map(lld),
    "dislocation": raw["Dislocation"].str.strip().str.lower().eq("yes"),
    "infection": ~raw["Infection"].str.strip().str.lower().eq("clean"),
    "hhs_2w": raw["HHS on post-op 14 days"].astype(float),
    "hhs_1m": raw["HHS on 1 month follow up"].astype(float),
    "hhs_3m": raw["HHS on 3 months follow up"].astype(float),
    "hhs_6m": raw["HHS on 6 months follow up"].astype(float),
    "katz": raw["ADL on 6 months follow up"].str.strip().str.upper(),
})
c = d["comorb_text"].str.lower()
d["any_comorb"] = ~c.isin(["none", ""])
d["htn"] = c.str.contains("htn")
d["dm"] = c.str.contains("dm")
d["gain"] = d["hhs_6m"] - d["hhs_2w"]
d["bmi_cat"] = pd.cut(d["bmi"], [0, 18.5, 23, 25, 30, 100], right=False,
                      labels=["underweight", "normal", "overweight", "obese I", "obese II"])
T, H = d[d.group == "THA"], d[d.group == "HA"]
res = {"n": {"THA": len(T), "HA": len(H)}, "continuous": {}, "binary": {}, "categorical": {}}


def cont(col, label):
    a, b = T[col].to_numpy(), H[col].to_numpy()
    va, vb = a.var(ddof=1) / len(a), b.var(ddof=1) / len(b)
    se = np.sqrt(va + vb)
    df = (va + vb) ** 2 / (va ** 2 / (len(a) - 1) + vb ** 2 / (len(b) - 1))
    diff = a.mean() - b.mean()
    tq = stats.t.ppf(0.975, df)
    res["continuous"][label] = {
        "THA_mean": round(a.mean(), 2), "THA_sd": round(a.std(ddof=1), 2),
        "THA_median_iqr": [float(np.median(a)), float(np.percentile(a, 25)), float(np.percentile(a, 75))],
        "THA_range": [float(a.min()), float(a.max())],
        "HA_mean": round(b.mean(), 2), "HA_sd": round(b.std(ddof=1), 2),
        "HA_median_iqr": [float(np.median(b)), float(np.percentile(b, 25)), float(np.percentile(b, 75))],
        "HA_range": [float(b.min()), float(b.max())],
        "diff": round(diff, 2), "ci95": [round(diff - tq * se, 2), round(diff + tq * se, 2)],
        "welch_p": float(f"{stats.ttest_ind(a, b, equal_var=False).pvalue:.2g}"),
        "mann_whitney_p": float(f"{stats.mannwhitneyu(a, b, alternative='two-sided').pvalue:.2g}"),
        "hedges_g": round(diff / np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2) * (1 - 3 / (4 * (len(a) + len(b)) - 9)), 2),
    }


def newcombe(x1, n1, x2, n2, z=1.959964):
    def w(x, n):
        p = x / n; den = 1 + z * z / n
        ctr = (p + z * z / (2 * n)) / den
        half = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
        return ctr - half, ctr + half
    p1, p2 = x1 / n1, x2 / n2
    l1, u1 = w(x1, n1); l2, u2 = w(x2, n2)
    dd = p1 - p2
    return dd, dd - np.sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2), dd + np.sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)


def binary(mask_t, mask_h, label):
    a, b, n1, n2 = int(mask_t.sum()), int(mask_h.sum()), len(T), len(H)
    p = 1.0 if (a == b and a in (0, n1)) else stats.fisher_exact([[a, n1 - a], [b, n2 - b]]).pvalue
    p1, p2 = a / n1, b / n2
    pooled = np.sqrt((p1 * (1 - p1) + p2 * (1 - p2)) / 2)
    dd, lo, hi = newcombe(a, n1, b, n2)
    res["binary"][label] = {"THA": a, "HA": b, "THA_pct": round(100 * p1), "HA_pct": round(100 * p2),
                            "diff_pct": round(100 * dd, 1), "ci95_pct": [round(100 * lo, 1), round(100 * hi, 1)],
                            "fisher_p": float(f"{p:.2g}"),
                            "std_diff": round(abs(p1 - p2) / pooled, 2) if pooled else 0.0}


def std_diff_cont(col):
    a, b = T[col], H[col]
    return round(abs(a.mean() - b.mean()) / np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2), 2)


for col, label in [("age", "Age, years"), ("bmi", "BMI, kg/m2"), ("op_time", "Operative time, min"),
                   ("blood", "Blood loss, mL"), ("hhs_2w", "HHS 2 weeks"), ("hhs_1m", "HHS 1 month"),
                   ("hhs_3m", "HHS 3 months"), ("hhs_6m", "HHS 6 months"), ("gain", "HHS gain 2 weeks to 6 months")]:
    cont(col, label)
res["continuous"]["Age, years"]["std_diff"] = std_diff_cont("age")
res["continuous"]["BMI, kg/m2"]["std_diff"] = std_diff_cont("bmi")

for col, label in [("female", "Female"), ("low_ses", "Low socio-economic class"), ("fall", "Low-energy fall"),
                   ("left", "Left side"), ("any_comorb", "Any comorbidity"), ("htn", "Hypertension"),
                   ("dm", "Diabetes"), ("unaided", "Walking without support"), ("high_activity", "High activity"),
                   ("ga", "General anaesthesia"), ("dislocation", "Dislocation"), ("infection", "Infection")]:
    binary(T[col], H[col], label)
binary(T.cognition.eq("Intact"), H.cognition.eq("Intact"), "Intact cognition")
binary(T.garden.isin(["III", "IV"]), H.garden.isin(["III", "IV"]), "Displaced (Garden III-IV)")
binary(T.bmi >= 25, H.bmi >= 25, "BMI >= 25")
binary(T.lld_cm > 0, H.lld_cm > 0, "Limb-length discrepancy, any")
binary(T.lld_cm >= 1, H.lld_cm >= 1, "Limb lengthening >= 1 cm")
binary(T.hhs_6m >= 80, H.hhs_6m >= 80, "HHS >= 80 at 6 months (good, conventional)")
binary(T.hhs_6m >= 81, H.hhs_6m >= 81, "HHS >= 81 at 6 months (thesis band)")
binary(T.hhs_6m >= 90, H.hhs_6m >= 90, "HHS >= 90 at 6 months (excellent)")
binary(T.katz.eq("A"), H.katz.eq("A"), "Katz index A")
for col, label in [("Bone cement impant syndrome", "Bone cement implantation syndrome"),
                   ("Femoral strom loosening", "Femoral stem loosening"),
                   ("Acetabular erosions", "Acetabular erosion"), ("Revision surgery", "Revision surgery")]:
    ev = ~raw[col].str.strip().str.lower().isin(["no", "clean", ""])
    binary(ev[d.group == "THA"], ev[d.group == "HA"], label + " (chart column)")

def exact_ffh_p(a, b):
    """Fisher-Freeman-Halton exact p for a 2 x k table by full enumeration (deterministic)."""
    from itertools import product
    from math import comb
    col = [x + y for x, y in zip(a, b)]
    n1 = sum(a); denom = comb(sum(col), n1); probs = {}
    for row in product(*[range(c_ + 1) for c_ in col[:-1]]):
        last = n1 - sum(row)
        if 0 <= last <= col[-1]:
            row = row + (last,); pr = 1.0
            for x, c_ in zip(row, col):
                pr *= comb(c_, x)
            probs[row] = pr / denom
    obs = probs[tuple(a)]
    return sum(pr for pr in probs.values() if pr <= obs * (1 + 1e-9))


for col in ["cognition", "garden", "occupation", "bmi_cat", "katz"]:
    tab = pd.crosstab(d[col], d["group"]).reindex(columns=["THA", "HA"]).fillna(0).astype(int)
    tab = tab[(tab.T.sum() > 0)]
    p = exact_ffh_p(tab["THA"].tolist(), tab["HA"].tolist())
    res["categorical"][col] = {"table": {str(k): [int(v["THA"]), int(v["HA"])] for k, v in tab.iterrows()},
                               "exact_p": float(f"{p:.2g}")}
res["implant"] = d.groupby("group").implant.value_counts().to_dict().__str__()

# Adjusted analyses of the six-month score (sensitivity)
d["tha"] = (d.group == "THA").astype(int)
models = {}
for name, f in {
    "unadjusted": "hhs_6m ~ tha",
    "adjusted (comorbidity, activity, age, sex)": "hhs_6m ~ tha + any_comorb + high_activity + age + female",
    "adjusted + walking unaided + intact cognition": "hhs_6m ~ tha + any_comorb + high_activity + age + female + unaided + intact",
}.items():
    dd = d.assign(intact=d.cognition.eq("Intact"))
    m = smf.ols(f, data=dd.astype({k: int for k in ["any_comorb", "high_activity", "female", "unaided", "intact"]})).fit(cov_type="HC3", use_t=True)
    ci = m.conf_int().loc["tha"]
    models[name] = {"difference": round(m.params["tha"], 2), "ci95": [round(ci[0], 2), round(ci[1], 2)],
                    "p": float(f"{m.pvalues['tha']:.2g}")}
res["six_month_models"] = models
# sensitivity: bipolar only (exclude the single unipolar hemiarthroplasty)
bip = d[d.implant != "Unipolar"]
a, b = bip[bip.group == "THA"].hhs_6m, bip[bip.group == "HA"].hhs_6m
res["bipolar_only_6m"] = {"n_HA": int(len(b)), "HA_mean": round(b.mean(), 2), "diff": round(a.mean() - b.mean(), 2),
                          "welch_p": float(f"{stats.ttest_ind(a, b, equal_var=False).pvalue:.2g}")}
# repeated measures: group, visit and their interaction (random intercept per patient)
long = d.reset_index().melt(id_vars=["index", "tha"], value_vars=["hhs_2w", "hhs_1m", "hhs_3m", "hhs_6m"],
                            var_name="visit", value_name="hhs")
long["week"] = long.visit.map({"hhs_2w": 2, "hhs_1m": 4, "hhs_3m": 13, "hhs_6m": 26})
mm = smf.mixedlm("hhs ~ tha * C(visit, Treatment('hhs_2w'))", long, groups=long["index"]).fit(reml=True)
inter = {k: [round(mm.params[k], 2), float(f"{mm.pvalues[k]:.2g}")] for k in mm.params.index if "tha:" in k}
res["mixed_model_group_by_visit_interaction"] = inter
res["exact_scores"] = {
    "n_scoring_exactly_80_at_6m": {"THA": int((T.hhs_6m == 80).sum()), "HA": int((H.hhs_6m == 80).sum())},
    "hhs_6m_range": {"THA": [float(T.hhs_6m.min()), float(T.hhs_6m.max())], "HA": [float(H.hhs_6m.min()), float(H.hhs_6m.max())]},
    "lld_values_cm": {"THA": sorted(T.lld_cm[T.lld_cm > 0].tolist()), "HA": sorted(H.lld_cm[H.lld_cm > 0].tolist())},
    "ga_by_group": {"THA": int(T.ga.sum()), "HA": int(H.ga.sum())},
    "age_overall_mean_sd": [round(d.age.mean(), 2), round(d.age.std(ddof=1), 2)],
    "age_bands_overall": {"55-59": int((d.age < 60).sum()), "60-64": int(((d.age >= 60) & (d.age < 65)).sum()), "65-70": int((d.age >= 65).sum())},
    "comorbidity_detail": {g: grp.comorb_text.str.upper().str.replace(" ", "").value_counts().to_dict() for g, grp in d.groupby("group")},
    "occupation_by_group_sex": {f"{g} {'F' if f else 'M'}": grp.occupation.value_counts().to_dict()
                                for (g, f), grp in d.groupby(["group", "female"])},
}
json.dump(res, open(os.path.join(HERE, "results_patient_level.json"), "w"), indent=2, default=str)

L = ["# Patient-level analysis (master chart, n = 21 per group)\n",
     "## Continuous variables (mean (SD); difference THA - HA with Welch 95% CI)\n",
     "| Variable | THA mean (SD) | THA median (IQR) | THA range | HA mean (SD) | HA median (IQR) | HA range | Difference (95% CI) | Welch p | Mann-Whitney p | Hedges g |",
     "|---|---|---|---|---|---|---|---|---|---|---|"]
for k, v in res["continuous"].items():
    L.append(f"| {k} | {v['THA_mean']} ({v['THA_sd']}) | {v['THA_median_iqr'][0]:g} ({v['THA_median_iqr'][1]:g}-{v['THA_median_iqr'][2]:g}) | {v['THA_range'][0]:g}-{v['THA_range'][1]:g} | "
             f"{v['HA_mean']} ({v['HA_sd']}) | {v['HA_median_iqr'][0]:g} ({v['HA_median_iqr'][1]:g}-{v['HA_median_iqr'][2]:g}) | {v['HA_range'][0]:g}-{v['HA_range'][1]:g} | "
             f"{v['diff']} ({v['ci95'][0]} to {v['ci95'][1]}) | {v['welch_p']} | {v['mann_whitney_p']} | {v['hedges_g']} |")
L += ["\n## Binary variables (Fisher's exact; Newcombe 95% CI)\n",
      "| Variable | THA n (%) | HA n (%) | Difference, % (95% CI) | p | Std. diff. |", "|---|---|---|---|---|---|"]
for k, v in res["binary"].items():
    L.append(f"| {k} | {v['THA']} ({v['THA_pct']}) | {v['HA']} ({v['HA_pct']}) | {v['diff_pct']} ({v['ci95_pct'][0]} to {v['ci95_pct'][1]}) | {v['fisher_p']} | {v['std_diff']} |")
L += ["\n## Categorical variables (THA, HA counts)\n"]
for k, v in res["categorical"].items():
    L.append(f"- {k}: {v['table']}; exact p = {v['exact_p']}")
L += ["\n## Six-month Harris Hip Score: THA minus HA\n", "| Model | Difference (95% CI) | p |", "|---|---|---|"]
for k, v in models.items():
    L.append(f"| {k} | {v['difference']} ({v['ci95'][0]} to {v['ci95'][1]}) | {v['p']} |")
L += [f"\n- Implants: {res['implant']}", f"- Bipolar only (unipolar hemiarthroplasty excluded): {res['bipolar_only_6m']}",
      f"- Mixed model, group-by-visit interaction terms (estimate, p): {inter}",
      f"- Other: {json.dumps(res['exact_scores'], default=str)}",
      f"- Standardised differences: age {res['continuous']['Age, years']['std_diff']}, BMI {res['continuous']['BMI, kg/m2']['std_diff']}"]
open(os.path.join(HERE, "results_patient_level.md"), "w").write("\n".join(L) + "\n")
print("\n".join(L))
