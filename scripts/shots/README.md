# Website screenshots, by script

Each `*.py` here is one shot (or a few related ones). It runs inside SciQLop with batch mode
(`sciqlop --batch`), builds the state it shows with the public `SciQLop.user_api`, and saves PNGs.

```bash
scripts/shots/run.sh                       # every shot
scripts/shots/run.sh gallery_01_hero ...   # some shots
```

- SciQLop comes from the checkout next to this repo (`../SciQLop`, override with `SCIQLOP=`), run with `uv run`.
- Shots run signed out of CoCat (null keyring), so they can't show or change your real catalogues.
- Each shot can take 4 GB of memory. Run one at a time: `run.sh` does, so don't start it twice.
- Each shot runs under Xvfb at scale 2 (2940×1846 image by default) with a fresh SciQLop profile in `.state/`:
  no personal catalogs, settings or tours leak in. The Speasy config and cache are shared.
- Output lands in `out/` with a `.log` per shot. Look at every image before copying it into `content/`.
- `shotlib.py`: window setup, waiting, captures, red annotation arrows. `mms.py`, `callisto.py`: shared data.
- A shot needing the embedded browser says `# needs: webengine` in its header.

## What makes a good picture

The page column is about 715 px wide, so a full-size window becomes unreadable there.

- Shoot a small window: `main_window(size=READABLE_SIZE)`, or just wide enough for what the text talks about.
- Judge it at 715 px (`magick x.png -resize 715x`), never from a thumbnail.
- One or two marks per picture. If it needs numbers and a legend, crop it or make several pictures.
- Open a tutorial with a picture of the result.
- Don't put an animation next to a screenshot of the same step. Fold it: `> [!watch]- Watch: ...`.
- Lines coloured by time go from dark blue to dark red: shoot them with `main_window(theme="light")`.
- Check that the picture shows what the text says: times, values, names, and that no plot is a flat line.

A shot that fails or looks wrong is a SciQLop bug until shown otherwise: report it with the script as the
reproducer. Workarounds in the scripts are marked "reported 2026-10-11"; drop them once SciQLop is fixed.

The AI-assistant shot is made by hand.
