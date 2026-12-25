---
title: SciQLop
description: Free desktop application to plot, explore and label space plasma data from AMDA, CDAWeb, CSA and SSCWeb.
enableToc: false
cssclasses:
  - landing
---
<div class="hero">
  <h1>Explore space plasma data as fast as you can scroll</h1>
  <p>SciQLop is a free desktop application to plot, label and analyse data from space missions. Drag a product onto a plot, and the data follows you as you move in time.</p>
  <p class="hero-actions">
    <a class="button primary" data-no-popover="true" href="#download-sciqlop">Download</a>
    <a class="button" data-no-popover="true" href="/tutorials/Basic-Plotting-Workflow">Make your first plot</a>
    <a class="button" data-no-popover="true" href="/how-do-i">How do I…?</a>
  </p>
</div>

![[sciqlop_hero.png|MMS1 crossing the magnetopause on 16 October 2015: ion spectrum, magnetic field, density, velocity and temperatures on one time axis]]

## Download SciQLop

<!-- The links below are resolved to the latest GitHub release at page load by static/latest-release.js.
     The hardcoded version is the fallback when the GitHub API is unreachable: refresh it with
     scripts/bump-release.sh vX.Y.Z. -->
<!-- OS icons: Font Awesome Free 6 brands (CC BY 4.0) — https://fontawesome.com/license/free -->
<div class="download-grid">
  <div class="os-card">
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 448 512" aria-hidden="true"><path d="M0 93.7l183.6-25.3v177.4H0V93.7zm0 324.6l183.6 25.3V268.4H0v149.9zm203.8 28L448 480V268.4H203.8v177.9zm0-380.6v180.1H448V32L203.8 65.7z"/></svg>
    <h3>Windows</h3>
    <a class="dl-link" data-asset="^SciQLop-x64-setup-v.*\.exe$" href="https://github.com/SciQLop/SciQLop/releases/download/v0.14.2/SciQLop-x64-setup-v0.14.2.exe"><strong>Installer</strong> <small>.exe · x64</small></a>
    <a class="dl-link" data-asset="^SciQLop-x64-online-setup-v.*\.exe$" href="https://github.com/SciQLop/SciQLop/releases/download/v0.14.2/SciQLop-x64-online-setup-v0.14.2.exe"><strong>Online installer</strong> <small>.exe · x64, small download</small></a>
  </div>
  <div class="os-card">
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512" aria-hidden="true"><path d="M318.7 268.7c-.2-36.7 16.4-64.4 50-84.8-18.8-26.9-47.2-41.7-84.7-44.6-35.5-2.8-74.3 20.7-88.5 20.7-15 0-49.4-19.7-76.4-19.7C63.3 141.2 4 184.8 4 273.5q0 39.3 14.4 81.2c12.8 36.7 59 126.7 107.2 125.2 25.2-.6 43-17.9 75.8-17.9 31.8 0 48.3 17.9 76.4 17.9 48.6-.7 90.4-82.5 102.6-119.3-65.2-30.7-61.7-90-61.7-91.9zm-56.6-164.2c27.3-32.4 24.8-61.9 24-72.5-24.1 1.4-52 16.4-67.9 34.9-17.5 19.8-27.8 44.3-25.6 71.9 26.1 2 49.9-11.4 69.5-34.3z"/></svg>
    <h3>macOS</h3>
    <a class="dl-link" data-asset="^SciQLop-arm64-v.*\.dmg$" href="https://github.com/SciQLop/SciQLop/releases/download/v0.14.2/SciQLop-arm64-v0.14.2.dmg"><strong>Apple Silicon</strong> <small>.dmg · M1 and later</small></a>
    <a class="dl-link" data-asset="^SciQLop-x86_64-v.*\.dmg$" href="https://github.com/SciQLop/SciQLop/releases/download/v0.14.2/SciQLop-x86_64-v0.14.2.dmg"><strong>Intel</strong> <small>.dmg · x86_64</small></a>
  </div>
  <div class="os-card">
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 448 512" aria-hidden="true"><path d="M220.8 123.3c1 .5 1.8 1.7 3 1.7 1.1 0 2.8-.4 2.9-1.5.2-1.4-1.9-2.3-3.2-2.9-1.7-.7-3.9-1-5.5-.1-.4.2-.8.7-.6 1.1.3 1.3 2.3 1.1 3.4 1.7zm-21.9 1.7c1.2 0 2-1.2 3-1.7 1.1-.6 3.1-.4 3.5-1.6.2-.4-.2-.9-.6-1.1-1.6-.9-3.8-.6-5.5.1-1.3.6-3.4 1.5-3.2 2.9.1 1 1.8 1.5 2.8 1.4zM420 403.8c-3.6-4-5.3-11.6-7.2-19.7-1.8-8.1-3.9-16.8-10.5-22.4-1.3-1.1-2.6-2.1-4-2.9-1.3-.8-2.7-1.5-4.1-2 9.2-27.3 5.6-54.5-3.7-79.1-11.4-30.1-31.3-56.4-46.5-74.4-17.1-21.5-33.7-41.9-33.4-72C311.1 85.4 315.7.1 234.8 0 132.4-.2 158 103.4 156.9 135.2c-1.7 23.4-6.4 41.8-22.5 64.7-18.9 22.5-45.5 58.8-58.1 96.7-6 17.9-8.8 36.1-6.2 53.3-6.5 5.8-11.4 14.7-16.6 20.2-4.2 4.3-10.3 5.9-17 8.3s-14 6-18.5 14.5c-2.1 3.9-2.8 8.1-2.8 12.4 0 3.9.6 7.9 1.2 11.8 1.2 8.1 2.5 15.7.8 20.8-5.2 14.4-5.9 24.4-2.2 31.7 3.8 7.3 11.4 10.5 20.1 12.3 17.3 3.6 40.8 2.7 59.3 12.5 19.8 10.4 39.9 14.1 55.9 10.4 11.6-2.6 21.1-9.6 25.9-20.2 12.5-.1 26.3-5.4 48.3-6.6 14.9-1.2 33.6 5.3 55.1 4.1.6 2.3 1.4 4.6 2.5 6.7v.1c8.3 16.7 23.8 24.3 40.3 23 16.6-1.3 34.1-11 48.3-27.9 13.6-16.4 36-23.2 50.9-32.2 7.4-4.5 13.4-10.1 13.9-18.3.4-8.2-4.4-17.3-15.5-29.7zM223.7 87.3c9.8-22.2 34.2-21.8 44-.4 6.5 14.2 3.6 30.9-4.3 40.4-1.6-.8-5.9-2.6-12.6-4.9 1.1-1.2 3.1-2.7 3.9-4.6 4.8-11.8-.2-27-9.1-27.3-7.3-.5-13.9 10.8-11.8 23-4.1-2-9.4-3.5-13-4.4-1-6.9-.3-14.6 2.9-21.8zM183 75.8c10.1 0 20.8 14.2 19.1 33.5-3.5 1-7.1 2.5-10.2 4.6 1.2-8.9-3.3-20.1-9.6-19.6-8.4.7-9.8 21.2-1.8 28.1 1 .8 1.9-.2-5.9 5.5-15.6-14.6-10.5-52.1 8.4-52.1zm-13.6 60.7c6.2-4.6 13.6-10 14.1-10.5 4.7-4.4 13.5-14.2 27.9-14.2 7.1 0 15.6 2.3 25.9 8.9 6.3 4.1 11.3 4.4 22.6 9.3 8.4 3.5 13.7 9.7 10.5 18.2-2.6 7.1-11 14.4-22.7 18.1-11.1 3.6-19.8 16-38.2 14.9-3.9-.2-7-1-9.6-2.1-8-3.5-12.2-10.4-20-15-8.6-4.8-13.2-10.4-14.7-15.3-1.4-4.9 0-9 4.2-12.3zm3.3 334c-2.7 35.1-43.9 34.4-75.3 18-29.9-15.8-68.6-6.5-76.5-21.9-2.4-4.7-2.4-12.7 2.6-26.4v-.2c2.4-7.6.6-16-.6-23.9-1.2-7.8-1.8-15 .9-20 3.5-6.7 8.5-9.1 14.8-11.3 10.3-3.7 11.8-3.4 19.6-9.9 5.5-5.7 9.5-12.9 14.3-18 5.1-5.5 10-8.1 17.7-6.9 8.1 1.2 15.1 6.8 21.9 16l19.6 35.6c9.5 19.9 43.1 48.4 41 68.9zm-1.4-25.9c-4.1-6.6-9.6-13.6-14.4-19.6 7.1 0 14.2-2.2 16.7-8.9 2.3-6.2 0-14.9-7.4-24.9-13.5-18.2-38.3-32.5-38.3-32.5-13.5-8.4-21.1-18.7-24.6-29.9s-3-23.3-.3-35.2c5.2-22.9 18.6-45.2 27.2-59.2 2.3-1.7.8 3.2-8.7 20.8-8.5 16.1-24.4 53.3-2.6 82.4.6-20.7 5.5-41.8 13.8-61.5 12-27.4 37.3-74.9 39.3-112.7 1.1.8 4.6 3.2 6.2 4.1 4.6 2.7 8.1 6.7 12.6 10.3 12.4 10 28.5 9.2 42.4 1.2 6.2-3.5 11.2-7.5 15.9-9 9.9-3.1 17.8-8.6 22.3-15 7.7 30.4 25.7 74.3 37.2 95.7 6.1 11.4 18.3 35.5 23.6 64.6 3.3-.1 7 .4 10.9 1.4 13.8-35.7-11.7-74.2-23.3-84.9-4.7-4.6-4.9-6.6-2.6-6.5 12.6 11.2 29.2 33.7 35.2 59 2.8 11.6 3.3 23.7.4 35.7 16.4 6.8 35.9 17.9 30.7 34.8-2.2-.1-3.2 0-4.2 0 3.2-10.1-3.9-17.6-22.8-26.1-19.6-8.6-36-8.6-38.3 12.5-12.1 4.2-18.3 14.7-21.4 27.3-2.8 11.2-3.6 24.7-4.4 39.9-.5 7.7-3.6 18-6.8 29-32.1 22.9-76.7 32.9-114.3 7.2zm257.4-11.5c-.9 16.8-41.2 19.9-63.2 46.5-13.2 15.7-29.4 24.4-43.6 25.5s-26.5-4.8-33.7-19.3c-4.7-11.1-2.4-23.1 1.1-36.3 3.7-14.2 9.2-28.8 9.9-40.6.8-15.2 1.7-28.5 4.2-38.7 2.6-10.3 6.6-17.2 13.7-21.1.3-.2.7-.3 1-.5.8 13.2 7.3 26.6 18.8 29.5 12.6 3.3 30.7-7.5 38.4-16.3 9-.3 15.7-.9 22.6 5.1 9.9 8.5 7.1 30.3 17.1 41.6 10.6 11.6 14 19.5 13.7 24.6zM173.3 148.7c2 1.9 4.7 4.5 8 7.1 6.6 5.2 15.8 10.6 27.3 10.6 11.6 0 22.5-5.9 31.8-10.8 4.9-2.6 10.9-7 14.8-10.4s5.9-6.3 3.1-6.6-2.6 2.6-6 5.1c-4.4 3.2-9.7 7.4-13.9 9.8-7.4 4.2-19.5 10.2-29.9 10.2s-18.7-4.8-24.9-9.7c-3.1-2.5-5.7-5-7.7-6.9-1.5-1.4-1.9-4.6-4.3-4.9-1.4-.1-1.8 3.7 1.7 6.5z"/></svg>
    <h3>Linux</h3>
    <a class="dl-link" data-asset="^SciQLop-x86_64-v.*\.AppImage$" href="https://github.com/SciQLop/SciQLop/releases/download/v0.14.2/SciQLop-x86_64-v0.14.2.AppImage"><strong>AppImage</strong> <small>x86_64, no install needed</small></a>
  </div>
