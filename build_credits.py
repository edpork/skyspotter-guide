#!/usr/bin/env python3
"""Build credits.html from the firmware's logo credits file.

Usage: python3 build_credits.py /path/to/SkySpotter/firmware/assets/logos/CREDITS.md
Set SOURCE and UPDATED below first. Standard library only. The source file
stays in the private firmware repository; only credits.html is published.
"""
import html
import sys
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = 'firmware 0.5.2 (80e6a70)'
UPDATED = '30 December 2026'
NEEDS_ATTRIBUTION = ('CC BY-SA 4.0', 'CC BY-SA 3.0', 'CC BY 4.0', 'CC BY 2.5')
LINK = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')

text = Path(sys.argv[1]).read_text(encoding='utf-8')
header, *blocks = re.split(r'\n(?=## )', text)

entries = []
for block in blocks:
    lines = block.strip().splitlines()
    code, _, name = lines[0][3:].partition(' — ')
    fields = {}
    for line in lines[1:]:
        key, sep, value = line.partition(': ')
        if sep and key in ('Source', 'Artist', 'Credit', 'Licence'):
            fields[key] = value.strip()
    src = LINK.search(fields['Source'])
    lic = LINK.search(fields['Licence'])
    entries.append({
        'code': code.strip(), 'name': name.strip(),
        'file': src.group(1).removeprefix('File:'), 'url': src.group(2),
        'artist': fields['Artist'].rstrip('.'), 'credit': fields['Credit'].rstrip('.'),
        'licence': lic.group(1), 'licence_url': lic.group(2),
    })

counts = Counter(e['licence'] for e in entries)
assert len(entries) == 591, len(entries)
attrib = [e for e in entries if e['licence'] in NEEDS_ATTRIBUTION]
free = [e for e in entries if e['licence'] not in NEEDS_ATTRIBUTION]
esc = html.escape


def item(e, full):
    licence = f'<a href="{esc(e["licence_url"])}">{esc(e["licence"])}</a>'
    parts = [f'<a href="{esc(e["url"])}">{esc(e["file"])}</a>', esc(e['artist'])]
    if full and e['credit']:
        parts.append(esc(e['credit']))
    parts.append(licence)
    return (f'<li><span class="code">{esc(e["code"])}</span> <b>{esc(e["name"])}</b>'
            f'<br><span class="meta">{" · ".join(parts)}</span></li>')


rows = ''.join(f'<tr><td>{esc(k)}</td><td>{v}</td></tr>' for k, v in counts.most_common())

