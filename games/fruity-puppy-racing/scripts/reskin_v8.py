#!/usr/bin/env python3
"""Fruity Puppy Racing v8: fix cars to bot art, rebrand language, tropical courses.
Visual/text only: ids, weights, personalities, defaultKart wheels/gliders,
stat mods, wheel positions, seatY, track geometry, AI and saves are unchanged.
"""
import pathlib, re
BASE = pathlib.Path.home() / "workspace/fruity-puppy-racing/calex-source/games/calex-cart"
def read(p): return (BASE / p).read_text()
def write(p, t): (BASE / p).write_text(t)

def replace_in(path, pairs):
    t = read(path)
    for a, b in pairs:
        if a not in t:
            assert b in t, f"{path}: NEITHER old nor new found: {a[:80]}"
            continue
        t = t.replace(a, b, 1)
    write(path, t)

def block_replace(path, start_marker, end_marker, new_block):
    t = read(path)
    i = t.index(start_marker)
    j = t.index(end_marker, i)
    t = t[:i] + new_block + t[j:]
    write(path, t)

# ---------- 1. CARS ----------
# Monkey Jockey: red -> blue/white, matching bot art (blue helmet, blue/white kart)
t = read("src/data/racers.ts")
i = t.index("    name: 'Monkey Jockey',")
seg = t[i:i+500]
seg2 = seg.replace("color: 0xff4d6d,", "color: 0x2f8cff,", 1)
assert seg2 != seg
t = t[:i] + seg2 + t[i+500:]
write("src/data/racers.ts", t)

# Kart body extras / colour fixes in parts.ts (append extras by inserting before the
# closing of each signature body's model array: find body id, then its "    ],\n  }," )
def append_to_body(body_id, extras):
    t = read("src/data/parts.ts")
    i = t.index(f"    id: '{body_id}',")
    j = t.index("    ],\n  },", i)
    extras = [e for e in extras if e[:40] not in t[i:j]]
    t = t[:j] + "".join(f"      {e},\n" for e in extras) + t[j:]
    write("src/data/parts.ts", t)

append_to_body("shock-cruiser", [
    "{ shape: 'box', p: [0.75, 0.55, 0], s: [0.08, 0.3, 1.4], c: 0x40e0d0, mirror: true }",
    "{ shape: 'sphere', p: [0.7, 0.62, 0.3], s: [0.16, 0.16, 0.1], c: 0xff4d8a, seg: 8, mirror: true }",
    "{ shape: 'sphere', p: [0.7, 0.62, -0.3], s: [0.16, 0.16, 0.1], c: 0xff9f1c, seg: 8, mirror: true }",
])
append_to_body("nonna-chrome", [
    "{ shape: 'box', p: [0, 0.72, 1.2], s: [0.5, 0.12, 0.08], c: 0xc0c8d8 }",
    "{ shape: 'sphere', p: [0, 0.6, 1.15], s: [0.36, 0.36, 0.22], c: 0xff2a2a, seg: 10 }",
])
append_to_body("puppy-zoomster", [
    "{ shape: 'sphere', p: [0.7, 0.72, 1.0], s: [0.22, 0.3, 0.14], c: 0xff9ec7, seg: 8, mirror: true }",
    "{ shape: 'sphere', p: [0, 0.62, 1.72], s: [0.32, 0.32, 0.16], c: 0xff4d6d, seg: 8 }",
])
append_to_body("erv-sprayer", [
    "{ shape: 'sphere', p: [0.6, 0.68, 0.4], s: [0.18, 0.18, 0.1], c: 0xff7a1f, seg: 8, mirror: true }",
    "{ shape: 'sphere', p: [0.6, 0.68, -0.4], s: [0.18, 0.18, 0.1], c: 0xff4d8a, seg: 8, mirror: true }",
    "{ shape: 'box', p: [0, 0.95, 1.15], s: [0.44, 0.3, 0.12], c: 0xffd23f }",
])
append_to_body("pilot-drone", [
    "{ shape: 'torus', p: [0.85, 0.5, 0], s: [0.5, 0.5, 0.5], c: 0x4ce0ff, r: [0, 90, 0], mirror: true }",
    "{ shape: 'sphere', p: [0.3, 0.72, 1.35], s: [0.24, 0.24, 0.12], c: 0x4ce0ff, seg: 8, mirror: true }",
])
append_to_body("mj-racecar", [
    "{ shape: 'box', p: [0, 0.5, 0.5], s: [0.3, 0.1, 1.2], c: 0x2f8cff }",
])
append_to_body("dinny-pink", [
    "{ shape: 'box', p: [0, 0.85, 1.0], s: [0.44, 0.06, 0.3], c: 0xffffff }",
    "{ shape: 'box', p: [0, 0.88, 1.0], s: [0.3, 0.04, 0.2], c: 0x8a7a4a }",
])
append_to_body("fonk-funk", [
    "{ shape: 'sphere', p: [0.6, 0.7, 0.4], s: [0.2, 0.2, 0.12], c: 0xff9f1c, seg: 8, mirror: true }",
    "{ shape: 'cone', p: [0, 1.5, -0.62], s: [0.3, 0.4, 0.3], c: 0xff9f1c, seg: 6 }",
])
append_to_body("tank-treads", [
    "{ shape: 'box', p: [0.85, 0.65, 0], s: [0.1, 0.3, 1.6], c: 0xb85c2a, mirror: true }",
])

