---
title: Plots and graphs
---
# Plots

`panel.plots` and every `plot` call give you plot objects. `TimeSeriesPlot` and `XYPlot` share most of their
methods. `ProjectionPlot` is different.

## Common to time-series and XY plots

| Member | What it does |
|---|---|
| `plot.plot(...)` | Adds a graph to this plot. See below. |
| `plot.scatter(x, y, *, labels, name, colors, **kwargs)` | Adds a scatter graph, filled circles by default (experimental). |
| `plot.histogram2d(x, y, ...)` | Adds a 2D histogram to this plot (experimental). |
| `plot.waterfall(x, y, z, ...)` | Adds a waterfall to this plot (experimental). |
| `plot.add_hline(value, *, color=None, movable=False)` | Adds a horizontal line, returns a `HorizontalLine` (experimental). |
| `plot.remove_graph(graph)` | Removes a graph you got from `plot`, `scatter`, … (experimental). |
| `plot.set_x_range(lo, hi)` / `plot.set_y_range(lo, hi)` | Sets an axis range. Bounds are swapped if reversed. |
| `plot.y_scale_type` | `ScaleType.Linear` or `ScaleType.Logarithmic`. Settable. |
| `plot.set_axis_label(axis, label, unit=None)` | Labels `"x"`, `"y"`, `"y2"` or `"z"`. The unit shows as `label [unit]`. |
| `plot.set_axis_scale(axis, ScaleType.Logarithmic)` | Sets one axis to linear or log. |
| `plot.set_axis_range(axis, lo, hi)` | Sets one axis range. |
| `plot.set_axis_type(axis, AxisType.DateTime)` | `Linear`, `Logarithmic` or `DateTime`. |
| `plot.apply_hints(hints)` | Applies a `PlotHints` bundle (labels, units, scales) at once. |
| `plot.rescale_axes()` | Fits the axes to the visible data. Set the X or time range first. |
| `plot.replot()` | Forces a redraw. |
| `plot.overlay` | The plot's message overlay. See [Messages over a plot](#messages-over-a-plot). |
| `plot.plot_type` | `PlotType.TimeSeries` or `PlotType.XY`. |

The secondary Y axis on the right (experimental):

| Member | What it does |
|---|---|
| `plot.y2_visible` | Show or hide the right axis. |
| `plot.y2_scale_type` | Linear or log right axis. |
| `plot.set_y2_range(lo, hi)` | Right axis range. |
| `graph.y_axis = "y2"` | Move an existing line to the right axis. |

```python
from SciQLop.user_api.plot import ScaleType

b_plot, _ = p.plot(FGM)
_, n_graph = p.plot(DENSITY, plot_index=0)    # density on the same axes as B
n_graph.y_axis = "y2"                         # ... but against the right axis
b_plot.y2_visible = True
b_plot.y2_scale_type = ScaleType.Logarithmic
b_plot.set_y2_range(0.1, 100)
b_plot.set_axis_label("y", "B", "nT")
b_plot.set_axis_label("y2", "n", "cm^-3")
```

![[api_right_axis.png]]

A plot has a single colour scale. Adding a second colormap, histogram or waterfall to the same plot raises
`RuntimeError`. Colormaps cannot live on `y2`; `y_axis="y2"` is ignored for them.

## `TimeSeriesPlot`

The X axis is time and it is shared with the whole panel.

```python
graph = ts_plot.plot(*args, labels=None, name=None, colors=None, graph_type=None,
                     y_log_scale=False, z_log_scale=False, line_style=None, y_axis="y", **kwargs)
```

It accepts a product path, a function `f(start, stop)`, `(x, y)` or `(x, y, z)`. It returns the graph only, not a
tuple. With a product path, `labels=` raises `TypeError`; `name=` works on every path.

| Member | What it does |
|---|---|
| `ts_plot.time_range` | Get or set this plot's time range. |
| `ts_plot.set_x_range(start, stop)` | Same as setting `time_range`, with any datetime-like bounds. |
| `ts_plot.set_y_scale_type(scale)` | Same as `y_scale_type = scale`. |

## `XYPlot`

Any quantity on both axes. You usually get one from `panel.histogram2d` or `plot_type=PlotType.XY`.

```python
graph = xy_plot.plot(x, y)          # a curve
cmap = xy_plot.plot(x, y, z)        # a colormap
graph = xy_plot.plot(f)             # a function f(start, stop) -> (x, y)
```

A product path is rejected here with `ValueError`. `xy_plot.x_scale_type` and `xy_plot.y_scale_type` set the
scales.

## `ProjectionPlot`

A projection plot draws vector data as several 2-D projections, one panel per pair of components. Give it a
three-component product, like a velocity or a spacecraft position.

```python
VI = "speasy//cda//MMS//MMS1//DIS//MMS1_FPI_FAST_L2_DIS_MOMS//mms1_dis_bulkv_gse_fast"
proj, graph = p.plot_product(VI, plot_type=PlotType.Projection)
proj.set_x_range(-500, 500)
proj.set_y_range(-500, 500)
```

![[api_projection.png]]

