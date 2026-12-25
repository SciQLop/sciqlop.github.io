---
title: How do I…?
description: Find what you want to do, and go straight to the page that explains it.
---
Looking for one thing in particular? Find it here. Or press **Ctrl+K** on this site to search every page.

## Get started

- **Install or update SciQLop**: [[install|Install and update]]
- **Make my first plot**: [[Basic Plotting Workflow]]
- **Fix something that doesn't work**: [[troubleshooting|Troubleshooting]]
- **Learn every shortcut**: [[Keyboard and mouse]], or **F1** in SciQLop

## Find and plot data

- **Find a mission or an instrument**: type its name in an empty panel or in the Products tab:
  [[Basic Plotting Workflow#3. Drag a product onto it|Drag a product]]
- **Put two products on the same plot**: drop the second one in the middle of the plot:
  [[Basic Plotting Workflow#4. Add a second plot|Add a second plot]]
- **Hide a curve, change its colour**: click the curve and open **Properties**: [[Basic Plotting Workflow#Change how it looks|Change how it looks]]
- **Zoom one axis, or switch it to a log scale**: put the mouse over it, then turn the wheel or press **L**: [[Keyboard and mouse]]
- **Draw an orbit around a planet**, with its magnetopause and bow shock: [[Planetary scenes]]
- **Draw a hodogram**: [[Plots and graphs#`ProjectionPlot`|Projection plots]]
- **Plot a particle distribution**: [[Plotting#Data with several axes]]
- **Compare with 27 days earlier**, one solar rotation: use `time_offset`: [[Plotting#Plotting a product: `plot_product`|Plotting a product]]
- **Plot one quantity against another**: [[guides/2D histograms|2D histograms]]
- **Read values under the mouse**: turn on the crosshair with **Ctrl+Shift+H**
- **Open my own CDF file**: install the CDF Workbench plugin: [[Workspaces and plugins#Plugins|Plugins]]
- **Get radio spectra or seismic data**: [[Workspaces and plugins#Plugins|Plugins]]

## Save, reuse and share

- **Export a figure**: right-click the panel, then **Export**; from Python, `panel.save("figure.pdf")`
- **Reuse the same panel for another date**: [[plot templates|Plot templates]]
- **Send my plot to someone who doesn't have SciQLop**: right-click the panel, then **Export › Open in Speasy web
  viewer**, and send the link: [[Template format#Speasy proxy links]]
- **Turn my panel into a script**: right-click the panel, then **Export › Copy Python code**
- **Make one figure per day, for a month**: [[Batch quick-looks]]
- **Share a notebook that works on another computer**: [[Workspaces and plugins#Share a notebook]]

## Work with events

- **Mark an interval on a plot**: [[Catalogs#Creating an event]]
- **Go through my events one by one**: [[Catalogs#Reviewing events]]
- **Colour events by their type**: [[Catalogs#Catalog overlays: several catalogs on one panel]]
- **Build an event list from a threshold**: [[Catalogs#Building a catalog from data]]
- **Find a published event list**: [[Catalogs#Using published event lists]]
- **Collect events with a search**: [[Catalogs#Letting a search fill the catalog]]
- **Edit a catalog with colleagues**: [[Catalogs#Sharing catalogs]]

## Compute

- **Plot a quantity I compute myself**: [[virtual products|Virtual products]]
- **Change a parameter with a slider and see the result**: [[Virtual products and knobs#Knobs|Knobs]]
- **Filter, resample or make a spectrogram**: [[guides/DSP toolbox|Signal processing]]
- **Mark what my detector finds, as I move in time**: [[guides/Annotation layers|Annotation layers]]
- **Add an arrow, a label or a shaded band**: [[guides/Graphic primitives|Graphic primitives]]
- **Plot arrays I already have**: [[Plotting]]
- **Run a long computation without blocking the notebook**: `%job`: [[Magics and tracing]]
- **Install a Python package**: `%install`: [[Workspaces and plugins#Add Python packages]]

## Go further

- **Ask for a plot in plain words**: [[AI assistant]]
- **Look up a Python function**: [[Python API]]
- **Teach with SciQLop**: [[Teaching|Teaching with SciQLop]]
- **Use the data access or the plots without SciQLop**: [[Ecosystem|The SciQLop ecosystem]]
- **Cite SciQLop**: [10.5281/zenodo.7379012](https://doi.org/10.5281/zenodo.7379012)

Not on the list? [[Contact|Tell us]]: it may be missing from this page, or from SciQLop.
