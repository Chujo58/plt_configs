"""Render the same sine wave and a palette key for each local style."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "example_figs"


def preview(style):
    with plt.style.context(style):
        fig, (ax, key) = plt.subplots(2, 1, gridspec_kw={"height_ratios": [12, 1]})
        x = np.linspace(0, 4 * np.pi, 500)
        ax.plot(x, np.sin(x))
        ax.set(
            title=style.stem,
            xlabel="Phase (rad)",
            ylabel=r"$\sin(x)$",
            xlim=(0, 4 * np.pi),
            ylim=(-1.2, 1.2),
            yticks=[-1, -0.5, 0, 0.5, 1],
        )
        ax.set_xticks(
            np.arange(5) * np.pi,
            ["0", r"$\pi$", r"$2\pi$", r"$3\pi$", r"$4\pi$"],
        )

        colors = plt.rcParams["axes.prop_cycle"].by_key()["color"]
        key.bar(range(len(colors)), np.ones(len(colors)), color=colors, width=0.94)
        key.margins(0)
        key.set_axis_off()

        fig.savefig(OUTPUT / f"{style.stem}.png", dpi=160)
        plt.close(fig)


if __name__ == "__main__":
    OUTPUT.mkdir(exist_ok=True)
    for path in sorted((ROOT / "styles").glob("*.mplstyle")):
        preview(path)