| Member | What it does |
|---|---|
| `proj.plot(product)` | Adds a product. |
| `proj.set_x_range(lo, hi)` / `proj.set_y_range(lo, hi)` | Applies to every projection. |
| `proj.set_x_scale_type(scale)` / `proj.set_y_scale_type(scale)` | Applies to every projection. |
| `proj.set_axis_type(axis, axis_type)` | `axis` is `"x"` or `"y"`. |
| `proj.plot_time_colored_curve(x, y, t, *, z=None, name=None, colormap="viridis")` | A curve coloured by time (experimental). Needs one array per projection: pass `z` on a 3-projection plot. |

A projection plot has no `overlay`, no axis labels and no `y2` axis. That is by design: it is a different widget
from the other plots, a grid of 2-D projections, so those features don't exist there.

To draw an orbit around a planet with its magnetopause and bow shock, see [[Planetary scenes]].

## Messages over a plot

Every time-series and XY plot has an `overlay` for in-canvas messages.

```python
from SciQLop.user_api.plot import OverlayLevel, OverlayPosition, OverlaySizeMode

b_plot.overlay.show("Burst data only after 13:00", level=OverlayLevel.Warning,
                    size_mode=OverlaySizeMode.FitContent, position=OverlayPosition.Top)
b_plot.overlay.collapsible = True
b_plot.overlay.clear()
```

![[api_overlay_message.png]]

`show` and `clear` are experimental. `text`, `level`, `position` and `size_mode` read the current message.
`collapsible`, `collapsed` and `opacity` are settable. Don't keep the overlay object: read `plot.overlay` again
each time.

# Graphs

The second value returned by `plot` calls is a graph handle. Its type depends on what was drawn.

| Type | Members |
|---|---|
| `Graph` (lines, curves, scatter) | `name`, `data`, `set_data(x, y)`, `visible`, `y_axis`, `line_shape`, `gap_threshold` |
| `ColorMap` | `data`, `set_data(x, y, z)`, `visible` |
| `Histogram2D` | `data`, `set_data(x, y)`, `visible`, `z_log_scale`, `gradient`, `x_bin_edges`, `y_bin_edges` |
| `Waterfall` | `data`, `set_data(x, y, z)`, `visible`, `offsets`, `gain`, `normalize`, `colors`, `color`, `line_count` |

`plot.graphs` lists a plot's graphs in draw order, and `plot.remove_graph(plot.graphs[0])` removes the first one.
`plot.legend_visible = False` hides the legend.

```python
graph.visible = False
graph.set_data(t, y * 2)          # replace static data
x, y = graph.data
```

`set_data` replaces data you plotted from arrays. A graph fed by a product or a function gets new data on every
time range change.

Once its plot or panel is closed, a handle raises `ValueError: The graph does not exist anymore.` The same goes
for plots, panels and items.

## Colours and gradients

- Colours of primitives, waterfalls, timelines and overlays are strings: a name like `"red"`, `"#RRGGBB"`,
  `"#AARRGGBB"` (transparency first), or CSS `"rgb(46, 204, 113)"` and `"rgba(46, 204, 113, 0.5)"`. A colour SciQLop
  can't read raises `ValueError`.
- `colors=` on plot calls takes one colour per component. `QColor` objects are the safe choice there.
- Gradients are given by name: `hist.gradient = "viridis"`. Among them: `viridis`, `cividis`, `magma`, `inferno`,
  `plasma`, `turbo`, `coolwarm`, `jet`, `hot`, `cold`, `thermal` and `polar`. `SciQLopPlots.ColorGradient` values, like
  `ColorGradient.Hot`, work too.

## Styling a single line

> [!info] New in 0.15

`graph.lines` gives one handle per line of the graph. Each has a `color`, a `line_width`, a `line_style`, a `marker`, a
`marker_size` and a `marker_color`. The same names on the graph change all its lines at once.

```python
from SciQLop.user_api.plot import GraphLineStyle

b_graph.line_width = 2                               # every line
b_graph.lines[2].color = "#e74c3c"                   # Bz only
b_graph.lines[2].line_style = GraphLineStyle.Dash
```

## Steps and states

Data that holds its value until the next sample reads better as steps:

```python
from SciQLop.user_api.plot import LineShape

plot, mode = p.plot_data(t, instrument_mode, line_shape=LineShape.StepLeft, gap_threshold=0)
plot.set_axis_tick_labels("y", {0: "off", 1: "survey", 2: "burst"})
```

- `line_shape` is `Line`, `StepLeft`, `StepRight` or `StepCenter`.
- `gap_threshold=0` stops the line from breaking at long flat stretches.
- Both are also properties of the graph, so you can change them later.
- `set_axis_tick_labels` shows names instead of numbers. `None` restores the numbers.

## Interval timelines

A timeline draws named intervals on lanes, like the modes of several instruments under your data (experimental).

- `plot, tl = panel.add_timeline()` adds a plot made of lanes.
- `ts_plot.add_timeline()` adds a strip of lanes to an existing plot.

```python
plot, tl = p.add_timeline()
tl.set_intervals(start=["2015-10-16T10:00", "2015-10-16T12:00"],
                 stop=["2015-10-16T12:00", "2015-10-16T14:30"],
                 lane=["FGM", "FPI"], label=["survey", "burst"])
```

Times can be epoch seconds, `datetime64`, datetimes or date strings. `category=[...]` groups intervals by colour and
`ids=[...]` gives each one your own identifier.

`tl.on_edit`, `on_create`, `on_delete`, `on_hover` and `on_selection` report what the user does, with your ids. Edits
are proposals: the timeline only changes when you call `set_intervals` again.
