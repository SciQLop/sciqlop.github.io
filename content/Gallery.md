---
title: Gallery
---

Real archive data, real events, no synthetic series. Every screenshot below comes from a live SciQLop
session; the products, intervals and features behind each one are listed in the
[sources manifest](https://github.com/SciQLop/sciqlop.github.io/blob/v4/content/gallery/SOURCES.md).

## Magnetopause crossing, five plots, one time axis

![[01-hero-mms-magnetopause-crossing.png]]

MMS1 on the dayside magnetopause, the Burch et al. 2016 electron diffusion region event of 2015-10-16.
FPI-DIS burst omni spectrum, FGM burst B GSM, ion density, bulk velocity and temperatures, stacked on a shared
time axis.

## Orbit projections with linked time markers

![[02-projection-orbit-time-colored.png]]

A full day of MMS1 position in XY, YZ and ZX projections, coloured by time. The red markers are one linked
time marker at the 13:05:42 crossing, shown on all three projections at once.

## Background subtraction on a type II radio burst

![[03-dsp-background-subtract-type-ii-burst.png]]

The type II burst from the X9.3 flare of 2017-09-06, e-CALLISTO station HUMAIN. Left: raw spectrum,
dominated by instrumental gain bands. Right: the same data after `dsp.background_subtract(q=10)` (see the [[guides/DSP toolbox|DSP toolbox]] tutorial).

## Waterfall: the drift is the lag

![[04-waterfall-type-ii-drift.png]]

Same burst as a 20-channel waterfall. The peak walks later going down the stack. That lag *is* the type II
frequency drift.

## Two plasma regimes in one 2-D histogram

![[05-histogram2d-plasma-regimes.png]]

Three days of MMS1 ion density against perpendicular temperature, log bins on both axes. Hot tenuous
magnetosphere upper left, cold dense magnetosheath lower right, joined by the boundary-crossing track.

## Data-aware annotation layers

![[06-annotation-layer-detector.png]]

A `detectors/magnetosheath` layer on the density plot: shaded spans where the ion density exceeds a threshold,
orange markers at the crossings, and the threshold itself as a red line.

## Parameterised virtual products

![[07-knobs-parameterized-virtual-product.png]]

A virtual product with two knobs, declared with `Annotated[..., Knob(...)]`. The Inspector exposes them as
labelled controls; the threshold knob is drawn on the plot as a movable line.

## Catalog overlays

![[08-catalog-overlays-multi-plot.png]]

Two colour-coded catalogs over three plots: magnetosheath intervals in blue, boundary crossings in orange.
MMS1 sits in the magnetosheath until about 13:40, then enters the magnetosphere. The events were derived from the data, not hand-drawn.

## Marking an event

![[09-graphic-primitives-annotated-crossing.png]]

A line, a shaded span and text from the graphic-primitives API mark the magnetopause crossing and the electron
diffusion region found by Burch et al. (2016). The magnetopause time is read from the ion density,
not placed by hand.

## Light and dark themes

<div class="theme-grid">

![[10-theme-light.png|The same panel under the light theme]]

![[10-theme-dark.png|The same panel under the dark theme]]

![[10-theme-neutral.png|The same panel under the neutral theme]]

![[10-theme-space.png|The same panel under the space theme]]

</div>

The same panel under four of the eight themes that come with SciQLop: light and dark on the first row, neutral and
space on the second. Pick yours in **Settings › Appearance**; it changes right away.

![[sciqlop_theme.png|The whole SciQLop window under one of the themes]]

## AI assistant

![[11-ai-assistant-dock.png]]

The agent dock mid-job. It plotted the panel on the right from a one-sentence request, then checked its own
work with a screenshot tool before reporting.

## Guided tours

![[12b-guided-tour-add-more-data.png]]

Coach marks walk new users through their first plot, over real content.

## Find any product

![[14-products-smart-search.png]]

The search box of the Products tab narrows the tree as you type, with hit counts and
data coverage per node.

![[13-empty-panel-search-overlay.png]]

A new empty panel opens with a search box, or takes a drop.
