# Data description

All logarithms, entropies, rates, regrets, and exponents are in bits. Notation, sections, figures, and tables are those of the paper, [arXiv:2609.29688](https://arxiv.org/abs/2609.29688). "Exponent" in a column for a finite blocklength `n` means the effective exponent `-(1/n) log2 P`, where `P` is the error probability averaged over the uniform code ensemble (codes drawn uniformly from all codes with `M` distinct codewords). CSV files have one header line; JSON files are plain text.

The guessing orders are:

- **matched**: noise effects in nonincreasing order of their posterior probability under the true channel;
- **envelope**: noise effects in nonincreasing order of the supremum of the posterior probabilities over the class;
- **merged**: the matched orders of several channels, merged in rounds;
- **minimax orders**: all orders that attain the minimax guesswork regret.

## Generalized Gaussian noise: guesswork regret (Section 8.1)

### `ggn_order_reversal.csv` (Fig. 1(a))

Costs of the noise effects `e_A = (1,0,0)` and `e_B = (0,1,1)` at received magnitudes (2, 0.6, 0.6). The matched order tests the noise effect of smaller cost first.

| Column | Definition |
|---|---|
| `beta` | shape of the noise density, 401 values in [1, 2] |
| `cost_eA`, `cost_eB` | costs of `e_A` and `e_B` |

### `ggn_finite_class_regret.csv` (Table 1, Fig. 1(b))

Class of 15 channels: shapes {1, 1.25, 1.5, 1.75, 2} and scales {0.8, 1, 1.2}. One received block for each `n`, with magnitudes obtained by truncating or periodically repeating (3.92, 0.86, 1.86, 0.90, 0.73, 1.12, 1.37, 0.76).

| Column | Definition |
|---|---|
| `n` | blocklength |
| `rho_star` | minimax guesswork regret, attained by the envelope order |
| `mix_excess` | excess regret over the minimax of the order of the equal-weight mixture of the posteriors |
| `plugin_beta1p5_excess` | excess regret of the matched order of the channel with shape 1.5 and scale 1 |
| `plugin_beta2_excess` | excess regret of the matched order of the channel with shape 2 and scale 1 |
| `log2_S` | logarithm of the Shtarkov sum (upper bound on the minimax regret) |
| `log2_S_minus_log2_harmonic` | `log2_S` minus the logarithm of the `2^n`-th harmonic number (lower bound) |
| `log2_K` | logarithm of the number of channels |

## Two binary symmetric channels (Section 8.2)

Class of two binary symmetric channels with crossover probabilities `p1 = 0.1` and `p2 = 0.6`. The true channel is the first one unless stated otherwise.

### `bsc_two_channel_example.csv` (Fig. 2)

Nominal rate 0.05; `M = max{2, floor(2^(0.05 n) + 1/2)}` codewords.

| Column | Definition |
|---|---|
| `n`, `M` | blocklength and number of codewords |
| `exponent_matched`, `exponent_envelope` | effective exponents of the matched order and of the envelope order of the class |
| `exponent_tilt` | effective exponent of the envelope order of the tilt-closed class |
| `exponent_merged_lower`, `exponent_merged_upper` | lower and upper bounds on the effective exponent of the merged order |
| `exponent_minimax_orders_upper` | upper bound on the effective exponent of every minimax order |
| `log10_ratio_envelope` | base-10 logarithm of the error probability of the envelope order divided by that of the matched order |
| `ratio_tilt` | error probability of the envelope order of the tilt-closed class divided by that of the matched order |
| `ratio_merged_upper`, `ratio_merged_lower` | bounds on the corresponding ratio for the merged order |
| `log10_ratio_minimax_orders_lower` | base-10 logarithm of a lower bound on the corresponding ratio for every minimax order |
| `log10_Pe_matched` | base-10 logarithm of the error probability of the matched order |
| `sqrt_n_times_B` | `sqrt(n) B`, where `log2 B` is the minimax guesswork regret |
| `log2_jstar_over_n` | `(1/n) log2 j*`, where `j*` is the largest index that attains the maximum in the minimax regret |
| `min_weight_outside_Astar` | smallest weight, below `n/2`, of a noise effect that is not among the first `j*` of the envelope order |

### `bsc_exponent_vs_rate.csv` (Figs. 2(a) and 3(a))

| Column | Definition |
|---|---|
| `rate` | code rate |
| `Er_matched` | random coding exponent, attained by the matched order |
| `E_envelope` | error exponent of the envelope order |
| `bound_minimax_orders` | upper bound on the error exponent of every sequence of minimax orders, before the minimum with `Er_matched` |

The minima that define `Er_matched` and `E_envelope` are computed on a grid of 400,001 weight fractions.

### `bsc_constants.csv` (Fig. 3(a), constants of Section 6)

| Quantity | Definition |
|---|---|
| `p1`, `p2` | crossover probabilities |
| `g_p1`, `g_p2` | the function `g` of the paper at `p1` and `p2` |
| `omega_0`, `R_0` | weight fraction `ω_0`, and the rate `R_0` at and above which the envelope order has the random coding exponent |
| `t_p1`, `R_crit` | weight fraction `ω_cr(p1)`, and the critical rate `1 - h_b(ω_cr(p1))` |
| `omega_star`, `d_omega_star` | weight fraction `ω*`, and the divergence `d_b(ω* ‖ p1)` |
| `hb_p2` | binary entropy of `p2` |
| `E0_at_1` | Gallager's function of the first channel at 1 |
| `capacity_p1` | capacity of the first channel |
| `R_minimax_loss` | rate `R_mm` below which every sequence of minimax orders has an exponent smaller than the random coding exponent |

### `bsc_excess_exponent_vs_rate.csv` (Fig. 3(b))

Largest error exponent `E*(R, δ)` when the regret exceeds the minimax by at most `log2(1 + λ_n)` with `-(1/n) log2 λ_n → δ`.

| Column | Definition |
|---|---|
| `rate` | code rate |
| `Er_matched` | random coding exponent |
| `Estar_delta_0.08`, `Estar_delta_0.12`, `Estar_delta_inf` | `E*(R, δ)` for `δ` = 0.08, 0.12, and infinity |

### `bsc_exponential_excess.json`

| Key | Definition |
|---|---|
| `constants` | `q1 = 1 - p1`; `a1 = log2(q1/p1)`; `omega_star`; `d_star = d_b(ω* ‖ p1)`; `t = ω_cr(p1)`; `E0_1`, Gallager's function at 1; `R_crit`, critical rate; `C2`, capacity of the second channel |
| `Er_C2`, `Er_C2_check` | random coding exponent of the first channel at the rate `C2`, computed in two ways |
| `omega_c`, `delta_c` | weight fraction at the threshold, and the threshold `δ_c` |
| `table` | for several values of `delta`: `omega_delta = ω*_δ`; `d = d_b(ω*_δ ‖ p1)`; `R_mm_delta`, the rate below which the exponent is smaller than the random coding exponent (`null` if there is no loss); `loss_grid`, the smallest and largest rates with a loss on a grid of step 0.001 |
| `second_channel` | for several rates `R`: `Er_W2`, random coding exponent of the second channel; `heavy_true_deadline_bound`, upper bound on the exponent under the second channel for the alternative construction in the remark "Deadlines of the noise effects of weight above n/2" of the Appendix |

### `bsc_parameter_region.json`

Shares of the grid points with `0 < p1 < 1/2 < p2 < 1 - p1` at which the hypotheses of the theorems hold.

| Key | Definition |
|---|---|
| `step`, `grid_points` | grid step and number of grid points |
| `hypothesis`, `hypothesis_fraction` | number and fraction of points with `g(p2) > g(p1)` |
| `delta_c_positive`, `delta_c_positive_fraction` | number and fraction of points with, in addition, `ω_cr(p1) < 1 - p2`, which is equivalent to `δ_c > 0` |
| `delta_c_zero_fraction` | fraction of points with `g(p2) > g(p1)` and `δ_c = 0` |
| `g_minimizer_below_half` | the value of `p` below 1/2 that minimizes `g` |

### `bsc_joint_construction_checks.json`

Evaluation, in multiple-precision arithmetic, of the constructions in the proofs of the theorems "Largest exponents with minimax regret" (`delta` is `null`) and "Exponentially small excess regret".

| Key | Definition |
|---|---|
| `n`, `delta` | blocklength and decay rate `δ` |
| `eps`, `zeta`, `eta`, `xi` | parameters `ε`, `χ`, `η`, `ξ` of the construction |
| `max_Dm_over_Bprime` | largest value of the left-hand side of the first condition divided by its right-hand side (the condition holds if it is at most 1) |
| `attained_at` | weight and weight class at which this value is attained; the classes `A1`, `A2`, `A3` are the sets `E_1`, `E_2`, `E_3` of the proof |
| `violations`, `breakpoints` | number of violations of the second condition, and number of points at which it is tested |
| `W1`, `W2` | results under the first and the second channel for several rates `R`: `order_lower`, lower bound on the effective exponent of the constructed order; `matched_lower`, `matched_upper`, bounds on the effective exponent of the matched order of this channel; `Er`, random coding exponent |

## Two channels with two reliability levels (Section 8.3)

The crossover probabilities at levels 1 and 2 are (0.05, 0.15) for channel 1 and (0.40, 0.10) for channel 2; the levels are equiprobable. A joint type is described by the probability of level 1 and the conditional probabilities `ω_1`, `ω_2` of an error in the hard decision at the two levels.

### `soft_two_level_certified_exponents.csv` (Table 2)

| Column | Definition |
|---|---|
| `channel`, `R` | index of the true channel, and code rate |
| `Er` | random coding exponent |
| `E_env_upper`, `E_env_lower`, `gap` | upper and lower bounds on the error exponent of the envelope order, and their difference |
| `matched_upper`, `matched_lower` | the same bounds for the class that contains only the true channel; they bracket `Er` |
| `piece_j`, `piece_k` | indices of the convex problem that attains the minimum |
| `gamma1`, `omega1`, `omega2` | minimizing joint type: probability of level 1 (`τ_{Y,1}` in the paper), `ω_1`, `ω_2` |

### `soft_two_level_exponents.csv` (Table 2, column for the bound of the corollary)

| Column | Definition |
|---|---|
| `channel`, `R`, `Er` | as above |
| `rho` | maximizing parameter in the random coding exponent |
| `E_env`, `E_env_reduced` | exponent of the envelope order, computed by two numerical searches |
| `E_matched_types`, `E_matched_reduced` | the same for the class that contains only the true channel |
| `corollary_bound` | upper bound of the corollary on the exponent of the envelope order; equal to `Er` where the corollary gives no smaller bound (a dash in Table 2) |
| `P1`, `w1`, `w2` | minimizing joint type: probability of level 1, `ω_1`, `ω_2` |
| `r_at_minimizer` | the function `r` of the paper at this joint type |

### `soft_two_level_example.json`

| Key | Definition |
|---|---|
| `theta`, `crossover`, `log_base`, `capacity` | level probabilities, crossover probabilities, base of the logarithms, capacities |
| `corollary` | for each channel: the joint type `τ*` (`P_star`, `w_star`), its conditional entropy `H_star`, and its relative entropy `D_star`; the values `s_1(τ*)`, `s_2(τ*)` (`s_star`) and their maximum `s(τ*)` (`s_env_star`); `branch_entropy`, for `k` = 1, 2, the largest conditional entropy of a joint type with the same distribution of the levels and with `s_k` at least `s(τ*)`, and the larger of the two, `r_star` = `r(τ*)`; `E0_1`, Gallager's function at 1; `dE0_at_1`, its derivative there; `critical_rate`; `identity_residual`, the numerical residual of `D_star + 1 - H_star = E0_1`; the joint type `τ'` (`w_prime`, `H_prime`, `s_prime`), the margins in the two strict inequalities of the corollary (`margin_s`, `margin_H`), and `condition_holds` |
| `exponents` | the rows of `soft_two_level_exponents.csv` |
| `finite` | rate 0.10, for each blocklength `n` and true channel `channel`: lower and upper bounds on the effective exponents of the envelope order (`env_lo`, `env_up`) and of the matched order of the true channel (`matched_lo`, `matched_up`) |
| `brute_force` | for each true channel `channel` and guessing order `order`: error probability `Pe`, computed by listing all noise effects at `n` = 10 (`M` = 4 codewords) and `n` = 12 (`M` = 8), and its bounds `lower` and `upper`; `ok` states whether `Pe` lies between them |

## Generalized Gaussian noise at short blocklengths (Section 8.4)

True channel: shape 1.5, scale 1, antipodal signaling; code rate 1/4.

### `ggn_gallager_curve.csv` (Fig. 4(a))

| Column | Definition |
|---|---|
| `rho` | moment order, 101 values in [0, 1] |
| `Lambda_m_bits` | guessing exponent `Λ_W(ρ)` |
| `E0_bits` | Gallager's function `E_0(ρ; W)` |
| `E0_minus_rho_R_bits` | `E_0(ρ; W) - ρ R` with `R = 1/4` |

### `ggn_gallager_optimum.csv` (Fig. 4(a))

| Column | Definition |
|---|---|
| `beta`, `sigma`, `rate` | shape, scale, and code rate |
| `H_X_given_Y_bits` | conditional entropy of the input given the output |
| `rho_star`, `Er_bits` | maximizing `ρ`, and the random coding exponent |

### `ggn_mc_blocks.csv`

One row for each sampled output block: 4000, 2000, 1000, and 300 blocks for `n` = 4, 8, 12, and 16.

| Column | Definition |
|---|---|
| `n`, `M`, `block` | blocklength, number of codewords, and index of the block |
| `conditional_error_<order>` | error probability given the block, averaged over the code ensemble |

The orders are `matched`; `envelope_class`, the envelope order of the class with shapes {1, 1.5, 2} and scales [0.8, 1.2]; `envelope_tilt`, the envelope order of the class with the scales enlarged to [0.8, 2.4]; and `merged`, the merged order of the three matched orders of the class.

### `ggn_mc_summary.csv` (Table 3, Fig. 4(b))

| Column | Definition |
|---|---|
| `n`, `M`, `blocks` | blocklength, number of codewords, and number of sampled blocks |
| `master_seed` | seed; the generator for blocklength `n` is NumPy's `default_rng(SeedSequence([master_seed, n]))` |
| `Pe_<order>`, `Pe_<order>_se` | estimated error probability and its standard error |
| `exponent_<order>`, `exponent_<order>_ci95_low`, `exponent_<order>_ci95_high` | effective exponent and nominal 95% interval |
| `ratio_<order>`, `ratio_<order>_se` | error probability divided by that of the matched order, and the standard error computed from the paired blocks |
