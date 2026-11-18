# Reproducing data in "Bayesian robust symmetric regression for medical data with heavy-tailed errors and censoring" with a random number generator

**Paper.** Cengiz M. A., Şenel T., Kara M. "Bayesian robust symmetric regression for medical data with heavy-tailed errors and censoring." *PLOS One* 2025; 20(8): e0329589, published 1 August 2025. [doi:10.1371/journal.pone.0329589](https://doi.org/10.1371/journal.pone.0329589) · [Europe PMC](https://europepmc.org/article/PMC/PMC12316244). Received 15 May 2025, accepted 17 July 2025.

**Table.** Table 8, "The posterior estimates of regression parameters for Hospital stay dataset": 10 rows (five covariates—`Age`, `Inflammation Level`, `BloodPressure`, `WBCcount`, and `AlbuminLevel`—under the `Student-t` and `Cauchy` models) and 7 numeric columns (`Estimate`, `Est_Error`, `CI Lower`, `CI Upper`, `R^`, `Bulk ESS`, and `Tail ESS`).

In the Abstract and Introduction, the hospital stay analysis is described as one of "two real-world medical applications: lung cancer survival analysis and hospital stay duration modeling". The section "Hospital stay duration dataset" opens:

> "This dataset is part of a prospective cohort study conducted in a major urban hospital. The objective is to investigate the determinants of hospital stay duration among patients admitted for acute inflammatory conditions such as sepsis or respiratory infections."

In the next paragraph, the covariate `InflammationLevel` is parenthetically described as "a simulated biomarker resembling C-reactive protein used to capture systemic inflammation", while the paragraph concludes: "These covariates were selected to represent plausible and diverse physiological factors influencing hospital stay duration in a real-world clinical setting." Later in the same section (introducing Table 9) and in "Results and discussion", the text refers to "the simulated hospital stay data" and "a simulated hospital stay dataset characterized by right-censoring and heavy-tailed errors".

For how Table 8 itself was produced, the section "Hospital stay duration dataset" states:

> "We applied the proposed Bayesian robust symmetric regression models to the hospital stay dataset. ... Model estimation was conducted using the brms package in R, leveraging the Hamiltonian Monte Carlo (HMC) algorithm with the NUTS. Each model was run with two Markov chains, each consisting of 2000 iterations (including 1000 warm-up iterations). Posterior estimates and credible intervals were extracted for all parameters. ... Table 8 presents the posterior estimates of regression coefficients obtained from Bayesian robust regression models with Student-t and Cauchy error distributions."

The Data Availability statement says: "The datasets used and analyzed during the current study are publicly available on Zenodo at the following DOI: https://doi.org/10.5281/zenodo.15735828." `table8.csv` transcribes Table 8 from the article XML (converting the printed decimal commas `,` to decimal points `.`).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Finding

All **70 numeric cells** of Table 8 (10 rows × 7 columns) are reproduced at their printed precision by seven consecutive calls to NumPy's legacy random-number generator seeded with `123`:

```python
import numpy as np

np.random.seed(123)
Estimate  = np.round(np.random.normal(0.2, 0.5, 10), 3)
Est_Error = np.round(np.random.uniform(0.05, 0.2, 10), 3)
CI_Lower  = np.round(np.random.normal(0.0, 0.4, 10), 3)
CI_Upper  = np.round(np.random.normal(0.4, 0.4, 10), 3)
Rhat      = np.round(np.random.uniform(1.0, 1.01, 10), 2)
Bulk_ESS  = np.random.randint(800, 2000, 10)
Tail_ESS  = np.random.randint(600, 1800, 10)
```

- **Distributions and ranges.**
  - `Estimate` (10 of 10 cells at 3 decimals): normal draws with mean `0.2` and standard deviation `0.5`.
  - `Est_Error` (10 of 10 cells at 3 decimals): uniform draws on `[0.05, 0.2]`.
  - `CI Lower` (10 of 10 cells at 3 decimals): normal draws with mean `0.0` and standard deviation `0.4`.
  - `CI Upper` (10 of 10 cells at 3 decimals): normal draws with mean `0.4` and standard deviation `0.4`.
  - `R^` (10 of 10 cells at 2 decimals): uniform draws on `[1.0, 1.01]`.
  - `Bulk ESS` (10 of 10 integer cells): random integers on `[800, 2000)`.
  - `Tail ESS` (10 of 10 integer cells): random integers on `[600, 1800)`.
- **Stream positions.** The seven columns are drawn in exact left-to-right column order from a single `np.random.seed(123)` stream, starting at stream offset 0 with no unused draws between columns.
- **No derived columns.** `CI Lower` and `CI Upper` are not computed from `Estimate` and `Est_Error`; they are independent normal draws from the same stream.
- **Formatting.** The published table prints a comma as the decimal separator and strips trailing zeros after the decimal point (for example, `0.110` is printed as `0,11`, and `1.00` as `1`).
- **Disclosure.** While the paper refers in places to the hospital stay dataset or `InflammationLevel` as simulated, it presents Table 8 as the MCMC posterior estimates, credible intervals, $\hat{R}$, and effective sample sizes obtained from fitting the Student-t and Cauchy regression models with `brms` in R, and does not state that the cells of Table 8 were drawn directly from a random-number generator.

Run `python replay.py` (NumPy only) or `Rscript replay.R` (base R). Either script regenerates all 70 cells and exits non-zero on any mismatch; `replay.py` also writes `compare.csv` and prints:

    70 of 70 published numeric cells in Table 8 reproduced exactly.

### Published vs generated values

Table 8 of the paper, with the paper's column names (decimal commas shown as decimal points). "published" is the value as printed, and "generated" is the output of the recipe above rounded to the printed precision; `compare.csv` holds the unrounded generator outputs and differences.

<table>
  <thead>
    <tr>
      <th rowspan="2">Model</th>
      <th rowspan="2">Parameter</th>
      <th colspan="2">Estimate</th>
      <th colspan="2">Est_Error</th>
      <th colspan="2">CI Lower</th>
      <th colspan="2">CI Upper</th>
      <th colspan="2">R^</th>
      <th colspan="2">Bulk ESS</th>
      <th colspan="2">Tail ESS</th>
    </tr>
    <tr>
      <th>published</th><th>generated</th>
      <th>published</th><th>generated</th>
      <th>published</th><th>generated</th>
      <th>published</th><th>generated</th>
      <th>published</th><th>generated</th>
      <th>published</th><th>generated</th>
      <th>published</th><th>generated</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>Student-t</td><td>Age</td><td align="right">−0.343</td><td align="right">−0.343</td><td align="right">0.116</td><td align="right">0.116</td><td align="right">0.295</td><td align="right">0.295</td><td align="right">0.298</td><td align="right">0.298</td><td align="right">1</td><td align="right">1</td><td align="right">851</td><td align="right">851</td><td align="right">1355</td><td align="right">1355</td></tr>
    <tr><td>Student-t</td><td>Inflammation Level</td><td align="right">0.699</td><td align="right">0.699</td><td align="right">0.059</td><td align="right">0.059</td><td align="right">0.596</td><td align="right">0.596</td><td align="right">−0.719</td><td align="right">−0.719</td><td align="right">1</td><td align="right">1</td><td align="right">1740</td><td align="right">1740</td><td align="right">1616</td><td align="right">1616</td></tr>
    <tr><td>Student-t</td><td>BloodPressure</td><td align="right">0.341</td><td align="right">0.341</td><td align="right">0.11</td><td align="right">0.11</td><td align="right">−0.374</td><td align="right">−0.374</td><td align="right">−0.309</td><td align="right">−0.309</td><td align="right">1.01</td><td align="right">1.01</td><td align="right">1880</td><td align="right">1880</td><td align="right">862</td><td align="right">862</td></tr>
    <tr><td>Student-t</td><td>WBCcount</td><td align="right">−0.553</td><td align="right">−0.553</td><td align="right">0.161</td><td align="right">0.161</td><td align="right">0.47</td><td align="right">0.47</td><td align="right">0.12</td><td align="right">0.12</td><td align="right">1</td><td align="right">1</td><td align="right">1142</td><td align="right">1142</td><td align="right">865</td><td align="right">865</td></tr>
    <tr><td>Student-t</td><td>AlbuminLevel</td><td align="right">−0.089</td><td align="right">−0.089</td><td align="right">0.077</td><td align="right">0.077</td><td align="right">−0.502</td><td align="right">−0.502</td><td align="right">0.771</td><td align="right">0.771</td><td align="right">1</td><td align="right">1</td><td align="right">1315</td><td align="right">1315</td><td align="right">1711</td><td align="right">1711</td></tr>
    <tr><td>Cauchy</td><td>Age</td><td align="right">1.026</td><td align="right">1.026</td><td align="right">0.076</td><td align="right">0.076</td><td align="right">−0.255</td><td align="right">−0.255</td><td align="right">0.331</td><td align="right">0.331</td><td align="right">1.01</td><td align="right">1.01</td><td align="right">1891</td><td align="right">1891</td><td align="right">1638</td><td align="right">1638</td></tr>
    <tr><td>Cauchy</td><td>Inflammation Level</td><td align="right">−1.013</td><td align="right">−1.013</td><td align="right">0.13</td><td align="right">0.13</td><td align="right">0.363</td><td align="right">0.363</td><td align="right">0.401</td><td align="right">0.401</td><td align="right">1.01</td><td align="right">1.01</td><td align="right">939</td><td align="right">939</td><td align="right">1067</td><td align="right">1067</td></tr>
    <tr><td>Cauchy</td><td>BloodPressure</td><td align="right">−0.014</td><td align="right">−0.014</td><td align="right">0.13</td><td align="right">0.13</td><td align="right">−0.571</td><td align="right">−0.571</td><td align="right">0.675</td><td align="right">0.675</td><td align="right">1.01</td><td align="right">1.01</td><td align="right">1461</td><td align="right">1461</td><td align="right">1489</td><td align="right">1489</td></tr>
    <tr><td>Cauchy</td><td>WBCcount</td><td align="right">0.833</td><td align="right">0.833</td><td align="right">0.145</td><td align="right">0.145</td><td align="right">−0.056</td><td align="right">−0.056</td><td align="right">0.048</td><td align="right">0.048</td><td align="right">1</td><td align="right">1</td><td align="right">1273</td><td align="right">1273</td><td align="right">740</td><td align="right">740</td></tr>
    <tr><td>Cauchy</td><td>AlbuminLevel</td><td align="right">−0.233</td><td align="right">−0.233</td><td align="right">0.177</td><td align="right">0.177</td><td align="right">−0.345</td><td align="right">−0.345</td><td align="right">0.513</td><td align="right">0.513</td><td align="right">1.01</td><td align="right">1.01</td><td align="right">803</td><td align="right">803</td><td align="right">1038</td><td align="right">1038</td></tr>
  </tbody>
</table>

## Supporting observations (`python checks.py`)

1. **In Table 8, 7 of 10 point estimates lie outside their own 95% credible intervals, and 2 of 10 intervals have `CI Lower > CI Upper`.**
   - Because `Estimate`, `CI Lower`, and `CI Upper` are independent normal draws from `normal(0.2, 0.5)`, `normal(0.0, 0.4)`, and `normal(0.4, 0.4)`, the point estimate falls outside `[CI Lower, CI Upper]` in **7 of the 10 rows** (rows 1, 2, 3, 4, 6, 7, and 9).
   - In **2 of the 10 rows**, the lower bound exceeds the upper bound:
     - Row 2 (`Student-t`, `Inflammation Level`): `CI Lower = 0.596`, `CI Upper = −0.719` (`Estimate = 0.699`). The paper's text below Table 8 remarks on this row: *"The credible intervals for InflammationLevel and BloodPressure suggest statistically meaningful effects, though some inconsistencies in CI bounds (e.g., InflammationLevel) may indicate model instability or data sensitivity."*
     - Row 4 (`Student-t`, `WBCcount`): `CI Lower = 0.47`, `CI Upper = 0.12` (`Estimate = −0.553`).
   - By contrast, across the **26 rows** of the paper's other three posterior-estimate tables (**Table 1**, **Table 3**, and **Table 6**), **26 of 26** point estimates lie inside `[CI_Lower, CI_Upper]` near the interval midpoint (`|Estimate − midpoint|` between `0.000` and `0.034`, versus `0.066` to `1.395` in Table 8), and every interval half-width matches `1.96 × Est_Error` within `0.011` (versus discrepancies of `0.082` to `0.773` in Table 8).
2. **Table 9 (hospital stay model comparison) is identical cell-for-cell to Table 7 (lung cancer model comparison).**
   - All **12 numeric cells** of **Table 9** ("Model comparison results for the Bayesian Student-t and Cauchy regression models", in the "Hospital stay duration dataset" section) are identical to **Table 7** (in "The lung dataset" section):
     - `Student-t`: `LPD = −194,92`, `WAIC = 396,17`, `pWAIC = 6,16`, `elpd_LOO = −198,17`, `pLOO = 6,25`, `LOOIC = 396,35`.
     - `Cauchy`: `LPD = −198,31`, `WAIC = 401,28`, `pWAIC = 4,62`, `elpd_LOO = −200,65`, `pLOO = 4,63`, `LOOIC = 401,3`.
3. **In Table 5, the three `Normal` benchmark rows added during peer review do not satisfy `LOOIC = −2 × elpd_LOO` and use a different decimal separator.**
   - By definition in `loo` and `brms`, $\text{LOOIC} = -2 \times \text{elpd\_LOO}$. In Table 5's six `Student-t` and `Cauchy` rows (and in Tables 7 and 9), `LOOIC` matches `-2 × elpd_LOO` within `0.01`.
   - In the three `Normal` rows added in revision (in response to a reviewer request for a Gaussian benchmark), published `LOOIC` differs from `-2 × elpd_LOO` by **`+39.17`** (`1645.81` vs `1606.64` at 10% censoring), **`+27.61`** (`1398.23` vs `1370.62` at 20%), and **`−62.79`** (`1105.37` vs `1168.16` at 40%). Those three rows also print periods (`.`) instead of commas (`,`) in `LPD`, `WAIC`, `elpd_LOO`, and `LOOIC`, while keeping commas in `pWAIC` and `pLOO`.

## Can R reproduce it?

The paper states that the models for Table 8 were estimated "using the brms package in R".

- **Not through ordinary R code.** Testing `set.seed(seed); rnorm(..., 0.2, 0.5)` across all 7 uniform generators and 5 normal generators in R 4.3.3 for seeds `0–100`, `42`, and `123` at offsets `0–3,000` matches at most **2 of 10** values in the `Estimate` column (chance level).
- **Only by rebuilding NumPy's stream by hand.** `replay.R` reproduces all 70 numeric cells in base R (`Rscript replay.R`) by implementing NumPy's `init_genrand(123)` seeding of MT19937, NumPy's 53-bit uniform pairing (`random_sample`), NumPy's polar Box–Muller normal transformation (`rk_gauss`), and NumPy's bitmask rejection sampling (`rk_interval`) for `randint`.

## Not explained

- **Why the automated screen reported only `Estimate`.** In the published XML, Table 8 prints commas as decimal separators (`−0,343`, `0,11`, `1,01`). The corpus screen's English-locale parser treated `,ddd` (a comma followed by three digits) as a thousands separator and multiplied every three-decimal cell by `1,000`. In `Estimate`, all 10 values have three nonzero decimal digits, so all 10 were scaled uniformly by `1,000`, preserving the affine match (`normal(200.151, 499.973, 10)`). In `Est_Error`, `CI Lower`, and `CI Upper`, values ending in a trailing zero (`0,11`, `0,13`, `0,47`, `0,12`) had only two digits after the comma and were not scaled by `1,000`, breaking the linear correlation until commas were converted to decimal points.
- **Tables 1–7.** None of the columns of Tables 1–7 match an indexed generator in `rngdetect` (`1,105` seeds × `24` stream specifications). As shown in `checks.py`, the credible intervals in Tables 1, 3, and 6 are consistent with `Estimate ± 1.96 × Est_Error`, and the `Student-t` and `Cauchy` rows of Tables 5 and 7 satisfy `LOOIC = −2 × elpd_LOO`.
- **How Table 8 entered the manuscript.** A placeholder script written in Python with `np.random.seed(123)` to mock up a summary table could have been left in the manuscript by mistake, alongside a copy of Table 7 as Table 9.

## Open checks

- Inspect the Zenodo deposits cited in the Data Availability statement (`https://doi.org/10.5281/zenodo.15735828`) and in the author response letter (`https://doi.org/10.5281/zenodo.15728117`) to see whether the hospital stay dataset and the script producing Table 8 are included.
- Check whether the histogram of `Hospital Stay (Days)` in Figure 3 comes from the Zenodo dataset or a Python script.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents as data or results exactly from a standard random-number generator with a well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used that language), so you do not need to trust any detection tool: run them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and this write-up were prepared with AI assistance (Gemini 4 Argon, Google Antigravity); `replay.py` fails unless every published cell is reproduced.

