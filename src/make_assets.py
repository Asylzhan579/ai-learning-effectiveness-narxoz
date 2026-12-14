"""Write the figures and LaTeX tables used in the paper from the pipeline results."""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

from src import process_data as p
from src import simulate

FIG, TAB = Path("paper/figures"), Path("paper/tables")
COLOR = {"AI": "#1f5fbf", "Conventional": "#d9730d"}
MARK = {"AI": "o", "Conventional": "s"}
LINE = {"AI": "-", "Conventional": "--"}
NAME = {"AI": "AI-assisted", "Conventional": "Conventional"}


def style() -> None:
    plt.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "Liberation Serif", "DejaVu Serif"],
                         "font.size": 8, "pdf.fonttype": 42, "axes.spines.top": False,
                         "axes.spines.right": False, "axes.linewidth": 0.6})


def save(fig, name: str) -> None:
    fig.savefig(FIG / f"{name}.pdf", bbox_inches="tight")
    fig.savefig(FIG / f"{name}.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def fig_scores(data) -> None:
    fig, ax = plt.subplots(figsize=(3.45, 2.1))
    x = np.arange(3)
    for c in p.CONDITIONS:
        v = data[data.condition == c][["pre_score", "post_score", "delayed_score"]].to_numpy()
        half = stats.t.ppf(0.975, len(v) - 1) * v.std(0, ddof=1) / np.sqrt(len(v))
        off = -0.04 if c == "AI" else 0.04
        ax.errorbar(x + off, v.mean(0), half, color=COLOR[c], marker=MARK[c], ls=LINE[c], capsize=2.5, label=NAME[c])
    ax.set_xticks(x, ["Pre-test", "Post-test", "Day 7"])
    ax.set_ylabel("Score (0–10)")
    ax.set_ylim(3, 8.5)
    ax.legend(frameon=False, loc="lower right")
    save(fig, "scores")


def fig_paired(data) -> None:
    fig, axes = plt.subplots(1, 3, figsize=(7.1, 2.0))
    for ax, (m, title) in zip(axes, [("norm_gain", "(a) Normalized gain"), ("delayed_score", "(b) Day-7 score"),
                                     ("study_time_min", "(c) Study time (min)")]):
        x = np.sort(p.differences(data, m).to_numpy())
        rank = np.arange(len(x))
        colors = [COLOR["AI"] if v > 0 else COLOR["Conventional"] if v < 0 else "0.5" for v in x]
        ax.bar(rank, x, color=colors, width=0.75)
        ax.axhline(x.mean(), color="black", lw=1, ls="--")
        ax.axhline(0, color="black", lw=0.5)
        ax.set_title(f"{title}: mean {x.mean():+.2f}", fontsize=8)
        ax.set_xticks([])
        ax.set_xlabel("Students (sorted)")
    axes[0].set_ylabel("AI − Conventional")
    fig.tight_layout(w_pad=1.0)
    save(fig, "paired")


def num(v: float, nd: int = 2, sign: bool = False) -> str:
    text = f"{v:+.{nd}f}" if sign else f"{v:.{nd}f}"
    return text.replace("-", "$-$")


def pval(v: float) -> str:
    return "$<$0.001" if v < 0.001 else f"{v:.3f}"


def table(name: str, spec: str, head: str, rows: list[str]) -> None:
    body = "\n".join(r + r" \\" for r in rows)
    (TAB / f"{name}.tex").write_text(
        f"\\begin{{tabular}}{{{spec}}}\n\\toprule\n{head} \\\\\n\\midrule\n{body}\n\\bottomrule\n\\end{{tabular}}\n",
        encoding="utf-8")


def tables(res: dict, mc) -> None:
    d, e = res["data"], res["effects"]
    rows = []
    for m, label, nd in [("pre_score", "Pre-test (0--10)", 2), ("post_score", "Post-test (0--10)", 2),
                         ("norm_gain", "Gain $g$", 2), ("delayed_score", "Day-7 $d$ (0--10)", 2),
                         ("retention_change", "$d-$post", 2), ("efficiency", "$g/t$ (min$^{-1}$)", 3),
                         ("study_time_min", "Time $t$ (min)", 1)]:
        c, a = (d.loc[d.condition == k, m] for k in ("Conventional", "AI"))
        r = e.loc[m]
        rows.append(f"{label} & {num(c.mean(), nd)}$\\pm${num(c.std(), nd)} & {num(a.mean(), nd)}$\\pm${num(a.std(), nd)}"
                    f" & {num(r.mean_diff, nd, True)} [{num(r.bca_low, nd, True)}, {num(r.bca_high, nd, True)}]")
    table("results", "@{}lccc@{}", r"Measure & Conv. & AI & $\bar\Delta$ [95\% BCa CI]", rows)
    rows = []
    for m, label in [("norm_gain", "Gain $g$ (primary)"), ("delayed_score", "Day-7 $d$"), ("efficiency", "$g/t$")]:
        r = e.loc[m]
        rows.append(f"{label} & {num(r.dz, 2, True)} & {pval(r.p_t)} & {pval(r.p_perm)} & {pval(r.p_wilcoxon)} & {pval(r.p_holm)}")
    table("tests", "@{}lccccc@{}", r"Outcome & $d_z$ & $p_t$ & $p_{\rm perm}$ & $p_W$ & $p_{\rm Holm}$", rows)
    adj = res["adjusted"].set_index(["metric", "model"])
    r = e.loc["delayed_score"]
    rows = [f"Unadjusted paired mean & {num(r.mean_diff, 2, True)} & [{num(r.t_low, 2, True)}, {num(r.t_high, 2, True)}] & {pval(r.p_t)}"]
    for model, label in [("period+module", "+ period, module"), ("period+module+pretest", "+ period, module, pre"),
                         ("period+module+posttest", "+ period, module, post")]:
        a = adj.loc[("delayed_score", model)]
        rows.append(f"{label} & {num(a.estimate, 2, True)} & [{num(a.low, 2, True)}, {num(a.high, 2, True)}] & {pval(a.p)}")
    s = res["sensitivity"].set_index("metric").loc["delayed_score"]
    rows.append(f"Pre-test $<8$ only ($n={int(s.n)}$) & {num(s.mean_diff, 2, True)} & -- & {pval(s.p_perm)}")
    table("adjusted", "@{}lccc@{}", r"Day-7 score model & $\hat\Delta$ & 95\% CI & $p$", rows)
    seq = d.drop_duplicates("participant_id").set_index("participant_id")["sequence"]
    by = {m: p.differences(d, m).groupby(seq).mean() for m in ["pre_score", "post_score", "norm_gain", "delayed_score"]}
    counts = seq.value_counts()
    rows = []
    for name in ["AI-A>Conv-B", "AI-B>Conv-A", "Conv-A>AI-B"]:
        label = name.replace(">", r"$\rightarrow$")
        rows.append(f"{label} & {counts[name]} & " + " & ".join(num(by[m][name], 2, True) for m in by))
    table("sequence", "@{}lccccc@{}", r"Sequence & $n$ & Pre & Post & $g$ & Day 7", rows)
    rows = []
    for _, m in mc.iterrows():
        rows.append(f"{m.scenario.capitalize()} & {m.reject_t:.3f} & {m.reject_adjusted:.3f} & {m.cover_t:.3f} & {m.cover_percentile:.3f}")
    table("montecarlo", "@{}lcccc@{}", r"Scenario & Rej.$_t$ & Rej.$_{\rm adj}$ & Cov.$_t$ & Cov.$_{\rm pct}$", rows)


def main() -> None:
    FIG.mkdir(parents=True, exist_ok=True)
    TAB.mkdir(parents=True, exist_ok=True)
    cfg = p.load_config()
    res = p.run_pipeline(cfg)
    style()
    fig_scores(res["data"])
    fig_paired(res["data"])
    tables(res, simulate.run(cfg["out_dir"]))
    print("figures and tables written to paper/")


if __name__ == "__main__":
    main()
