---
title: Basic plotting workflow
---
In this tutorial you plot the magnetic field that the ACE spacecraft measured in the solar wind on a stormy day of May 2023.
Then you move around in the data. It takes about ten minutes, and no code. This is what you get:

![[plot_2plots.png]]

# Your first plot

## 1. Open a panel

A **panel** is the area that holds your plots. SciQLop starts on its welcome page: click **New plot panel**.

![[welcome.png]]

Later, the **+** button next to the tabs or **Ctrl+N** does the same. The rest of the welcome page is described in
[[Workspaces and plugins#The welcome page|Workspaces and plugins]].

## 2. Choose the time

The controls at the bottom of the panel set what it shows. Type `2023-05-19 13:56` as the **start time** and press Enter.
Leave the **duration** at `1d`, one day. Times are in UTC.

![[empty.png]]

> [!watch]- Watch: open a panel and set its time
> ![[new-panel-and-time-range.svg|Click the + button next to the panel tabs (or File › New plot panel). Under the new panel, type a start date and press Enter, then type a duration such as 3h.]]

## 3. Drag a product onto it

A **product** is something you can plot: a magnetic field, a density, a spectrum. They are all in the **Products** tab, the
first icon on the left edge.

1. Open **Products** and unfold `speasy › cda › ACE › MAG › AC_H0_MFI`.
2. Drag **Magnitude** onto the panel.

![[dragndrop.png]]

SciQLop downloads the data and plots it. The first time takes a few seconds. After that, the data is on your computer.

> [!tip] No need to dig through the tree
> Type a mission, an instrument or a parameter in the search box of the empty panel, like `ACE MAG`, and pick a result. You
> can also right-click a product in the tree and choose **Plot in...**.

> [!warning]- Nothing shows up?
> - Leave the mouse over the product in the tree: the tooltip gives the dates it covers. Is your day among them?
> - Look at the small ▶ button at the right end of the status bar. It shows the network activity: SciQLop may still be
>   downloading. A month of MMS burst data takes a while.
> - Check your internet connection.
>
> More in [[troubleshooting|Troubleshooting]].

## 4. Add a second plot

Now drag **BGSM**, the field vector, from the same place. Where you drop it matters:

- near the **top or bottom edge** of a plot, where a blue highlight appears, it becomes a new plot above or below. Do this
  one now.
- in the **middle** of a plot, it is drawn over what is there. Use it to compare two products with the same unit.

> [!watch]- Watch: where to drop a product
> ![[drop-on-a-panel.svg|The middle of a plot adds the product to it. Its top or bottom edge opens a blue placeholder; drop there for a new plot above or below.]]

You now have the picture at the top of this page: around 20:30 the field
jumps from about 6 to 12 nT, and it stays strong for hours.

# Move around

## Zoom

Hold **Ctrl** (**⌘** on macOS) and turn the wheel. Zoom out to see what came before and after.

A new panel stops at one day, so that a slip of the wheel doesn't download months of data. To go further, pick a larger
**Zoom limit** at the bottom of the panel. Here are ten days:

![[zoomedout.png]]

While SciQLop fetches what is missing, the data you had stays in the middle.

## Move in time

Turn the wheel alone, or drag the plot left or right. The buttons at the bottom of the panel step too: **◀** and **▶** move
by one duration, **|◀** and **▶|** by five.

> [!watch]- Watch: the wheel and the keys
> ![[plot-keys-and-wheel.svg|Over a plot, the wheel moves in time and Ctrl+wheel zooms in time; Shift+wheel zooms vertically. Over an axis, the wheel zooms that axis. Click a plot, then press M to fit it, or L over an axis for a log scale; H hides the selected curve.]]

Three more worth knowing:

- **Shift** + wheel zooms the vertical axis, and **M** fits it to the data.
- The wheel over an axis zooms that axis only.
- Right-click the panel to fit all plots, export a PNG or a PDF, or copy the Python code that rebuilds it.

[[Keyboard and mouse]] has the full list.

# Change how it looks

## Hide a curve

A vector has one entry in the legend. Click its **▸** to list the components, then double-click one to hide it. Double-click
again to bring it back.

![[hide.png]]

## Plot properties

Click a plot or a curve, then open the **Properties** tab.

![[properties1.png]]

The tree lists the panel, its plots, their axes and their curves. Select one, and its settings appear below. Here **Plot0**,
the lower plot, is selected: a dashed frame marks it.

- **A plot**: show or hide the legend, turn the crosshair on or off.
- **An axis**: its label, log scale and range. **Auto scale** is on the vertical axis.
- **A curve**, such as Bx: its colour and style.

>[!tip] Panel and plot names
>Panels and plots get their names in creation order, and a deleted one's number is not reused. So after a few deletions the names can skip numbers. The first panel is `Panel0`.

>[!tip] Delete a plot
>Select a plot or a curve in the **Properties** tree and press **Delete**. To reorder the plots, drag them up or down in that tree.

# Find any command

Press **Ctrl+K** (**⌘K** on macOS), type a few letters of what you want, such as "new pa" for **New plot panel**, and press Enter.

> [!watch]- Watch: the command palette
> ![[command-palette.svg|Press Ctrl+K (Cmd+K on macOS) to open the command palette. Type a few letters of what you want, such as "new pa" for New plot panel, and press Enter.]]

# Opening JupyterLab

Everything in this tutorial works without code. When you want to script SciQLop, open JupyterLab: click the
**JupyterLab** card on the welcome page, or use **Tools › Open JupyterLab**. It opens in a new tab, on its
launcher. Click **Python 3 (jupyqt)** under **Notebook** to start a notebook.

![[jupyterlab.png]]

That notebook runs inside SciQLop: its cells can create panels, plot products and read the data on screen. The
[[plot templates]] tutorial writes its first script there, and the [[Python API]] reference covers the rest.
