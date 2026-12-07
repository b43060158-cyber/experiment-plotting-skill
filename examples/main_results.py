from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
STYLE = ROOT / "skills" / "experiment-plotting" / "assets" / "main-results.mplstyle"
OUTPUT = Path(__file__).resolve().parent

models = ["Baseline", "Method A", "Method B", "Ours"]
low = np.array([18, 24, 29, 42])
medium = np.array([31, 34, 38, 35])
high = 100 - low - medium
colors = ("#5278B8", "#6BAED6", "#DCE6F1")

with plt.style.context(STYLE):
    fig, ax = plt.subplots()
    x = np.arange(len(models))
    ax.bar(x, low, color=colors[0], edgecolor="#777777", linewidth=0.45, label="Low")
    ax.bar(x, medium, bottom=low, color=colors[1], edgecolor="#777777", linewidth=0.45, label="Medium")
    ax.bar(x, high, bottom=low + medium, color=colors[2], edgecolor="#777777", linewidth=0.45, label="High")
    ax.set_xticks(x, models)
    ax.set_ylabel("Share of evaluations (%)")
    ax.set_ylim(0, 100)
    ax.grid(axis="y")
    fig.suptitle("Main Results", y=0.985)
    ax.legend(
        ncol=3,
        loc="lower center",
        bbox_to_anchor=(0.5, 1.03),
        handlelength=1.3,
        handletextpad=0.45,
        columnspacing=0.9,
        borderaxespad=0.2,
    )
    fig.tight_layout(rect=(0, 0, 1, 0.99), pad=0.2)
    fig.savefig(OUTPUT / "main-results.pdf")
    fig.savefig(OUTPUT / "main-results.png", dpi=600)
