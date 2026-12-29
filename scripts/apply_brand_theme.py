#!/usr/bin/env python3
"""Apply the approved brand edition to every final HTML page, after all generators.

Only the stylesheet reference and existing browser theme colour are changed.
Styles are loaded after page-specific rules. Verification files without HTML
heads are intentionally untouched.
"""
from pathlib import Path
import re

SITE = Path(__file__).resolve().parents[1] / "site"
ASSET = "assets/brand-edition.css"
VERSION = "20261229-portrait1"
COLOUR = "#132238"
MARKER = 'data-uklb-brand="20261229-portrait1"'
LINK_RE = re.compile(r'<link\b[^>]*\bdata-uklb-brand\s*=\s*["\'][^"\']*["\'][^>]*>\s*', re.I)
THEME_RE = re.compile(r'<meta\b[^>]*\bname\s*=\s*["\']theme-color["\'][^>]*>', re.I)
HEAD_END = re.compile(r'</head\s*>', re.I)

def decorate(raw, relative):
    if not HEAD_END.search(raw):
        return raw
    prefix = "../" * (len(relative.parts)-1)
    link = f'<link rel="stylesheet" href="{prefix}{ASSET}?v={VERSION}" {MARKER}>'
    # Preserve all other text, links, embedded JSON, scripts, styles and metadata.
    raw = LINK_RE.sub("", raw)
    meta = f'<meta name="theme-color" content="{COLOUR}">'
    if THEME_RE.search(raw):
        raw = THEME_RE.sub(meta, raw, count=1)
    else:
        link = meta + "\n" + link
    return HEAD_END.sub(lambda m: link+"\n"+m.group(0), raw, count=1)

def apply(site=SITE):
    if not (site/ASSET).is_file():
        raise RuntimeError("Brand stylesheet missing")
    decorated = 0
    for page in sorted(site.rglob("*.html")):
        raw = page.read_text(encoding="utf-8")
        if not HEAD_END.search(raw):
            continue
        result = decorate(raw, page.relative_to(site))
        if result.count(MARKER) != 1:
            raise RuntimeError("Duplicate/missing brand stylesheet in "+str(page))
        if result != raw:
            page.write_text(result, encoding="utf-8")
        decorated += 1
    if not decorated:
        raise RuntimeError("No HTML pages found")
    print(f"Approved UK Live Brief brand applied to {decorated} pages; all editorial content retained.")
    return decorated

if __name__ == "__main__":
    apply()
