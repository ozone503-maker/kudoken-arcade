#!/usr/bin/env python3
"""Fruity Puppy mid-level reskin of Calex Cart (MIT, msoyaph/AI-Kids-Games).
Keeps every id, weight, personality, defaultKart and track geometry unchanged,
so physics, AI, challenges and saves keep working. Only display data changes:
racer names/bios/colours/models, cup/track names, titles, paints/body names,
and the save prefix. Playtest build: all racers + all cups unlocked.
"""
import re, pathlib
ROOT = pathlib.Path.home() / "workspace/fruity-puppy-racing/calex-source/games/calex-cart"
SRC = ROOT / "src"

INK = "0x1d1d2b"
SKIN = "0xffd2a1"
WHITE = "0xffffff"

def part(shape, p, s, c, **kw):
    d = f"{{ shape: '{shape}', p: {list(p)}, s: {list(s)}, c: {c}"
    if "seg" in kw: d += f", seg: {kw['seg']}"
    if "r" in kw: d += f", r: {list(kw['r'])}"
    if kw.get("mirror"): d += ", mirror: true"
    return d + " }"

def racer(rid, name, bio, kind, weight, color, color2, personality, defaultKart, voice, model):
    m = ",\n      ".join(model)
    return f"""  {{
    id: '{rid}',
    name: '{name}',
    bio: '{bio}',
    kind: '{kind}',
    weight: '{weight}',
    color: {color},
    color2: {color2},
    personality: '{personality}',
    defaultKart: {{ body: '{defaultKart[0]}', wheels: '{defaultKart[1]}', glider: '{defaultKart[2]}' }},
    voice: {voice},
    unlocked: true,
    model: [
      {m},
    ],
  }}"""