</div>
<p class="download-alt">Latest release: <strong class="download-version">v0.14.2</strong> ·
<a href="https://github.com/SciQLop/SciQLop/releases/latest">release notes and all files on GitHub</a></p>
<script src="./static/latest-release.js" defer></script>

First time? See [[install|Install and update]].

## What you can do with it

<div class="card-grid">
  <a class="card" data-no-popover="true" href="/tutorials/Basic-Plotting-Workflow"><strong>Plot data from the main archives</strong><span>Tens of thousands of products from MMS, Cluster, THEMIS, Solar Orbiter, Parker Solar Probe, ACE, Wind and more, served by AMDA, CDAWeb, CSA and SSCWeb.</span></a>
  <a class="card" data-no-popover="true" href="/tutorials/Catalogs"><strong>Label events</strong><span>Mark intervals on the plots and jump from one to the next. Edit a list live with colleagues, or start from hundreds of published ones.</span></a>
  <a class="card" data-no-popover="true" href="/tutorials/virtual-products"><strong>Compute your own quantities</strong><span>Write a short Python function. SciQLop plots it like any other product, with sliders for its parameters.</span></a>
  <a class="card" data-no-popover="true" href="/reference/Python-API/Python-API"><strong>Work from notebooks</strong><span>JupyterLab is built in and drives the same window: what you plot from a cell appears next to it.</span></a>
  <a class="card" data-no-popover="true" href="/guides/"><strong>Analyse</strong><span>Filters, spectrograms, 2D histograms, automatic markers and drawings on top of the data.</span></a>
  <a class="card" data-no-popover="true" href="/tutorials/plot-templates"><strong>Reuse and share</strong><span>Save a panel as a template, export it as PNG or PDF, copy it as Python code, or send a web link.</span></a>
  <a class="card" data-no-popover="true" href="/guides/AI-assistant"><strong>Ask in plain words</strong><span>Connect Claude, GitHub Copilot, opencode, Kimi or Albert. It finds products and builds plots, and asks before changing anything.</span></a>
  <a class="card" data-no-popover="true" href="/guides/Workspaces-and-plugins"><strong>Make it yours</strong><span>One workspace per study, with its own Python packages. Plugins for radio spectra, CDF files, seismology and more.</span></a>
  <a class="card" data-no-popover="true" href="/Teaching"><strong>Teach</strong><span>One installer, a guided tour and ready-made notebooks: students plot real data within minutes.</span></a>
