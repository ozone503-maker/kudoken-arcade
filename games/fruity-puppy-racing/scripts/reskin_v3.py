#!/usr/bin/env python3
"""v3: exact Monkey Jockey riders, dogs OUT as drivers.
Roster in MJ selection order: ShockBot, Nonna, Ipo, Erv, Mystery Drone Pilot,
Monkey Jockey, Dinny, Fonk. 8 racers = player + 7 AI, the game's default grid.
Reuses v2 models for the 6 returning riders; Dinny and Fonk are new models.
Ids preserved where a rider already existed, so challenges/saves keep working:
ShockBot=juno, Nonna=zing, Ipo=calex, Erv=pip, Pilot=grumbo,
Monkey Jockey=fennel, Dinny=waddles, Fonk=luma.
Removed ids (mochi/Tank, sprocket/Buff, trixie, bo, yuki) drop out of RACERS;
their challenge rewards are retargeted to paints below.
"""
import re, pathlib
BASE = pathlib.Path.home()/"workspace/fruity-puppy-racing/calex-source/games/calex-cart"
RACERS = BASE/"src/data/racers.ts"
t = RACERS.read_text()

# Extract a racer's model block by id from the current file
def extract_model(rid):
    i = t.index(f"    id: '{rid}',")
    j = t.index("    model: [", i) + len("    model: [")
    k = t.index("\n    ],", j)
    return t[j:k].strip()

def extract_field(rid, field):
    i = t.index(f"    id: '{rid}',")
    if field == 'defaultKart':
        mm = re.search(r"    defaultKart: (\{[^}]+\}),", t[i:i+800])
    else:
        mm = re.search(rf"    {field}: ([^,\n]+),", t[i:i+800])
    assert mm, (rid, field)
    return mm.group(1).strip()

def part(shape, p, s, c, **kw):
    d = f"{{ shape: '{shape}', p: {list(p)}, s: {list(s)}, c: {c}"
    if "seg" in kw: d += f", seg: {kw['seg']}"
    if "r" in kw: d += f", r: {list(kw['r'])}"
    if kw.get("mirror"): d += ", mirror: true"
    return d + " }"

INK="0x1d1d2b"; STEEL="0xb8c0cc"; WHITE="0xffffff"
dinny = [
    part('capsule',[0,0.38,0],[1.15,0.6,1.0],'0xff6fae'),
    part('box',[0,0.5,0.34],[0.5,0.18,0.06],WHITE),
    part('sphere',[0,1.0,0.04],[0.74,0.68,0.72],'0x8a7a4a',seg=12),
    part('sphere',[0.14,1.06,0.36],[0.1,0.12,0.05],INK,seg=6,mirror=True),
    part('sphere',[0,0.9,0.4],[0.16,0.1,0.08],'0xa89a62',seg=6),
    part('capsule',[0.3,0.46,0.2],[0.4,0.5,0.4],'0xff6fae',r=[-65,0,12],mirror=True),
    part('sphere',[0.2,0.55,0.45],[0.16,0.16,0.16],'0x8a7a4a',seg=6,mirror=True),
]
fonk = [
    part('capsule',[0,0.38,0],[1.2,0.6,1.0],'0x7c5cff'),
    part('sphere',[0,1.0,0.04],[0.74,0.72,0.72],STEEL,seg=14),
    part('box',[0,1.02,0.36],[0.6,0.14,0.06],INK),
    part('sphere',[0.14,1.04,0.38],[0.09,0.11,0.05],'0xffd23f',seg=6,mirror=True),
    part('sphere',[0,1.22,0.02],[0.66,0.3,0.66],'0x7c5cff',seg=10),
    part('capsule',[0.3,0.46,0.2],[0.4,0.5,0.4],'0x7c5cff',r=[-65,0,12],mirror=True),
    part('sphere',[0.2,0.55,0.45],[0.16,0.16,0.16],STEEL,seg=6,mirror=True),
]

