# plt_configs

Six Matplotlib styles for slides, notebooks, and astronomy papers. Pick a style
before creating your figure. The colors, fonts, ticks, and export settings follow.

## Quick start

From the repository root, run `python install.py` with the Python environment
you use for plotting. Matplotlib is the only dependency for the styles.

```python
import matplotlib.pyplot as plt
import numpy as np

plt.style.use("3blue1brown")
x = np.linspace(0, 4 * np.pi, 500)
fig, ax = plt.subplots()
ax.plot(x, np.sin(x))
ax.set(xlabel="Phase (rad)", ylabel=r"$\sin(x)$")
fig.savefig("sine.png")
plt.show()
```

If your notebook was already open, run `plt.style.reload_library()` before
selecting a style. To try one without installing, use
`plt.style.use("styles/mnras.mplstyle")` from the repository root.

## Same wave, six styles

The color cycle starts with cyan and firebrick, followed by purple, green,
pink, cream, and golden yellow. The light styles use deeper shades for contrast
on white, including cocoa in place of cream. The swatches and style names
appear only in these examples.

|                               `3blue1brown`                               |                                 `white`                                  |
| :-----------------------------------------------------------------------: | :----------------------------------------------------------------------: |
|           ![White axes on black](example_figs/3blue1brown.png)            |              ![Black axes on white](example_figs/white.png)              |
|   [`3blue1brown_transparent`](example_figs/3blue1brown_transparent.png)   |        [`white_transparent`](example_figs/white_transparent.png)         |
| ![White axes over navy](example_figs/3blue1brown_transparent_preview.png) | ![Black axes over pale blue](example_figs/white_transparent_preview.png) |
|                              `mnras` · 84 mm                              |                               `aa` · 88 mm                               |
|              ![MNRAS single column](example_figs/mnras.png)               |                ![A&A single column](example_figs/aa.png)                 |

The transparent styles keep the text, ticks, and axes visible while clearing
both backgrounds. The blue backdrops are for the gallery. Click either
transparent style name for the original PNG.

For papers, `mnras` and `aa` use 8 pt serif labels and inward ticks. The widths
follow the single-column guidance for [MNRAS](https://academic.oup.com/mnras/pages/general_instructions)
and [A&A](https://www.aanda.org/doc_journal/instructions/aadoc.pdf#page=10).
Use `fig.savefig("figure.pdf")` to preserve the page width and vector lines.
Avoid `bbox_inches="tight"` when you need the exact width.

## Installation and updates

The installer copies the files in [styles/](styles/) into Matplotlib's
[stylelib directory](https://matplotlib.org/stable/users/explain/customizing.html#distributing-styles).
It skips identical files and stops if a local copy differs. Run
`python install.py --force` to replace those copies.

For a project-only installation, run these commands from the repository root.
Keep the same `MPLCONFIGDIR` set when you launch Python or Jupyter.

```bash
export MPLCONFIGDIR="$PWD/.mplconfig"
python install.py
```

## Customize

- Edit a `.mplstyle` file to adjust fonts, sizes, or ticks.
- To change the palettes, edit the HUSL values in [tools/palette.py](tools/palette.py)
  and run `python tools/palette.py` with Seaborn installed.
- Run `python tools/preview.py` to refresh [example_figs/](example_figs/) directly
  from the style files. Run `python -m pytest -q` to check installation and rendering.
