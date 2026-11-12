"""Internal-consistency checks on the tables of PMC12316244 that need no random-number generator.

1. Table 8 credible intervals vs point estimates and standard errors, compared with Tables 1, 3,
   and 6.
2. Table 9 (hospital stay model comparison) vs Table 7 (lung cancer model comparison).
3. Table 5 LOOIC vs -2 * elpd_LOO and decimal-separator formatting in the Normal benchmark rows
   added during peer review.

Run:  python checks.py
"""

import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
t8_rows = list(csv.DictReader(open(HERE / "table8.csv", encoding="utf-8")))

# Published values from Tables 1, 3, and 6 (comma decimals converted to points)
TABLES_1_3_6 = {
    "Table 1 (simulation, Student-t)": [
        ("10% Intercept", 1.189, 0.099, 0.988, 1.379),
        ("10% x1",        2.019, 0.140, 1.756, 2.299),
        ("10% x2",       -1.110, 0.148,-1.409,-0.806),
        ("20% Intercept", 0.933, 0.114, 0.709, 1.163),
        ("20% x1",        1.847, 0.137, 1.586, 2.126),
        ("20% x2",       -0.984, 0.151,-1.271,-0.685),
        ("40% Intercept", 1.086, 0.127, 0.835, 1.341),
        ("40% x1",        2.439, 0.179, 2.091, 2.813),
        ("40% x2",       -1.019, 0.176,-1.362,-0.676),
    ],
    "Table 3 (simulation, Cauchy)": [
        ("10% Intercept", 1.019, 0.116, 0.780, 1.239),
        ("10% x1",        2.183, 0.162, 1.874, 2.501),
        ("10% x2",       -1.196, 0.159,-1.498,-0.881),
        ("20% Intercept", 0.943, 0.128, 0.693, 1.190),
        ("20% x1",        1.892, 0.147, 1.603, 2.179),
        ("20% x2",       -1.008, 0.181,-1.369,-0.654),
        ("40% Intercept", 1.206, 0.155, 0.912, 1.520),
        ("40% x1",        1.741, 0.196, 1.373, 2.130),
        ("40% x2",       -1.259, 0.204,-1.672,-0.868),
    ],
    "Table 6 (lung cancer dataset)": [
        ("Student-t Intercept", 5.554, 0.544, 4.523, 6.653),
        ("Student-t age",       0.000, 0.008,-0.018, 0.015),
        ("Student-t sex",       0.470, 0.153, 0.172, 0.755),
        ("Student-t ph.ecog",  -0.449, 0.106,-0.672,-0.246),
        ("Cauchy Intercept",    4.946, 0.393, 4.188, 5.747),
        ("Cauchy age",          0.009, 0.006,-0.003, 0.020),
        ("Cauchy sex",          0.479, 0.117, 0.267, 0.713),
        ("Cauchy ph.ecog",     -0.424, 0.074,-0.579,-0.286),
    ],
}

print("1. Table 8 credible intervals vs point estimates and standard errors")
n_outside, n_inverted = 0, 0
t8_mid_diffs, t8_hw_diffs = [], []
for i, r in enumerate(t8_rows, 1):
    est, se = float(r["Estimate"]), float(r["Est_Error"])
    lo, hi = float(r["CI Lower"]), float(r["CI Upper"])
    inv = lo > hi
    inside = lo <= est <= hi
    n_inverted += int(inv)
    n_outside += int(not inside)
    mid = 0.5 * (lo + hi)
    hw = 0.5 * (hi - lo)
    t8_mid_diffs.append(abs(est - mid))
    t8_hw_diffs.append(abs(hw - 1.96 * se))
    flags = []
    if inv:
        flags.append("CI Lower > CI Upper")
    if not inside:
        flags.append("Estimate outside [CI Lower, CI Upper]")
    flag_str = "; ".join(flags) if flags else "Estimate inside CI"
    print(f"   Row {i:2d} ({r['Model']:<9} {r['Parameter']:<18}): "
          f"Estimate={est:6.3f}, Est_Error={se:5.3f}, CI=[{lo:6.3f}, {hi:6.3f}] -> {flag_str}")

print(f"\n   Table 8 summary (10 rows):")
print(f"     - Point estimate outside [CI Lower, CI Upper]: {n_outside} of 10 rows")
print(f"     - Inverted interval bounds (CI Lower > CI Upper): {n_inverted} of 10 rows "
      f"(rows 2 and 4)")
