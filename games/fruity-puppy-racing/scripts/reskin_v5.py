#!/usr/bin/env python3
"""v5: cars upgrade — each driver gets a UNIQUE signature kart, persona-matched.
New bodies clone the racer's current default body (same wheel positions, seatY,
stat mods, decals) and add themed extras, so balance/physics don't change.
Driver models also get persona extras (head-height accessories move with the head
in driverRig; shoulder-height mirrored extras are avoided except at head height).
Roster unchanged (v4: 8 MJ riders + Tank).
"""
import re, pathlib
BASE = pathlib.Path.home()/"workspace/fruity-puppy-racing/calex-source/games/calex-cart"
PARTS = BASE/"src/data/parts.ts"
RACERS = BASE/"src/data/racers.ts"
pt = PARTS.read_text()
rt = RACERS.read_text()

def body_block(text, bid):
    m = re.search(rf"  \{{\n    id: '{bid}',\n(.*?)\n  \}},", text, flags=re.S)
    assert m, bid
    return "  {\n    id: '" + bid + "',\n" + m.group(1) + "\n  },"

# (racer_id, new_body_id, new_body_name, kart_extras)
cars = [
 ('juno','shock-cruiser','Shock Cruiser', [
   "{ shape: 'box', p: [0.75, 0.55, 0], s: [0.08, 0.3, 1.4], c: 0xd9a066, mirror: true }",
   "{ shape: 'box', p: [0, 0.5, 1.7], s: [1.2, 0.1, 0.1], c: 0xffd23f }",
   "{ shape: 'torus', p: [0, 0.95, -0.6], s: [0.5, 0.5, 0.5], c: 0x40e0d0, r: [90, 0, 0] }",
 ]),
 ('zing','nonna-chrome','Nonna Chrome', [
   "{ shape: 'sphere', p: [0, 0.6, 1.15], s: [0.3, 0.3, 0.2], c: 0xff2a2a, seg: 10 }",
   "{ shape: 'box', p: [0, 0.7, -0.4], s: [0.6, 0.2, 0.4], c: 0xffffff }",
   "{ shape: 'box', p: [0, 1.0, -0.62], s: [0.5, 0.08, 0.3], c: 0xff2a2a }",
 ]),
 ('calex','puppy-zoomster','Puppy Zoomster', [
   "{ shape: 'sphere', p: [0.3, 1.15, -1.15], s: [0.2, 0.3, 0.14], c: 0xff9ec7, seg: 8, mirror: true }",
   "{ shape: 'sphere', p: [0, 0.6, 1.7], s: [0.25, 0.25, 0.15], c: 0xff4d6d, seg: 8 }",
   "{ shape: 'box', p: [0, 0.62, -0.32], s: [0.7, 0.1, 0.1], c: 0xff7ab8 }",
 ]),
 ('pip','erv-sprayer','Erv Sprayer', [
   "{ shape: 'cyl', p: [0, 1.05, -1.0], s: [0.25, 0.5, 0.25], c: 0xffffff, seg: 8 }",
   "{ shape: 'cyl', p: [0, 1.32, -1.0], s: [0.08, 0.2, 0.08], c: 0x1d1d2b, seg: 6 }",
   "{ shape: 'box', p: [0, 0.85, -0.45], s: [0.56, 0.1, 0.1], c: 0x8a7a4a }",
 ]),
 ('grumbo','pilot-drone','Pilot Drone', [
   "{ shape: 'cyl', p: [0.3, 1.6, -1.05], s: [0.05, 0.5, 0.05], c: 0x4ce0ff, seg: 4, mirror: true }",
   "{ shape: 'sphere', p: [0.3, 0.7, 1.35], s: [0.18, 0.18, 0.1], c: 0x4ce0ff, seg: 8, mirror: true }",
   "{ shape: 'box', p: [0, 1.0, -0.4], s: [0.7, 0.1, 0.5], c: 0x3a6db5 }",
 ]),
 ('fennel','mj-racecar','MJ Racecar', [
   "{ shape: 'sphere', p: [0, 0.7, 1.2], s: [0.5, 0.5, 0.4], c: 0xffffff, seg: 10 }",
   "{ shape: 'box', p: [0, 0.5, 0.5], s: [0.3, 0.1, 1.2], c: 0xff4d6d }",
   "{ shape: 'box', p: [0, 0.5, -1.0], s: [0.2, 0.2, 0.4], c: 0xd9b48a }",
 ]),
 ('waddles','dinny-pink','Dinny Pink', [
   "{ shape: 'box', p: [0, 1.2, -0.62], s: [0.6, 0.2, 0.2], c: 0xff6fae }",
   "{ shape: 'box', p: [0.5, 0.9, 0.9], s: [0.2, 0.3, 0.06], c: 0xffffff, mirror: true }",
   "{ shape: 'sphere', p: [0, 0.9, 1.1], s: [0.2, 0.2, 0.15], c: 0x8a7a4a, seg: 8 }",
 ]),
 ('luma','fonk-funk','Fonk Funk', [
   "{ shape: 'sphere', p: [0, 1.3, -0.62], s: [0.35, 0.35, 0.35], c: 0xffd23f, seg: 8 }",
   "{ shape: 'torus', p: [0, 0.9, 0.9], s: [0.5, 0.5, 0.5], c: 0xffd23f, r: [90, 0, 0] }",
   "{ shape: 'box', p: [0, 0.7, 1.2], s: [0.7, 0.1, 0.1], c: 0x7c5cff }",
 ]),
 ('mochi','tank-treads','Tank Treads', [
   "{ shape: 'box', p: [0.85, 0.4, 0], s: [0.22, 0.5, 2.0], c: 0x2b2b3a, mirror: true }",
   "{ shape: 'cyl', p: [0.3, 1.05, -1.15], s: [0.12, 0.6, 0.12], c: 'metal', seg: 8, mirror: true }",
   "{ shape: 'box', p: [0, 0.8, 1.15], s: [0.8, 0.3, 0.1], c: 0xb85c2a }",
 ]),
]

