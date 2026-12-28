# REDRAW v1 — sheet-true robots (for Jessie's red pen — NOT deployed)

All 7 robots regenerated from the true character sheets in `../sheets/`, in the game's
bold comic illustration style (thick ink, cel shading), full-body hero + attack poses
on plain dark charcoal. Cutouts processed with the house pipeline (rembg u2net via
`~/workspace/.rembg-venv`, bbox crop, 480px tall — see `process_redraw.py`).

Files per fighter: `<name>-hero.webp` / `<name>-atk.webp` (full art on dark bg) and
`<name>-hero-cutout.png` / `<name>-atk-cutout.png` (transparent, game-ready).
Review strip for attack cutouts: `cutout-check-atk.jpg`.

## Per-character: what changed vs the current in-game sprite

- **SHOCKBOT** (sheet-10) — The Hawaiian shirt and bucket hat are GONE. He now wears the
  sheet outfit: camouflage jumpsuit, leopard-print FEDORA, gear backpack with hoses,
  dials and antenna, knee pads, combat boots, paw-print shoulder patch. Mustache QC:
  BLACK handlebar, present and correct in both poses (never grey, never missing).
  Turquoise necklace, sunglasses and headphones kept. Attack = sonic rings blasting
  from the vintage mic.
- **TANK** (sheet-13) — Was a side-profile rust mech with crate forearms and a furnace
  backpack, no mic. Now front-facing and sheet-true: both glowing YELLOW eyes, dark
  fedora, real brown leather jacket worn open over the scratched cream barrel chest,
  vintage mic in his fist. Attack = overhead mic-swing slam with impact burst.
  NOTE: sheet-13 is a bust-only video frame, so his legs/lower body are extrapolated
  in the sheet's style (rusty riveted plating, heavy boots) — flag if you want them different.
- **IPO** (sheet-06, left figure) — Was a lanky unclothed pink dog with boxing gloves and
  a long snout. Now sheet-true: white FRUITY PUPPY cap (lettering rendered legibly),
  light blue floral sundress, big blue eyes, long floppy ears, rounder softer face.
  Still tall, upright and humanoid — never a quadruped. Attack = full-body pounce.
  Small note: proportions render a touch more compact/cute than the sheet's taller build.
  SUPERSEDED for the fighter: Ipo's locked look is the redraw-v4 karate gi (white gi,
  pink belt, pink Crocs, FRUITY PUPPY cap) — see canon/CANON.md. The dress looks in
  this folder are dead; do not reuse.
- **ERV** (sheet-07) — Was a green-skinned toad in side profile with no shorts. Now
  front-facing with the sheet's brown-olive warty cane-toad skin, white BEACH TANK TOP,
  and the green floral board shorts he was missing. Sunglasses DOWN over his eyes,
  grumpy as required, spray bottle in hand. (The pink suit in sheet-06 is Dinny — ignored,
  as instructed.) Attack keeps its green spray-mist cloud.
- **NONNA** (sheets 05 + 08) — TOTAL canon replacement. The human grandma (purple dress,
  apron, glasses, rolling pin) is gone. She is now what the sheets say she is: a full
  CHROME ROGUE TERMINATOR endoskeleton — metal skull, GLOWING RED eyes, white HAIRNET,
  bandaid on the skull, and the GLOWING RED CORE in her chest (the treasure chest/power).
  Attack = hurling a flaming meatball of energy while the chest core flares.
- **MONKEY JOCKEY** (sheet-11) — Was a red baseball cap + purple/yellow checkered shirt,
  barefoot, crouched, with a tail. Now sheet-exact: BLUE racing helmet with goggles pushed
  up, camouflage jumpsuit, utility belt with the big silver carabiner, wrist guards,
  combat boots, upright boxing stance, cocky grin. No tail. Attack = photo-finish dash.
- **BUFF BRO BOT** (sheet-02) — Was bare chrome with a red headband, one yellow eye and
  skinny legs under a giant torso. Now sheet-true: tight GREY TEE over the muscle torso,
  polished stern humanoid chrome face with ear-discs, and legs as massive as the arms.
  Headband and blue shorts gone. Attack = leaping double-fist Bro Slam.

## Technique notes (honest flags)

- Plain rembg dropped the attack FX (ShockBot's rings, Tank's raised arm + burst, Erv's
  mist, Nonna's fireball — it reads detached effects as background). Fixed with a union
  alpha (rembg ∪ background-color-distance key) in `fix_atk2.py`; all four attacks now
  keep their effects and complete bodies.
- Erv's attack cutout has a faint soft halo where the mist fades into the background —
  visible only against a flat backdrop, worth a look at sprite size.
- ShockBot's attack keeps a teal speed-swoosh at his feet (part of the raw art).
- Nothing has been deployed or swapped into the game. This folder is the review batch.