</div>

See what it looks like on real events in the [[Gallery]].

## Two gestures to start with

<div class="gesture-grid">
<figure>

![[plot-a-product.svg|Open the Products pane, search for a product, and drag it onto a panel. Its data is plotted.]]

<figcaption><strong>Drag to plot.</strong> Drop a product onto a panel. SciQLop downloads the data.</figcaption>
</figure>
<figure>

![[plot-keys-and-wheel.svg|Over a plot, the wheel moves in time and Ctrl plus the wheel zooms.]]

<figcaption><strong>Scroll to travel.</strong> The wheel moves in time, <strong>Ctrl</strong> + wheel zooms.</figcaption>
</figure>
</div>

For everything else, press **Ctrl+K** in SciQLop and type what you want.

## Plots, events and notebooks in one window

Events you mark show as coloured zones on every plot, and as rows in a table:

![[sciqlop_catalogs.png|The Catalogs pane next to a panel whose events are drawn as coloured zones]]

Notebooks run inside SciQLop, next to the plots they make:

![[sciqlop_jupyterlab_plot_side_by_side.png|JupyterLab open beside a plot panel in the same window]]

## Where to go next

<div class="card-grid">
  <a class="card" data-no-popover="true" href="/tutorials/"><strong>Learn step by step</strong><span>Five tutorials on real events, starting without any code.</span></a>
  <a class="card" data-no-popover="true" href="/how-do-i"><strong>Find one thing</strong><span>A list of common tasks, each with a link to its page.</span></a>
  <a class="card" data-no-popover="true" href="/reference/"><strong>Look up a function</strong><span>The Python API, by topic.</span></a>
  <a class="card" data-no-popover="true" href="/troubleshooting"><strong>Fix a problem</strong><span>It doesn't start, a plot stays empty, events are gone.</span></a>
  <a class="card" data-no-popover="true" href="/whats-new"><strong>What's new</strong><span>What each version brought, and what comes next.</span></a>
  <a class="card" data-no-popover="true" href="/Contact"><strong>Talk to us</strong><span>Questions, ideas and bug reports are welcome.</span></a>
