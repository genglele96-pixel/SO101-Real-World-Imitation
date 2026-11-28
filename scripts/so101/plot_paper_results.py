"""Export publication figures from the released SO-101 training records."""

import argparse
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator, StrMethodFormatter


ROOT = Path(__file__).resolve().parents[2]
POLICY_STYLE = {
    "ACT": {"color": "#0072B2", "linestyle": "-", "marker": "o"},
    "SmolVLA": {"color": "#D55E00", "linestyle": "--", "marker": "s"},
}
STYLE = {
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "text.color": "#17212D",
    "axes.labelcolor": "#17212D",
    "axes.edgecolor": "#62707D",
    "axes.linewidth": 0.65,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.axisbelow": True,
    "axes.grid": True,
    "grid.color": "#DCE3EA",
    "grid.linewidth": 0.55,
    "xtick.color": "#344150",
    "ytick.color": "#344150",
    "xtick.major.width": 0.65,
    "ytick.major.width": 0.65,
    "xtick.minor.width": 0.45,
    "figure.facecolor": "white",
    "savefig.facecolor": "white",
    "pdf.fonttype": 42,
}


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def label_panel(ax, letter, title):
    ax.set_title(f"{letter}   {title}", loc="left", fontsize=10.5, fontweight="bold", pad=8)


def training_loss_figure(results):
    logs = {
        "ACT": "act_training_metrics.csv",
        "SmolVLA": "training_metrics.csv",
    }
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.9), sharex=True)
    for letter, ax, (name, filename) in zip("ab", axes, logs.items()):
        rows = read_csv(results / filename)
        steps = [int(row["step"]) / 1_000 for row in rows]
        losses = [float(row["loss"]) for row in rows]
        ax.plot(steps, losses, color=POLICY_STYLE[name]["color"], linewidth=1.15)
        ax.set_yscale("log")
        ax.set_xlim(0, 50)
        ax.set_xticks(range(0, 51, 10))
        ax.set_xlabel("Training updates (×10³)")
        ax.set_ylabel("Training loss")
        label_panel(ax, letter, name)
    fig.subplots_adjust(left=0.11, right=0.98, bottom=0.25, top=0.87, wspace=0.39)
    fig.text(
        0.5, 0.055, "Distinct loss objectives, each on its own log scale. Logs every 200 updates (ACT) and 100 (SmolVLA).",
        ha="center", fontsize=8, color="#465564",
    )
    return fig


def checkpoint_action_fit_figure(results):
    rows = read_csv(results / "checkpoint_metrics.csv")
    policies = {
        name: sorted((row for row in rows if row["model"] == name), key=lambda row: int(row["step"]))
        for name in POLICY_STYLE
    }
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.05), sharex=True, sharey=True)
    for letter, ax, (metric, title) in zip("ab", axes, (
        ("normalized_mae", "Normalized MAE"),
        ("normalized_rmse", "Normalized RMSE"),
    )):
        for name, checkpoints in policies.items():
            ax.plot(
                [int(row["step"]) / 1_000 for row in checkpoints],
                [float(row[metric]) for row in checkpoints],
                label=name, linewidth=1.3, markersize=4.5, **POLICY_STYLE[name],
            )
        ax.set_xticks(range(10, 51, 10))
        ax.set_xlim(8, 52)
        ax.yaxis.set_major_locator(MaxNLocator(5))
        ax.yaxis.set_major_formatter(StrMethodFormatter("{x:.2f}"))
        ax.set_xlabel("Checkpoint updates (×10³)")
        label_panel(ax, letter, title)
    axes[0].set_ylim(bottom=0)
    axes[0].set_ylabel("Normalized action error")
    fig.legend(
        *axes[0].get_legend_handles_labels(), loc="upper center",
        bbox_to_anchor=(0.5, 0.998), ncol=2, frameon=False, fontsize=9,
    )
    fig.subplots_adjust(left=0.12, right=0.98, bottom=0.245, top=0.79, wspace=0.17)
    fig.text(
        0.5, 0.055, "15 observations from five training episodes · 50-step prediction horizon",
        ha="center", fontsize=8, color="#465564",
    )
    return fig


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, default=ROOT / "results/so101")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "media/so101/paper")
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with plt.rc_context(STYLE):
        for stem, build in (
            ("training-loss", training_loss_figure),
            ("checkpoint-action-fit", checkpoint_action_fit_figure),
        ):
            figure = build(args.results)
            figure.savefig(
                args.output_dir / f"{stem}.png", dpi=300, metadata={"Software": "SO-101 result figures"},
            )
            figure.savefig(
                args.output_dir / f"{stem}.pdf",
                metadata={"Creator": "SO-101 result figures", "CreationDate": None, "ModDate": None},
            )
            plt.close(figure)


if __name__ == "__main__":
    main()