# --- Racer models: body y<0.72, head y>=0.72, arms mirrored at shoulder height, forward ---
# Ipo: tall pink humanoid dog, white gi, pink belt, Fruity Puppy cap
ipo = [
    part('capsule',[0,0.38,0],[1.25,0.62,1.0],WHITE),
    part('box',[0,0.42,0.32],[0.7,0.14,0.06],'0xff7ab8'),  # pink belt
    part('sphere',[0,1.0,0.04],[0.78,0.72,0.72],'0xff9ec7',seg=14),  # pink dog head
    part('sphere',[0,0.92,0.36],[0.42,0.3,0.28],'0xffc7dd',seg=10),  # muzzle
    part('sphere',[0,0.98,0.5],[0.12,0.1,0.08],INK,seg=6),  # nose
    part('sphere',[0.14,1.06,0.36],[0.09,0.12,0.05],INK,seg=6,mirror=True),  # eyes
    part('capsule',[0.3,1.28,-0.05],[0.28,0.7,0.18],'0xff9ec7',r=[-12,0,-14],mirror=True),  # long dog ears
    part('sphere',[0,1.3,0.02],[0.7,0.32,0.7],'0xff4d6d',seg=10),  # Fruity Puppy cap
    part('box',[0,1.28,0.4],[0.5,0.06,0.28],'0xff4d6d'),  # cap brim
    part('capsule',[0.32,0.46,0.2],[0.4,0.5,0.4],'0xff9ec7',r=[-65,0,12],mirror=True),  # arms
    part('sphere',[0.22,0.55,0.45],[0.16,0.16,0.16],'0xff9ec7',seg=6,mirror=True),
]
# Erv: cane toad scientist, olive-brown, black sunglasses DOWN, white tank top
erv = [
    part('capsule',[0,0.36,0],[1.15,0.58,0.95],WHITE),
    part('sphere',[0,0.98,0.04],[0.82,0.68,0.78],'0x8a7a4a',seg=14),
    part('sphere',[0,0.9,0.38],[0.5,0.34,0.24],'0xa89a62',seg=10),
    part('box',[0,1.02,0.36],[0.62,0.16,0.06],INK),  # sunglasses DOWN over eyes
    part('sphere',[0.2,1.14,0.2],[0.1,0.1,0.08],'0x6d5f33',seg=6,mirror=True),  # warts
    part('sphere',[0,0.82,0.4],[0.16,0.1,0.08],'0x5a4a28',seg=6),
    part('capsule',[0.3,0.44,0.2],[0.42,0.5,0.42],'0x8a7a4a',r=[-65,0,12],mirror=True),
    part('sphere',[0.2,0.54,0.44],[0.17,0.17,0.17],'0x8a7a4a',seg=6,mirror=True),
]
# ShockBot: Hawaiian shirt, leopard hat, sunglasses, headphones, turquoise necklace, BLACK mustache
shock = [
    part('capsule',[0,0.38,0],[1.25,0.62,1.0],'0x2fbf8f'),
    part('box',[0,0.5,0.34],[0.5,0.2,0.06],'0xffd23f'),  # shirt front
    part('torus',[0,0.68,0.02],[0.62,0.62,0.8],'0x40e0d0',r=[90,0,0]),  # turquoise necklace
    part('sphere',[0,1.0,0.04],[0.74,0.72,0.72],'0xb8c0cc',seg=14),  # robot head
    part('sphere',[0,1.18,0.02],[0.7,0.34,0.7],'0xd9a066',seg=10),  # leopard hat
    part('torus',[0,1.1,0.02],[0.9,0.9,0.5],'0xd9a066',r=[90,0,0]),  # hat brim
    part('box',[0,1.02,0.36],[0.6,0.14,0.06],INK),  # sunglasses
    part('sphere',[0.34,1.0,0.0],[0.16,0.22,0.16],'0x2b2b3a',seg=8,mirror=True),  # headphones
    part('box',[0,0.88,0.38],[0.34,0.1,0.06],INK),  # BLACK mustache (not grey)
    part('sphere',[0.12,1.0,0.4],[0.08,0.08,0.04],'0xffd23f',seg=6,mirror=True),  # eyes glow
    part('capsule',[0.32,0.46,0.2],[0.42,0.5,0.42],'0xb8c0cc',r=[-65,0,12],mirror=True),
    part('sphere',[0.22,0.55,0.45],[0.17,0.17,0.17],'0xb8c0cc',seg=6,mirror=True),
]
# Tank: huge rusty robot, yellow eyes, fedora, leather jacket
tank = [
    part('capsule',[0,0.4,0],[1.5,0.7,1.2],'0x5a3a22'),
    part('box',[0,0.5,0.34],[0.6,0.24,0.06],'0x3a2415'),
    part('sphere',[0,1.02,0.04],[0.9,0.82,0.84],'0xb85c2a',seg=14),
    part('cyl',[0,1.32,0],[0.7,0.28,0.7],'0x3a2415',seg=10),  # fedora
    part('torus',[0,1.22,0],[0.95,0.95,0.5],'0x3a2415',r=[90,0,0]),  # fedora brim
    part('sphere',[0.16,1.06,0.38],[0.11,0.11,0.05],'0xffd23f',seg=8,mirror=True),  # yellow eyes
    part('box',[0,0.9,0.42],[0.36,0.08,0.06],'0x2b2b3a'),
    part('capsule',[0.38,0.48,0.2],[0.5,0.6,0.5],'0xb85c2a',r=[-65,0,12],mirror=True),
    part('sphere',[0.26,0.58,0.46],[0.2,0.2,0.2],'0xb85c2a',seg=6,mirror=True),
]
# Monkey Jockey: blue helmet + goggles, camo
mj = [
    part('capsule',[0,0.36,0],[1.05,0.54,0.9],'0x4a7a3a'),
    part('sphere',[0,0.98,0.04],[0.66,0.6,0.62],'0xd9b48a',seg=12),
    part('sphere',[0,1.18,0.02],[0.68,0.36,0.66],'0x2f6bff',seg=10),  # blue helmet
    part('box',[0,1.0,0.36],[0.56,0.14,0.06],'0x1d1d2b'),  # goggles
    part('sphere',[0.3,1.02,0.0],[0.14,0.18,0.12],'0xd9b48a',seg=6,mirror=True),  # ears
    part('sphere',[0.12,0.98,0.36],[0.07,0.1,0.05],INK,seg=6,mirror=True),
    part('capsule',[0.28,0.44,0.2],[0.36,0.46,0.36],'0x4a7a3a',r=[-65,0,12],mirror=True),
    part('sphere',[0.18,0.52,0.44],[0.15,0.15,0.15],'0xd9b48a',seg=6,mirror=True),
]
# Nonna: chrome, hairnet, red chest core
nonna = [
    part('capsule',[0,0.38,0],[1.15,0.6,1.0],'0xc0c8d8'),
    part('sphere',[0,0.48,0.34],[0.28,0.28,0.12],'0xff2a2a',seg=10),  # red chest core
    part('sphere',[0,1.0,0.04],[0.74,0.7,0.72],'0xd9dee8',seg=14),
    part('sphere',[0,1.2,0.02],[0.7,0.3,0.68],'0xffffff',seg=10),  # hairnet
    part('sphere',[0.14,1.02,0.38],[0.09,0.11,0.05],'0xff2a2a',seg=6,mirror=True),
    part('capsule',[0.3,0.46,0.2],[0.4,0.5,0.4],'0xc0c8d8',r=[-65,0,12],mirror=True),
    part('sphere',[0.2,0.55,0.45],[0.16,0.16,0.16],'0xc0c8d8',seg=6,mirror=True),
]
# Buff Bro Bot: grey tee, massive arms
buff = [
    part('capsule',[0,0.38,0],[1.35,0.62,1.05],'0x8a8fa8'),
    part('sphere',[0,1.0,0.04],[0.72,0.7,0.7],'0xb8c0cc',seg=12),
    part('sphere',[0.14,1.02,0.38],[0.09,0.11,0.05],'0x2b2b3a',seg=6,mirror=True),
    part('capsule',[0.4,0.48,0.2],[0.56,0.62,0.56],'0x8a8fa8',r=[-65,0,12],mirror=True),
    part('sphere',[0.28,0.58,0.46],[0.22,0.22,0.22],'0x8a8fa8',seg=6,mirror=True),
]
# Mantis: alien champion, green, big eyes, antennae
mantis = [
    part('capsule',[0,0.4,0],[1.0,0.6,0.9],'0x3fae4a'),
    part('cone',[0,1.02,0.04],[0.7,0.7,0.6],'0x5ac85a',seg=6,r=[0,0,0]),
    part('sphere',[0.18,1.1,0.3],[0.16,0.2,0.08],'0xffd23f',seg=8,mirror=True),
    part('cyl',[0.16,1.4,0],[0.04,0.4,0.04],'0x3fae4a',seg=4,r=[0,0,-18],mirror=True),
    part('capsule',[0.3,0.46,0.2],[0.3,0.55,0.3],'0x3fae4a',r=[-65,0,12],mirror=True),
    part('sphere',[0.2,0.56,0.44],[0.13,0.13,0.13],'0x3fae4a',seg=6,mirror=True),
]
# Mystery Drone Pilot: blue alien, denim shirt
pilot = [
    part('capsule',[0,0.38,0],[1.15,0.6,1.0],'0x3a6db5'),
    part('sphere',[0,1.0,0.04],[0.76,0.72,0.72],'0x4ce0ff',seg=14),
    part('sphere',[0.16,1.04,0.36],[0.13,0.18,0.06],INK,seg=8,mirror=True),
    part('cyl',[0.14,1.38,0],[0.04,0.36,0.04],'0x4ce0ff',seg=4,r=[0,0,-16],mirror=True),
    part('capsule',[0.3,0.46,0.2],[0.4,0.5,0.4],'0x3a6db5',r=[-65,0,12],mirror=True),
    part('sphere',[0.2,0.55,0.45],[0.16,0.16,0.16],'0x4ce0ff',seg=6,mirror=True),
]
# Ozone (Jessie): neutral, cap + sunglasses, no caricature
ozone = [
    part('capsule',[0,0.38,0],[1.2,0.6,1.0],'0x2b2b3a'),
    part('sphere',[0,1.0,0.04],[0.64,0.62,0.62],SKIN,seg=12),
    part('sphere',[0,1.16,0.02],[0.66,0.32,0.66],'0x1d1d2b',seg=10),
    part('box',[0,1.14,0.4],[0.48,0.05,0.26],'0x1d1d2b'),
    part('box',[0,1.0,0.36],[0.56,0.12,0.05],INK),
    part('box',[0,0.88,0.38],[0.3,0.12,0.05],'0x8a8fa8'),  # beard
    part('capsule',[0.3,0.46,0.2],[0.4,0.5,0.4],'0x2b2b3a',r=[-65,0,12],mirror=True),
    part('sphere',[0.2,0.55,0.45],[0.16,0.16,0.16],SKIN,seg=6,mirror=True),
]
# Ryan "Ninjaneer": neutral, cap, beard
ryan = [
    part('capsule',[0,0.38,0],[1.2,0.6,1.0],'0x4a7a3a'),
    part('sphere',[0,1.0,0.04],[0.64,0.62,0.62],SKIN,seg=12),
    part('sphere',[0,1.16,0.02],[0.66,0.32,0.66],'0x6d4c41',seg=10),
    part('box',[0,1.14,0.4],[0.48,0.05,0.26],'0x6d4c41'),
    part('sphere',[0.12,1.0,0.36],[0.08,0.11,0.05],INK,seg=6,mirror=True),
    part('box',[0,0.88,0.38],[0.32,0.14,0.05],'0x6d4c41'),
    part('capsule',[0.3,0.46,0.2],[0.4,0.5,0.4],'0x4a7a3a',r=[-65,0,12],mirror=True),
    part('sphere',[0.2,0.55,0.45],[0.16,0.16,0.16],SKIN,seg=6,mirror=True),
]
# Gavin "The General": cap, blue shades on the brim, grey chin beard
gavin = [
    part('capsule',[0,0.38,0],[1.2,0.6,1.0],'0x2f6bff'),
    part('sphere',[0,1.0,0.04],[0.64,0.62,0.62],SKIN,seg=12),
    part('sphere',[0,1.16,0.02],[0.66,0.32,0.66],'0x1d1d2b',seg=10),
    part('box',[0,1.14,0.4],[0.48,0.05,0.26],'0x1d1d2b'),
    part('box',[0,1.24,0.42],[0.5,0.1,0.05],'0x2f8cff'),  # blue shades on the brim
    part('box',[0,0.88,0.38],[0.3,0.12,0.05],'0x8a8fa8'),
    part('capsule',[0.3,0.46,0.2],[0.4,0.5,0.4],'0x2f6bff',r=[-65,0,12],mirror=True),
    part('sphere',[0.2,0.55,0.45],[0.16,0.16,0.16],SKIN,seg=6,mirror=True),
]
# Dia: neutral, dark hair, headband
dia = [
    part('capsule',[0,0.38,0],[1.15,0.6,1.0],'0xff4d6d'),
    part('sphere',[0,1.0,0.04],[0.64,0.62,0.62],SKIN,seg=12),
    part('sphere',[0,1.18,0.0],[0.68,0.34,0.66],'0x1d1d2b',seg=10),
    part('box',[0,1.08,0.36],[0.6,0.08,0.05],'0xffd23f'),  # headband
    part('sphere',[0.12,1.0,0.36],[0.08,0.11,0.05],INK,seg=6,mirror=True),
    part('capsule',[0.3,0.46,0.2],[0.38,0.5,0.38],'0xff4d6d',r=[-65,0,12],mirror=True),
    part('sphere',[0.2,0.55,0.45],[0.16,0.16,0.16],SKIN,seg=6,mirror=True),
]

