#!/usr/bin/env python3
"""Check every internal link, anchor, image and video of the built site.

    npx quartz build && scripts/check-links.py

External links are listed with --external, not fetched.
"""
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

PUBLIC = Path(__file__).resolve().parent.parent / "public"
SITE = "https://site.local/"
SCHEMES_LEFT_ALONE = {"mailto", "data", "javascript"}


class Page(HTMLParser):
    def __init__(self, html: str):
        super().__init__()
        self.ids: set[str] = set()
        self.targets: list[str] = []
        self.redirect = 'http-equiv="refresh"' in html
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        wanted = {"a": "href", "img": "src", "video": "src", "source": "src", "script": "src"}.get(tag)
        if wanted and attrs.get(wanted):
            self.targets.append(attrs[wanted])
        if tag == "video" and attrs.get("poster"):
            self.targets.append(attrs["poster"])


def file_for(url_path: str) -> Path | None:
    path = PUBLIC / unquote(url_path).lstrip("/")
    candidates = [path / "index.html"] if url_path.endswith("/") else [path, Path(f"{path}.html"), path / "index.html"]
    return next((c for c in candidates if c.is_file()), None)


def problem(page_url: str, target: str, pages: dict[Path, Page]) -> str | None:
    if "@" in target and not target.startswith("mailto:") and "://" not in target:
        return "mangled email link"
    if urlsplit(target).scheme in SCHEMES_LEFT_ALONE:
        return None
    url = urlsplit(urljoin(page_url, target))
    if url.netloc != urlsplit(SITE).netloc:
        return None
    found = file_for(url.path)
    if found is None:
        return "no such page or file"
    anchor = unquote(url.fragment)
    if anchor and found in pages and anchor not in pages[found].ids:
        return "no such section"
    return None


def main() -> int:
    pages = {f: Page(f.read_text()) for f in PUBLIC.rglob("*.html")}
    checked = {f: p for f, p in pages.items() if not p.redirect and f.name != "404.html"}
    failures = 0
    for file, page in sorted(checked.items()):
        url = SITE + str(file.relative_to(PUBLIC)).removesuffix(".html").removesuffix("index")
        for target in dict.fromkeys(page.targets):
            reason = problem(url, target, pages)
            if reason:
                failures += 1
                print(f"{file.relative_to(PUBLIC)}: {target}  ({reason})")
    if "--external" in sys.argv:
        print(*sorted({t for p in checked.values() for t in p.targets if t.startswith("http")}), sep="\n")
    print(f"{len(checked)} pages checked, {failures} broken links")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
