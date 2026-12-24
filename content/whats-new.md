---
title: What's New
---

Highlights of recent SciQLop releases. Full details in the
[changelog](https://github.com/SciQLop/SciQLop/blob/main/CHANGELOG.md) and
[GitHub releases](https://github.com/SciQLop/SciQLop/releases).

## v0.14 — October 2026: the dependable release

The latest version is **v0.14.2**, released on 2026-12-22. Get it from the [download cards](/#download-sciqlop).

**Starting and updating**

- **Updates that can't break a workspace.** The new version installs next to the one you use, and the next start
  switches to it. A failed update changes nothing.
  See [[under-the-hood#updating-without-breaking-ab-environments|Under the hood]].
- **Reset environment.** When SciQLop fails to start, one button rebuilds its Python environment. Notebooks and
  settings are kept.
- **Notebooks remember what they need.** SciQLop offers to install the missing packages, or to make a matching
  workspace. See [[Workspaces and plugins#Share a notebook]].
- **Linux:** the AppImage starts without `libfuse2`.

**Everyday use**

- **Your own shortcuts.** Change any of them in Settings, and press **F1** to list them. See [[Keyboard and mouse]].
- **Simpler settings.** Expert options are hidden until you tick **Show advanced settings**.
- **No more puzzling empty plots.** Outside a product's time range, SciQLop says so and offers to go to its first or
  last data.
- **Smoother.** Panels stay responsive while data loads, and small pans no longer download anything.
- **Plugin Store.** **Update all**, and a notice on the welcome page when plugins have updates.
- **Help after a crash.** Each start keeps its own log, and an assistant can draft the bug report.

**For Python users**

- **Timelines**, step lines, text ticks and more colour maps. See [[Plots and graphs]].
- **Lines coloured by a value** and **time cursors** in virtual products. See [[Virtual products and knobs]].
- **`%%vp --debug`** reports what went in, what came out and which line failed.
- **`catalogs.persist(path)`** saves a catalog from a script, and `panel.catalog_mode` changes the mode.
  See [[Analysis tools#Catalogs]].
- Name, list and reorder panels and plots. See [[Panels]].
- With pip, SciQLop now needs Python 3.13 or 3.14. The installers bring their own.

**v0.14.2** contains fixes only. YAML templates open again, projection plots work with every product, `TimeRange` takes
any numpy date, and several crashes are gone, two of them on macOS.

## Coming in 0.15

Not released yet. This is what is being prepared:

- **A new look**, and a **File** menu.
- **New catalogs**: three sections (My catalogues, Shared, Reference), and shared projects on our [catalogue server](https://sciqlop.lpp.polytechnique.fr/cocat/).
- **Right-click an event** on a plot to delete it, zoom to it or copy its times.
- **Animated guides** inside SciQLop: short loops that show one gesture each. The tutorials on this site already use them.
- **Batch mode**: make plots from a script, without a window. See [[Batch quick-looks]].

## v0.13 — September 2026: the assistant release

Released 2026-09-14.

- **AI assistant** — an agent chat dock with pluggable backends (Claude Code, GitHub Copilot, OpenCode, Kimi, Albert)
  that can plot products, fetch and describe data, run notebook cells and inspect your workspace. The transcript
  shows the model's thinking, live and when resuming a session.
- **Smart product search** — hybrid full-text + semantic ranking in the sidebar, and a search overlay on every
  new empty panel.
- **Guided tours** — in-app coach-mark onboarding (Getting Started, Catalogs, Settings); replay from Tools.
- **Background jobs** — the `%job` magic runs long computations off the kernel.
- **DSP: `background_subtract`** — per-channel background removal for dynamic spectra (percentile, sliding
  window, diff/ratio/dB). See the [[guides/DSP toolbox|DSP toolbox]] tutorial.
- **Catalogs from Python** — `panel.add_catalog_overlay(path, override_color=...)`, plus a colour swatch per
  catalog in the list. See [[Catalogs]].
- **Graphic primitives** — `VerticalLine`, `StraightLine`, `HorizontalSpan`, `RectangularSpan`, `remove()` and
  `visible` on every item. See [[guides/Graphic primitives|Graphic primitives]].
- **2D histograms** — logarithmic bins with `BinStrategy.Log`. See [[guides/2D histograms|2D histograms]].
- **Windows**: per-user install, no administrator rights needed. **HTTP proxy** support for every download
  path (uv, Speasy, Jupyter, Qt WebEngine), with a proxy page in the online installer.
- **User API hardening** — a fuzzing campaign turned dozens of silent failures into clear `ValueError` /
  `TypeError` messages: unknown product paths, garbage time ranges (`TimeRange` now parses strings and
  timezone-aware datetimes correctly), invalid virtual-product arguments, failing `panel.save`.
- Fixes for the embedded JupyterLab (recovery after Shut Down / Log Out, package-update breakage) and for
  cross-thread widget access from notebook cells and agent tools.
- **v0.13.1 (2026-10-01)** — bugfix release. Creating or updating a workspace could fail with
  "can't find Rust compiler". An old dependency was pulled in on Python 3.14. It is now pinned to a recent
  version.

## v0.12 — May–August 2026: the analysis release

- **Parameterized virtual products (knobs)** — keyword arguments on your callback become interactive sliders,
  spinboxes, draggable threshold lines and time-range spans in the plot inspector.
- **Annotation layers** — Python functions returning markers, spans or horizontal lines, rendered as overlays on
  your plots; register them with `@register_layer`, the `%%layer` magic, or drag-and-drop from the product tree.
- **DSP toolbox** (`SciQLop.user_api.dsp`) — gap-aware filtering (`filtfilt`, FIR/IIR), resampling, rolling
  statistics, FFT and spectrograms, round-tripping Speasy variables with their metadata.
- **2D histograms** and **in-canvas overlays** (status/info messages on plots).
- **"Copy Python code"** — right-click any graph to get a ready-to-run reproducer snippet (SciQLop panel or
  matplotlib notebook flavor).
- **Editable event metadata** — the catalog event table is now a full editing surface: typed columns, bulk edit,
  tag chips, custom attributes; drag events between catalogs.
- **Panel templates** — save any panel layout as shareable YAML, re-instantiate from the welcome page.
- **ISTP-aware plots** — axis labels, units and log scales picked up automatically from product metadata.
- Graphic primitives (text, ellipses, arrows, images on plots), per-panel crosshair, Perfetto-based profiling,
  much faster startup.
- **v0.12.2 (2026-08-06)** — bugfix release: code execution in the embedded JupyterLab and console
  silently hung in the 0.12.1 installers (IPython 9.16 change); and JupyterLab no longer breaks after package
  updates. If you installed 0.12.1, update.

## v0.11 — April 2026: the platform release

- **Catalog system rewrite** — local, collaborative ([cocat](https://github.com/SciQLop/cocat), real-time CRDT
  co-editing) and read-only Speasy catalogs in one unified browser, with color-coded overlays and jump-to-event.
- **Command palette** (Ctrl+K) — fuzzy-search every action, with multi-step argument chains.
- **Workspaces** — isolated per-project Python environments managed by uv, all from the welcome page.
- **App Store** — browse and hot-install community plugins from a live registry.
- **`%%vp` cell magic** — define virtual products from a notebook cell with typed annotations and hot reload.
- **Fluent plot API**, Speasy `plot()` backend, settings system, dark mode and theming.

