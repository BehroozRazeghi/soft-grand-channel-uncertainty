"""Draw the eight figure panels of the paper from the files in data/, as PDF and PNG.

Usage:
    python scripts/regenerate_figures.py                           # all panels
    python scripts/regenerate_figures.py fig_bsc_excess_exponent   # selected panels

Panel (figures/)                   Figure    Data (data/)
fig_gg_order_reversal              1(a)      ggn_order_reversal.csv
fig_gg_rank_regret                 1(b)      ggn_finite_class_regret.csv
fig_bsc_effective_exponent         2(a)      bsc_two_channel_example.csv, bsc_exponent_vs_rate.csv
fig_bsc_error_ratio                2(b)      bsc_two_channel_example.csv
fig_bsc_exponent_vs_rate           3(a)      bsc_exponent_vs_rate.csv, bsc_constants.csv
fig_bsc_excess_exponent            3(b)      bsc_excess_exponent_vs_rate.csv
fig_gg_gallager_functions          4(a)      ggn_gallager_curve.csv, ggn_gallager_optimum.csv
fig_gg_error_ratio                 4(b)      ggn_mc_summary.csv

Labels are set in Matplotlib's STIX fonts; LaTeX is not needed. Existing panels are replaced.
"""
from pathlib import Path
import csv
import sys

import matplotlib as mpl
mpl.use("pdf")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]

