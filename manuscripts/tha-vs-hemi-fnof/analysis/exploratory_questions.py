"""Exploratory screening of alternative research questions (THA vs HA, FNOF, n = 42).

Hypothesis-screening only. Output is aggregate (counts, means, SDs, coefficients, CIs, p values);
no patient-level values are written. Cells with n < 2 are suppressed and SDs/CIs are not given for
cells with n < 5. Coding is copied from patient_level.py (checked by the sanity block below).

Run: tools/paper-orchestra/.venv/bin/python manuscripts/tha-vs-hemi-fnof/analysis/exploratory_questions.py \
        manuscripts/tha-vs-hemi-fnof/private/master_chart_deidentified.csv
Writes analysis/exploratory_questions.md
"""
import os
import re
import sys
import warnings
from itertools import product
from math import comb

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import stats
from scipy.special import expit

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(20240601)

# --------------------------------------------------------------------------------------------
# Loading and coding: identical to patient_level.py
# --------------------------------------------------------------------------------------------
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

# derived variables for this script
d["tha"] = (d.group == "THA").astype(int)
d["intact"] = d.cognition.eq("Intact")
d["comorb_n"] = [0 if t in ("", "none") else len(re.split(r"\s*\+\s*", t)) for t in c]
d["comorb_cat"] = pd.cut(d.comorb_n, [-1, 0, 1, 99], labels=["0", "1", "2+"]).astype(str)
d["old"] = (d.age >= 65).astype(int)
d["age_c"] = d.age - d.age.mean()
d["bmi25"] = (d.bmi >= 25).astype(int)
d["lld_any"] = (d.lld_cm > 0).astype(int)
d["displaced"] = d.garden.isin(["III", "IV"]).astype(int)
d["bpm"] = d.blood / d.op_time
d["g1"] = d.hhs_1m - d.hhs_2w
d["g2"] = d.hhs_3m - d.hhs_1m
d["g3"] = d.hhs_6m - d.hhs_3m
d["occ3"] = d.occupation.replace({"Employed": "Working (labourer/employed)", "Labourer": "Working (labourer/employed)"})
for col in ["female", "high_activity", "any_comorb", "htn", "dm", "intact", "unaided", "low_ses", "left", "ga", "fall"]:
    d[col + "_i"] = d[col].astype(int)
T, H = d[d.group == "THA"], d[d.group == "HA"]

# --------------------------------------------------------------------------------------------
# Output machinery
# --------------------------------------------------------------------------------------------
rows = {}       # question -> list of table rows
notes = {}      # question -> list of note strings
KEY = {}        # question -> (key label, estimate text, p)
NPRIM = [0]
NP = [0]
HEAD = "| Test | n | Estimate (95% CI) | p | Plain reading |\n|---|---|---|---|---|"


def fp(p):
    return "NA" if p is None else ("<0.001" if p < 0.001 else f"{p:.3f}")


def fpe(p):
    return "<0.001" if p < 0.001 else f"={p:.3f}"


def est(b, lo, hi, dp=2):
    return f"{b:+.{dp}f} ({lo:+.{dp}f} to {hi:+.{dp}f})"


def reading(p, dirtxt, small=False):
    if small:
        return "Cell n < 5: too small to interpret"
    if p is None:
        return "Descriptive only"
    if p < 0.05:
        return f"Nominal signal, {dirtxt}; exploratory and uncorrected"
    if p < 0.15:
        return f"Weak hint ({dirtxt}); compatible with no effect"
    return "No clear evidence of an effect; CI wide"


def add(q, test, n, estimate, p, dirtxt="", prim=False, small=False, text=None, keylabel=None):
    rows.setdefault(q, []).append(f"| {test} | {n} | {estimate} | {fp(p)} | {text or reading(p, dirtxt, small)} |")
    if p is not None and not small:
        NP[0] += 1
    if prim:
        NPRIM[0] += 1
        KEY[q] = (keylabel or test, estimate, p, small)


def note(q, s):
    notes.setdefault(q, []).append(s)


def desc(x):
    x = np.asarray(x, float)
    if len(x) < 2:
        return "n<2 suppressed"
    if len(x) < 5:
        return f"{x.mean():.1f} (SD withheld, n<5)"
    return f"{x.mean():.1f} ({x.std(ddof=1):.1f})"


