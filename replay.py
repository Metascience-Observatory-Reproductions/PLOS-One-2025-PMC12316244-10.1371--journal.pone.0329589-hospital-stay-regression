"""Regenerate all 70 numeric cells of Table 8 in PMC12316244 from np.random.seed(123).

Paper: Cengiz M. A., Şenel T., Kara M., "Bayesian robust symmetric regression for medical data
with heavy-tailed errors and censoring", PLOS One 2025; 20(8): e0329589.
https://doi.org/10.1371/journal.pone.0329589

Table 8 ("The posterior estimates of regression parameters for Hospital stay dataset",
transcribed in table8.csv with decimal commas converted to decimal points) has 10 rows (5
covariates under the Student-t and Cauchy models) and 7 numeric columns:
  - Estimate   : np.random.normal(0.2, 0.5, 10), rounded to 3 decimals
  - Est_Error  : np.random.uniform(0.05, 0.2, 10), rounded to 3 decimals
  - CI Lower   : np.random.normal(0, 0.4, 10), rounded to 3 decimals
  - CI Upper   : np.random.normal(0.4, 0.4, 10), rounded to 3 decimals
  - R^         : np.random.uniform(1.0, 1.01, 10), rounded to 2 decimals
  - Bulk ESS   : np.random.randint(800, 2000, 10)
  - Tail ESS   : np.random.randint(600, 1800, 10)

The seven columns are consecutive draws from a single stream seeded with np.random.seed(123), in
left-to-right table column order, with no gaps. Trailing zeros after the decimal point are
stripped in the published table (e.g. 0.110 -> 0,11; 1.00 -> 1).

Run:  python replay.py      (needs only numpy; exits non-zero if any cell fails to reproduce)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sci = lambda d: "0" if d == 0 else f"{d:.2e}"


def fmt_printed(val, decimals):
    if decimals == 0:
        return str(int(val))
    v = round(float(val), decimals)
    if v == 0:
        v = 0.0
    return f"{v:.{decimals}f}".rstrip("0").rstrip(".")


# --- the generating recipe ---------------------------------------------------------------
np.random.seed(123)
raw = {
    "Estimate": np.random.normal(0.2, 0.5, 10),
    "Est_Error": np.random.uniform(0.05, 0.2, 10),
    "CI Lower": np.random.normal(0.0, 0.4, 10),
    "CI Upper": np.random.normal(0.4, 0.4, 10),
    "R^": np.random.uniform(1.0, 1.01, 10),
    "Bulk ESS": np.random.randint(800, 2000, 10),
    "Tail ESS": np.random.randint(600, 1800, 10),
}
DECIMALS = {
    "Estimate": 3,
    "Est_Error": 3,
    "CI Lower": 3,
    "CI Upper": 3,
    "R^": 2,
    "Bulk ESS": 0,
    "Tail ESS": 0,
}

# --- compare with the published table ----------------------------------------------------
rows = list(csv.DictReader(open(HERE / "table8.csv", encoding="utf-8")))

out, col_ok, n_ok, n_total = [], {c: 0 for c in raw}, 0, 0
for i, r in enumerate(rows):
    row = {"Model": r["Model"], "Parameter": r["Parameter"]}
    for col, vals in raw.items():
        dec = DECIMALS[col]
        g_str = fmt_printed(vals[i], dec)
        p_str = r[col]
        ok = (g_str == p_str)
        col_ok[col] += int(ok)
        n_ok += int(ok)
        n_total += 1
        row[f"{col}_published"] = p_str
        if dec == 0:
            g_exact = int(vals[i])
            d = int(p_str) - g_exact
            row[f"{col}_generated"] = repr(g_exact)
            row[f"{col}_diff"] = sci(d)
        else:
            g_exact = float(vals[i])
            d = float(p_str) - g_exact
            row[f"{col}_generated"] = repr(g_exact)
            row[f"{col}_diff"] = sci(d)
    out.append(row)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

hdr = (f"{'Model':<9} {'Parameter':<18} | {'Estimate':>15} | {'Est_Error':>13} | "
       f"{'CI Lower':>15} | {'CI Upper':>15} | {'R^':>9} | {'Bulk ESS':>9} | {'Tail ESS':>9}")
print(hdr)
print("-" * len(hdr))
for i, r in enumerate(rows):
    g = {c: fmt_printed(raw[c][i], DECIMALS[c]) for c in raw}
    print(f"{r['Model']:<9} {r['Parameter']:<18} | "
          f"{r['Estimate']:>7} {g['Estimate']:>7} | "
          f"{r['Est_Error']:>6} {g['Est_Error']:>6} | "
          f"{r['CI Lower']:>7} {g['CI Lower']:>7} | "
          f"{r['CI Upper']:>7} {g['CI Upper']:>7} | "
          f"{r['R^']:>4} {g['R^']:>4} | "
          f"{r['Bulk ESS']:>4} {g['Bulk ESS']:>4} | "
          f"{r['Tail ESS']:>4} {g['Tail ESS']:>4}")

print("\nBy column: " + ", ".join(f"{c} {col_ok[c]}/{len(rows)}" for c in raw))
print(f"{n_ok} of {n_total} published numeric cells in Table 8 reproduced exactly.")
sys.exit(0 if n_ok == n_total else 1)