# Colour swaps inside existing signature bodies (explicit colours only, not paint tokens)
replace_in("src/data/parts.ts", [
    # MJ: red stripe -> blue, tan tail -> blue
    ("{ shape: 'box', p: [0, 0.5, 0.5], s: [0.3, 0.1, 1.2], c: 0xff4d6d },\n      { shape: 'box', p: [0, 0.5, -1.0], s: [0.2, 0.2, 0.4], c: 0xd9b48a },",
     "{ shape: 'box', p: [0, 0.5, 0.5], s: [0.3, 0.1, 1.2], c: 0x2f8cff },\n      { shape: 'box', p: [0, 0.5, -1.0], s: [0.2, 0.2, 0.4], c: 0x2f8cff },"),
    # Shock surfboard sides: tan -> turquoise
    ("{ shape: 'box', p: [0.75, 0.55, 0], s: [0.08, 0.3, 1.4], c: 0xd9a066, mirror: true },",
     "{ shape: 'box', p: [0.75, 0.55, 0], s: [0.08, 0.3, 1.4], c: 0x40e0d0, mirror: true },"),
    # Erv spray tank: white -> amber juice, keep black nozzle
    ("{ shape: 'cyl', p: [0, 1.05, -1.0], s: [0.25, 0.5, 0.25], c: 0xffffff, seg: 8 },",
     "{ shape: 'cyl', p: [0, 1.05, -1.0], s: [0.25, 0.5, 0.25], c: 0xff8a1f, seg: 8 },"),
    # Erv main bubble body -> black Thorny Toad kart (was paint token)
    ("{ shape: 'sphere', p: [0, 0.6, 0.05], s: [1.4, 0.7, 2.1], c: 'paint', seg: 12 },\n      { shape: 'box', p: [0, 0.36, 0], s: [1.2, 0.16, 1.9], c: 'trim' },\n      { shape: 'torus', p: [0, 0.8, 0.05], s: [1.2, 1.7, 1.2], r: [90, 0, 0], c: 'paint2' },",
     "{ shape: 'sphere', p: [0, 0.6, 0.05], s: [1.4, 0.7, 2.1], c: 0x1d1d2b, seg: 12 },\n      { shape: 'box', p: [0, 0.36, 0], s: [1.2, 0.16, 1.9], c: 'trim' },\n      { shape: 'torus', p: [0, 0.8, 0.05], s: [1.2, 1.7, 1.2], r: [90, 0, 0], c: 'paint2' },"),
    # Dinny: gold base -> pink convertible
    ("{ shape: 'box', p: [0, 0.5, 0.05], s: [1.4, 0.3, 2.3], c: 0xffd23f },\n      { shape: 'capsule', p: [0, 0.82, -0.1], s: [1.65, 1.6, 1.2], r: [90, 0, 0], c: 'paint', seg: 10 },",
     "{ shape: 'box', p: [0, 0.5, 0.05], s: [1.4, 0.3, 2.3], c: 0xff6fae },\n      { shape: 'capsule', p: [0, 0.82, -0.1], s: [1.65, 1.6, 1.2], r: [90, 0, 0], c: 'paint', seg: 10 },"),
    # Fonk: gold base -> red flame kart, purple stripe -> orange flame
    ("{ shape: 'box', p: [0, 0.5, 0.05], s: [1.4, 0.3, 2.3], c: 0xffd23f },\n      { shape: 'capsule', p: [0, 0.82, -0.1], s: [1.65, 1.6, 1.2], r: [90, 0, 0], c: 'paint', seg: 10 },\n      { shape: 'box', p: [0, 0.98, -0.1], s: [1.2, 0.4, 1.2], c: 'paint' },\n      { shape: 'box', p: [0, 0.8, -0.4], s: [0.62, 0.14, 0.5], c: 0x8d2b4a },\n      { shape: 'box', p: [0, 1.15, -0.62], s: [0.62, 0.6, 0.12], c: 0xffd23f },",
     "{ shape: 'box', p: [0, 0.5, 0.05], s: [1.4, 0.3, 2.3], c: 0xff2a2a },\n      { shape: 'capsule', p: [0, 0.82, -0.1], s: [1.65, 1.6, 1.2], r: [90, 0, 0], c: 'paint', seg: 10 },\n      { shape: 'box', p: [0, 0.98, -0.1], s: [1.2, 0.4, 1.2], c: 'paint' },\n      { shape: 'box', p: [0, 0.8, -0.4], s: [0.62, 0.14, 0.5], c: 0x8d2b4a },\n      { shape: 'box', p: [0, 1.15, -0.62], s: [0.62, 0.6, 0.12], c: 0xffd23f },"),
    ("{ shape: 'box', p: [0, 0.7, 1.2], s: [0.7, 0.1, 0.1], c: 0x7c5cff },",
     "{ shape: 'box', p: [0, 0.7, 1.2], s: [0.7, 0.1, 0.1], c: 0xff9f1c },"),
])

