#!/usr/bin/env python3
"""office-room.svg 를 index.html 안으로 인라인한다."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SVG = os.path.join(ROOT, "office-room.svg")
HTML = os.path.join(ROOT, "index.html")

svg = open(SVG, encoding="utf-8").read().strip()
html = open(HTML, encoding="utf-8").read()

pattern = re.compile(r"<!--OFFICE_SVG_START-->.*?<!--OFFICE_SVG_END-->", re.S)
if not pattern.search(html):
    raise SystemExit("markers not found")

html = pattern.sub(lambda m: "<!--OFFICE_SVG_START-->\n" + svg + "\n        <!--OFFICE_SVG_END-->", html, count=1)
open(HTML, "w", encoding="utf-8").write(html)
print("inlined svg:", len(svg), "bytes ->", HTML)