def welch(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    va, vb = a.var(ddof=1) / len(a), b.var(ddof=1) / len(b)
    se = np.sqrt(va + vb)
    df = (va + vb) ** 2 / (va ** 2 / (len(a) - 1) + vb ** 2 / (len(b) - 1))
    diff = a.mean() - b.mean()
    tq = stats.t.ppf(0.975, df)
    return diff, diff - tq * se, diff + tq * se, stats.ttest_ind(a, b, equal_var=False).pvalue, \
        stats.mannwhitneyu(a, b, alternative="two-sided").pvalue


def cmp2(q, test, a, b, na_, nb_, dp=2, dirtxt="", prim=False, unit="", keylabel=None):
    """Two-group comparison a - b (Welch + Mann-Whitney). a, b: arrays."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    n = f"{len(a)} / {len(b)}"
    if min(len(a), len(b)) < 2:
        add(q, test, n, "not estimable", None, small=True)
        return
    if min(len(a), len(b)) < 5:
        mw = stats.mannwhitneyu(a, b, alternative="two-sided").pvalue
        add(q, test, n, f"{a.mean() - b.mean():+.{dp}f} (CI withheld, n<5); MWU p{fpe(mw)}", mw,
            prim=prim, small=True, keylabel=keylabel)
        return
    diff, lo, hi, p, mw = welch(a, b)
    add(q, test, n, f"{est(diff, lo, hi, dp)}{unit}; means {desc(a)} vs {desc(b)}; MWU p{fpe(mw)}", p,
        dirtxt=dirtxt or (f"higher in {na_}" if diff > 0 else f"higher in {nb_}"), prim=prim, keylabel=keylabel)


def ols_terms(q, label, formula, data, terms, dirtxts=None, dp=2, prim_term=None, nstr=None, unit="",
              keylabel=None):
    m = smf.ols(formula, data=data).fit(cov_type="HC3", use_t=True)
    ci = m.conf_int()
    for t in terms:
        b = m.params[t]
        dtxt = (dirtxts or {}).get(t, f"{'positive' if b > 0 else 'negative'} direction")
        add(q, f"{label}: `{t}`", nstr or str(int(m.nobs)), est(b, ci.loc[t, 0], ci.loc[t, 1], dp) + unit,
            m.pvalues[t], dirtxt=dtxt, prim=(t == prim_term), keylabel=keylabel)
    return m


def joint(m, terms):
    if len(terms) == 1:
        return float(m.pvalues[terms[0]])
    return float(m.wald_test(", ".join(f"{t} = 0" for t in terms), scalar=True, use_f=True).pvalue)


def corr(x, y, kind):
    x, y = np.asarray(x, float), np.asarray(y, float)
    r, p = (stats.pearsonr(x, y) if kind == "pearson" else stats.spearmanr(x, y))
    n = len(x)
    se = (1.0 if kind == "pearson" else 1.06) / np.sqrt(n - 3)
    z = np.arctanh(r)
    return float(r), float(np.tanh(z - 1.96 * se)), float(np.tanh(z + 1.96 * se)), float(p)


def corr_rows(q, name, x, y, sub_groups=True, prim_first=False, kinds=("spearman",), keylabel=None):
    first = True
    for lab, dd in ([("pooled", d)] + ([("THA", T), ("HA", H)] if sub_groups else [])):
        for k in kinds:
            r, lo, hi, p = corr(dd[x], dd[y], k)
            add(q, f"{name}, {k} ({lab})", str(len(dd)), est(r, lo, hi, 2).replace("+", ""), p,
                dirtxt="positive" if r > 0 else "negative", prim=(prim_first and first and lab == "pooled"),
                keylabel=keylabel)
            first = False


def fisher_or(q, test, a, b, labs, prim=False, keylabel=None):
    """a,b boolean arrays for exposure groups 1 and 2; outcome = True. Exact (conditional) OR and Fisher p."""
    x1, n1, x2, n2 = int(a.sum()), len(a), int(b.sum()), len(b)
    tab = [[x1, n1 - x1], [x2, n2 - x2]]
    p = stats.fisher_exact(tab).pvalue
    small = min(n1, n2) < 5
    try:
        r = stats.contingency.odds_ratio(tab, kind="conditional")
        ci = r.confidence_interval(0.95)
        e = (f"OR {r.statistic:.2f} ({ci.low:.2f} to {ci.high:.2f}); {x1}/{n1} vs {x2}/{n2}" if np.isfinite(r.statistic)
             else f"OR undefined (zero cell; exact lower bound {ci.low:.2f}); {x1}/{n1} vs {x2}/{n2}")
    except Exception:
        e = f"OR not estimable; {x1}/{n1} vs {x2}/{n2}"
    add(q, test, f"{n1} / {n2}", e, p, dirtxt=f"more frequent in {labs[0]}" if x1 / n1 > x2 / n2 else f"more frequent in {labs[1]}",
        prim=prim, small=small, keylabel=keylabel)


def ffh_p(a, b):
    col = [x + y for x, y in zip(a, b)]
    n1 = sum(a)
    denom = comb(sum(col), n1)
    probs = {}
    for row in product(*[range(c_ + 1) for c_ in col[:-1]]):
        last = n1 - sum(row)
        if 0 <= last <= col[-1]:
            row = row + (last,)
            pr = 1.0
            for x, c_ in zip(row, col):
                pr *= comb(c_, x)
            probs[row] = pr / denom
    obs = probs[tuple(a)]
    return sum(pr for pr in probs.values() if pr <= obs * (1 + 1e-9))


def auc(score, y):
    s1, s0 = score[y == 1], score[y == 0]
    a = stats.mannwhitneyu(s1, s0).statistic / (len(s1) * len(s0))
    n1, n0 = len(s1), len(s0)
    q1, q2 = a / (2 - a), 2 * a * a / (1 + a)
    se = np.sqrt((a * (1 - a) + (n1 - 1) * (q1 - a * a) + (n0 - 1) * (q2 - a * a)) / (n1 * n0))
    return a, a - 1.96 * se, a + 1.96 * se


def firth_logit(X, y, names):
    X = np.asarray(X, float)
    y = np.asarray(y, float)
    b = np.zeros(X.shape[1])
    for _ in range(200):
        p = expit(X @ b)
        W = p * (1 - p)
        I = X.T @ (X * W[:, None])
        Iinv = np.linalg.inv(I)
        h = np.einsum("ij,jk,ik->i", X * np.sqrt(W)[:, None], Iinv, X * np.sqrt(W)[:, None])
        U = X.T @ (y - p + h * (0.5 - p))
        step = Iinv @ U
        mx = np.abs(step).max()
        if mx > 1:
            step *= 1 / mx
        b = b + step
        if np.abs(step).max() < 1e-9:
            break
    p = expit(X @ b)
    W = p * (1 - p)
    cov = np.linalg.inv(X.T @ (X * W[:, None]))
    se = np.sqrt(np.diag(cov))
    z = b / se
    return b, se, 2 * stats.norm.sf(np.abs(z)), expit(X @ b)


# --------------------------------------------------------------------------------------------
# Sanity check against the published analysis
# --------------------------------------------------------------------------------------------
def chk(name, got, want, tol):
    ok = abs(got - want) <= tol
    return ok, f"| {name} | {got:.2f} | {want} | {'OK' if ok else 'MISMATCH'} |"


checks = [
    chk("HHS 6 mo THA mean", T.hhs_6m.mean(), 82.5, 0.05), chk("HHS 6 mo THA SD", T.hhs_6m.std(ddof=1), 1.7, 0.05),
    chk("HHS 6 mo HA mean", H.hhs_6m.mean(), 78.6, 0.05), chk("HHS 6 mo HA SD", H.hhs_6m.std(ddof=1), 2.6, 0.05),
    chk("Operative time THA", T.op_time.mean(), 81.4, 0.05), chk("Operative time HA", H.op_time.mean(), 68.6, 0.05),
    chk("Blood loss THA", T.blood.mean(), 374, 0.6), chk("Blood loss HA", H.blood.mean(), 300, 0.6),
    chk("Comorbidity THA (n)", T.any_comorb.sum(), 8, 0), chk("Comorbidity HA (n)", H.any_comorb.sum(), 16, 0),
    chk("High activity THA (n)", T.high_activity.sum(), 15, 0), chk("High activity HA (n)", H.high_activity.sum(), 8, 0),
    chk("Intact cognition THA (n)", T.intact.sum(), 20, 0), chk("Intact cognition HA (n)", H.intact.sum(), 15, 0),
]
SANITY_OK = all(k for k, _ in checks)
sanity_md = ["| Quantity | Reproduced | Published | Status |", "|---|---|---|---|"] + [s for _, s in checks]
print("\n".join(sanity_md))
if not SANITY_OK:
    raise SystemExit("Sanity check failed: fix coding before continuing.")

# --------------------------------------------------------------------------------------------
# A. Determinants of receiving THA
# --------------------------------------------------------------------------------------------
q = "A"
preds = ["any_comorb_i", "high_activity_i", "intact_i", "age", "female_i"]
pn = {"any_comorb_i": "Any comorbidity", "high_activity_i": "High pre-injury activity",
      "intact_i": "Intact cognition", "age": "Age (per year)", "female_i": "Female sex"}
X = sm.add_constant(d[preds].astype(float))
y = d.tha.values
sep = False
try:
    lg = sm.Logit(y, X).fit(disp=0, maxiter=200)
    sep = (np.abs(lg.params[preds]) > 8).any() or (lg.bse[preds] > 5).any() or not lg.mle_retvals["converged"]
except Exception:
    sep = True
if not sep:
    ci = lg.conf_int()
    for t in preds:
        add(q, f"Multivariable logistic (plain): {pn[t]}", "42", f"OR {np.exp(lg.params[t]):.2f} ({np.exp(ci.loc[t, 0]):.2f} to {np.exp(ci.loc[t, 1]):.2f})",
            lg.pvalues[t], dirtxt="higher odds of THA" if lg.params[t] > 0 else "lower odds of THA",
            prim=(t == "any_comorb_i"), keylabel="Comorbidity -> receiving THA (adjusted OR)")
    a_, alo, ahi = auc(lg.predict(X).values, y)
    add(q, "Plain logistic c-statistic (apparent)", "42", f"{a_:.2f} ({alo:.2f} to {ahi:.2f})", None,
        text="Apparent discrimination, not optimism-corrected")
else:
    note(q, "Plain logistic showed separation or non-convergence; Firth fit reported instead.")
b_, se_, p_, ph_ = firth_logit(X.values, y, ["const"] + preds)
for i, t in enumerate(preds, start=1):
    add(q, f"Multivariable logistic (Firth, sensitivity): {pn[t]}", "42",
        f"OR {np.exp(b_[i]):.2f} ({np.exp(b_[i] - 1.96 * se_[i]):.2f} to {np.exp(b_[i] + 1.96 * se_[i]):.2f})", p_[i],
        dirtxt="higher odds of THA" if b_[i] > 0 else "lower odds of THA", prim=(sep and t == "any_comorb_i"),
        keylabel="Comorbidity -> receiving THA (adjusted OR)")
a2, alo2, ahi2 = auc(ph_, y)
add(q, "Firth c-statistic (apparent)", "42", f"{a2:.2f} ({alo2:.2f} to {ahi2:.2f})", None,
    text="Apparent discrimination, not optimism-corrected")
for t in preds:
    col = d[t.replace("_i", "")] if t.endswith("_i") else None
    if col is not None:
        fisher_or(q, f"Univariable exact: {pn[t]} (THA vs HA)", col[d.group == "THA"].values, col[d.group == "HA"].values, ("THA", "HA"))
fisher_or(q, "Univariable exact: walking without support before injury", T.unaided.values, H.unaided.values, ("THA", "HA"))
tab = pd.crosstab(d.occupation, d.group).reindex(columns=["THA", "HA"]).fillna(0).astype(int)
pocc = ffh_p(tab["THA"].tolist(), tab["HA"].tolist())
add(q, "Occupation vs group (Fisher-Freeman-Halton exact)", "21 / 21",
    "; ".join(f"{k}: {v['THA']}/{v['HA']}" for k, v in tab.iterrows()) + " (THA/HA)", pocc, dirtxt="occupation mix differs")
note(q, "Events per variable is about 4 (21 THA, 5 predictors); expect unstable ORs. Comorbidity, activity and cognition are strongly "
        "correlated with one another and with surgeon choice, so the model describes allocation, not causes. Cell n < 5 in occupation (Employed n = 1).")

# --------------------------------------------------------------------------------------------
# B. Age modification of THA-HA difference in 6-month HHS
# --------------------------------------------------------------------------------------------
q = "B"
for lab, mask in [("55-64", d.age < 65), ("65-70", d.age >= 65)]:
    a, b = d[mask & (d.group == "THA")].hhs_6m, d[mask & (d.group == "HA")].hhs_6m
    cmp2(q, f"THA - HA six-month HHS within age {lab}", a, b, "THA", "HA", dp=1)
m = smf.ols("hhs_6m ~ tha * old", data=d).fit(cov_type="HC3", use_t=True)
ci = m.conf_int()
add(q, "Interaction group x age band (>=65), OLS HC3", "42", est(m.params["tha:old"], ci.loc["tha:old", 0], ci.loc["tha:old", 1]), m.pvalues["tha:old"],
    dirtxt="age modifies the difference", prim=True, keylabel="Age band x group interaction on 6-month HHS")
m = smf.ols("hhs_6m ~ tha * age_c", data=d).fit(cov_type="HC3", use_t=True)
ci = m.conf_int()
add(q, "Interaction group x age (per year, centred), OLS HC3", "42", est(m.params["tha:age_c"], ci.loc["tha:age_c", 0], ci.loc["tha:age_c", 1]),
    m.pvalues["tha:age_c"], dirtxt="age modifies the difference")
add(q, "Age main effect on HHS in HA (slope per year)", "21", est(m.params["age_c"], ci.loc["age_c", 0], ci.loc["age_c", 1]) + " (at THA = 0)", m.pvalues["age_c"], dirtxt="older age lower HHS in HA" if m.params["age_c"] < 0 else "older age higher HHS in HA")
note(q, "Age-band cells by group: " + ", ".join(f"{g} {lab} n={int(((d.group == g) & mk).sum())}" for g in ["THA", "HA"] for lab, mk in [("55-64", d.age < 65), ("65-70", d.age >= 65)]) + ".")

# --------------------------------------------------------------------------------------------
# C. Sex
# --------------------------------------------------------------------------------------------
q = "C"
for g, dd in [("THA", T), ("HA", H)]:
    for col, lab, dp in [("hhs_6m", "six-month HHS", 1), ("op_time", "operative time (min)", 1), ("blood", "blood loss (mL)", 0)]:
        cmp2(q, f"Female - male {lab}, within {g}", dd[dd.female][col], dd[~dd.female][col], "women", "men", dp=dp,
             prim=(g == "HA" and col == "hhs_6m") and False)
m = smf.ols("hhs_6m ~ tha * female_i", data=d).fit(cov_type="HC3", use_t=True)
ci = m.conf_int()
add(q, "Interaction group x female sex on six-month HHS, OLS HC3", "42", est(m.params["tha:female_i"], ci.loc["tha:female_i", 0], ci.loc["tha:female_i", 1]),
    m.pvalues["tha:female_i"], dirtxt="sex modifies the difference", prim=True, keylabel="Sex x group interaction on 6-month HHS")
cell = d.groupby(["group", "female"]).size()
note(q, "Cells: " + ", ".join(f"{g} {'F' if f else 'M'} n={v}" for (g, f), v in cell.items()) + ".")

# --------------------------------------------------------------------------------------------
# D. BMI
# --------------------------------------------------------------------------------------------
q = "D"
corr_rows(q, "BMI vs operative time", "bmi", "op_time", prim_first=True, keylabel="BMI vs operative time (Spearman, pooled)")
corr_rows(q, "BMI vs blood loss", "bmi", "blood")
for out, lab, dp in [("op_time", "operative time (min per kg/m2)", 2), ("blood", "blood loss (mL per kg/m2)", 1)]:
    ols_terms(q, f"OLS {lab} ~ BMI + group", f"{out} ~ bmi + tha", d, ["bmi"], dp=dp)
for out, lab, dp in [("op_time", "operative time (min)", 1), ("blood", "blood loss (mL)", 0)]:
    cmp2(q, f"BMI>=25 minus <25, {lab}, pooled", d[d.bmi25 == 1][out], d[d.bmi25 == 0][out], "BMI>=25", "BMI<25", dp=dp)
    ols_terms(q, f"OLS {lab} ~ BMI>=25 + group", f"{out} ~ bmi25 + tha", d, ["bmi25"], dp=dp)
note(q, "BMI>=25 cells: " + ", ".join(f"{g} {int(((d.group == g) & (d.bmi25 == 1)).sum())}/{int((d.group == g).sum())}" for g in ["THA", "HA"]) + " (n with BMI>=25 / group size).")

# --------------------------------------------------------------------------------------------
# E. Recovery trajectory
# --------------------------------------------------------------------------------------------
q = "E"
for lab, col in [("2 wk to 1 mo", "g1"), ("1 to 3 mo", "g2"), ("3 to 6 mo", "g3"), ("total 2 wk to 6 mo", "gain")]:
    add(q, f"Gain {lab}, mean (SD)", "21 / 21", f"THA {desc(T[col])}; HA {desc(H[col])}", None, text="Descriptive")
    cmp2(q, f"THA - HA gain {lab}", T[col], H[col], "THA", "HA", dp=2, prim=(col == "g3"), keylabel="Interval gain pattern (3-6 mo gain, THA - HA)")


def share(dd, col_cum):
    return dd[col_cum].mean() / dd["gain"].mean()


d["cum1"] = d.g1
d["cum3"] = d.g1 + d.g2
T, H = d[d.group == "THA"], d[d.group == "HA"]
shares = {}
for lab, col in [("by 1 month", "cum1"), ("by 3 months", "cum3")]:
    pt = {g: share(dd, col) for g, dd in [("THA", T), ("HA", H)]}
    bt = {"THA": [], "HA": []}
    for g, dd in [("THA", T), ("HA", H)]:
        for _ in range(5000):
            s = dd.sample(len(dd), replace=True, random_state=int(rng.integers(1 << 31)))
            bt[g].append(share(s, col))
    for g in ["THA", "HA"]:
        lo, hi = np.percentile(bt[g], [2.5, 97.5])
        add(q, f"Share of total gain achieved {lab}, {g} (ratio of means, bootstrap CI)", "21", f"{100 * pt[g]:.0f}% ({100 * lo:.0f}% to {100 * hi:.0f}%)", None, text="Descriptive")
    diffb = np.array(bt["THA"]) - np.array(bt["HA"])
    lo, hi = np.percentile(diffb, [2.5, 97.5])
    pb = min(1.0, 2 * min((diffb <= 0).mean(), (diffb >= 0).mean()))
    add(q, f"Difference in share {lab}, THA - HA (bootstrap)", "21 / 21", f"{100 * (pt['THA'] - pt['HA']):+.0f} pts ({100 * lo:+.0f} to {100 * hi:+.0f})",
        max(pb, 1 / 5000), dirtxt="front-loaded recovery differs", prim=(lab == "by 1 month"), keylabel="Share of 2-wk-to-6-mo gain achieved by 1 month (THA - HA)")
long = d.reset_index().melt(id_vars=["index", "tha"], value_vars=["hhs_2w", "hhs_1m", "hhs_3m", "hhs_6m"], var_name="visit", value_name="hhs")
m1 = smf.mixedlm("hhs ~ tha * C(visit)", long, groups=long["index"]).fit(reml=False)
m0 = smf.mixedlm("hhs ~ tha + C(visit)", long, groups=long["index"]).fit(reml=False)
lr = 2 * (m1.llf - m0.llf)
add(q, "Group x visit interaction, mixed model likelihood-ratio test (df 3)", "42 patients x 4 visits", f"chi2 = {lr:.1f}", float(stats.chi2.sf(lr, 3)),
    dirtxt="trajectory shapes differ", prim=True, keylabel="Group x visit trajectory difference (LRT)")
note(q, "Gain shares are ratios of group mean gains; a patient-level share is unstable when a patient's total gain is small. Bootstrap (5000 resamples within group, fixed seed); the p value is the two-sided bootstrap proportion.")

# --------------------------------------------------------------------------------------------
# F. Limb-length discrepancy
# --------------------------------------------------------------------------------------------
q = "F"
cmp2(q, "Six-month HHS, discrepancy minus none, pooled", d[d.lld_any == 1].hhs_6m, d[d.lld_any == 0].hhs_6m, "discrepancy", "none", dp=1,
     prim=False)
m = ols_terms(q, "OLS six-month HHS ~ discrepancy + group", "hhs_6m ~ lld_any + tha", d, ["lld_any"], dp=1, prim_term="lld_any",
              keylabel="Limb-length discrepancy -> 6-month HHS (adjusted)")
for g, dd in [("THA", T), ("HA", H)]:
    add(q, f"Within {g}: n with discrepancy / without", f"{int((dd.lld_cm > 0).sum())} / {int((dd.lld_cm == 0).sum())}",
        f"discrepancy mean HHS {desc(dd[dd.lld_cm > 0].hhs_6m)}; none {desc(dd[dd.lld_cm == 0].hhs_6m)}", None, small=(dd.lld_cm > 0).sum() < 5)
note(q, "The coding takes the first number of the discrepancy text, so direction (lengthening vs shortening) is not distinguished; only 'any recorded discrepancy' is tested. Four of five are in HA, so the pooled and group-adjusted contrasts are nearly confounded with group.")

# --------------------------------------------------------------------------------------------
# G. Comorbidity burden
# --------------------------------------------------------------------------------------------
q = "G"
cc = pd.crosstab(d.comorb_cat, d.group).reindex(index=["0", "1", "2+"], columns=["THA", "HA"]).fillna(0).astype(int)
note(q, "Comorbidity count cells (THA/HA): " + ", ".join(f"{k}: {v['THA']}/{v['HA']}" for k, v in cc.iterrows()) + ". Hypertension " +
     f"{int(T.htn.sum())}/{int(H.htn.sum())}, diabetes {int(T.dm.sum())}/{int(H.dm.sum())}.")
d["c1"] = (d.comorb_cat == "1").astype(int)
d["c2"] = (d.comorb_cat == "2+").astype(int)
for out, lab, dp in [("blood", "blood loss (mL)", 0), ("op_time", "operative time (min)", 1), ("hhs_6m", "six-month HHS", 1)]:
    m = ols_terms(q, f"{lab} ~ comorbidity count (ref 0) + group", f"{out} ~ c1 + c2 + tha", d, ["c1", "c2"], dp=dp,
                  dirtxts={"c1": "1 condition vs none", "c2": "2+ conditions vs none"})
    add(q, f"{lab}: joint test of comorbidity count (2 df)", "42", f"F test, HC3; 2+ vs none {est(m.params['c2'], m.conf_int().loc['c2', 0], m.conf_int().loc['c2', 1], 1)}", joint(m, ["c1", "c2"]), dirtxt="count matters",
        prim=(out == "op_time"), keylabel="Comorbidity count -> operative time (adjusted joint F test)")
    ols_terms(q, f"{lab} ~ any comorbidity + group", f"{out} ~ any_comorb_i + tha", d, ["any_comorb_i"], dp=dp,
              prim_term=None)
    ols_terms(q, f"{lab} ~ hypertension + group", f"{out} ~ htn_i + tha", d, ["htn_i"], dp=dp)
    ols_terms(q, f"{lab} ~ diabetes + group", f"{out} ~ dm_i + tha", d, ["dm_i"], dp=dp)
for g, dd in [("THA", T), ("HA", H)]:
    cmp2(q, f"Any minus no comorbidity, operative time (min), within {g}", dd[dd.any_comorb].op_time, dd[~dd.any_comorb].op_time, "comorbid", "none", dp=1)
    cmp2(q, f"Any minus no comorbidity, blood loss (mL), within {g}", dd[dd.any_comorb].blood, dd[~dd.any_comorb].blood, "comorbid", "none", dp=0)
note(q, "The 2+ conditions cell holds a single THA patient, so the adjusted count effect on operative time rests almost entirely on HA patients; the direction (more comorbid, shorter operation) is clinically counter-intuitive and may reflect selection of lighter procedures or timing, not physiology.")
note(q, "Comorbidity is strongly imbalanced between groups (more in HA), so group adjustment with 42 patients is fragile. Cells with n < 5 should not be read individually.")

# --------------------------------------------------------------------------------------------
# H. Cognition within HA
# --------------------------------------------------------------------------------------------
q = "H"
hi_ = H[H.intact]
hn = H[~H.intact]
cmp2(q, "Six-month HHS, intact minus impaired cognition, within HA", hi_.hhs_6m, hn.hhs_6m, "intact", "impaired", dp=1, prim=True,
     keylabel="Cognition -> 6-month HHS within HA")
fisher_or(q, "Katz A at six months, intact vs impaired, within HA", hi_.katz.eq("A").values, hn.katz.eq("A").values, ("intact", "impaired"))
add(q, "Katz B count within HA by cognition (intact / impaired)", f"{len(hi_)} / {len(hn)}", f"{int(hi_.katz.eq('B').sum())} / {int(hn.katz.eq('B').sum())}", None, text="Counts only")
note(q, "Impaired = mild plus moderate SPMSQ impairment. Only HA has impaired patients in meaningful number (THA impaired n = " + str(int((~T.intact).sum())) + ").")

# --------------------------------------------------------------------------------------------
# I. HHS vs Katz
# --------------------------------------------------------------------------------------------
q = "I"
ka, kb = d[d.katz == "A"].hhs_6m, d[d.katz == "B"].hhs_6m
cmp2(q, "Six-month HHS, Katz A minus Katz B, pooled", ka, kb, "Katz A", "Katz B", dp=1, prim=True, keylabel="Katz A vs B -> 6-month HHS")
add(q, "Katz B count by group (THA / HA)", "21 / 21", f"{int((T.katz == 'B').sum())} / {int((H.katz == 'B').sum())}", None, text="Counts only")
note(q, "Only two patients are Katz B; the two measures cannot be cross-validated and SDs/CI are withheld by design (n < 5).")

# --------------------------------------------------------------------------------------------
# J. Two-week HHS as predictor of six-month HHS
# --------------------------------------------------------------------------------------------
q = "J"
corr_rows(q, "HHS 2 wk vs 6 mo", "hhs_2w", "hhs_6m", kinds=("pearson", "spearman"), prim_first=True, keylabel="2-week HHS vs 6-month HHS (Pearson, pooled)")
for lab, dd in [("pooled", d), ("THA", T), ("HA", H)]:
    m = smf.ols("hhs_6m ~ hhs_2w", data=dd).fit(cov_type="HC3", use_t=True)
    ci = m.conf_int()
    add(q, f"Slope of 6-mo HHS on 2-wk HHS, {lab}", str(len(dd)), est(m.params["hhs_2w"], ci.loc["hhs_2w", 0], ci.loc["hhs_2w", 1]) + f"; R2 = {m.rsquared:.2f}", m.pvalues["hhs_2w"],
        dirtxt="higher early score, higher late score" if m.params["hhs_2w"] > 0 else "inverse")
m = smf.ols("hhs_6m ~ hhs_2w + tha", data=d).fit(cov_type="HC3", use_t=True)
ci = m.conf_int()
add(q, "Slope of 6-mo HHS on 2-wk HHS, adjusted for group", "42", est(m.params["hhs_2w"], ci.loc["hhs_2w", 0], ci.loc["hhs_2w", 1]) + f"; R2 = {m.rsquared:.2f}", m.pvalues["hhs_2w"],
    dirtxt="2-week score adds information beyond group" if m.pvalues["hhs_2w"] < 0.05 else "no added value beyond group")
add(q, "SD of total gain (2 wk to 6 mo)", "42", f"pooled {d.gain.std(ddof=1):.2f}; THA {T.gain.std(ddof=1):.2f}; HA {H.gain.std(ddof=1):.2f}; pooled mean {d.gain.mean():.1f}", None, text="Descriptive")
vc = d.gain.value_counts().sort_index()
add(q, "Distribution of total gain, pooled (gain value: count)", "42", "; ".join(f"{k:g}: {v}" for k, v in vc.items()), None, text="Counts only")
note(q, "Six-month scores span a narrow band (SD about 2 within group), so low variance limits any correlation. Two-week and six-month scores are mechanically linked to the gain.")

# --------------------------------------------------------------------------------------------
# K. Socio-economic class and occupation vs HHS
# --------------------------------------------------------------------------------------------
q = "K"
add(q, "Low SES by group (THA / HA)", "21 / 21", f"{int(T.low_ses.sum())} / {int(H.low_ses.sum())}", None, text="Counts only")
cmp2(q, "Six-month HHS, low minus not-low SES, pooled", d[d.low_ses].hhs_6m, d[~d.low_ses].hhs_6m, "low SES", "not low", dp=1)
ols_terms(q, "OLS six-month HHS ~ low SES + group", "hhs_6m ~ low_ses_i + tha", d, ["low_ses_i"], dp=1, prim_term="low_ses_i", keylabel="Low SES -> 6-month HHS (adjusted)")
oc = d.occ3.value_counts()
d["occ_w"] = (d.occ3 == "Working (labourer/employed)").astype(int)
d["occ_h"] = (d.occ3 == "Housewife").astype(int)
m = ols_terms(q, "OLS six-month HHS ~ occupation (ref Retired) + group", "hhs_6m ~ occ_h + occ_w + tha", d, ["occ_h", "occ_w"], dp=1,
              dirtxts={"occ_h": "housewife vs retired", "occ_w": "working vs retired"})
add(q, "Occupation joint test (2 df)", "42", "F test, HC3", joint(m, ["occ_h", "occ_w"]), dirtxt="occupation matters")
note(q, "Occupation cells: " + ", ".join(f"{k} n={v}" for k, v in d.occupation.value_counts().items()) + ". Employed (n = 1) was merged with labourers (n = 6) for modelling; occupation is also nearly aliased with sex (housewife), and 36/42 are low SES so the not-low cell is small.")

# --------------------------------------------------------------------------------------------
# L. Fracture displacement
# --------------------------------------------------------------------------------------------
q = "L"
add(q, "Garden III-IV vs I-II by group (THA / HA)", "21 / 21", f"displaced {int(T.displaced.sum())} / {int(H.displaced.sum())}; undisplaced {int((1 - T.displaced).sum())} / {int((1 - H.displaced).sum())}", None, text="Counts only; undisplaced cells may be < 5")
for out, lab, dp in [("op_time", "operative time (min)", 1), ("blood", "blood loss (mL)", 0), ("hhs_6m", "six-month HHS", 1)]:
    cmp2(q, f"Displaced minus undisplaced {lab}, pooled", d[d.displaced == 1][out], d[d.displaced == 0][out], "displaced", "undisplaced", dp=dp)
    ols_terms(q, f"OLS {lab} ~ displaced + group", f"{out} ~ displaced + tha", d, ["displaced"], dp=dp, prim_term="displaced" if out == "hhs_6m" else None,
              keylabel="Displacement (Garden III-IV) -> 6-month HHS (adjusted)")
note(q, "No Garden I patients are present; the undisplaced stratum is Garden II only (n = " + str(int((d.displaced == 0).sum())) + ").")

# --------------------------------------------------------------------------------------------
# M. Operative time vs blood loss
# --------------------------------------------------------------------------------------------
q = "M"
corr_rows(q, "Operative time vs blood loss", "op_time", "blood", kinds=("pearson", "spearman"), keylabel="Operative time vs blood loss (Pearson, pooled)")
m = ols_terms(q, "OLS blood loss ~ operative time + group", "blood ~ op_time + tha", d, ["op_time"], dp=2, unit=" mL/min", prim_term="op_time", keylabel="Operative time -> blood loss, per minute (adjusted for group)")
add(q, "Blood loss per minute, mean (SD)", "21 / 21", f"THA {desc(T.bpm)}; HA {desc(H.bpm)} mL/min", None, text="Descriptive")
cmp2(q, "THA - HA blood loss per minute", T.bpm, H.bpm, "THA", "HA", dp=2, unit=" mL/min")
note(q, "Pooled correlation is inflated by the group difference in both variables (THA is longer and bloodier); the within-group and group-adjusted rows are the ones to trust.")

# --------------------------------------------------------------------------------------------
# N. Other columns
# --------------------------------------------------------------------------------------------
q = "N"
for out, lab, dp in [("hhs_6m", "six-month HHS", 1), ("op_time", "operative time (min)", 1), ("blood", "blood loss (mL)", 0)]:
    cmp2(q, f"Left minus right side, {lab}, pooled", d[d.left][out], d[~d.left][out], "left", "right", dp=dp)
add(q, "Mode of injury (fall / RTA)", "42", f"{int(d.fall.sum())} / {int((~d.fall).sum())}", None, small=True, text="Too few to test (RTA n = 1)")
add(q, "Anaesthesia (GA by group THA / HA; remainder regional)", "21 / 21", f"{int(T.ga.sum())} / {int(H.ga.sum())} GA (total GA {int(d.ga.sum())})", None, small=True, text="Too few to test (GA n = 2)")
add(q, "Implant: unipolar hemiarthroplasty (n)", "21 HA", f"{int((H.implant == 'Unipolar').sum())}", None, small=True, text="Too few to test; published sensitivity analysis excludes it")
add(q, "Dislocation / infection (THA / HA events)", "21 / 21", f"dislocation {int(T.dislocation.sum())}/{int(H.dislocation.sum())}; infection {int(T.infection.sum())}/{int(H.infection.sum())}", None, small=True, text="Too few events to test")
ols_terms(q, "OLS six-month HHS ~ age (per year) + group", "hhs_6m ~ age + tha", d, ["age"], dp=2)
ols_terms(q, "OLS six-month HHS ~ BMI (per kg/m2) + group", "hhs_6m ~ bmi + tha", d, ["bmi"], dp=2)
ols_terms(q, "OLS six-month HHS ~ high activity + group", "hhs_6m ~ high_activity_i + tha", d, ["high_activity_i"], dp=1)
ols_terms(q, "OLS six-month HHS ~ any comorbidity + group", "hhs_6m ~ any_comorb_i + tha", d, ["any_comorb_i"], dp=1)
ols_terms(q, "OLS six-month HHS ~ walking unaided + group", "hhs_6m ~ unaided_i + tha", d, ["unaided_i"], dp=1)

# --------------------------------------------------------------------------------------------
# Compose markdown
# --------------------------------------------------------------------------------------------
TITLES = {
    "A": "A. What drove the choice of operation?",
    "B": "B. Does age modify the THA-HA difference in six-month HHS?",
    "C": "C. Sex: outcomes within group and sex x group interaction",
    "D": "D. BMI, operative time and blood loss",
    "E": "E. Recovery trajectory",
    "F": "F. Limb-length discrepancy and six-month HHS",
    "G": "G. Comorbidity burden",
    "H": "H. Cognition within the HA group",
    "I": "I. Agreement of HHS and Katz ADL",
    "J": "J. Does the two-week HHS predict the six-month HHS?",
    "K": "K. Socio-economic class and occupation",
    "L": "L. Fracture displacement",
    "M": "M. Operative time vs blood loss",
    "N": "N. Other columns and extra clinically sensible screens",
}
UNTESTABLE = {"I"}
CAVEAT = {
    "A": "Few events per variable; predictors collinear; describes allocation, not causes",
    "B": "Cells of 4-14 patients; interaction tests have very low power",
    "C": "Small sex-by-group cells; interaction CI wide",
    "D": "Direction is counter-intuitive (higher BMI, shorter operation); modest n",
    "E": "Ratio of means is unstable and ceiling-bound; same data as published trajectory model",
    "F": "n = 5 (4 in HA); direction not coded; nearly confounded with group",
    "G": "2+ cell has 1 THA; counter-intuitive direction; adjustment fragile",
    "H": "Impaired n = 6, HA only; one group",
    "I": "Katz B n = 2; cannot be tested",
    "J": "Narrow score range; correlation partly mechanical with gain",
    "K": "Not-low SES n = 6; occupation aliased with sex",
    "L": "No Garden I; undisplaced = Garden II, n = 5",
    "M": "Mechanical link (longer surgery, more bleeding); group-adjusted slope shown",
    "N": "Best of ~5 extras chosen by smallest p (selection bias); side/injury/anaesthesia untestable",
}

def signal(qq):
    lab, e, p, small = KEY[qq]
    if qq in UNTESTABLE or small or p is None:
        return "untestable"
    return "yes" if p < 0.05 else ("weak" if p < 0.15 else "none")

# headline row for N: pick smallest p among non-small rows (age, BMI, activity, comorb, walking, side)
npv = []
for r in rows["N"]:
    cells = [x.strip() for x in r.strip("|").split("|")]
    try:
        pv = float(cells[3].replace("<", ""))
    except ValueError:
        continue
    if "Too few" not in cells[4]:
        npv.append((pv, cells[0], cells[2]))
npv.sort()
KEY["N"] = (f"Best of N extras: {npv[0][1]}", npv[0][2], npv[0][0], False)

out = ["# Exploratory alternative research questions (THA vs HA, femoral neck fracture, n = 42)\n",
       f"> **Multiplicity warning.** About 40 comparisons were screened without any correction for multiplicity "
       f"(the tables print {NP[0]} p values in all because pooled, within-group, adjusted and rank-based variants overlap; {NPRIM[0]} are headline comparisons used in the summary). "
       "At alpha 0.05 about two nominal p < 0.05 are expected by chance among 40 independent tests, and more among the overlapping rows printed here, so any single p < 0.05 below is hypothesis-generating, not evidence. "
       "Null results are reported in full. Sample is 21 THA versus 21 HA, age 55-70, non-randomised, with strong baseline imbalance "
       "(comorbidity, activity, cognition), so adjusted contrasts are fragile.\n",
       "Methods: Welch t test (with Mann-Whitney p shown in the estimate cell) for two-group comparisons; Fisher exact (conditional OR) and Fisher-Freeman-Halton for tables; "
       "OLS with HC3 standard errors and t-based inference for adjusted models; Spearman/Pearson with Fisher-z CIs (Spearman SE 1.06/sqrt(n-3)); Firth penalised logistic as sensitivity. "
       "Cells with n < 5 are flagged and given no SD or CI; cells with n < 2 are suppressed. Estimates are first-named group minus second-named unless stated. "
       "Only aggregate values appear. Coding is copied from `patient_level.py`.\n",
       "## Sanity check against the published analysis\n"] + sanity_md + ["\nAll quantities reproduce, so the coding matches the published analysis.\n"]
for qq in TITLES:
    out.append(f"## {TITLES[qq]}\n")
    out.append(HEAD)
    out += rows[qq]
    for s in notes.get(qq, []):
        out.append(f"\n- Note: {s}")
    out.append("")

order = sorted(TITLES, key=lambda k: (signal(k) == "untestable", 1 if KEY[k][2] is None else KEY[k][2]))
out += ["## Ranked summary\n", "| Rank | Question | Signal | Key number | p | Main caveat |", "|---|---|---|---|---|---|"]
for i, qq in enumerate(order, 1):
    lab, e, p, small = KEY[qq]
    out.append(f"| {i} | {TITLES[qq]} - {lab} | {signal(qq)} | {e.split(';')[0]} | {fp(p)} | {CAVEAT[qq]} |")
out.append("\nSignal rule: yes = headline p < 0.05, weak = 0.05 to 0.15, none = p >= 0.15, untestable = cell n < 5. "
           "A 'yes' here is nominal and uncorrected; with about 40 screened comparisons it should be treated as a lead to confirm, not a finding.")
open(os.path.join(HERE, "exploratory_questions.md"), "w").write("\n".join(out) + "\n")
print(f"headline comparisons {NPRIM[0]}, all p values {NP[0]}")
