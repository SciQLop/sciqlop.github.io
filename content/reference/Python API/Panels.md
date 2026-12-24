---
title: Panels
---
A panel is a tab holding a stack of plots that share one time axis.

## Create, find, list, close

| Call | What it does |
|---|---|
| `create_plot_panel(name=None)` | Opens a new panel and returns its `PlotPanel`. A name already taken is made unique. |
| `list_plot_panels()` | The names of the open panels. |
| `plot_panel(name)` | Returns the panel with that tab name, or `None`. A non-string name raises `TypeError`. |
| `panel.name` | The panel's name, like `"Panel0"` (experimental). |
| `panel.close()` | Closes the panel cleanly (experimental). |
| `fluent.panel(name)` | A [[Plotting#Fluent builder|fluent builder]] over an existing panel. |

```python
flux = create_plot_panel(name="Flux")
list_plot_panels()            # ['Flux']
same = plot_panel("Flux")     # find it again later
```

Without a name, panels are called `Panel0`, `Panel1`, … in creation order.

## Time, navigation and export

| Member | What it does |
|---|---|
| `panel.time_range` | Get or set the panel's time range. The setter moves every plot. |
| `panel.duration` | Get or set the duration text of the time-range bar (for example `"1h"`). |
| `panel.step_forward(n=1)` / `panel.step_backward(n=1)` | Move the time range by `n` steps, like the bar's arrows. |
| `panel.zoom_limit_seconds` | Widest time span allowed, in seconds. `0` means unlimited. |
| `panel.catalog_mode` | Get or set the catalog mode: `"view"`, `"jump"` or `"edit"`. |
| `panel.is_busy()` | `True` while a graph is still fetching data (experimental). |
| `panel.wait_for_data(timeout=10.0, poll_interval=0.1)` | Waits until nothing is fetching. Returns `False` on timeout (experimental). |
| `panel.save(path)` | Saves the panel as `.png`, `.pdf`, `.jpg`, `.jpeg` or `.bmp`, picked from the extension. |
| `panel.save_template(name_or_path)` | Saves the layout as a template. See [[plot templates]]. |

```python
p.time_range = TimeRange("2015-10-16T13:00", "2015-10-16T13:10")
if p.wait_for_data(timeout=30):
    p.save("/tmp/mms_crossing.png")
```

> [!tip] Wide time ranges
> A panel clips spans wider than `zoom_limit_seconds`. If you push a range of several days, raise the limit
> first, but only when a limit is set. `0` already means unlimited.
> ```python
> span = 7 * 86400
> if 0 < p.zoom_limit_seconds < span:
>     p.zoom_limit_seconds = span
> ```

> [!info] New in 0.15
> - `panel.settle(timeout=None)` waits until the panel shows its data: downloaded, drawn and rescaled. It raises
>   `TimeoutError` after `timeout` seconds. `wait_for_data` now waits for the same thing, so an export right after it no
>   longer shows the old axis range.
> - `panel.save(path, width=1600, height=900)` picks the image size. Without a size, `panel.save(path, scale=2)` makes
>   the image twice as large as the panel, for a sharper picture.
>
> To make images from a script with no window, see [[Batch quick-looks]].

`save_template("my_layout")` writes `my_layout.json` in the templates folder. A name with a `/` is used as a
file path instead.

## Managing the plots of a panel

| Member | What it does |
|---|---|
| `panel.plots` | The panel's plots, top to bottom, as `TimeSeriesPlot`, `XYPlot` or `ProjectionPlot`. |
| `panel.move_plot(from_index, to_index)` | Moves a plot up or down. Negative indices count from the end. |
| `panel.remove_plot(i)` | Removes plot `i`. Negative indices count from the end. The plots below slide up. |
| `panel.add_sub_panel(orientation=Orientation.Horizontal)` | Adds a nested panel and returns it as a `PlotPanel` (experimental). |

```python
p.plots[1].y_scale_type = ScaleType.Logarithmic
p.move_plot(-1, 0)    # bring the last plot to the top
p.remove_plot(-1)     # drop the last plot
```

## Your own entries in the panel menu

`register_panel_menu(title, entries)` adds a submenu to every panel's right-click menu. `entries(panel)` returns
`(label, callback)` pairs. `unregister_panel_menu(title)` removes it.

```python
from SciQLop.user_api.plot import register_panel_menu

def entries(panel):
    return [("Save as PNG", lambda: panel.save(f"/tmp/{panel.name}.png"))]

register_panel_menu("My tools", entries)
```