page = f'''<!doctype html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>SkySpotter Credits</title>
<meta name="description" content="Data sources, software and airline logo credits for the SkySpotter aircraft tracking display.">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header><div class="wrap"><h1>SkySpotter Credits</h1><p>Firmware 0.5.2 · Updated {UPDATED} · <a href="./">User guide</a></p></div></header>
<main class="wrap">
<p><b>Designed and Built by Robert W. Ayres.</b> SkySpotter is independent and not endorsed by any airline, data provider or rights holder. Trademarks remain with their owners.</p>
<details class="contents"><summary>Contents</summary><ul>
<li><a href="#data">Data and assets</a></li><li><a href="#software">Software</a></li>
<li><a href="#logos">Airline logos</a><ul><li><a href="#attribution">Attribution required ({len(attrib)})</a></li><li><a href="#public-domain">Public domain and CC0 ({len(free)})</a></li></ul></li>
</ul></details>

<h2 id="data">Data and assets</h2>
<div class="table"><table>
<tr><th>Used for</th><th>Source</th><th>Terms</th></tr>
<tr><td>Aircraft positions</td><td><a href="https://adsb.fi/">adsb.fi</a>; backup <a href="https://adsb.lol/">adsb.lol</a></td><td>adsb.fi personal-use terms; adsb.lol data under the Open Database License (ODbL)</td></tr>
<tr><td>Aircraft and operators</td><td><a href="https://www.adsbdb.com/">ADSBdb</a></td><td>Aircraft data credited by ADSBdb to PlaneBase</td></tr>
<tr><td>Routes</td><td><a href="https://github.com/vradarserver/standing-data">Virtual Radar Server standing data</a>, served by <a href="https://github.com/adsblol/vrs-standing-data">adsb.lol</a>; ADSBdb as a second check</td><td>CC0 1.0</td></tr>
<tr><td>Photographs</td><td><a href="https://www.planespotters.net/">Planespotters.net</a></td><td>Each photo remains its photographer's copyright and is credited on screen with a link to the original. No photos are stored in the firmware.</td></tr>
<tr><td>Weather and local time</td><td><a href="https://open-meteo.com/">Open-Meteo.com</a></td><td><a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a></td></tr>
<tr><td>Airport weather (METAR)</td><td><a href="https://aviationweather.gov/">US Aviation Weather Center</a> (aviationweather.gov)</td><td>US government data, public domain; credited on screen</td></tr>
<tr><td>Radar maps</td><td>Made with <a href="https://www.naturalearthdata.com/">Natural Earth</a>, 1:50m land, lakes and country boundaries</td><td>Public domain</td></tr>
<tr><td>Typeface</td><td><a href="https://github.com/googlefonts/roboto-classic">Roboto</a>, Copyright 2011 The Roboto Project Authors</td><td><a href="https://openfontlicense.org">SIL Open Font License 1.1</a></td></tr>
<tr><td>Logo to airline mapping</td><td><a href="https://www.wikidata.org/">Wikidata</a></td><td>CC0</td></tr>
</table></div>

<h2 id="software">Software</h2>
<ul>
<li><a href="https://github.com/espressif/arduino-esp32">Arduino core for ESP32</a> 3.3.12 by Espressif: LGPL 2.1, with Apache 2.0 and other component licences.</li>
<li><a href="https://github.com/moononournation/Arduino_GFX">Arduino_GFX</a> 1.4.4, from the display maker's package: BSD-style Adafruit licence.</li>
<li><a href="https://github.com/nothings/stb">stb_image</a> 2.30 by Sean Barrett and contributors, for photos: MIT.</li>
</ul>

<h2 id="logos">Airline logos</h2>
<p>SkySpotter shows {len(entries)} airline logos from <a href="https://commons.wikimedia.org/">Wikimedia Commons</a>. The catalogue identifies operators and implies no airline endorsement. Trademarks remain with their owners.</p>
<p>Each original and its resized tile on the display keep the licence listed below, including ShareAlike where it applies. Changes made: near-white outer padding trimmed, resized with the aspect ratio kept, placed on a white background, reduced to the display's 16-bit colour and stored with lossless compression. The Air Canada, WestJet and KLM logos were also cropped. Each entry links to its file page on Wikimedia Commons, which records the author, source and licence.</p>
<div class="table"><table><tr><th>Licence</th><th>Logos</th></tr>{rows}<tr><th>Total</th><th>{len(entries)}</th></tr></table></div>

<h3 id="attribution">Attribution required ({len(attrib)})</h3>
<p class="meta">Code, operator, source file, artist, credit and licence.</p>
<ul class="credits">{''.join(item(e, True) for e in attrib)}</ul>

<h3 id="public-domain">Public domain and CC0 ({len(free)})</h3>
<p class="meta">Code, operator, source file, artist and licence.</p>
<ul class="credits">{''.join(item(e, False) for e in free)}</ul>

<p class="meta">Built from the SkySpotter logo credits file in {SOURCE}.</p>
</main>
</body>
</html>
'''
(ROOT / 'credits.html').write_text(page, encoding='utf-8')
print(f'{len(entries)} logos: {len(attrib)} attribution, {len(free)} public domain or CC0')
for k, v in counts.most_common():
    print(f'  {v:3} {k}')