print(f"     - |Estimate - CI midpoint|: min {min(t8_mid_diffs):.3f}, max {max(t8_mid_diffs):.3f}")
print(f"     - |CI half-width - 1.96 * Est_Error|: min {min(t8_hw_diffs):.3f}, "
      f"max {max(t8_hw_diffs):.3f}")

other_mid_diffs, other_hw_diffs, other_n, other_in = [], [], 0, 0
for tname, rows in TABLES_1_3_6.items():
    for label, est, se, lo, hi in rows:
        other_n += 1
        other_in += int(lo <= est <= hi)
        other_mid_diffs.append(abs(est - 0.5 * (lo + hi)))
        other_hw_diffs.append(abs(0.5 * (hi - lo) - 1.96 * se))
print(f"\n   Comparison with Tables 1, 3, and 6 ({other_n} rows total):")
print(f"     - Point estimate inside [CI_Lower, CI_Upper]: {other_in} of {other_n} rows (0 inverted)")
print(f"     - |Estimate - CI midpoint|: min {min(other_mid_diffs):.3f}, "
      f"max {max(other_mid_diffs):.3f}")
print(f"     - |CI half-width - 1.96 * Est_Error|: min {min(other_hw_diffs):.3f}, "
      f"max {max(other_hw_diffs):.3f}")

print("\n2. Table 9 (hospital stay model comparison) vs Table 7 (lung cancer model comparison)")
TABLE7 = [
    ("Student-t", "-194,92", "396,17", "6,16", "-198,17", "6,25", "396,35"),
    ("Cauchy",    "-198,31", "401,28", "4,62", "-200,65", "4,63", "401,3"),
]
TABLE9 = [
    ("Student-t", "-194,92", "396,17", "6,16", "-198,17", "6,25", "396,35"),
    ("Cauchy",    "-198,31", "401,28", "4,62", "-200,65", "4,63", "401,3"),
]
same_cells = sum(a == b for r7, r9 in zip(TABLE7, TABLE9) for a, b in zip(r7[1:], r9[1:]))
print(f"   {same_cells} of 12 numeric cells in Table 9 are identical to Table 7:")
for r in TABLE9:
    print(f"     {r[0]:<9}: LPD={r[1]}, WAIC={r[2]}, pWAIC={r[3]}, "
          f"elpd_LOO={r[4]}, pLOO={r[5]}, LOOIC={r[6]}")

print("\n3. Table 5: LOOIC vs -2 * elpd_LOO (and decimal separator in the Normal rows)")
TABLE5 = [
    ("10%", "Student-t", -506.46, 1018.44, 5.36, -509.28, 5.42, 1018.56, "comma"),
    ("10%", "Cauchy",    -700.30, 1404.40, 3.80, -702.21, 3.81, 1404.42, "comma"),
    ("10%", "Normal",    -790.06, 1613.34, 5.45, -803.32, 5.61, 1645.81, "period in 4 cols"),
    ("20%", "Student-t", -449.73,  904.64, 5.05, -452.35, 5.08,  904.69, "comma"),
    ("20%", "Cauchy",    -594.85, 1194.07, 4.35, -597.04, 4.36, 1194.09, "comma"),
    ("20%", "Normal",    -668.41, 1345.67, 5.38, -685.31, 5.85, 1398.23, "period in 4 cols"),
    ("40%", "Student-t", -377.30,  759.71, 4.97, -379.89, 5.01,  759.78, "comma"),
    ("40%", "Cauchy",    -466.83,  937.89, 4.22, -468.95, 4.23,  937.90, "comma"),
    ("40%", "Normal",    -595.34, 1123.85, 5.08, -584.08, 5.92, 1105.37, "period in 4 cols"),
]
for cens, model, lpd, waic, pwaic, elpd_loo, ploo, looic, sep in TABLE5:
    expected_looic = -2.0 * elpd_loo
    diff = looic - expected_looic
    print(f"   {cens} {model:<9}: elpd_LOO={elpd_loo:7.2f}, -2*elpd_LOO={expected_looic:7.2f}, "
          f"published LOOIC={looic:7.2f} (diff={diff:+6.2f}; {sep})")
