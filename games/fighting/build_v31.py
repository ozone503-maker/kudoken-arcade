#!/usr/bin/env python3
"""BROBOTS FIGHTER v3.1 builder: patches v3 -> v3.1. CSS/layout only.
Fixes (from the owner's phone screenshot, portrait ~393x830):
(1) deck overflowed the right edge (HP/HK/BLOCK clipped) — clusters flex with
    min-width:0 and deck sizes step down at <=430px so everything fits >=360px.
(2) dead black bands: canvas was vertically centered in a flex:1 arena zone.
    Now the arena zone is exactly the canvas height (pinned to the top) and the
    deck flexes to fill the rest of 100dvh (min 26dvh), its clusters stretched
    full-height with rows spread evenly — panel, not void.
Every replacement is anchored and asserted. Gameplay/engine/art untouched.
"""
import os

BASE = os.path.expanduser('~/workspace/your_files/brobots-fighter')
SRC = os.path.join(BASE, 'brobots-fighter-v3.html')
DST = os.path.join(BASE, 'brobots-fighter-v3.1.html')

html = open(SRC).read()
n0 = len(html)

def rep(old, new, count=1):
    global html
    c = html.count(old)
    assert c >= count, 'NOT FOUND (%d): %s' % (c, old[:90])
    html = html.replace(old, new, count)

# ================= title =================
rep('<title>BROBOTS FIGHTER v3 — Space Factory Showdown</title>',
    '<title>BROBOTS FIGHTER v3.1 — Space Factory Showdown</title>')

# ================= CSS: clusters may shrink =================
rep('''  .tcl{display:flex;flex-direction:column;gap:8px;align-items:center;justify-content:center;}
  .trow{display:flex;gap:8px;justify-content:center;align-items:center;}''',
    '''  .tcl{display:flex;flex-direction:column;gap:8px;align-items:center;justify-content:center;min-width:0;}
  .trow{display:flex;gap:8px;justify-content:center;align-items:center;min-width:0;max-width:100%;}
  .tbtn{flex:0 0 auto;}''')

# ================= CSS bug 2: arena zone = canvas height, pinned to top =================
rep('''  body.touch #stagewrap{flex:1 1 auto;min-height:0;display:flex;align-items:center;justify-content:center;background:#0b0b10;}''',
    '''  body.touch #stagewrap{flex:0 1 auto;min-height:0;display:flex;align-items:flex-start;justify-content:center;background:#0b0b10;}''')

# ================= CSS bug 1+2: deck flexes to fill, never past 100vw =================
rep('''  body.touch #touchui{flex:0 0 auto;height:26dvh;min-height:178px;box-sizing:border-box;background:#101016;border-top:2px solid #8e99a4;
    flex-direction:row;align-items:center;justify-content:space-between;padding:6px 10px;gap:6px;}''',
    '''  body.touch #touchui{flex:1 1 auto;min-height:max(178px,26dvh);box-sizing:border-box;background:#101016;border-top:2px solid #8e99a4;max-width:100vw;
    flex-direction:row;align-items:stretch;justify-content:space-between;padding:6px 10px;gap:6px;}
  body.touch #touchui>.tcl{flex:0 1 auto;min-width:0;justify-content:space-evenly;}
  /* v3.1 narrow phones (<=430px): step deck sizes down so all 3 action columns fit >=360px wide */
  @media (max-width:430px){
    body.touch #touchui{padding:6px;gap:5px;}
    body.touch .tcl{gap:5px;}
    body.touch .trow{gap:5px;}
    body.touch .tbtn{width:46px;height:46px;font-size:19px;}
    body.touch .tbtn.abtn{font-size:11.5px;}
    body.touch .tbtn.act{width:74px;height:36px;font-size:11.5px;}
    body.touch .tbtn.mini{width:32px;height:32px;font-size:12px;}
  }
  /* v3.1 wider + taller phones: spend the spare room on bigger buttons */
  @media (pointer:coarse) and (min-width:560px) and (min-height:740px){
    body.touch .tbtn{width:60px;height:60px;}
    body.touch .tbtn.act{width:96px;height:46px;}
    body.touch .trow{gap:10px;}
    body.touch .tcl{gap:10px;}
  }''')

# ================= script header note =================
rep('''   BROBOTS FIGHTER v3 — deck below the arena, bigger fighters, six-button layout.''',
    '''   BROBOTS FIGHTER v3.1 — v3 + phone layout fixes: deck fits narrow screens, arena pinned to top, deck fills the rest.''')

# ================= sanity =================
style = html[html.index('<style>'):html.index('</style>')]
assert 'position:absolute' not in style.replace(' ', ''), 'position:absolute crept in'
assert 'align-items:flex-start' in style, 'canvas not pinned to arena top'
assert 'flex:1 1 auto;min-height:max(178px,26dvh)' in style, 'deck does not flex to fill'
assert '@media (max-width:430px)' in style, 'narrow step-down missing'
# engine + art payload must be untouched: everything after </style> except the header note
tail_src = open(SRC).read().split('</style>', 1)[1]
tail_dst = html.split('</style>', 1)[1]
assert tail_src.replace('BROBOTS FIGHTER v3 — deck below the arena, bigger fighters, six-button layout.',
                        'BROBOTS FIGHTER v3.1 — v3 + phone layout fixes: deck fits narrow screens, arena pinned to top, deck fills the rest.') == tail_dst, \
    'non-CSS content changed beyond the version note'

open(DST, 'w').write(html)
print('v3.1 written: %d bytes (v3 was %d)' % (len(html), n0))