# ---------- 2. LANGUAGE ----------
replace_in("src/ui/screens/menus.ts", [
    ("'An original kart racer · Made for racers aged 10–14'",
     "'A Fruity Puppy kart racer · Fresh from FlashTown, Big Island, Hawaii'"),
    ("big('🎓 New here? Driving School', 'Six quick lessons: steer, drift, rocket starts…', 'teal school-prompt'",
     "big('🎓 New here? Puppy Driving School', 'Six quick lessons: steer, drift, rocket starts…', 'teal school-prompt'"),
])
replace_in("src/ui/screens/school.ts", [
    ("'🎓 Driving School'", "'🎓 Puppy Driving School'"),
])
replace_in("src/ui/screens/unlockHints.ts", [
    ("'Driving School: win gold in all six lessons'", "'Puppy Driving School: win gold in all six lessons'"),
])
# Challenges: old cup/track names -> branded names (descriptions only, ids unchanged)
t = read("src/data/challenges.ts")
for a, b in [
    ("Win gold in the Sunrise Cup", "Win gold in the FlashTown Cup"),
    ("Sunrise Champion", "FlashTown Champion"),
    ("Win gold in the Thunder Cup", "Win gold in the Kilauea Cup"),
    ("Thunder Champion", "Kilauea Champion"),
    ("Win gold in the Galaxy Cup", "Win gold in the Island Sky Cup"),
    ("Galaxy Champion", "Island Sky Champion"),
    ("Win gold in the Legend Cup", "Win gold in the Big Island Legends Cup"),
    ("Legend Champion", "Big Island Legends Champion"),
    ("Win gold in the Frost Cup", "Win gold in the Mauna Kea Cup"),
    ("Frost Champion", "Mauna Kea Champion"),
    ("Frosty Ghosts", "Mauna Kea Ghosts"),
    ("Beat 2 staff ghosts on Frost Cup tracks.", "Beat 2 FlashTown ghosts on Mauna Kea Cup tracks."),
    ("Beat 4 staff ghosts in Time Trial.", "Beat 4 FlashTown ghosts in Time Trial."),
    ("Beat 12 staff ghosts in Time Trial.", "Beat 12 FlashTown ghosts in Time Trial."),
    ("Win a race on Seashell Boardwalk.", "Win a race on Kona Pier."),
    ("Win a race on Avalanche Peak.", "Win a race on Mauna Loa Peak."),
    ("Win a race in Lantern Village.", "Win a race in Volcano Village."),
    ("Comeback Kid", "Comeback Pup"),
]:
    assert a in t, f"challenges: {a}"
    t = t.replace(a, b, 1)
write("src/data/challenges.ts", t)

# School lessons
t = read("src/data/school.ts")
for a, b in [
    ("name: 'Steering Gates'", "name: 'Puppy Steering'"),
    ("name: 'Drift & Sparks'", "name: 'Drift & Lava Sparks'"),
    ("name: 'Shortcut Secrets'", "name: 'Jungle Shortcuts'"),
    ("name: 'Glider Rings'", "name: 'Trade Wind Rings'"),
]:
    assert a in t, f"school: {a}"
    t = t.replace(a, b, 1)
write("src/data/school.ts", t)

