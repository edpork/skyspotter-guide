#!/usr/bin/env python3
"""Build index.html from guide.md. Needs: pip install markdown"""
import re
from datetime import date
from pathlib import Path
import markdown

ROOT = Path(__file__).resolve().parent
UPDATED = '16 December 2026'
text = (ROOT / 'guide.md').read_text()
version = re.search(r'firmware (\d+\.\d+\.\d+)', text).group(1)
text = re.sub(r'^# .*\n', '', text, count=1)
md = markdown.Markdown(extensions=['tables', 'toc', 'sane_lists'], extension_configs={'toc': {'toc_depth': '2-3'}})
body = md.convert(text)
# One or two screenshots on consecutive lines become a figure row.
body = re.sub(r'<p>((?:\s*<img [^>]+>)+)\s*</p>', lambda m: '<div class="shots">' + m.group(1).strip() + '</div>', body)
body = body.replace('<img ', '<img loading="lazy" ')
body = body.replace('<table>', '<div class="table"><table>').replace('</table>', '</table></div>')
page = f'''<!doctype html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>SkySpotter User Guide</title>
<meta name="description" content="How to set up and use the SkySpotter aircraft tracking display.">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header><div class="wrap"><h1>SkySpotter User Guide</h1><p>Firmware {version} · Updated {UPDATED}<span class="pdf"> · <a href="SkySpotter-User-Guide.pdf">PDF for printing</a></span></p></div></header>
<main class="wrap">
<details class="contents"><summary>Contents</summary>{md.toc}</details>
{body}
</main>
</body>
</html>
'''
(ROOT / 'index.html').write_text(page)
