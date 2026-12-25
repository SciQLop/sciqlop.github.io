---
title: Keyboard and mouse
description: Every shortcut and mouse gesture of SciQLop on one page.
---
Press **F1** in SciQLop to see this list with your own changes. To change a shortcut, open
**Settings › Keyboard Shortcuts**. On macOS, use **⌘** instead of **Ctrl**.

One to remember: **Ctrl+K** opens the command palette, which finds every other action by name.

![[sciqlop_command_palette.png|The command palette, open over a plot panel, lists the matching actions as you type]]

## Mouse, on a plot

| Gesture | What it does |
|---|---|
| Wheel | Move in time |
| **Ctrl** + wheel | Zoom in time |
| **Shift** + wheel | Zoom the vertical axis |
| **Ctrl+Shift** + wheel | Move along the vertical axis |
| Wheel over an axis | Zoom that axis only |
| Drag | Move the plot |
| Click a curve, a plot or an axis | Select it; the **Properties** tab then shows its settings |
| Right-click | The panel's menu |
| Right-click an event | The event's menu: edit, zoom, copy, delete (new in 0.15) |
| **Shift** + click, in `Edit` mode | Start a new event; click again to finish it |

> [!watch]- Watch: the wheel and the keys
> ![[plot-keys-and-wheel.svg|Over a plot, the wheel moves in time and Ctrl plus the wheel zooms. M fits the axis under the mouse, L switches it to a log scale.]]

## Keys, with the mouse over a plot

| Key | What it does |
|---|---|
| **M** | Fit the axis under the mouse to the data |
| **L** | Switch the axis under the mouse between linear and log |
| **H** | Hide or show the selected curve |
| **O** | Give all plots the same height |
| **Esc** | Deselect, or cancel the event you are drawing |

## Keys, for the whole panel

| Key | What it does |
|---|---|
| **Ctrl+Shift+A** | Fit every plot to its data |
| **Ctrl+Shift+E** | Give all plots the same height |
| **Ctrl+Shift+H** | Show or hide the crosshair and its values |
| **Ctrl+Shift+M** | Next catalog mode: View, Jump, Edit |
| **Menu** or **Shift+F10** | The menu of the selected event (new in 0.15) |

## Keys, everywhere

| Key | What it does |
|---|---|
| **Ctrl+K** | Command palette |
| **Ctrl+N** | New plot panel (new in 0.15) |
| **Ctrl+Q** | Quit (new in 0.15) |
| **F11** | Full screen |
| **F1** | Shortcut list |
| **Del** | Delete the selected catalog or events, in the Catalogs tab |
| **Ctrl+Enter** | Send your message to the [[AI assistant]] |

## The right-click menu of a panel

- **Catalogs**: show or hide catalogs, change their mode and colours. See [[Catalogs]].
- **Autoscale & Layout**: fit the plots, or give them the same height.
- **Crosshair**: read the values under the mouse, on every plot at once.
- **Export**: PNG, PDF, or **Open in Speasy web viewer**, which gives you a link to share.
  **Copy Python code** is there too: the script that redraws the panel or one plot.
- **Properties**, **Inputs**, **Reduce**: change the plot under the mouse on the spot (new in 0.15).
- **Panel templates**: save the panel to reuse it. See [[plot templates]].