# Parts: generic bodies / paints / decals / gliders -> Fruity Puppy names (ids unchanged)
t = read("src/data/parts.ts")
for a, b in [
    ("    name: 'Zoomster',", "    name: 'FlashTown Zoomster',"),
    ("    name: 'Bubble Buggy',", "    name: 'Bubble Pup',"),
    ("    name: 'Brick Bruiser',", "    name: 'Lava Brick',"),
    ("    name: 'Rocket Racer',", "    name: 'Rocket Pup',"),
    ("    name: 'Bathtub Blaster',", "    name: 'Taro Tub',"),
    ("    name: 'Pickup Pal',", "    name: 'Farm Pickup',"),
    ("    name: 'Scooter Swift',", "    name: 'Island Scooter',"),
    ("    name: 'Royal Coach',", "    name: 'Royal Pup',"),
    ("    name: 'Snow Cat',", "    name: 'Mauna Snowcat',"),
    ("    name: 'Learner',", "    name: 'Puppy Learner',"),
    ("{ id: 'cherry', name: 'Cherry Pop',", "{ id: 'cherry', name: 'Guava Pop',"),
    ("{ id: 'grape', name: 'Grape Soda',", "{ id: 'grape', name: 'Grape Guava',"),
    ("{ id: 'bubblegum', name: 'Bubblegum',", "{ id: 'bubblegum', name: 'Bubble Pup Pink',"),
    ("{ id: 'midnight', name: 'Midnight',", "{ id: 'midnight', name: 'Volcano Night',"),
    ("{ id: 'gold', name: 'Golden Glory',", "{ id: 'gold', name: 'Mauna Gold',"),
    ("{ id: 'lava', name: 'Lava Lamp',", "{ id: 'lava', name: 'Kilauea Lamp',"),
    ("{ id: 'prism', name: 'Prism',", "{ id: 'prism', name: 'Rainbow Prism',"),
    ("{ id: 'aurora', name: 'Aurora',", "{ id: 'aurora', name: 'Mauna Aurora',"),
    ("{ id: 'snowflakes', name: 'Snowflakes',", "{ id: 'snowflakes', name: 'Mauna Flakes',"),
    ("    name: 'Cloud Puff',", "    name: 'Puppy Cloud',"),
    ("    name: 'Snowflake',", "    name: 'Mauna Flake',"),
    ("    name: 'Paper Wing',", "    name: 'Lilikoi Wing',"),
    ("    name: 'Party Parasol',", "    name: 'FlashTown Parasol',"),
]:
    assert a in t, f"parts: {a[:60]}"
    t = t.replace(a, b, 1)
write("src/data/parts.ts", t)

# Items: light Fruity Puppy touches (ids unchanged)
t = read("src/data/items.ts")
for a, b in [
    ("name: 'Goo Puddle'", "name: 'Guava Goo'"),
    ("name: 'Turbo Can'", "name: 'Turbo Juice'"),
    ("name: 'Triple Turbo'", "name: 'Triple Juice'"),
    ("name: 'Bubble Shield'", "name: 'Bubble Balm Shield'"),
    ("name: 'Puff Cloud'", "name: 'Puppy Puff'"),
]:
    assert a in t, f"items: {a}"
    t = t.replace(a, b, 1)
write("src/data/items.ts", t)

# game.json metadata (not in the built file, kept for the repo/site)
gj = pathlib.Path(BASE / "game.json")
g = gj.read_text()
g = g.replace('"slug": "calex-cart"', '"slug": "fruity-puppy-racing"')
g = g.replace('"title": "Calex Cart"', '"title": "Fruity Puppy Racing"')
g = g.replace('"tagline": "Drift, boost and chase the finish."', '"tagline": "Drift, boost and chase the finish — from FlashTown, Big Island."')
g = g.replace('Drift, boost and glide through 20 bright tracks in an original 3D kart racer. Win five cups, including the snowy Frost Cup, earn Driving School medals, chase ghosts or race a friend.',
              'Drift, boost and glide through 20 bright tropical tracks in a Fruity Puppy 3D kart racer. Win five Big Island cups, earn Puppy Driving School medals, chase ghosts or race a friend.')
g = g.replace('Calex Cart is a bright, original 3D kart racer. Drift for sparks, glide over canyons, skid across ice and dodge paper planes and goo puddles across 20 tracks in five cups, including the winter Frost Cup, with 13 racers. There is Time Trial with your own ghost and staff ghosts, Versus, balloon Battle and Coin Rush, a six-lesson Driving School, instant replays and two-player split-screen. On phones and tablets it has frosted-glass touch controls.',
              'Fruity Puppy Racing is a bright, tropical 3D kart racer from FlashTown, Big Island. Drift for sparks, glide over canyons, race past palms, hibiscus and lava across 20 tracks in five Big Island cups, with 9 racers. There is Time Trial with your own ghost and FlashTown ghosts, Versus, balloon Battle and Coin Rush, a six-lesson Puppy Driving School, instant replays and two-player split-screen. On phones and tablets it has frosted-glass touch controls.')
