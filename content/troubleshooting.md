---
title: Troubleshooting
description: What to do when SciQLop does not start, shows no data, loses events or crashes.
---
## SciQLop doesn't start

- **Rebuild its Python environment.** Use the **Reset environment** button of the error window, or start SciQLop with
  `--reset-environment`. Your notebooks and settings are kept.
- **Behind a proxy**, the first start can't download its packages until the proxy is set. See
  [[install#Behind a proxy]].
- **On Linux, without FUSE**, start the AppImage with `--appimage-extract-and-run`.

## A plot stays empty

1. **Is there data at that time?** Many products only exist for a few years, and burst data for a few minutes. When the
   panel is outside a product's range, SciQLop says so and offers to go to its first or last data.
2. **Is the archive up?** Try a product from another provider. When a whole archive is down, all you can do is wait.
3. **Is it your own function?** Read the red message over the plot. For a virtual product made with `%%vp` ([[Magics and tracing|magics]]), add `--debug`: it
   prints what went in, what came out, and which line failed.

## A product is not in the tree

- Try fewer words in the search box: the mission and the instrument, like `MMS FGM`.
- The tree follows each archive's own names. Turn on **Settings › Application › Smart Search** to search by meaning
  too. It downloads a small model the first time.
- Some data comes from [[Workspaces and plugins#Plugins|plugins]]: radio spectra, seismology, BepiColombo.

## My events disappeared

If they are still in the Catalogs tab but not on the plot, the catalog is not shown on that panel. Drag it from the tab onto the panel.

**After updating to 0.15**, your catalogs move to **My catalogues**. If you are signed in to CoCat, they are in your
account. To import them again, right-click **My catalogues** and choose **Import tscat catalogues**.

**With 0.14**, changes are not saved by themselves. Click the save icon next to **My Catalogs**, or call
`catalogs.persist(path)` from Python. SciQLop asks before closing with unsaved changes.

**Changed by a colleague, or by mistake?** Right-click the project, choose **History…** and restore an earlier version.

## My notebook can't find a package

Each workspace has its own Python packages. Install the missing one from a cell:

```python
%install astropy
```

See [[Workspaces and plugins]].

## My code raises an error

[[Threading and common errors#Common errors]] lists the messages you are most likely to meet, with their cause.

## SciQLop crashed

At the next start, SciQLop tells you so and offers to open the log. If you have an [[AI assistant]] installed, it can
also read the log and draft the bug report for you to review.

Each start keeps its own log. **View › Logs** shows the current one. The last ten are `sciqlop-<date>-<number>.log`
files, in this folder:

| System | Folder |
|---|---|
| Linux | `~/.local/share/sciqlop/logs/` |
| macOS | `~/Library/Application Support/sciqlop/logs/` |
| Windows | `%LOCALAPPDATA%\LPP\sciqlop\logs\` |

## Still stuck?

[Open an issue](https://github.com/SciQLop/SciQLop/issues/new) with your SciQLop version, your system, what you did and
the log. Or [[Contact|write to us]].