racers = [
    racer('calex','Ipo','The Fruity Puppy herself — a tall pink dog, racing for great skin and FlashTown.','animal','medium','0xff7ab8','0xff4d6d','balanced',('zoomster','standard','kite'),1.1,ipo),
    racer('pip','Erv','The cane toad scientist from Rooster Island. He does not moisturize. He sprays.','animal','light','0x8a7a4a','0xffffff','showoff',('bubble','standard','paper'),1.35,erv),
    racer('juno','ShockBot','Hawaiian shirt, leopard hat, black mustache, vintage mic energy.','robot','medium','0x2fbf8f','0x40e0d0','balanced',('zoomster','slick','kite'),1.2,shock),
    racer('mochi','Tank','The huge tank-like guy — rusty, fedora, leather jacket, yellow eyes.','robot','light','0xb85c2a','0xffd23f','careful',('bubble','roller','kite'),1.45,tank),
    racer('fennel','Monkey Jockey','Blue helmet, goggles, camo — the rescue-dog racer from the jungle.','animal','light','0x2f6bff','0x4a7a3a','showoff',('scooter','slick','butterfly'),1.3,mj),
    racer('zing','Nonna','Chrome, hairnet, red chest core. Do not mess with Nonna.','robot','light','0xc0c8d8','0xff2a2a','itemFocused',('scooter','gear','paper'),1.6,nonna),
    racer('sprocket','Buff Bro Bot','Grey tee, arms as massive as legs. Very polite about overtaking you.','robot','medium','0x8a8fa8','0x2b2b3a','itemFocused',('pickup','gear','kite'),0.85,buff),
    racer('luma','Mantis','The mantis champion — the endgame challenger, here to race for Earth.','fantasy','medium','0x3fae4a','0xffd23f','showoff',('royal','slick','butterfly'),1.4,mantis),
    racer('grumbo','Drone Pilot','The blue alien pilot, denim shirt, here from the sky.','fantasy','heavy','0x4ce0ff','0x3a6db5','careful',('brick','chunky','kite'),0.6,pilot),
    racer('waddles','Ozone','Jessie — the builder, racing for FlashTown and the billion-dollar mission.','kid','heavy','0x2b2b3a','0xffd23f','aggressive',('royal','chunky','parasol'),0.9,ozone),
    racer('trixie','Ryan','The Ninjaneer — formulator, fisherman, Rooster Island.','kid','heavy','0x4a7a3a','0xffd23f','aggressive',('brick','chunky','cloudpuff'),0.75,ryan),
    racer('bo','Gavin','The General — sports broadcaster, cap and blue shades on the brim.','kid','heavy','0x2f6bff','0xffd23f','balanced',('pickup','chunky','parasol'),0.7,gavin),
    racer('yuki','Dia','BroBots best friend — the real-life Sara Connor of the crew.','fantasy','medium','0xff4d6d','0xffd23f','itemFocused',('snowcat','spikes','snowflake'),0.95,dia),
]
header = "import type { RacerData } from './types';\n\n// Driver models: origin = seat centre, +Z forward (the face looks toward +Z). Heads sit around y ≈ 1.\n// Fruity Puppy mid-level reskin: same ids / weights / physics as Calex Cart, new canon drivers.\nexport const RACERS: RacerData[] = [\n"
footer = "];\n\nexport function findRacer(id: string): RacerData {\n  return RACERS.find((r) => r.id === id) ?? RACERS[0];\n}\n"
(SRC/'data/racers.ts').write_text(header + ",\n".join(racers) + "\n" + footer)

