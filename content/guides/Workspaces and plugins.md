---
title: Workspaces and plugins
description: Keep each study in its own workspace, install Python packages, and add data sources and tools with plugins.
---
# Workspaces

A workspace is a folder for one study. It holds your notebooks, its own Python packages and its own choice of plugins.
What you install in one workspace never breaks another.

## The welcome page

![[sciqlop_welcome.png]]

The box at the top filters everything on the page as you type. Below it:

- **New plot panel**, **JupyterLab**, **Take a tour** and **Watch the guides** (new in 0.15) are the four starting points.
- **Resume** reopens the last workspace.
- **Recent workspaces** lists the others. Create one, open one, or pick the SciQLop version it runs.
- **Examples** are ready-made notebooks and virtual products to add to your workspace.
- **Templates** are the panels you saved as [[plot templates]].
- **Featured plugins** shows a few plugins. **Browse all** opens the Plugin Store.

It is a tab like the others. If you close it, reopen it from the **View** menu. SciQLop reopens the last one you used; untick **Reopen last workspace** in **Settings › Workspaces** to always
start on the default one.

## Add Python packages

From a notebook cell:

```python
%install astropy sunpy
%workspace deps        # what this workspace asks for
%workspace status      # its name, folder and versions
```

The packages are remembered: they are there again the next time you open the workspace. `%workspace help` lists the rest.

## Share a notebook

A notebook saved from SciQLop remembers the SciQLop version and the packages it needs. When a colleague opens it,
SciQLop offers to install what is missing, or to create a matching workspace.

## Where the files are

| System | Folder |
|---|---|
| Linux | `~/.local/share/sciqlop/workspaces/` |
| macOS | `~/Library/Application Support/sciqlop/workspaces/` |
| Windows | `%LOCALAPPDATA%\LPP\sciqlop\workspaces\` |

**Settings › Workspaces** lets you choose another folder.

# Plugins

Plugins add data sources and tools. Open **Tools › Plugin Store**, pick one and install it: it loads right away. The
welcome page tells you when plugins have updates, and **Update all** installs them.

![[sciqlop_appstore.png]]

You can also [browse the store on the web](https://sciqlop.github.io/sciqlop-appstore/). Among the plugins:

| Plugin | What it adds |
|---|---|
| **CDF Workbench** | Opens any CDF file, shows its variables and attributes, and plots them. |
| **Radio Dynamic Spectra** | Solar and heliospheric radio spectra. |
| **MMS Particle Spectra** | Energy, pitch-angle and gyrophase spectrograms of MMS FPI and HPCA, computed by pyspedas. |
| **MSA BepiColombo** | Data and quick-looks of the MSA mass spectrometer. |
| **FDSN Seismology** | Seismic waveforms from FDSN data centres. |
| **Tohban** | BepiColombo/Mio observation plans as timelines. |
| **Claude, GitHub Copilot, opencode, Kimi, Albert** | An [[AI assistant]] in SciQLop. |

To turn a plugin on or off, open **Settings › Plugins**.

## Publish your own plugin

Wrote something useful? Add it to the store through a
[short form on GitHub](https://github.com/SciQLop/sciqlop-appstore/issues/new/choose).
