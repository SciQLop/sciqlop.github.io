---
title: Install and update
description: Download SciQLop for Windows, macOS or Linux, keep it up to date, and set it up behind a proxy.
---
**[Get the download for your computer](/#download-sciqlop)**, then follow the steps below. SciQLop comes with everything it
needs, its own Python included.

## Windows

1. Download the **Installer** and run it. It doesn't ask for administrator rights.
2. Start SciQLop from the Start menu.

The **Online installer** is a much smaller file. It downloads the rest while installing, and has a page for your HTTP
proxy.

## macOS

1. Pick the right file: **Apple Silicon** for M1 and later, **Intel** for older Macs. The Apple menu ›
   *About This Mac* tells you which one you have.
2. Open the `.dmg` and drag SciQLop to *Applications*.

## Linux

1. Download the **AppImage** (x86_64).
2. Make it executable, then run it:

```bash
chmod +x SciQLop-*.AppImage
./SciQLop-*.AppImage
```

Where FUSE is not available, in a container for example, add `--appimage-extract-and-run`.

## With uv

SciQLop is also [on PyPI](https://pypi.org/project/SciQLop/), for Python 3.13 and 3.14. With
[uv](https://docs.astral.sh/uv/), one command downloads and starts it:

```bash
uvx sciqlop
```

## The first start

The first start takes longer: SciQLop prepares the Python environment of your first **workspace**, and needs the
network for that. SciQLop then offers a guided tour of your first plot, or a few short animated guides. Both stay in the
**Help** menu.

Next step: the [[Basic Plotting Workflow]] tutorial.

## Update SciQLop

SciQLop tells you on the welcome page when a new version is out. The new version is installed next to the one you are
using, and the next start switches to it. A failed update changes nothing.

From 0.15, most updates don't need a new installer: press **Update this workspace** on the welcome page, then restart.

To try the next version early, set **Settings › Workspaces › SciQLop version** to *Latest release candidate* (new in 0.15).

Each workspace keeps its own version. Its card on the welcome page shows it, in orange when it is outdated, and lets you
pick another one. So a study you finished last year can stay on the version it was made with.

## Behind a proxy

Open **Settings › Application › Network** and fill in **proxy url**, for example `http://proxy.example:8080`. It is used
for package installation and for data downloads. Left empty, SciQLop uses your system's proxy.

## Work on SciQLop itself

```bash
git clone https://github.com/SciQLop/SciQLop
cd SciQLop
uv run sciqlop
```

Something went wrong? See [[troubleshooting|Troubleshooting]].
