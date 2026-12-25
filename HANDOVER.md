# Handover — sciqlop.github.io

_Last updated 2026-12-25, after the review that brought the site to SciQLop 0.15._

## What this repo is

The public SciQLop website (https://sciqlop.github.io), built with **Quartz 4**
(Markdown in `content/` → static HTML in `public/`). Branch **`v4`** is the live
branch: every push to it runs `.github/workflows/deploy.yml` (`npx quartz build` →
GitHub Pages). `docs/` is Quartz's own documentation, not ours — ignore it.

```
navigation.ts       page order, once, for the menu, the section pages and the previous/next links
content/
  index.md          landing page: hero, download cards, what you can do, where to go next
  install.md  how-do-i.md  troubleshooting.md
  tutorials/        step by step, in order
  guides/           one page per tool: keyboard, workspaces and plugins, AI assistant, analysis tools
  reference/        Python API by topic, template format
  Gallery.md        captions from gallery/SOURCES.md
  whats-new.md      release highlights
  under-the-hood.md  Ecosystem.md  Teaching.md  Contact.md  workshlops/
scripts/
  check-links.py    after a build: every internal link, section, picture, picture size and stray [[
  bump-release.sh   refresh the fallback release links and check the URLs
  sync-guides.sh    copy SciQLop's animated guides here (never edit the copies)
  shots/            scripted screenshots, see its README
quartz/components/PrevNext.tsx        previous/next links
quartz/static/latest-release.js      points the download cards at the latest release
quartz/styles/custom.scss            our CSS (cards, hero, gallery, diagrams)
```

A new page goes in `navigation.ts`, on its section page (`index.md`, hand-written cards) and in `how-do-i.md`.
A section page with `cssclasses: section-page` hides Quartz's automatic list of pages.

Local preview: `npm ci` once if `node_modules/` is missing (it lives outside `$HOME`
in the toolbox and vanishes on container recreation), then `npx quartz build --serve` (or plain `npx quartz build` and open
`public/index.html`). Builds take ~2 s.

## State of play

The site describes **SciQLop 0.15**, due days after 2026-12-25. What 0.14 lacks is marked "New in 0.15", which stays
true after the release. The download links still point at v0.14.2.

On the day 0.15 ships: run `scripts/bump-release.sh`, drop the "Out in the next few days" box in What's New, and retake
`landing_welcome` and `tutorial_welcome` (their pictures show "0.15.0.dev0"). Retake `landing_appstore` once the store's
plugins accept 0.15: on 2026-12-25 most were capped at `sciqlop <0.15`, so the site keeps the 0.14 picture.

## Recurring maintenance

**On every SciQLop release**
- The download cards resolve the latest release themselves at page load
  (`quartz/static/latest-release.js` queries the GitHub API and matches each link's
  `data-asset` regex against the asset names; GitHub asset names are versioned, so
  `releases/latest/download/...` can't be used). Nothing to do for the links
  themselves. Still run `scripts/bump-release.sh vX.Y.Z` so the hardcoded fallback
  (used when the API is unreachable or rate-limited) stays current; it also checks
  every binary URL. If an installer is renamed, update its `data-asset` regex.
- Add a section to What's New. Mark new features "New in X.Y" on their page.
- If the window looks different, retake the window screenshots (`scripts/shots/run.sh`).
- Check tutorials still match the released `user_api` (verify against the
  **tag**, not `main`: `git -C ../SciQLop show vX.Y.Z:SciQLop/user_api/...`).

**Conventions**
- Product paths in code samples are `//`-separated (`speasy//cda//MMS//...`).
  Single `/` is broken — v0.12 raises `ValueError`.
- Spelling is **SciQLop** everywhere (the old "SciQLOP" was normalised out).
- `%%vp` / `%%layer` are safe: Obsidian `%%comments%%` are disabled in `quartz.config.ts` because
  they silently deleted the text between two cell magics (What's New lost ~20 lines).
- The Python API pages were checked on 2026-12-25 against the v0.14.2 tag and `main`, by reading the code.
- `npx quartz build --serve` crashes when an editor saves through a temp file (ENOENT on
  `*.md.tmp.*`); restart it, or wrap it in a `while true` loop.
- Don't add wikilinks to pages that don't exist; Quartz renders them as broken
  links (ten of those were removed in August).
- OS icons in the hero are inline Font Awesome Free brand SVGs (CC BY 4.0 —
  attribution comment is in `index.md`, keep it).

## Known gaps / ideas not done

- Pictures still missing: DSP toolbox (low-pass, spectrogram), 2D histograms (density / T_perp), Graphic primitives
  (ellipse, pixmap). They need CDAWeb, which was down on 2026-12-25. Run `scripts/shots/run.sh tutorial_dsp_toolbox
  tutorial_2d_histograms tutorial_graphic_primitives` and look at each one before using it.
- Visual checks: no browser in the toolbox and the playwright MCP wants Chrome. What
  works: `python3 -m venv <dir> && <dir>/bin/pip install playwright && <dir>/bin/playwright
  install chromium` (Chromium lands in `~/.cache/ms-playwright`, survives), then
  `python3 -m http.server` in `public/` and a short Playwright script. Local URLs need
  the `.html` suffix.

## Where the deeper notes live

- Claude project memory for this repo lives in two folders, depending on whether the
  session was started from `/var/home` or `/home`:
  `~/.claude/projects/-var-home-jeandet-Documents-prog-sciqlop-github-io/memory/`
  (`gallery-shoot-workflow.md` is in the `-home-` twin)
  (`site-review-2026-08.md` = review + what was implemented,
  `gallery-2026-08-19.md` = shoot notes and the SciQLop API bugs found while
  shooting — most already fixed in SciQLop/SciQLopPlots, see that file).
- Feature/version facts came from the SciQLop and Speasy CHANGELOGs; re-derive
  from there rather than trusting this file when in doubt.
