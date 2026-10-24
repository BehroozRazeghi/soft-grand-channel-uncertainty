from pathlib import Path
import csv
import shutil

import matplotlib as mpl
mpl.use("pdf")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
FIG = ROOT / "figures"

if shutil.which("latex") is None:
    raise RuntimeError("A LaTeX installation is required to render the figure labels.")

mpl.rcParams.update({
    "text.usetex": True,
    "text.latex.preamble": r"\usepackage{amsmath}\usepackage{amsfonts}",
    "font.family": "serif",
    "font.serif": ["Times"],
    "font.sans-serif": ["Helvetica"],
    "font.monospace": ["Courier"],
    "font.size": 8.0,
    "axes.labelsize": 8.5,
    "legend.fontsize": 7.0,
    "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5,
    "lines.linewidth": 1.25,
    "lines.markersize": 4.2,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

PDF_METADATA = {
    "Creator": "Soft GRAND under Channel Uncertainty",
    "CreationDate": None,
    "ModDate": None,
}


def read_csv(name):
    with open(DATA / name, newline="") as f:
        return list(csv.DictReader(f))


def save(fig, name):
    fig.tight_layout()
    fig.savefig(FIG / name, bbox_inches="tight", metadata=PDF_METADATA)
    plt.close(fig)


def finish(ax):
    ax.grid(True, color="0.82", linewidth=0.5, alpha=0.65)
    ax.tick_params(direction="in")


# Figure 1(a): order reversal
rows = read_csv("ggn_order_reversal.csv")
beta = np.array([float(r["beta"]) for r in rows])
cost_a = np.array([float(r["cost_eA"]) for r in rows])
cost_b = np.array([float(r["cost_eB"]) for r in rows])

diff = cost_a - cost_b
cross_idx = np.where(np.sign(diff[:-1]) != np.sign(diff[1:]))[0][0]
x0, x1 = beta[cross_idx], beta[cross_idx + 1]
y0, y1 = diff[cross_idx], diff[cross_idx + 1]
beta_cross = x0 - y0 * (x1 - x0) / (y1 - y0)

fig, ax = plt.subplots(figsize=(3.45, 2.65))
ax.plot(beta, cost_a, label=r"$c_\beta(e_A)=\ell_\beta(2)$")
ax.plot(beta, cost_b, linestyle="--", label=r"$c_\beta(e_B)=2\ell_\beta(0.6)$")
ax.axvline(beta_cross, linestyle=":", linewidth=1.0, color="0.25")
ax.text(beta_cross + 0.013, 2.1, rf"$\beta\approx {beta_cross:.3f}$",
        rotation=90, va="bottom", fontsize=7.0)
ax.set_xlabel(r"Shape parameter $\beta$")
ax.set_ylabel(r"Correction cost $c_\beta(e)$")
ax.legend(frameon=False, loc="upper left")
finish(ax)
save(fig, "fig_ggn_order_reversal.pdf")


# Figure 1(b): finite-class regret
rows = read_csv("ggn_finite_class_regret.csv")
n = np.array([int(r["n"]) for r in rows])
mix = np.array([float(r["mix_excess"]) for r in rows])
p15 = np.array([float(r["plugin_beta1p5_excess"]) for r in rows])
p20 = np.array([float(r["plugin_beta2_excess"]) for r in rows])

fig, ax = plt.subplots(figsize=(3.45, 2.65))
ax.axhline(0.0, linewidth=1.0, color="C0", label=r"Posterior-envelope order")
ax.plot(n, mix, marker="s", linestyle="--",
        label=r"Equal-weight posterior-mixture order")
ax.plot(n, p15, marker="^", linestyle="-.",
        label=r"Plug-in order, $(\beta,\sigma)=(1.5,1)$")
ax.plot(n, p20, marker="v", linestyle=":",
        label=r"Plug-in order, $(\beta,\sigma)=(2,1)$")
ax.set_xlabel(r"Blocklength $n$")
ax.set_ylabel(r"Excess regret $\Delta\mathfrak{r}_n(\pi_n)$ (bits)")
ax.set_xticks(n)
ax.set_ylim(bottom=-0.08)
ax.legend(fontsize=6.2, frameon=False, loc="upper left")
finish(ax)
save(fig, "fig_ggn_finite_class_regret.pdf")


# Figure 2: tilt-containing envelope order
rows = read_csv("ggn_tilt_closure_finite_block.csv")
n = np.array([int(r["n"]) for r in rows])
rank_m = np.array([float(r["normalized_log_first_moment_matched"]) for r in rows])
rank_e = np.array([float(r["normalized_log_first_moment_envelope"]) for r in rows])
err_m = np.array([float(r["conditional_error_matched"]) for r in rows])
err_e = np.array([float(r["conditional_error_envelope"]) for r in rows])

fig, ax = plt.subplots(figsize=(3.45, 2.62))
ax.plot(n, rank_m, marker="o", label=r"Matched posterior order")
ax.plot(n, rank_e, marker="s", linestyle="--",
        label=r"$\mathcal V_{\rm tc}$-envelope order")
ax.set_xlabel(r"Blocklength $n$")
ax.set_ylabel(r"$\mu_n(\pi_n\mid r^n)$ (bits/use)")
ax.set_xticks(n)
ax.legend(frameon=False, loc="upper left")
finish(ax)
save(fig, "fig_ggn_tilt_closure_rank_moment.pdf")

fig, ax = plt.subplots(figsize=(3.45, 2.62))
ax.semilogy(n, err_m, marker="o", label=r"Matched posterior order")
ax.semilogy(n, err_e, marker="s", linestyle="--",
            label=r"$\mathcal V_{\rm tc}$-envelope order")
ax.set_xlabel(r"Blocklength $n$")
ax.set_ylabel(r"$\overline P_{e,\pi_n}^{(n)}(r^n)$")
ax.set_xticks(n)
ax.legend(frameon=False, loc="upper right")
finish(ax)
save(fig, "fig_ggn_tilt_closure_error.pdf")


# Figure 3(a): Gallager benchmark
rows = read_csv("ggn_gallager_curve.csv")
rho = np.array([float(r["rho"]) for r in rows])
lam = np.array([float(r["Lambda_m_bits"]) for r in rows])
e0 = np.array([float(r["E0_bits"]) for r in rows])
objective = np.array([float(r["E0_minus_rho_R_bits"]) for r in rows])

# Continuous maximization values reported in the manuscript.
rho_star = 0.99882
e_r = 0.14448327

fig, ax = plt.subplots(figsize=(3.45, 2.72))
ax.plot(rho, lam, label=r"$\Lambda_{\rm m}(\rho)$")
ax.plot(rho, e0, linestyle="--", label=r"$E_0^{\rm U}(\rho)$")
ax.plot(rho, objective, linestyle=":",
        label=r"$E_0^{\rm U}(\rho)-\rho R_{\rm c}$, $R_{\rm c}=1/4$")
ax.scatter([rho_star], [e_r], s=18, color="C2", zorder=3)
ax.annotate(rf"$E_r^{{\rm U}}(1/4)\approx {e_r:.4f}$",
            (rho_star, e_r), xytext=(-56, 12),
            textcoords="offset points", fontsize=7.0)
ax.set_xlabel(r"Moment parameter $\rho$")
ax.set_ylabel(r"Exponent functions (bits/use)")
ax.legend(fontsize=6.4, frameon=False, loc="upper left")
finish(ax)
save(fig, "fig_ggn_gallager_functions.pdf")


# Figure 3(b): channel-averaged effective exponents
rows = read_csv("ggn_channel_averaged_exponent_mc.csv")
n = np.array([int(r["n"]) for r in rows], dtype=float)

fig, ax = plt.subplots(figsize=(3.45, 2.72))
handles = []
for key, marker, ls, color, offset, display in (
    ("matched", "o", "-", "C0", -0.08, r"Matched posterior order"),
    ("envelope", "s", "--", "C1", 0.08, r"$\mathcal V_{\rm exp}$-envelope order"),
):
    y = np.array([float(r[f"exponent_{key}"]) for r in rows])
    lo = np.array([float(r[f"exponent_{key}_ci95_low"]) for r in rows])
    hi = np.array([float(r[f"exponent_{key}_ci95_high"]) for r in rows])
    ax.plot(n, y, linestyle=ls, color=color, linewidth=1.1, zorder=1)
    h = ax.errorbar(n + offset, y, yerr=np.vstack((y - lo, hi - y)),
                    marker=marker, markersize=3.2, linestyle="none",
                    color=color, capsize=3.5, capthick=1.0,
                    elinewidth=1.1, label=display, zorder=3)
    handles.append(h)

handles.append(ax.axhline(e_r, linestyle=":", linewidth=1.0, color="C2",
                          label=r"$E_r^{\rm U}(1/4)$ (asymptotic)"))
ax.set_xlabel(r"Blocklength $n$")
ax.set_ylabel(r"Effective exponent $\widehat E_{\pi_n}^{(n)}$ (bits/use)")
ax.set_xticks(n)
ax.legend(handles=handles, fontsize=6.2, frameon=False, loc="upper right")
finish(ax)
save(fig, "fig_ggn_channel_averaged_exponent.pdf")

print("Regenerated six manuscript figures in", FIG)
