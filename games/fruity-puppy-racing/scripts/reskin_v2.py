#!/usr/bin/env python3
"""v2: all drivers = Monkey Jockey riders (monkey + robots).
Keeps ids, weights, personalities, defaultKarts, voices.
Replaces: Monkey Jockey model -> racing suit/helmet monkey;
Mantis/Drone Pilot/Ozone/Ryan/Gavin/Dia -> Grease Monkey, Solar Bowler,
Aloha Bot, Neville Bottard, Banzai Bot, Berry the Plant Bot (BROBOTS dossier bots, draft filler for the 13 grid).
Core 7 (Ipo, Erv, ShockBot, Tank, Monkey Jockey, Nonna, Buff Bro Bot) unchanged.
"""
import re, pathlib
P = pathlib.Path.home()/"workspace/fruity-puppy-racing/calex-source/games/calex-cart/src/data/racers.ts"
t = P.read_text()

def model(parts):
    return "model: [\n      " + ",\n      ".join(parts) + ",\n    ]"

def part(shape, p, s, c, **kw):
    d = f"{{ shape: '{shape}', p: {list(p)}, s: {list(s)}, c: {c}"
    if "seg" in kw: d += f", seg: {kw['seg']}"
    if "r" in kw: d += f", r: {list(kw['r'])}"
    if kw.get("mirror"): d += ", mirror: true"
    return d + " }"

INK="0x1d1d2b"; TAN="0xd9b48a"; STEEL="0xb8c0cc"; WHITE="0xffffff"

