#!/usr/bin/env python3
"""BROBOTS FIGHTER v3.3 builder: patches v3.2 -> v3.3. Roster cut only.
The owner cut one robot tonight — the roster drops from 8 to 7 (Tank stays
the final boss). The cut fighter's roster row, select presence, ladder slot,
sprite/stage renderers and all three embedded artworks (fighter, attack,
stage painting) are removed so the download slims down. His art files stay
on disk in art/ in case he returns. The engine's generic movement-kind
plumbing is untouched (no fighter references it by name anymore).
Every patch is anchored + asserted; the scrub is verified total at the end:
the cut fighter's name/id must not appear anywhere in the shipped file.
"""
import os, re

BASE = os.path.expanduser('~/workspace/your_files/brobots-fighter')
SRC = os.path.join(BASE, 'brobots-fighter-v3.2.html')
DST = os.path.join(BASE, 'brobots-fighter-v3.3.html')

src_html = open(SRC).read()
html = src_html
n0 = len(html)

def rep(old, new, count=1):
    global html
    c = html.count(old)
    assert c == count, 'COUNT %d != %d for: %s' % (c, count, old[:90])
    html = html.replace(old, new)

def cut(pattern, label, flags=0):
    global html
    html2, n = re.subn(pattern, '', html, count=1, flags=flags)
    assert n == 1, 'CUT FAILED: ' + label
    html = html2

# ================= title =================
rep('<title>BROBOTS FIGHTER v3.2 — Space Factory Showdown</title>',
    '<title>BROBOTS FIGHTER v3.3 — Space Factory Showdown</title>')

# ================= script header note =================
rep("BROBOTS FIGHTER v3.2 — Erv's stage repainted as ROOSTER ISLAND (Ryan's place: ice cream bean + citrus trees, roosters, Mauna Kea).",
    "BROBOTS FIGHTER v3.3 — roster cut to 7 robots by the owner (one bot retired tonight; his art files stay archived on disk in case he returns).")

# ================= embedded art: drop his 3 images =================
for key in ('bull', 'bull-atk', 'stage-bull'):
    cut(r', "%s": "data:[^"]+"' % re.escape(key), 'ART_URIS ' + key)

# ================= ART_SCALE entry =================
rep('buff: 1.12, bull: 0.98, tank: 1.08', 'buff: 1.12, tank: 1.08')

# ================= roster row =================
cut(r"  \{ id:'bull',[^\n]*\n", 'FIGHTERS row')

# ================= stage renderer (also fix buff's trailing comma) =================
rep("""  buff:     function(c, t){ drawStageArt(c, 'buff'); },
  bull:     function(c, t){ drawStageArt(c, 'bull'); }
""",
    """  buff:     function(c, t){ drawStageArt(c, 'buff'); }
""")

# ================= fallback sprite renderer =================
cut(r"\n  /\* BULL BOT[\s\S]*?\n  \},\n(?=  /\* TANK)", 'SPRITES block')

# ================= select screen: hardcoded 8s -> roster size =================
rep("s.phase = 'cpu'; s.cur = (s.cur + 1) % 8;",
    "s.phase = 'cpu'; s.cur = (s.cur + 1) % FIGHTERS.length;")
rep("if (pressed.ArrowLeft){ s.cur = (s.cur + 7) % 8; sfx.pick(); }",
    "if (pressed.ArrowLeft){ s.cur = (s.cur + FIGHTERS.length - 1) % FIGHTERS.length; sfx.pick(); }")
rep("if (pressed.ArrowRight){ s.cur = (s.cur + 1) % 8; sfx.pick(); }",
    "if (pressed.ArrowRight){ s.cur = (s.cur + 1) % FIGHTERS.length; sfx.pick(); }")
rep("if (pressed.ArrowUp || pressed.ArrowDown){ s.cur = (s.cur + 4) % 8; sfx.pick(); }",
    "if (pressed.ArrowUp || pressed.ArrowDown){ s.cur = (s.cur + 4) % FIGHTERS.length; sfx.pick(); }")
rep("""  for (let i = 0; i < 8; i++){
    const r = cellRect(i);""",
    """  for (let i = 0; i < FIGHTERS.length; i++){
    const r = cellRect(i);""")
rep("""  for (let i = 0; i < 8; i++){
    const d = FIGHTERS[i], r = cellRect(i), sel = s.cur === i;""",
    """  for (let i = 0; i < FIGHTERS.length; i++){
    const d = FIGHTERS[i], r = cellRect(i), sel = s.cur === i;""")

# ================= ladder caption: 7 opponents -> 6 =================
rep('ARCADE: climb the 7-bot ladder — Tank waits at the top.',
    'ARCADE: climb the 6-bot ladder — Tank waits at the top.')

# ================= total scrub + sanity =================
# (base64 payloads contain random 'bull'-looking byte sequences — scrub-check
#  the code with data URIs masked out, and check the art keys separately)
code_only = re.sub(r'"data:[^"]+"', '"data:..."', html)
assert 'bull' not in code_only.lower(), 'a bull reference survived in code'
assert 'DUSTBOWL' not in html, 'his stage name survived'
assert 'v3.2' not in html, 'old version string survived'
assert 'ROOSTER ISLAND' in html, 'Rooster Island lost in the patch'
assert html.count("{ id:'") == 7, 'roster row count != 7'
m = re.search(r'const ART_URIS = \{(.*?)\};', html, re.S)
keys = re.findall(r'"([a-z\-]+)": "data:', m.group(1))
assert len(keys) == 21, 'ART_URIS key count %d != 21' % len(keys)
assert not any('bull' in k for k in keys), 'bull art key survived'
assert html.count('% 8') == 0 and 'i < 8' not in html, 'hardcoded 8 survived'

open(DST, 'w').write(html)
print('v3.3 written: %d bytes (v3.2 was %d, saved %d)' % (len(html), n0, n0 - len(html)))
