#!/usr/bin/env python3
"""Link audit for the Social Paradox static site.
Checks every internal href (file + anchor), and lists external links."""
import os
import re
import sys
from html.parser import HTMLParser

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(_ROOT, "social-paradox-website") if os.path.isdir(os.path.join(_ROOT, "social-paradox-website")) else _ROOT
PAGES = ["index.html", "paid-advertising.html", "content-production.html",
         "website-development.html", "work.html", "about.html", "contact.html"]

ANCHOR_RE = re.compile(r'<a[^>]+href="([^"]+)"', re.I)
ID_RE = re.compile(r'id="([^"]+)"')


def ids_of(html):
    return set(ID_RE.findall(html))


failures = []
external = set()

for page in PAGES:
    path = os.path.join(SITE, page)
    with open(path, encoding="utf-8") as f:
        html = f.read()
    own_ids = ids_of(html)
    for href in ANCHOR_RE.findall(html):
        if href.startswith(("mailto:", "tel:")):
            continue
        if href.startswith("http"):
            external.add(href)
            continue
        if href.startswith("#"):
            frag = href[1:]
            if frag and frag not in own_ids:
                failures.append(f"{page}: dead anchor {href}")
            continue
        file_part, _, frag = href.partition("#")
        target = os.path.join(SITE, file_part)
        if not os.path.exists(target):
            failures.append(f"{page}: missing file -> {href}")
            continue
        if frag:
            with open(target, encoding="utf-8") as tf:
                tids = ids_of(tf.read())
            if frag not in tids:
                failures.append(f"{page}: anchor #{frag} not in {file_part}")

print("=== FAILURES ===" if failures else "=== ALL INTERNAL LINKS OK ===")
for f_ in failures:
    print(" -", f_)
print("\n=== EXTERNAL LINKS ===")
for e in sorted(external):
    print(" -", e)
sys.exit(1 if failures else 0)
