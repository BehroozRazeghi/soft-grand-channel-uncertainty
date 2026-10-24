# Soft GRAND under Channel Uncertainty: Minimax Posterior-Envelope Ordering and Gallager-Exponent Preservation

This repository contains the numerical data and figure-generation material for the paper:

**Behrooz Razeghi, "Soft GRAND under Channel Uncertainty: Minimax Posterior-Envelope Ordering and Gallager-Exponent Preservation."**

Paper: [arXiv:2609.29688](https://arxiv.org/abs/2609.29688)

## Source code

The source implementation used to generate the numerical data is not distributed in this repository because the applicability of third-party patent rights related to GRAND remains unresolved.

The implementation was developed independently and does not copy or incorporate source code from GRAND-MATLAB, SOGRAND-C, or other existing GRAND repositories.

The repository provides archived numerical data and a script for regenerating the manuscript figures.

## Repository structure

```text
.
├── data/          archived numerical data
├── figures/       manuscript figures
├── scripts/       figure regeneration from archived data
└── src/           source-code availability notice
```

## Numerical studies

The repository contains data for the three numerical studies reported in the paper.

### 1. Order reversal and finite-class rank regret

The order-reversal calculation uses received magnitudes `(2, 0.6, 0.6)` and compares two correction patterns as the generalized-Gaussian shape parameter varies over `[1,2]`.

The finite-class calculation uses

- `beta in {1, 1.25, 1.5, 1.75, 2}`;
- `sigma in {0.8, 1.0, 1.2}`;
- `n in {4, 8, 12, 16}`.

All `2^n` correction patterns are included for each displayed blocklength. The archived data are in:

```text
data/ggn_order_reversal.csv
data/ggn_finite_class_regret.csv
```

### 2. Tilt-containing posterior-envelope order

The physical posterior is `(beta, sigma) = (1.5, 1)`. The auxiliary family uses

- `beta in {1, 1.25, 1.5, 1.75, 2}`;
- `sigma in [0.8, 2.4]`;
- `n in {4, 6, 8, 10, 12}`;
- `M_n = 2^(n/2)`.

The archived data report the normalized logarithm of the conditional mean rank and the conditional uniform-subset ensemble error probability for the matched and posterior-envelope orders:

```text
data/ggn_tilt_closure_finite_block.csv
```

These are finite-block calculations. They do not establish asymptotic exponent equality or monotonicity with blocklength.

### 3. Channel-averaged finite-block error and Gallager benchmark

The physical generalized-Gaussian BPSK channel uses `(beta, sigma) = (1.5, 1)` and code rate `R_c = 1/4`.

The Gallager calculation uses a stored grid of `rho in [0,1]`. The channel-averaged finite-block calculation uses

- `n in {4, 8, 12}`;
- `M_n = 2^(n/4)`;
- 2,000, 1,000, and 300 independent output blocks, respectively;
- master random seed `20260819`, with a separate keyed stream for each blocklength.

For each sampled output block, the numerical calculation used all `2^n` correction patterns and evaluated the conditional uniform-subset collision expression. Monte Carlo sampling was used only for the expectation over the continuous channel output.

The retained data are:

```text
data/ggn_gallager_curve.csv
data/ggn_channel_averaged_blocks.csv
data/ggn_channel_averaged_exponent_mc.csv
```

The reported confidence intervals are pointwise nominal 95% Student-t intervals for the Monte Carlo mean, transformed to the effective-exponent scale. They quantify Monte Carlo uncertainty in the channel-output expectation only.

The numerical calculations are not used to prove the asymptotic results in the paper.

## Regenerating the figures

The public figure script was tested with Python 3.12, NumPy 2.3.5, and Matplotlib 3.10.8.

```bash
python3 -m venv env
source env/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python scripts/regenerate_figures.py
```

A LaTeX installation is required for the figure labels. The tested environment used pdfTeX with `amsmath`, `mathptmx`, `helvet`, and `courier`.

The script regenerates the six manuscript figures from the archived CSV files and the numerical constants reported in the manuscript. It does not regenerate the archived numerical data.

## Figures

The manuscript uses:

```text
figures/fig_ggn_order_reversal.pdf
figures/fig_ggn_finite_class_regret.pdf
figures/fig_ggn_tilt_closure_rank_moment.pdf
figures/fig_ggn_tilt_closure_error.pdf
figures/fig_ggn_gallager_functions.pdf
figures/fig_ggn_channel_averaged_exponent.pdf
```

## License

The files distributed in this repository are released under the BSD 3-Clause License. See [`LICENSE`](LICENSE).

The software license does not grant rights under third-party patents. See [`PATENT_NOTICE.md`](PATENT_NOTICE.md).

## Citation

```bibtex
@misc{razeghi2026softgranduncertainty,
  title         = {Soft GRAND under Channel Uncertainty: Minimax Posterior-Envelope Ordering and Gallager-Exponent Preservation},
  author        = {Razeghi, Behrooz},
  year          = {2026},
  eprint        = {2609.29688},
  archivePrefix = {arXiv}
}
```

Citation metadata are also provided in [`CITATION.cff`](CITATION.cff).
