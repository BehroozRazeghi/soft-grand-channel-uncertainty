# Soft GRAND under Channel Uncertainty

### Minimax Guesswork Regret and Random Coding Error Exponents

**Behrooz Razeghi** · [arXiv:2609.29688](https://arxiv.org/abs/2609.29688)

**How should a decoder order its guesses when it does not know the channel?**
We find the order with the smallest worst-case regret, show that it can lose about half of the error exponent, and show that, for finite classes of channels, giving up a vanishing amount of regret removes the loss.

<p align="center">
  <img src="figures/fig_bsc_excess_exponent.png" width="49%" alt="Largest error exponent versus rate for several decay rates of the excess regret">
  <img src="figures/fig_bsc_error_ratio.png" width="49%" alt="Error probability relative to the matched order versus blocklength">
</p>

<p align="center"><em>Two binary symmetric channels with crossover probabilities 0.1 and 0.6; the true channel is the first.<br>
Left: the largest achievable error exponent when the regret may exceed its minimum by log<sub>2</sub>(1 + 2<sup>−δn</sup>) bits; the closer the regret is forced to its minimum, the lower the exponent. Right: at n = 301, every order with minimum regret has more than 10<sup>11</sup> times the error probability of the order that knows the channel.</em></p>

## The problem

Soft GRAND decodes by guessing. It makes a hard decision on each received symbol, then tests candidate error patterns $e^n$, the *noise effects*, until one of them yields a codeword. If the patterns are tested in decreasing order of posterior probability, the first codeword found is a maximum-likelihood (ML) codeword.

That order depends on the channel. Two plausible channels can rank the same two patterns differently:

<p align="center">
  <img src="figures/fig_gg_order_reversal.png" width="52%" alt="Costs of two noise effects as functions of the noise shape, crossing at 1.257">
</p>

<p align="center"><em>One received block, two error patterns, generalized Gaussian noise of shape β. The pattern of smaller cost should be tested first, and the answer flips at β ≈ 1.257.</em></p>

So we ask for one order that works for a whole class of channels $\mathcal W$. Let $G_\pi(e^n|y^n)$ be the position of $e^n$ in the order $\pi$, its *guesswork*. In the order matched to a channel $W$, the guesswork of $e^n$ is at most $1/p_W(e^n|y^n)$, the reciprocal of its posterior probability. The **guesswork regret** of an order compares its guesswork with this benchmark, in the worst case over the class:

```math
\mathrm{reg}(\pi;y^n)=\sup_{W\in\mathcal W}\ \max_{e^n}\ \log\bigl[\,G_\pi(e^n|y^n)\;p_W(e^n|y^n)\,\bigr].
```

## Main results

Error exponents are for random codes: they give the exponential rate at which the error probability, averaged over codes of a fixed rate, decays with the blocklength $n$. The *matched order* is the order that knows the channel; its exponent is the *ML exponent*.

### 1. The order with minimum regret is explicit

Sort the patterns by the **posterior envelope** $\sup_{W}p_W(e^n|y^n)$. No order has a smaller regret, for any class and any received block. The minimum equals the logarithm of the Shtarkov sum of the posteriors, which plays the same role in universal data compression, up to a term logarithmic in the blocklength.

### 2. Less reliability means more guessing

For random codes and *every* guessing order, the expected number of guesses is within constant factors of

```math
1+\frac{|\mathcal A|^n}{M_n}\,\overline P_{\mathrm e},
```

where $M_n$ is the number of codewords, $|\mathcal A|$ the alphabet size, and $\overline P_{\mathrm e}$ the average error probability. An order that loses error exponent pays the same amount in complexity exponent.

### 3. Minimum regret can be expensive

Take the two binary symmetric channels above at rate $R=0.05$, with the first one true:

| Order | Error exponent (bits) | Expected number of guesses grows as |
|---|:---:|:---:|
| Matched to the true channel (ML) | **0.272** | $2^{0.678n}$ |
| Best of all orders with minimum regret | 0.147 | $2^{0.803n}$ |
| Envelope order | 0.137 | $2^{0.813n}$ |

The envelope order never has more than one bit of regret, and its error probability still vanishes at every rate below capacity. Its exponent is nevertheless smaller than the ML exponent at every rate below 0.2285.

<p align="center">
  <img src="figures/fig_bsc_exponent_vs_rate.png" width="49%" alt="Error exponents of three orders versus rate">
  <img src="figures/fig_bsc_effective_exponent.png" width="49%" alt="Effective exponents of five orders versus blocklength">
</p>

<p align="center"><em>Left: exponents versus rate. Right: finite blocklengths at rate 0.05. The merged order (result 5) and the envelope order of a larger, tilt-closed family stay close to the matched order.</em></p>

### 4. There is a sharp threshold

Allow the regret to exceed its minimum by $\log_2(1+2^{-\delta n})$ bits. For two binary symmetric channels with crossover probabilities on opposite sides of 1/2, under an explicit condition, we determine the best error exponent under the better channel for every $\delta>0$, and one sequence of orders attains it together with the ML exponent under the other channel. The ML exponent is attained at all rates **if and only if** $\delta\le\delta_c$. For the channels above, $\delta_c\approx0.0515$.

### 5. A vanishing excess repairs the loss

For every finite class of memoryless channels with positive equivocation, an excess of only $\log(1+1/n)$ over the minimum regret suffices for the ML exponent **under every channel of the class, at every rate**. The construction is simple:

- **Merge:** take the matched orders of the $K$ channels and let each contribute its next pattern in turn. The regret is at most $\log K$, and the expected number of guesses is at most $4K$ times the smallest possible.
- **Interleave:** after every $n$ patterns of the envelope order, insert one pattern of the merged order.

### 6. Soft information does not remove the problem

The loss is not specific to hard detection. Consider two channels whose outputs carry one of two reliability levels, with every hard decision more likely right than wrong. The channels disagree on which level to trust. Under the first channel, in bits:

| Rate | ML exponent | Envelope order | Loss |
|:---:|:---:|:---:|:---:|
| 0.05 | 0.2946 | 0.2099 | 29% |
| 0.10 | 0.2446 | 0.1599 | 35% |
| 0.20 | 0.1446 | 0.0846 | 41% |
| 0.30 | 0.0654 | 0.0434 | 34% |

For finite output alphabets the paper gives the exponent of the envelope order as a minimum over joint types, and a condition under which it is smaller than the ML exponent. Whether *every* order with minimum regret loses exponent for such classes is open.

### 7. Generalized Gaussian noise of unknown shape and scale

For antipodal signaling with shape and scale known only to lie in given intervals, the shape between 1 (Laplacian) and 2 (Gaussian), two orders attain the ML exponent under every channel of the class: a merged order built from a number of matched orders that is polynomial in $n$, and the envelope order of a suitably enlarged class. In a simulation at short blocklengths, orders of these two types also come closer to the matched order than the envelope order of the original class does.

<p align="center">
  <img src="figures/fig_gg_error_ratio.png" width="49%" alt="Excess error probability of three orders relative to the matched order">
  <img src="figures/fig_gg_rank_regret.png" width="49%" alt="Excess guesswork regret of three orders over the minimax">
</p>

<p align="center"><em>Left: excess error probability over the matched order at rate 1/4, true shape 1.5 and scale 1. At n = 16 it is 6.6% for the envelope order of the class, 2.8% for the merged order, and 2.4% for the envelope order of the enlarged class. Right: regret above the minimum for a class of 15 channels, at one received block for each n. Relying on the matched order of a single channel costs up to 4.1 bits at n = 16.</em></p>

## Reproduce the figures

```bash
git clone https://github.com/BehroozRazeghi/soft-grand-channel-uncertainty.git
cd soft-grand-channel-uncertainty
python3 -m venv .venv && source .venv/bin/activate   # Python 3.12 or later
pip install -r requirements.txt
python scripts/regenerate_figures.py
```

This draws all eight panels of the paper, as PDF and PNG, from the numerical results in [`data/`](data). Every file and column is defined in [`data/README.md`](data/README.md).

The code that produced the numerical results is not distributed, because the applicability of third-party patent rights related to GRAND remains unresolved; see [`src/README.md`](src/README.md).

## Cite

```bibtex
@misc{razeghi2026softgranduncertainty,
  title         = {Soft {GRAND} under Channel Uncertainty: Minimax Guesswork Regret and Random Coding Error Exponents},
  author        = {Razeghi, Behrooz},
  year          = {2026},
  eprint        = {2609.29688},
  archivePrefix = {arXiv}
}
```

## License

[BSD 3-Clause](LICENSE). The license does not grant rights under third-party patents; see the [patent notice](PATENT_NOTICE.md).