mpl.rcParams.update({
    "text.usetex": False,
    "font.family": "STIXGeneral",
    "mathtext.fontset": "stix",
    "font.size": 9.0,
    "axes.labelsize": 9.0,
    "legend.fontsize": 8.0,
    "xtick.labelsize": 8.0,
    "ytick.labelsize": 8.0,
    "lines.linewidth": 1.25,
    "lines.markersize": 4.2,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "legend.frameon": False,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

PDF_METADATA = {"Creator": "Soft GRAND under Channel Uncertainty", "CreationDate": None, "ModDate": None}
FIGSIZE = (3.45, 2.7)
GREY = "0.35"


def read_csv(name):
    with open(ROOT / "data" / name, newline="") as f:
        return list(csv.DictReader(f))


def column(rows, key):
    return np.array([float(r[key]) for r in rows])


def constants(name):
    return {r["quantity"]: float(r["value"]) for r in read_csv(name)}


def finish(ax):
    ax.grid(True, color="0.85", linewidth=0.5)
    ax.set_axisbelow(True)
    ax.tick_params(direction="out")


def fig_order_reversal():
    rows = read_csv("ggn_order_reversal.csv")
    beta, cost_a, cost_b = column(rows, "beta"), column(rows, "cost_eA"), column(rows, "cost_eB")
    diff = cost_a - cost_b
    i = np.where(np.sign(diff[:-1]) != np.sign(diff[1:]))[0][0]
    beta_cross = beta[i] - diff[i] * (beta[i + 1] - beta[i]) / (diff[i + 1] - diff[i])
    fig, ax = plt.subplots(figsize=FIGSIZE, layout="constrained")
    ax.plot(beta, cost_a, color="C0", label=r"$c_\beta(e_A)=\ell_\beta(2)$")
    ax.plot(beta, cost_b, color="C1", linestyle="--", label=r"$c_\beta(e_B)=2\,\ell_\beta(0.6)$")
    ax.axvline(beta_cross, linestyle=":", linewidth=1.0, color=GREY)
    ax.text(beta_cross + 0.02, 6.6, rf"$\beta\approx{beta_cross:.3f}$", color=GREY, fontsize=8.0, va="center")
    ax.set_xlabel(r"Shape $\beta$")
    ax.set_ylabel(r"Cost of the noise effect")
    ax.set_xticks([1.0, 1.25, 1.5, 1.75, 2.0])
    ax.legend(loc="lower right")
    finish(ax)
    return fig


def fig_rank_regret():
    rows = read_csv("ggn_finite_class_regret.csv")
    n = column(rows, "n")
    fig, ax = plt.subplots(figsize=FIGSIZE, layout="constrained")
    ax.plot(n, np.zeros_like(n), color="C0", marker="o", label=r"Envelope order")
    ax.plot(n, column(rows, "mix_excess"), color="C1", marker="s", markerfacecolor="none",
            markersize=7.0, linestyle="--", label=r"Equal-weight mixture order")
    ax.plot(n, column(rows, "plugin_beta1p5_excess"), color="C2", marker="^", linestyle="-.",
            label=r"Matched order of $(\beta,\sigma)=(1.5,1)$")
    ax.plot(n, column(rows, "plugin_beta2_excess"), color="C3", marker="v", linestyle=":",
            label=r"Matched order of $(\beta,\sigma)=(2,1)$")
    ax.set_xlabel(r"Blocklength $n$")
    ax.set_ylabel(r"Excess guesswork regret (bits)")
    ax.set_xticks(n)
    ax.set_ylim(-0.25, 4.5)
    ax.legend(loc="upper left")
    finish(ax)
    return fig


def fig_bsc_exponent():
    rows = read_csv("bsc_two_channel_example.csv")
    limits = read_csv("bsc_exponent_vs_rate.csv")
    at_rate = next(r for r in limits if abs(float(r["rate"]) - 0.05) < 1e-9)
    n = column(rows, "n")
    fig, ax = plt.subplots(figsize=FIGSIZE, layout="constrained")
    every = 6
    ax.plot(n, column(rows, "exponent_matched"), color="C0", marker="o", markevery=every, label=r"Matched order")
    ax.plot(n, column(rows, "exponent_tilt"), color="C1", marker="s", markerfacecolor="none",
            markersize=6.5, markevery=every, linestyle="--", label=r"Tilt-closed envelope order")
    ax.plot(n, column(rows, "exponent_merged_lower"), color="C2", marker="^", markevery=every,
            linestyle="-.", label=r"Merged order")
    ax.plot(n, column(rows, "exponent_minimax_orders_upper"), color="0.15", linestyle=(0, (5, 1.5, 1, 1.5, 1, 1.5)),
            label=r"Bound, minimax-regret orders")
    ax.plot(n, column(rows, "exponent_envelope"), color="C3", marker="v", markevery=every,
            linestyle=":", label=r"Two-channel envelope order")
    for key, text, x, ha in (("Er_matched", r"$E_r(0.05;W_{0.1})=%.3f$", 300, "right"),
                             ("E_envelope", r"$E_{\rm env}=%.3f$", 300, "right")):
        value = float(at_rate[key])
        ax.axhline(value, color=GREY, linewidth=0.8)
        ax.text(x, value - 0.006, text % value, color=GREY, fontsize=8.0, va="top", ha=ha)
    ax.set_xlabel(r"Blocklength $n$")
    ax.set_ylabel(r"Effective exponent (bits)")
    ax.set_xticks([15, 100, 200, 300])
    ax.set_ylim(0.1, 0.52)
    ax.legend(loc="upper right")
    finish(ax)
    return fig


def fig_bsc_ratio():
    rows = read_csv("bsc_two_channel_example.csv")
    n = column(rows, "n")
    fig, ax = plt.subplots(figsize=FIGSIZE, layout="constrained")
    every = 6
    ax.semilogy(n, column(rows, "ratio_tilt"), color="C1", marker="s", markerfacecolor="none",
                markersize=6.5, markevery=every, linestyle="--", label=r"Tilt-closed envelope order")
    ax.semilogy(n, column(rows, "ratio_merged_upper"), color="C2", marker="^", markevery=every,
                linestyle="-.", label=r"Merged order")
    ax.semilogy(n, 10.0 ** column(rows, "log10_ratio_minimax_orders_lower"), color="0.15",
                linestyle=(0, (5, 1.5, 1, 1.5, 1, 1.5)), label=r"Bound, minimax-regret orders")
    ax.semilogy(n, 10.0 ** column(rows, "log10_ratio_envelope"), color="C3", marker="v",
                markevery=every, linestyle=":", label=r"Two-channel envelope order")
    ax.set_xlabel(r"Blocklength $n$")
    ax.set_ylabel(r"Error probability / matched")
    ax.set_xticks([15, 100, 200, 300])
    ax.set_ylim(0.5, 1e13)
    ax.set_yticks([1, 1e3, 1e6, 1e9, 1e12])
    ax.legend(loc="upper left")
    finish(ax)
    return fig


def fig_bsc_rate():
    rows = read_csv("bsc_exponent_vs_rate.csv")
    c = constants("bsc_constants.csv")
    rate = column(rows, "rate")
    er, env, bound = column(rows, "Er_matched"), column(rows, "E_envelope"), column(rows, "bound_minimax_orders")
    fig, ax = plt.subplots(figsize=FIGSIZE, layout="constrained")
    ax.plot(rate, er, color="C0", label=r"Matched order, $E_r(R;W_{0.1})$")
    below = rate <= c["R_minimax_loss"]
    ax.plot(rate[below], bound[below], color="0.15", linestyle=(0, (5, 1.5, 1, 1.5, 1, 1.5)),
            label=r"Best order with minimax regret")
    ax.plot(rate, env, color="C3", linestyle=":", linewidth=1.6, label=r"Two-channel envelope order")
    for x, text in ((c["R_minimax_loss"], r"$R_{\rm mm}$"), (c["R_0"], r"$R_0$")):   # values in the caption
        ax.axvline(x, color=GREY, linewidth=0.8, linestyle=":")
        ax.text(x + 0.006, 0.205, text, color=GREY, fontsize=8.0, va="center", ha="left")
    ax.set_xlabel(r"Rate $R$ (bits per channel use)")
    ax.set_ylabel(r"Error exponent (bits)")
    ax.set_xlim(0.0, 0.55)
    ax.set_ylim(0.0, 0.33)
    ax.legend(loc="upper right")
    finish(ax)
    return fig


def fig_bsc_excess():
    rows = read_csv("bsc_excess_exponent_vs_rate.csv")
    rate, er = column(rows, "rate"), column(rows, "Er_matched")
    fig, ax = plt.subplots(figsize=FIGSIZE, layout="constrained")
    ax.plot(rate, er, color="C0", label=r"$\delta\leq\delta_c$: $E_r(R;W_{0.1})$")
    curves = (("Estar_delta_0.08", r"$\delta=0.08$", "C2", (0, (4, 1.5))),
              ("Estar_delta_0.12", r"$\delta=0.12$", "C1", (0, (1.2, 1.2))),
              ("Estar_delta_inf", r"$\delta\geq0.1467$ (minimax regret)", "0.15", (0, (5, 1.5, 1, 1.5, 1, 1.5))))
    for key, label, color, style in curves:      # each curve is shown where it is below E_r
        y = column(rows, key)
        below = y < er - 1e-9
        ax.plot(rate[below], y[below], color=color, linestyle=style, label=label)
    ax.set_xlabel(r"Rate $R$ (bits per channel use)")
    ax.set_ylabel(r"Error exponent $E^{\star}\!(R,\delta)$ (bits)")
    ax.set_xlim(0.0, 0.3)
    ax.set_ylim(0.0, 0.33)
    ax.legend(loc="upper right")
    finish(ax)
    return fig


def fig_gallager():
    rows = read_csv("ggn_gallager_curve.csv")
    opt = read_csv("ggn_gallager_optimum.csv")[0]
    rho_star, er = float(opt["rho_star"]), float(opt["Er_bits"])
    rho = column(rows, "rho")
    fig, ax = plt.subplots(figsize=FIGSIZE, layout="constrained")
    ax.plot(rho, column(rows, "Lambda_m_bits"), color="C0", label=r"$\Lambda_W(\rho)$")
    ax.plot(rho, column(rows, "E0_bits"), color="C1", linestyle="--", label=r"$E_0(\rho;W)$")
    ax.plot(rho, column(rows, "E0_minus_rho_R_bits"), color="C2", linestyle=":",
            label=r"$E_0(\rho;W)-\rho R$, $R=1/4$")
    ax.plot([rho_star], [er], marker="o", color="C2", linestyle="none")
    ax.annotate(rf"$E_r\approx{er:.4f}$", (rho_star, er), xytext=(-52, -13),
                textcoords="offset points", fontsize=8.0)
    ax.set_xlabel(r"Moment order $\rho$")
    ax.set_ylabel(r"Bits")
    ax.set_ylim(-0.02, 0.68)
    ax.legend(loc="upper left")
    finish(ax)
    return fig


def fig_gg_ratio():
    rows = read_csv("ggn_mc_summary.csv")
    n = column(rows, "n")
    fig, ax = plt.subplots(figsize=FIGSIZE, layout="constrained")
    handles = []
    for key, marker, ls, color, offset, fill, name in (
        ("envelope_class", "v", ":", "C3", -0.25, "C3", r"Envelope order of $\Theta_{\rm c}$"),
        ("merged", "^", "-.", "C2", 0.0, "C2", r"Merged order"),
        ("envelope_tilt", "s", "--", "C1", 0.25, "none", r"Envelope order of $\widetilde\Theta_{\rm c}$ (enlarged class)"),
    ):
        y = 100.0 * (column(rows, f"ratio_{key}") - 1.0)
        half = 100.0 * 1.96 * column(rows, f"ratio_{key}_se")
        ax.plot(n, y, linestyle=ls, color=color, linewidth=1.0, zorder=1)
        handles.append(ax.errorbar(n + offset, y, yerr=half, marker=marker, markersize=4.5,
                                   markerfacecolor=fill, linestyle="none", color=color,
                                   capsize=3.0, elinewidth=1.0, label=name, zorder=3))
    ax.set_xlabel(r"Blocklength $n$")
    ax.set_ylabel(r"Excess error probability ($\%$ of matched)")
    ax.set_xticks(n)
    ax.set_ylim(0.0, 8.0)
    ax.legend(handles=handles, loc="upper left")
    finish(ax)
    return fig


FIGURES = {
    "fig_gg_order_reversal": fig_order_reversal,
    "fig_gg_rank_regret": fig_rank_regret,
    "fig_bsc_effective_exponent": fig_bsc_exponent,
    "fig_bsc_error_ratio": fig_bsc_ratio,
    "fig_bsc_exponent_vs_rate": fig_bsc_rate,
    "fig_bsc_excess_exponent": fig_bsc_excess,
    "fig_gg_gallager_functions": fig_gallager,
    "fig_gg_error_ratio": fig_gg_ratio,
}


def main(names):
    unknown = [name for name in names if name not in FIGURES]
    if unknown:
        sys.exit("unknown panel: " + ", ".join(unknown) + "\navailable: " + ", ".join(FIGURES))
    out = ROOT / "figures"
    out.mkdir(exist_ok=True)
    selected = names or list(FIGURES)
    for name in selected:
        fig = FIGURES[name]()
        fig.savefig(out / f"{name}.pdf", metadata=PDF_METADATA)
        fig.savefig(out / f"{name}.png", dpi=300, metadata={"Software": None})
        plt.close(fig)
    print(f"{len(selected)} panel(s) written to {out}")


if __name__ == "__main__":
    main(sys.argv[1:])