# current default body per racer (from racers.ts, before we change it)
def racer_default_body(rid):
    i = rt.index(f"    id: '{rid}',")
    m = re.search(r"defaultKart: \{ body: '([^']+)'", rt[i:i+600])
    return m.group(1)

new_bodies = []
for rid, bid, bname, extras in cars:
    orig_id = racer_default_body(rid)
    block = body_block(pt, orig_id)
    block = block.replace(f"id: '{orig_id}'", f"id: '{bid}'", 1)
    # name line: "    name: '...'," first occurrence after id
    block = re.sub(r"    name: '[^']+',", f"    name: '{bname}',", block, count=1)
    block = block.replace("unlocked: false", "unlocked: true")
    # append extras before model closing "    ],"
    idx = block.rfind("    ],")
    assert idx > 0, bid
    block = block[:idx] + "      " + ",\n      ".join(extras) + ",\n" + block[idx:]
    new_bodies.append(block)

pt = pt.replace("export const BODIES: BodyData[] = [\n",
                "export const BODIES: BodyData[] = [\n" + "\n".join(new_bodies) + "\n", 1)
PARTS.write_text(pt)
print("new bodies:", ", ".join(b for _, b, _, _ in cars))

# Update each racer's defaultKart body, and append driver persona extras
driver_extras = {
 'juno': [
   "{ shape: 'sphere', p: [0.38, 1.0, 0], s: [0.16, 0.22, 0.16], c: 0x2b2b3a, seg: 8, mirror: true }",
   "{ shape: 'box', p: [0.2, 0.88, 0.42], s: [0.2, 0.06, 0.06], c: 0x1d1d2b }",
   "{ shape: 'box', p: [0, 0.92, 0.42], s: [0.34, 0.08, 0.06], c: 0x1d1d2b }",
 ],
 'zing': [
   "{ shape: 'box', p: [0, 0.3, 0.36], s: [0.5, 0.3, 0.06], c: 0xffffff }",
   "{ shape: 'box', p: [0, 1.32, 0.02], s: [0.5, 0.08, 0.5], c: 0xffffff }",
 ],
 'calex': [
   "{ shape: 'sphere', p: [0, 0.2, -0.5], s: [0.18, 0.18, 0.3], c: 0xff9ec7, seg: 8 }",
   "{ shape: 'box', p: [0, 0.42, 0.32], s: [0.7, 0.1, 0.06], c: 0xff4d6d }",
 ],
 'pip': [
   "{ shape: 'sphere', p: [0.2, 1.14, 0.3], s: [0.08, 0.08, 0.08], c: 0x6d5f33, seg: 6, mirror: true }",
   "{ shape: 'box', p: [0.14, 1.1, 0.4], s: [0.16, 0.05, 0.05], c: 0x1d1d2b, mirror: true }",
 ],
 'grumbo': [
   "{ shape: 'box', p: [0, 0.5, 0.34], s: [0.6, 0.2, 0.06], c: 0xffffff }",
   "{ shape: 'sphere', p: [0, 1.3, 0], s: [0.6, 0.3, 0.6], c: 0x3a6db5, seg: 10 }",
 ],
 'fennel': [
   "{ shape: 'sphere', p: [0, 0.2, -0.45], s: [0.14, 0.14, 0.3], c: 0xd9b48a, seg: 8 }",
   "{ shape: 'box', p: [0, 1.18, 0.36], s: [0.3, 0.08, 0.06], c: 0xff4d6d }",
 ],
 'waddles': [
   "{ shape: 'box', p: [0.38, 0.5, 0.4], s: [0.06, 0.3, 0.22], c: 0xffffff }",
   "{ shape: 'sphere', p: [0.2, 1.12, 0.3], s: [0.07, 0.07, 0.07], c: 0x6d5f33, seg: 6, mirror: true }",
 ],
 'luma': [
   "{ shape: 'sphere', p: [0, 1.32, 0], s: [0.7, 0.4, 0.7], c: 0x2b2b3a, seg: 10 }",
   "{ shape: 'torus', p: [0, 0.68, 0.34], s: [0.5, 0.5, 0.5], c: 0xffd23f, r: [90, 0, 0] }",
 ],
 'mochi': [
   "{ shape: 'box', p: [0.5, 0.6, -0.1], s: [0.3, 0.3, 0.3], c: 0x5a3a22, mirror: true }",
   "{ shape: 'cyl', p: [0.3, 0.9, -0.4], s: [0.1, 0.4, 0.1], c: 'metal', seg: 6, mirror: true }",
 ],
}
for rid, bid, _, _ in cars:
    # defaultKart body, within this racer's block only
    i = rt.index(f"    id: '{rid}',")
    j = rt.index("defaultKart:", i)
    k = rt.index("},", j)
    # replace the body token in that defaultKart line
    seg_end = rt.index("\n", j)
    line = rt[j:seg_end]
    line2 = re.sub(r"body: '[^']+'", f"body: '{bid}'", line, count=1)
    rt = rt[:j] + line2 + rt[seg_end:]
    # append driver extras before this racer's model closing
    mi = rt.index("    model: [", i)
    mc = rt.index("\n    ],", mi)
    rt = rt[:mc] + "\n      " + ",\n      ".join(driver_extras[rid]) + "," + rt[mc:]
RACERS.write_text(rt)
print("racers updated with signature cars + driver extras")
