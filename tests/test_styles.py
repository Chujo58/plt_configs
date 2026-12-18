"""Exercise installation and rendering without changing user styles."""

import io
import os
from pathlib import Path
import subprocess
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import pytest

ROOT = Path(__file__).resolve().parents[1]
NAMES = {"3blue1brown", "3blue1brown_transparent", "white", "white_transparent", "aa", "mnras"}


def install(config, *args):
    return subprocess.run(
        [sys.executable, str(ROOT / "install.py"), *args],
        cwd=config,
        env=dict(os.environ, MPLCONFIGDIR=str(config), MPLBACKEND="Agg"),
        capture_output=True,
        text=True,
    )


def test_install_and_update(tmp_path):
    result = install(tmp_path)
    assert result.returncode == 0, result.stderr
    directory = tmp_path / "stylelib"
    assert {p.stem for p in directory.glob("*.mplstyle")} == NAMES
    assert install(tmp_path).returncode == 0

    custom = directory / "aa.mplstyle"
    custom.write_text("font.size: 14\n")
    assert install(tmp_path).returncode != 0
    assert custom.read_text() == "font.size: 14\n"
    assert install(tmp_path, "--force").returncode == 0
    assert custom.read_bytes() == (ROOT / "styles" / custom.name).read_bytes()


@pytest.mark.parametrize("name", sorted(NAMES))
def test_render(name, caplog):
    path = ROOT / "styles" / f"{name}.mplstyle"
    settings = mpl.rc_params_from_file(path, fail_on_error=True, use_default_template=False)
    assert not caplog.records
    dark = name.startswith("3blue1brown")
    clear = name.endswith("_transparent")
    ink = "white" if dark else "black"
    background = "none" if clear else "black" if dark else "white"

    # Each style should restore the full frame even after a style that hides it.
    hidden = {f"axes.spines.{side}": False for side in ("left", "bottom", "top", "right")}
    with plt.style.context([hidden, settings], after_reset=True):
        fig, ax = plt.subplots()
        ax.set(xlabel="Time", ylabel="Flux")
        lines = [ax.plot([0, 1], [i, i])[0] for i in range(8)]
        colors = [line.get_color() for line in lines]
        assert colors[:7] == [
            "#58c4dd", "#fc6255", "#b189c6", "#83c167", "#ecabc1",
            "#ffffff" if dark else "#444444",
            "#f4d345",
        ]
        assert colors[0] == colors[7]
        assert fig.get_facecolor() == ax.get_facecolor() == mpl.colors.to_rgba(background)
        for spine in ax.spines.values():
            assert spine.get_visible()
            assert spine.get_edgecolor() == mpl.colors.to_rgba(ink)
        assert ax.xaxis.label.get_color() == ax.yaxis.label.get_color() == ink
        assert ax.get_xticklines()[0].get_color() == ax.get_yticklabels()[0].get_color() == ink
        assert mpl.rcParams["text.color"] == ink
        if name in ("mnras", "aa"):
            width = 84 if name == "mnras" else 88
            assert fig.get_figwidth() * 25.4 == pytest.approx(width, abs=0.001)

        png = io.BytesIO()
        fig.savefig(png, format="png", dpi=80)
        plt.close(fig)
        png.seek(0)
        pixels = plt.imread(png)
        assert pixels[0, 0, 3] == (0 if clear else 1)
        assert pixels[:, :, 3].max() == 1