# Cups: names + all unlocked for playtest
cups = (SRC/'data/cups.ts').read_text()
cups = cups.replace("name: 'Sunrise Cup'", "name: 'FlashTown Cup'")
cups = cups.replace("name: 'Thunder Cup'", "name: 'Kilauea Cup'")
cups = cups.replace("name: 'Galaxy Cup'", "name: 'Island Sky Cup'")
cups = cups.replace("name: 'Legend Cup'", "name: 'Big Island Legends Cup'")
cups = cups.replace("name: 'Frost Cup'", "name: 'Mauna Kea Cup'")
cups = re.sub(r"unlocked: false", "unlocked: true", cups)
(SRC/'data/cups.ts').write_text(cups)

# Track display names only (ids, geometry, props unchanged)
track_names = {
    'Seashell Boardwalk': 'Kona Pier', 'Rooftop Rally': 'Kona Town Rally',
    'Candy Factory': 'Fruity Puppy Lab', 'Canyon Run': 'Kilauea Canyon Run',
    'Cinder Summit': 'Kilauea Summit', 'Spooky Swirl Fair': "Maku'u Market Fair",
    'Sunstone Ruins': 'Lava Ruins', 'Frostpeak Pass': 'Mauna Kea Pass',
    'Crater Hop Base': 'Kilauea Crater Hop', 'Coral Dome Dash': 'Coral Bay Dash',
    'Windmill Sky Isles': 'Trade Wind Isles', 'Gearworks Factory': 'Space Factory',
    'Neon Nightway': 'FlashTown Neon Night', 'Jadefall Temple': 'Eden Nova Jungle',
    'Sky Castle Soar': 'Waikoloa Sky Castle', 'Prism Parkway': 'Rainbow Falls Parkway',
    'Shiver Lake': 'Frozen Mauna Lake', 'Crystal Cavern': 'Crystal Lava Tube',
    'Lantern Village': 'Volcano Village', 'Avalanche Peak': 'Mauna Loa Peak',
}
for f in (SRC/'data/tracks').rglob('*.ts'):
    t = f.read_text()
    orig = t
    for old, new in track_names.items():
        t = t.replace(f"name: '{old}'", f"name: '{new}'")
    if t != orig: f.write_text(t)