pilot_parts = [
    part('capsule',[0,0.38,0],[1.15,0.6,1.0],'0x3a6db5'),
    part('sphere',[0,1.0,0.04],[0.76,0.72,0.72],'0x4ce0ff',seg=14),
    part('sphere',[0.16,1.04,0.36],[0.13,0.18,0.06],INK,seg=8,mirror=True),
    part('cyl',[0.14,1.38,0],[0.04,0.36,0.04],'0x4ce0ff',seg=4,r=[0,0,-16],mirror=True),
    part('capsule',[0.3,0.46,0.2],[0.4,0.5,0.4],'0x3a6db5',r=[-65,0,12],mirror=True),
    part('sphere',[0.2,0.55,0.45],[0.16,0.16,0.16],'0x4ce0ff',seg=6,mirror=True),
]

# (id, name, bio, kind, color, color2, model_parts_or_None_to_reuse)
roster = [
 ('juno','ShockBot','Hawaiian shirt, leopard hat, black mustache, vintage mic energy.','robot','0x2fbf8f','0x40e0d0',None),
 ('zing','Nonna','Chrome, hairnet, red chest core. Do not mess with Nonna.','robot','0xc0c8d8','0xff2a2a',None),
 ('calex','Ipo','The Fruity Puppy herself — a tall pink dog, racing for great skin and FlashTown.','animal','0xff7ab8','0xff4d6d',None),
 ('pip','Erv','The cane toad scientist from Rooster Island. He does not moisturize. He sprays.','animal','0x8a7a4a','0xffffff',None),
 ('grumbo','Mystery Drone Pilot','The blue alien pilot, denim shirt, here from the sky — a Monkey Jockey rider.','fantasy','0x4ce0ff','0x3a6db5',pilot_parts),
 ('fennel','Monkey Jockey','The monkey in the racing suit and helmet — ShockBots DJ and best friend, here to race.','animal','0xff4d6d','0xffffff',None),
 ('waddles','Dinny','Erv’s cousin, the toad in the pink suit, from Moon Tea — a Monkey Jockey rider.','animal','0xff6fae','0x8a7a4a',dinny),
 ('luma','Fonk','A Monkey Jockey rider with funk to spare.','robot','0x7c5cff','0xffd23f',fonk),
]

out = ["import type { RacerData } from './types';\n",
"// Driver models: origin = seat centre, +Z forward (the face looks toward +Z). Heads sit around y ≈ 1.\n",
"// Fruity Puppy v3: exact Monkey Jockey riders, dogs out as drivers. 8 racers = player + 7 AI.\n",
"export const RACERS: RacerData[] = ["]
for rid, name, bio, kind, color, color2, parts in roster:
    weight = extract_field(rid, 'weight')
    personality = extract_field(rid, 'personality')
    defaultKart = extract_field(rid, 'defaultKart')
    voice = extract_field(rid, 'voice')
    if parts is None:
        model_body = extract_model(rid)
        model_str = f"    model: [\n      {model_body},\n    ]"
    else:
        model_str = "    model: [\n      " + ",\n      ".join(parts) + ",\n    ]"
    # bio may contain an apostrophe (Erv's cousin) -> escape for TS single quotes
    bio_esc = bio.replace("'", "\\'")
    out.append(f"""  {{
    id: '{rid}',
    name: '{name}',
    bio: '{bio_esc}',
    kind: '{kind}',
    weight: {weight},
    color: {color},
    color2: {color2},
    personality: {personality},
    defaultKart: {defaultKart},
    voice: {voice},
    unlocked: true,
{model_str},
  }},""")
out.append("];\n\nexport function findRacer(id: string): RacerData {\n  return RACERS.find((r) => r.id === id) ?? RACERS[0];\n}\n")
RACERS.write_text("\n".join(out))
print("v3 racers written:", len(roster))

# Retarget dead racer challenge rewards to paints that exist
ch = BASE/"src/data/challenges.ts"
ct = ch.read_text()
ct = ct.replace("reward: { kind: 'racer', id: 'sprocket' }", "reward: { kind: 'paint', id: 'puppy-pink' }")
ct = ct.replace("reward: { kind: 'racer', id: 'trixie' }", "reward: { kind: 'paint', id: 'lilikoi' }")
ct = ct.replace("reward: { kind: 'racer', id: 'yuki' }", "reward: { kind: 'paint', id: 'kilauea' }")
ch.write_text(ct)
print("challenges retargeted")