</div>

## About the project

SciQLop stands for **SCI**entific **Q**t application for **L**earning from **O**bservations of **P**lasmas. It is free
software, under the [GNU GPL v3](https://github.com/SciQLop/SciQLop/blob/main/COPYING).

- **Cite it.** If SciQLop helped your research, cite
  [10.5281/zenodo.7379012](https://doi.org/10.5281/zenodo.7379012), which covers all versions.
- **Take part.** Report bugs and suggest features on the
  [issue tracker](https://github.com/SciQLop/SciQLop/issues), or send a pull request to the
  [repository](https://github.com/SciQLop/SciQLop). A star helps others find it.
- **Meet us.** The [Workshlop](/workshlops/) is our yearly hands-on workshop.
- **Look inside.** SciQLop is built on [[Ecosystem|libraries you can use on their own]], and
  [[under-the-hood|Under the hood]] explains how it stays fast.

The development of SciQLop is supported by the [CDPP](http://www.cdpp.eu/). We acknowledge support from the federation
[Plas@Par](https://www.plasapar.sorbonne-universite.fr).

SciQLop stands on [PySide6](https://doc.qt.io/qtforpython-6/index.html),
[QCustomPlot](https://www.qcustomplot.com/), [uv](https://github.com/astral-sh/uv), [Jupyter](https://jupyter.org/) and
[NumPy](https://numpy.org/). Thank you to their developers.