g = g.replace('"20 tracks in five cups, including the snowy Frost Cup"', '"20 tracks in five Big Island cups, including the Mauna Kea Cup"')
g = g.replace('"13 racers, kart parts, paints and decals to unlock"', '"9 racers, kart parts, paints and decals to unlock"')
g = g.replace('"Driving School: six lessons with medals that teach drifting and items"', '"Puppy Driving School: six lessons with medals that teach drifting and items"')
g = g.replace('"winter tracks"', '"tropical tracks"')
g = g.replace('"kids racing game"', '"tropical kart racing"')
g = g.replace('"minAge": 10,', '"minAge": 0,')
g = g.replace('"ageRange": "10–14",', '"ageRange": "All ages",')
gj.write_text(g)

# ---------- 3. TROPICAL COURSES ----------
# New hibiscus prop in common props
t = read("src/data/props/common.ts")
assert "  hibiscus: [" not in t
anchor = "  pine: ["
hib = """  hibiscus: [
    { shape: 'cyl', p: [0, 0.5, 0], s: [0.1, 1.0, 0.1], c: 0x2f9e3a, seg: 4 },
    { shape: 'box', p: [0.3, 0.6, 0], s: [0.6, 0.08, 0.3], r: [0, 0, 30], c: 0x2fae4a },
    { shape: 'ico', p: [0, 1.1, 0], s: [0.9, 0.5, 0.9], c: 0xff4d8a, seg: 0 },
    { shape: 'ico', p: [0.3, 1.15, 0.2], s: [0.5, 0.3, 0.5], c: 0xff9f1c, seg: 0 },
    { shape: 'sphere', p: [0, 1.2, 0], s: [0.22, 0.22, 0.22], c: 0xffd23f, seg: 5 },
  ],
"""
t = t.replace(anchor, hib + anchor, 1)
write("src/data/props/common.ts", t)

# Per-track: tropical sky, kerbs, and hibiscus/palm scatter (geometry untouched)
import glob
for path in glob.glob(str(BASE / "src/data/tracks/*/*.ts")) + glob.glob(str(BASE / "src/data/tracks/school/*.ts")):
    p = pathlib.Path(path)
    t = p.read_text()
    orig = t
    # Sky: daytime tracks -> bright tropical; night tracks keep night (night: true)
    is_night = "night: true" in t or "night:true" in t
    if not is_night:
        # Replace top/bottom/fog inside sky blocks only: simple global replaces for the
        # sky colour values that appear in this file's sky section are risky, so use
        # regex on the sky: { ... } block
        def tropical_sky(m):
            block = m.group(0)
            block = re.sub(r"top: 0x[0-9a-f]+", "top: 0x2f9cff", block)
            block = re.sub(r"bottom: 0x[0-9a-f]+", "bottom: 0xbfeaff", block)
            block = re.sub(r"fog: 0x[0-9a-f]+", "fog: 0xd6f2ff", block)
            block = re.sub(r"sunIntensity: [0-9.]+", "sunIntensity: 1.95", block)
            if "ground:" in block:
                if "waterGround: true" in block:
                    block = re.sub(r"ground: 0x[0-9a-f]+", "ground: 0x2aa6e0", block)
                else:
                    block = re.sub(r"ground: 0x[0-9a-f]+", "ground: 0x2fae4a", block)
            return block
        t = re.sub(r"sky: \{.*?\n  \},", tropical_sky, t, flags=re.S)
    # Kerbs: hibiscus pink + white (palette block)
    t = re.sub(r"kerb: 0x[0-9a-f]+", "kerb: 0xff4d8a", t)
    t = re.sub(r"kerb2: 0x[0-9a-f]+", "kerb2: 0xffffff", t)
    # Scatter: inject hibiscus + palm into the first scatter types list, bump density
    def add_tropical(m):
        inner = m.group(0)
        if "'hibiscus'" in inner:
            return inner
        inner = inner.replace("types: [", "types: ['hibiscus', 'palm', ", 1)
        inner = re.sub(r"density: (\d+)", lambda mm: f"density: {int(mm.group(1)) + 3}", inner, count=1)
        return inner
    t = re.sub(r"\{ types: \[[^\]]+\], density: \d+, near: \d+, far: \d+ \}", add_tropical, t, count=1)
    if t != orig:
        p.write_text(t)

print("v8 script done")
