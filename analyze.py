"""Recreate the route comparison from reported summary measurements."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent
ORDER = ["CFO/rGO-D", "CFO/rGO-OP"]


def load_routes():
    materials = pd.read_csv(ROOT / "data/materials.csv", index_col="material")
    routes = pd.read_csv(ROOT / "data/routes.csv", index_col="material")
    if len(materials) != 6 or sorted(routes.index) != ORDER:
        raise ValueError("Expected six materials and two distinct synthesis routes.")
    data = routes.join(materials, validate="one_to_one").loc[ORDER]
    for values in [materials.final_removal_pct, data.second_series_removal_pct]:
        if not values.between(0, 100).all():
            raise ValueError("Removal percentages must be between 0 and 100.")
    if data.isna().any().any() or not data.estimated_hours_after_GO.gt(0).all():
        raise ValueError("Check missing observations and processing times.")
    return data


def main():
    data = load_routes()
    seq, pot = data.estimated_hours_after_GO
    print(f"Estimated processing time saved: {seq-pot:g} h ({100*(seq-pot)/seq:.1f}%)")
    panels = [
        ("estimated_hours_after_GO", "Processing time (h)", 60, "%.0f"),
        ("final_removal_pct", "Removal · series 1 (%)", 110, "%.2f"),
        ("second_series_removal_pct", "Removal · series 2 (%)", 110, "%.1f"),
    ]
    fig, axes = plt.subplots(1, 3, figsize=(11, 4))
    for ax, (column, title, limit, fmt) in zip(axes, panels):
        values = data[column]
        if column.endswith("_pct"):
            gap = values.iloc[0] - values.iloc[1]
            print(f"{title}: sequential minus one-pot = {gap:.2f} percentage points")
        bars = ax.bar(["Sequential", "One-pot"], values, width=.58,
                      color=["#234674", "#00796c"])
        ax.bar_label(bars, fmt=fmt, padding=4)
        ax.set_ylim(0, limit)
        ax.set_title(title, pad=12)
        ax.spines[["top", "right"]].set_visible(False)
    fig.suptitle("CFO/rGO  |  Two preparation routes", fontsize=16)
    fig.tight_layout(pad=1.4)
    (ROOT / "figures").mkdir(exist_ok=True)
    matplotlib.rcParams["svg.fonttype"] = "none"
    matplotlib.rcParams["svg.hashsalt"] = "cfo-rgo"
    fig.savefig(ROOT / "figures/results.svg", metadata={"Date": None})
    plt.close(fig)


if __name__ == "__main__":
    main()
