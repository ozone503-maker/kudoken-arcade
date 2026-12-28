#!/usr/bin/env python3
"""BROBOTS FIGHTER v3.2 builder: patches v3.1 -> v3.2. Art + one name only.
Erv's home stage is repainted as ROOSTER ISLAND (canon, owner's words):
Ryan's place — huge ice cream bean trees, citrus trees (lemons + tangerines),
lots of roosters, Mauna Kea with the telescopes on top in the background,
Erv's bottle/spray workbench tucked under the trees. The stage display name
'THE SWAMP LAB' becomes 'ROOSTER ISLAND'. Engine, fighters, controls and
every other stage are untouched — proven by the reversibility assert below.
"""
import base64, os, re

BASE = os.path.expanduser('~/workspace/your_files/brobots-fighter')
SRC = os.path.join(BASE, 'brobots-fighter-v3.1.html')
DST = os.path.join(BASE, 'brobots-fighter-v3.2.html')

src_html = open(SRC).read()
html = src_html
n0 = len(html)

def rep(old, new, count=1):
    global html
    c = html.count(old)
    assert c >= count, 'NOT FOUND (%d): %s' % (c, old[:90])
    html = html.replace(old, new, count)

# ================= title =================
rep('<title>BROBOTS FIGHTER v3.1 — Space Factory Showdown</title>',
    '<title>BROBOTS FIGHTER v3.2 — Space Factory Showdown</title>')

# ================= script header note =================
rep('BROBOTS FIGHTER v3.1 — v3 + phone layout fixes: deck fits narrow screens, arena pinned to top, deck fills the rest.',
    "BROBOTS FIGHTER v3.2 — Erv's stage repainted as ROOSTER ISLAND (Ryan's place: ice cream bean + citrus trees, roosters, Mauna Kea).")

# ================= stage name =================
assert html.count('THE SWAMP LAB') == 1, 'expected exactly one SWAMP LAB'
rep("stage:'THE SWAMP LAB'", "stage:'ROOSTER ISLAND'")

# ================= stage-erv art swap =================
with open(os.path.join(BASE, 'art', 'stage-erv.jpg'), 'rb') as fh:
    new_uri = 'data:image/jpeg;base64,' + base64.b64encode(fh.read()).decode()
m = re.search(r'"stage-erv": "(data:image/jpeg;base64,[A-Za-z0-9+/=]+)"', html)
assert m, 'stage-erv URI not found in ART_URIS'
old_uri = m.group(1)
assert old_uri != new_uri, 'new stage art identical to old — nothing to swap'
html = html.replace(old_uri, new_uri, 1)

# ================= sanity + reversibility =================
assert 'ROOSTER ISLAND' in html, 'ROOSTER ISLAND missing'
assert 'THE SWAMP LAB' not in html, 'old stage name survived'
assert html.count(new_uri) == 1, 'new stage URI count wrong'
assert old_uri not in html, 'old stage URI survived'
# undoing the four swaps must reproduce v3.1 byte-for-byte (nothing else moved)
back = html.replace('<title>BROBOTS FIGHTER v3.2 — Space Factory Showdown</title>',
                    '<title>BROBOTS FIGHTER v3.1 — Space Factory Showdown</title>')
back = back.replace("BROBOTS FIGHTER v3.2 — Erv's stage repainted as ROOSTER ISLAND (Ryan's place: ice cream bean + citrus trees, roosters, Mauna Kea).",
                    'BROBOTS FIGHTER v3.1 — v3 + phone layout fixes: deck fits narrow screens, arena pinned to top, deck fills the rest.')
back = back.replace("stage:'ROOSTER ISLAND'", "stage:'THE SWAMP LAB'")
back = back.replace(new_uri, old_uri)
assert back == src_html, 'v3.2 differs from v3.1 beyond the four intended swaps'

open(DST, 'w').write(html)
print('v3.2 written: %d bytes (v3.1 was %d)' % (len(html), n0))