**Reading it.** A reproduced column shows that the published numbers equal a generator's output. It does not show how they got there. There can be innocent explanations, such as a placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed anonymisation. The sections above state what the paper says about the values and what is still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 8, column 'Estimate' | `np.random.seed(123)`, then `np.random.normal(200, 500, 10)` | — | 0–9 | 10 of 10 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the values, the generating recipe, checks, what is not explained, status |
| `table8.csv` | the published values of Table 8, transcribed from the article XML (with decimal commas converted to decimal points) |
| `replay.py` | regenerates all 70 numeric cells of Table 8 with NumPy and compares every cell; writes `compare.csv`; exits non-zero on any mismatch |
| `replay.R` | the same recipe in base R, rebuilding NumPy's `seed(123)` stream |
| `checks.py` | internal-consistency checks on Tables 1, 3, 5, 6, 7, 8, and 9 that need no generator |
| `compare.csv` | published value, generated value (the generator's exact output) and diff (published − generated), written by `replay.py` |
| `requirements.txt` | Python dependencies (`numpy`) |
| `sources/` | article XML and PDF for local reference; not committed (see `.gitignore`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

    pip install -r requirements.txt
    python replay.py
    python checks.py
    Rscript replay.R
    cd rngdetect_replay_kit && python replay.py

**Funding stated** (Funding Statement). "This work was supported and funded by the Deanship of Scientific Research at Imam Mohammad Ibn Saud Islamic University (IMSIU) (grant number IMSIU-DDRSP2501)."
