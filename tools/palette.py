"""Regenerate only the color cycles in the style sheets."""

from pathlib import Path

import seaborn as sns

# HUSL hue, saturation, lightness on white, lightness on black.
COLORS = [
    (228, 98, 50, 78),  # cyan
    (16, 85, 39, 61),   # firebrick
    (277, 74, 38, 63),  # purple
    (119, 78, 50, 79),  # green
    (345, 85, 49, 75),  # pink
    (40, 35, 28, 94),   # cocoa on white, cream on black
    (63, 98, 54, 85),   # golden yellow
]


def cycle(dark):
    colors = []
    for hue, saturation, on_white, on_black in COLORS:
        lightness = on_black if dark else on_white
        color = sns.husl_palette(1, h=hue / 359, s=saturation / 99, l=lightness / 99)
        # A hash starts a comment in a Matplotlib style sheet.
        colors.append(color.as_hex()[0].lstrip("#"))
    return f"axes.prop_cycle: cycler('color', {colors})"


if __name__ == "__main__":
    styles = Path(__file__).resolve().parents[1] / "styles"
    for path in sorted(styles.glob("*.mplstyle")):
        lines = path.read_text().splitlines()
        index, = (i for i, line in enumerate(lines) if line.startswith("axes.prop_cycle:"))
        lines[index] = cycle(dark=path.stem.startswith("3blue1brown"))
        path.write_text("\n".join(lines) + "\n")