# Titles / branding
def sub(path, pairs):
    p = ROOT/path if not str(path).startswith('src') else SRC/path[4:] if False else None
    return p
def replace_in(rel, pairs):
    p = ROOT/rel
    t = p.read_text()
    for a,b in pairs: t = t.replace(a,b)
    p.write_text(t)

replace_in('index.html', [
    ('Calex Cart — a bright, original 3D kart racer for ages 10–14.', 'Fruity Puppy Racing — a bright, original 3D kart racer from FlashTown, Big Island.'),
    ('<title>Calex Cart</title>', '<title>Fruity Puppy Racing</title>'),
    ('aria-label="Calex Cart game view"', 'aria-label="Fruity Puppy Racing game view"'),
    ('aria-label="Calex Cart"', 'aria-label="Fruity Puppy Racing"'),
])
# Boot logo letters: CALEX/CART -> FRUITY/PUPPY, keep colour cycling
idx = (ROOT/'index.html').read_text()
idx = re.sub(r'<div class="logo" aria-label="Fruity Puppy Racing">.*?</div>\s*<div class="road">',
    '<div class="logo" aria-label="Fruity Puppy Racing">\n        <span class="c1">F</span><span class="c2" style="animation-delay:.08s">R</span><span class="c3" style="animation-delay:.16s">U</span><span class="c4" style="animation-delay:.24s">I</span><span class="c1" style="animation-delay:.32s">T</span><span class="c2" style="animation-delay:.4s">Y</span>\n        <br />\n        <span class="c3" style="animation-delay:.48s">P</span><span class="c4" style="animation-delay:.56s">U</span><span class="c2" style="animation-delay:.64s">P</span><span class="c1" style="animation-delay:.72s">P</span><span class="c3" style="animation-delay:.8s">Y</span>\n      </div>\n      <div class="road">', idx, flags=re.S)
