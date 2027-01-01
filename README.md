# Soft GRAND under Channel Uncertainty: Minimax Guesswork Regret and Random Coding Error Exponents

Numerical data and figure-generation material for the paper

> Behrooz Razeghi, "Soft GRAND under Channel Uncertainty: Minimax Guesswork Regret and Random Coding Error Exponents," [arXiv:2609.29688](https://arxiv.org/abs/2609.29688), version 2.

Soft-input guessing random additive noise decoding (GRAND) tests candidate noise effects in an order computed from the channel output. The paper studies the choice of this order when the decoder knows only a class of channels: it determines the order that minimizes the guesswork regret, and the effect of regret minimization on the random coding error exponent and on the expected number of guesses. The data in this repository belong to the numerical illustrations in Section 8 of the paper. None of them is used in a proof.

Version 2 supersedes version 1, which was titled "Soft GRAND under Channel Uncertainty: Minimax Posterior-Envelope Ordering and Gallager-Exponent Preservation." All files in this repository correspond to version 2.

## Contents

```text
.
├── data/       archived numerical data; data/README.md defines every file and column
├── figures/    the eight figure panels of the paper
├── scripts/    script that draws the panels from the archived data
└── src/        source-code availability notice
```

## Figures, tables, and data

Figure, table, and section numbers are those of version 2 of the arXiv paper.

| Item | Section | Data | Panel |
|---|---|---|---|
| Fig. 1(a) | 8.1 | `ggn_order_reversal.csv` | `fig_gg_order_reversal.pdf` |
| Fig. 1(b) | 8.1 | `ggn_finite_class_regret.csv` | `fig_gg_rank_regret.pdf` |
| Table 1 | 8.1 | `ggn_finite_class_regret.csv` | |
| Fig. 2(a) | 8.2 | `bsc_two_channel_example.csv`, `bsc_exponent_vs_rate.csv` | `fig_bsc_effective_exponent.pdf` |
| Fig. 2(b) | 8.2 | `bsc_two_channel_example.csv` | `fig_bsc_error_ratio.pdf` |
| Fig. 3(a) | 8.2 | `bsc_exponent_vs_rate.csv`, `bsc_constants.csv` | `fig_bsc_exponent_vs_rate.pdf` |
| Fig. 3(b) | 8.2 | `bsc_excess_exponent_vs_rate.csv` | `fig_bsc_excess_exponent.pdf` |
| Table 2 | 8.3 | `soft_two_level_certified_exponents.csv`, `soft_two_level_exponents.csv` | |
| Fig. 4(a) | 8.4 | `ggn_gallager_curve.csv`, `ggn_gallager_optimum.csv` | `fig_gg_gallager_functions.pdf` |
| Fig. 4(b) | 8.4 | `ggn_mc_summary.csv` | `fig_gg_error_ratio.pdf` |
| Table 3 | 8.4 | `ggn_mc_summary.csv` | |

Further values quoted in the text are in `bsc_exponential_excess.json`, `bsc_parameter_region.json`, `bsc_joint_construction_checks.json`, and `soft_two_level_example.json`. The Monte Carlo results for each sampled output block are in `ggn_mc_blocks.csv`.

## Numerical studies

1. **Guesswork regret for a finite class (Section 8.1).** Generalized Gaussian noise with 15 pairs of shape and scale; one received block for each blocklength `n` in {4, 8, 12, 16}. All `2^n` noise effects are enumerated.
2. **Two binary symmetric channels (Section 8.2).** Crossover probabilities 0.1 and 0.6. Error probabilities are evaluated from closed-form expressions in multiple-precision arithmetic for `n` up to 301; error exponents are evaluated as functions of the rate.
3. **Two channels with two reliability levels (Section 8.3).** Binary input; the output consists of a hard decision and one of two equiprobable reliability levels. The crossover probabilities at the two levels are (0.05, 0.15) for the first channel and (0.40, 0.10) for the second. The exponents of the envelope order in Table 2 are bracketed by upper and lower bounds that differ by less than 5e-9 (computed in double precision).
4. **Generalized Gaussian noise at short blocklengths (Section 8.4).** Shape 1.5, scale 1, rate 1/4, `n` in {4, 8, 12, 16}. Four guessing orders are compared on the same sampled output blocks. For each block all `2^n` noise effects are enumerated; Monte Carlo sampling is used only for the expectation over the channel output. The confidence intervals are nominal, pointwise 95% intervals for the sampling error of this expectation.

The finite-blocklength results illustrate the theorems. They do not verify the asymptotic statements.

## Regenerating the figures

Python 3.12 or later is required for the pinned package versions.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/regenerate_figures.py
```

The script reads `data/` and writes the eight panels to `figures/`, replacing the files there. A single panel is drawn by giving its name, for example `python scripts/regenerate_figures.py fig_bsc_excess_exponent.pdf`. No LaTeX installation is needed. The script does not regenerate the archived data.

## Source code

The source implementation used to generate the numerical data is not distributed in this repository because the applicability of third-party patent rights related to GRAND remains unresolved. See [`src/README.md`](src/README.md).

## Citation

```bibtex
@misc{razeghi2026softgranduncertainty,
  title         = {Soft {GRAND} under Channel Uncertainty: Minimax Guesswork Regret and Random Coding Error Exponents},
  author        = {Razeghi, Behrooz},
  year          = {2026},
  eprint        = {2609.29688},
  archivePrefix = {arXiv}
}
```

Citation metadata are also provided in [`CITATION.cff`](CITATION.cff).

## License

The files in this repository are released under the BSD 3-Clause License; see [`LICENSE`](LICENSE). The license does not grant rights under third-party patents; see [`PATENT_NOTICE.md`](PATENT_NOTICE.md).
