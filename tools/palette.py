"""Regenerate only the color cycles in the style sheets."""

from pathlib import Path


def cycle(dark):
    # https://github.com/3b1b/manim/blob/master/manimlib/default_config.yml
    # Omit the leading hash because it starts a comment in a style sheet.
    colors = [
        "58c4dd",  # BLUE_C
        "fc6255",  # RED_C
        "b189c6",  # PURPLE_B
        "83c167",  # GREEN_C
        "ecabc1",  # MAROON_A
        "ffffff" if dark else "444444",  # WHITE or GREY_D
        "f4d345",  # YELLOW_D
    ]
    return f"axes.prop_cycle: cycler('color', {colors})"


if __name__ == "__main__":
    styles = Path(__file__).resolve().parents[1] / "styles"
    for path in sorted(styles.glob("*.mplstyle")):
        lines = path.read_text().splitlines()
        index, = (i for i, line in enumerate(lines) if line.startswith("axes.prop_cycle:"))
        lines[index] = cycle(dark=path.stem.startswith("3blue1brown"))
        path.write_text("\n".join(lines) + "\n")