(ROOT/'index.html').write_text(idx)

replace_in('src/ui/screens/menus.ts', [("'Calex Cart'", "'Fruity Puppy Racing'")])
replace_in('src/ui/styles.css', [('/* Calex Cart UI.', '/* Fruity Puppy Racing UI.')])
replace_in('src/data/songs.ts', [("name: 'Calex Theme'", "name: 'Fruity Puppy Theme'")])
replace_in('src/game/benchmark.ts', [('Calex Cart ', 'Fruity Puppy Racing ')])
replace_in('src/game/benchmark.ts', [('Calex Cart', 'Fruity Puppy Racing')])

# Save prefix -> fruitypuppy (new game, new saves)
replace_in('src/save/save.ts', [("const PREFIX = 'calexcart';", "const PREFIX = 'fruitypuppy';")])
replace_in('src/save/playtest.ts', [("'calexcart.playtest'", "'fruitypuppy.playtest'")])
replace_in('src/save/storage.ts', [("'calexcart.__probe'", "'fruitypuppy.__probe'")])

# Kart body names (ids unchanged) + new Fruity Puppy paints
parts = (SRC/'data/parts.ts').read_text()
body_names = {'zoomster':'Puppy Zoomster','bubble':'Bubble Pup','brick':'Brick Hauler','rocket':'Rocket Pup','bathtub':'Taro Tub','pickup':'Farm Pickup','scooter':'Island Scooter','royal':'Royal Pup','snowcat':'Mauna Snowcat','learner':'Learner Pup'}
for old,new in body_names.items():
    parts = re.sub(rf"(id: '{old}', name: ')[^']+(')", rf"\g<1>{new}\g<2>", parts)
# Insert new paints before the closing of PAINTS (anchor: gold paint line, keep order simple: append after 'aurora')
parts = parts.replace(
    "  { id: 'aurora', name: 'Aurora', color: 0x3fe0c0, color2: 0xb47bff, unlocked: false },",
    "  { id: 'aurora', name: 'Aurora', color: 0x3fe0c0, color2: 0xb47bff, unlocked: false },\n  { id: 'puppy-pink', name: 'Puppy Pink', color: 0xff7ab8, color2: 0xff4d6d, unlocked: true },\n  { id: 'lilikoi', name: 'Lilikoi Gold', color: 0xffd23f, color2: 0x7a4dff, unlocked: true },\n  { id: 'kilauea', name: 'Kilauea Lava', color: 0xff5a1f, color2: 0xffd23f, unlocked: true },\n  { id: 'taro', name: 'Taro Leaf', color: 0x3fae4a, color2: 0xffd23f, unlocked: true },")
(SRC/'data/parts.ts').write_text(parts)
print("reskin applied")
