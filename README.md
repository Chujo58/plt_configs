# plt_configs

Six Matplotlib styles for slides, notebooks, and astronomy papers. They share
a seven-color cycle drawn from [3Blue1Brown's Manim palette](https://github.com/3b1b/manim/blob/master/manimlib/default_config.yml#L142-L198).
Only the sixth color changes between dark and light backgrounds.

## Quick start

Run the installer from the repository root in the Python environment you use
for plotting. The styles require only Matplotlib.

```bash
python install.py
```

Select a style **before creating the figure**. If your notebook was already
open during installation, run `plt.style.reload_library()` after importing
`matplotlib.pyplot` and before calling `plt.style.use()`.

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

To try a style without installing it, use a file path such as
`plt.style.use("styles/mnras.mplstyle")` from the repository root.

## Same wave, six styles

Use `3blue1brown` for a black background or `white` for a white one. The
swatches and style names appear only in the gallery.

|                               `3blue1brown`                               |                                 `white`                                  |
| :-----------------------------------------------------------------------: | :----------------------------------------------------------------------: |
|           ![White axes on black](example_figs/3blue1brown.png)            |              ![Black axes on white](example_figs/white.png)              |
|                         `3blue1brown_transparent`                         |                           `white_transparent`                            |
| ![White axes on a transparent background](example_figs/3blue1brown_transparent.png) | ![Black axes on a transparent background](example_figs/white_transparent.png) |
|                              `mnras` · 84 mm                              |                               `aa` · 88 mm                               |
|              ![MNRAS single column](example_figs/mnras.png)               |                ![A&A single column](example_figs/aa.png)                 |

The middle row shows the original transparent PNGs, so the page color shows
through. View `3blue1brown_transparent` in dark mode to see its white labels
and axes. View `white_transparent` in light mode to see its black labels and axes.

For papers, `mnras` and `aa` use 8 pt serif labels and inward ticks. The widths
follow the single-column guidance for [MNRAS](https://academic.oup.com/mnras/pages/general_instructions)
and [A&A](https://www.aanda.org/doc_journal/instructions/aadoc.pdf#page=10).
Use `fig.savefig("figure.pdf")` to preserve the page width and vector lines.
Avoid `bbox_inches="tight"` when you need the exact width.

## Color cycle

The swatches run from left to right in plotting order. To reuse a color
explicitly, pass its Matplotlib code, for example `ax.plot(x, y, color="C2")`
for purple.

| Matplotlib | Manim color | Dark background | Light background |
| :--- | :--- | :--- | :--- |
| `C0` | `BLUE_C` | `#58C4DD` | `#58C4DD` |
| `C1` | `RED_C` | `#FC6255` | `#FC6255` |
| `C2` | `PURPLE_B` | `#B189C6` | `#B189C6` |
| `C3` | `GREEN_C` | `#83C167` | `#83C167` |
| `C4` | `MAROON_A` | `#ECABC1` | `#ECABC1` |
| `C5` | `WHITE` / `GREY_D` | `#FFFFFF` | `#444444` |
| `C6` | `YELLOW_D` | `#F4D345` | `#F4D345` |

Both `3blue1brown` styles use white for `C5`. The other four use dark gray
so the sixth line stays visible on white. Transparent styles keep their
assigned colors regardless of the background you place them on.

## Update installed styles

The installer copies the files in [styles/](styles/) into Matplotlib's
[stylelib directory](https://matplotlib.org/stable/users/explain/customizing.html#distributing-styles).
It skips identical files and stops if a local copy differs. To pick up the
new palette after updating this repository, save any edits to your installed
copies first, then run `python install.py --force` to replace them.

For a project-only installation, run these commands from the repository root.
Keep the same `MPLCONFIGDIR` set when you launch Python or Jupyter.

```bash
export MPLCONFIGDIR="$PWD/.mplconfig"
python install.py
```

## Customize

- Edit a `.mplstyle` file to adjust fonts, sizes, or ticks.
- To change the palette, edit the hex values in [tools/palette.py](tools/palette.py)
  and run `python tools/palette.py`.
- Run `python tools/preview.py` to refresh [the gallery](example_figs/) directly
  from the style files.
- Run `python -m pytest -q` to check installation, color order, and rendering.