new = {
'fennel': ("Monkey Jockey", "The monkey in the racing suit and helmet — ShockBots DJ and best friend, here to race.", "animal", "0xff4d6d", "0xffffff", [
    part('capsule',[0,0.36,0],[1.05,0.54,0.9],'0xff4d6d'),
    part('box',[0,0.48,0.32],[0.5,0.16,0.06],WHITE),
    part('sphere',[0,0.98,0.04],[0.66,0.6,0.62],TAN,seg=12),
    part('sphere',[0,0.92,0.36],[0.4,0.28,0.24],'0xffd9a8',seg=10),
    part('sphere',[0,1.18,0.02],[0.68,0.36,0.66],WHITE,seg=10),
    part('box',[0,1.0,0.36],[0.56,0.14,0.06],INK),
    part('sphere',[0.3,1.02,0.0],[0.14,0.18,0.12],TAN,seg=6,mirror=True),
    part('sphere',[0.12,0.98,0.36],[0.07,0.1,0.05],INK,seg=6,mirror=True),
    part('capsule',[0.28,0.44,0.2],[0.36,0.46,0.36],'0xff4d6d',r=[-65,0,12],mirror=True),
    part('sphere',[0.18,0.52,0.44],[0.15,0.15,0.15],TAN,seg=6,mirror=True),
]),
'luma': ("Grease Monkey", "Your ride-side BroBot — wrench in hand, best interest under the hood. Keeps real folks rollin.", "robot", "0x3a6db5", "0xffd23f", [
    part('capsule',[0,0.38,0],[1.2,0.6,1.0],'0x3a6db5'),
    part('box',[0,0.5,0.34],[0.5,0.2,0.06],'0xffd23f'),
    part('sphere',[0,1.0,0.04],[0.72,0.7,0.7],STEEL,seg=12),
    part('sphere',[0,1.16,0.02],[0.66,0.32,0.66],'0x6d4c41',seg=10),
    part('box',[0,1.14,0.4],[0.48,0.05,0.26],'0x6d4c41'),
    part('sphere',[0.14,1.02,0.38],[0.09,0.11,0.05],'0xffd23f',seg=6,mirror=True),
    part('capsule',[0.3,0.46,0.2],[0.4,0.5,0.4],STEEL,r=[-65,0,12],mirror=True),
    part('sphere',[0.2,0.55,0.45],[0.16,0.16,0.16],STEEL,seg=6,mirror=True),
]),
'grumbo': ("Solar Bowler", "League night looks, rooftop smarts — knocking down every pin between you and energy independence.", "robot", "0x2fbf8f", "0xffd23f", [
    part('capsule',[0,0.38,0],[1.2,0.6,1.0],'0x2fbf8f'),
    part('box',[0,0.5,0.34],[0.5,0.2,0.06],'0xffd23f'),
    part('sphere',[0,1.0,0.04],[0.72,0.7,0.7],STEEL,seg=12),
    part('sphere',[0,1.16,0.02],[0.66,0.32,0.66],'0xff9f1c',seg=10),
    part('box',[0,1.0,0.36],[0.56,0.12,0.05],INK),
    part('sphere',[0.14,1.02,0.38],[0.09,0.11,0.05],'0x2fbf8f',seg=6,mirror=True),
    part('capsule',[0.3,0.46,0.2],[0.4,0.5,0.4],STEEL,r=[-65,0,12],mirror=True),
    part('sphere',[0.2,0.55,0.45],[0.16,0.16,0.16],STEEL,seg=6,mirror=True),
]),
'waddles': ("Aloha Bot", "Aloha, from the BroBots — island warmth, robot reliability, lei included.", "robot", "0xff6fae", "0x3fae4a", [
    part('capsule',[0,0.38,0],[1.2,0.6,1.0],'0xff6fae'),
    part('torus',[0,0.68,0.02],[0.62,0.62,0.8],'0x3fae4a',r=[90,0,0]),
    part('sphere',[0,1.0,0.04],[0.72,0.7,0.7],STEEL,seg=12),
    part('sphere',[0,1.18,0.02],[0.66,0.3,0.66],'0xffd23f',seg=10),
    part('box',[0,1.0,0.36],[0.56,0.12,0.05],INK),
    part('sphere',[0.14,1.02,0.38],[0.09,0.11,0.05],'0xff6fae',seg=6,mirror=True),
    part('capsule',[0.3,0.46,0.2],[0.4,0.5,0.4],STEEL,r=[-65,0,12],mirror=True),
    part('sphere',[0.2,0.55,0.45],[0.16,0.16,0.16],STEEL,seg=6,mirror=True),
]),
'trixie': ("Neville Bottard", "The metaphysical mentor, reborn in bytes — law of assumption meets the age of automation.", "robot", "0x7c5cff", "0xffd23f", [
    part('capsule',[0,0.38,0],[1.2,0.6,1.0],'0x7c5cff'),
    part('sphere',[0,1.0,0.04],[0.72,0.7,0.7],STEEL,seg=12),
    part('sphere',[0,1.18,0.02],[0.66,0.34,0.66],'0x3a2a6a',seg=10),
    part('box',[0,0.88,0.38],[0.3,0.14,0.05],WHITE),
    part('sphere',[0.14,1.02,0.38],[0.09,0.11,0.05],'0x7c5cff',seg=6,mirror=True),
    part('capsule',[0.3,0.46,0.2],[0.4,0.5,0.4],STEEL,r=[-65,0,12],mirror=True),
    part('sphere',[0.2,0.55,0.45],[0.16,0.16,0.16],STEEL,seg=6,mirror=True),
]),
'bo': ("Banzai Bot", "Banzai! A BroBot with spirit, speed, and a headband to match.", "robot", "0xff2a2a", "0xffffff", [
    part('capsule',[0,0.38,0],[1.2,0.6,1.0],'0xff2a2a'),
    part('sphere',[0,1.0,0.04],[0.72,0.7,0.7],STEEL,seg=12),
    part('box',[0,1.08,0.36],[0.6,0.08,0.05],'0xff2a2a'),
    part('sphere',[0.14,1.02,0.38],[0.09,0.11,0.05],INK,seg=6,mirror=True),
    part('capsule',[0.3,0.46,0.2],[0.4,0.5,0.4],STEEL,r=[-65,0,12],mirror=True),
    part('sphere',[0.2,0.55,0.45],[0.16,0.16,0.16],STEEL,seg=6,mirror=True),
]),
'yuki': ("Berry the Plant Bot", "A plant bot from the farm — grows fast, races faster.", "robot", "0x3fae4a", "0xff4d6d", [
    part('capsule',[0,0.38,0],[1.15,0.6,1.0],'0x3fae4a'),
    part('sphere',[0,1.0,0.04],[0.72,0.7,0.7],'0x5ac85a',seg=12),
    part('cone',[0,1.4,0.0],[0.24,0.4,0.24],'0x3fae4a',seg=6),
    part('sphere',[0.14,1.02,0.38],[0.09,0.11,0.05],INK,seg=6,mirror=True),
    part('sphere',[0,0.9,0.4],[0.14,0.1,0.08],'0xff4d6d',seg=6),
    part('capsule',[0.3,0.46,0.2],[0.4,0.5,0.4],'0x3fae4a',r=[-65,0,12],mirror=True),
    part('sphere',[0.2,0.55,0.45],[0.16,0.16,0.16],'0x3fae4a',seg=6,mirror=True),
]),
}

for rid, (name, bio, kind, color, color2, parts) in new.items():
    # find block: from "    id: 'rid'," to the next racer block or end of array
    m = re.search(rf"(    id: '{rid}',\n)(.*?)(?=\n  \{{|\n\];)", t, flags=re.S)
    assert m, rid
    block = m.group(2)
    block = re.sub(r"    name: '[^']*',", f"    name: '{name}',", block, count=1)
    block = re.sub(r"    bio: '[^']*',", f"    bio: '{bio}',", block, count=1)
    block = re.sub(r"    kind: '[^']*',", f"    kind: '{kind}',", block, count=1)
    block = re.sub(r"    color: 0x[0-9a-f]+,", f"    color: {color},", block, count=1)
    block = re.sub(r"    color2: 0x[0-9a-f]+,", f"    color2: {color2},", block, count=1)
    block = re.sub(r"    model: \[.*?\n    \],", model(parts), block, count=1, flags=re.S)
    t = t[:m.start(2)] + block + t[m.end(2):]

P.write_text(t)
print("v2 racers applied:", ", ".join(new.keys()))
