# REDRAW v5 — accessory-correction pass (for Jessie's red pen — NOT deployed)

The accessories-rule pass ordered in canon/CANON.md: standing designs carry
NO accessories; gear exists only inside signature animations. All pieces in
the house style of redraw-v1 (bold comic illustration, thick ink, cel
shading, bright/saturated, heavy-combat Bruce Lee read, full body on plain
dark charcoal). Cutouts via the house pipeline (rembg u2net, bbox crop,
480px tall — see `process_v5.py`); attacks used the union-alpha trick
(rembg ∪ background-color-distance key, per redraw-v1/fix_atk2.py) so
detached FX survive.

**STATUS: 9 of 10 pieces delivered. nonna-atk is MISSING — see its entry.**

## Per-piece verdicts

- **TANK hero** (`tank-hero.png` + cutout) — PASS. Fedora GONE (bare riveted
  metal head), vintage mic GONE, both fists empty and cocked. Brown leather
  jacket still OPEN over the rusty cream barrel chest, yellow eyes, dust at
  his feet. Heavy-combat stance, not a standee.
- **TANK atk** (`tank-atk.png` + cutout) — PASS. Overhead two-fist slam,
  fists joined above his head, jacket flaring, ground exploding under him.
  No mic, no fedora. Minor flag: the frozen instant reads as the top of the
  slam (wind-up/apex) with the impact bursting at ground level, rather than
  the fists at the bottom of the swing — the two-fist overhead read is
  unambiguous either way.
- **SHOCKBOT hero** (`shockbot-hero.png` + cutout) — PASS, cleanest of the
  batch. Leopard fedora, sunglasses, headphones, turquoise necklace, mic,
  gear backpack/hoses, belt pouches and carabiner ALL GONE — plain belt,
  bare neck, robot eyes visible. Sheet-true camo jumpsuit + yellow paw-print
  shoulder patch kept. **Mustache QC: BLACK handlebar, present, solid
  black — never grey, never missing.** Empty-handed emcee fighter stance.
- **SHOCKBOT atk** (`shockbot-atk.png` + cutout) — PASS. Barehanded lunging
  straight punch with a small impact starburst at the fist. No mic, NO
  sonic rings (signature-only, code-drawn — left out as ordered), no gear.
  Mustache black and present. Minor flags: (1) knee pads present in the
  hero are absent here — jumpsuit knees are plain; (2) the top head panel
  renders silver-grey vs the hero's all-gold head. Both are small
  hero/atk consistency nits, not rule violations.
- **ERV hero** (`erv-hero.png` + cutout) — PASS. Sunglasses GONE — eyes
  fully visible, half-lidded, grumpy and unimpressed. Spray bottle GONE —
  both fists empty and cocked. Brown-olive warty cane toad, white beach
  tank top, green hibiscus board shorts, all as canon.
- **ERV atk** (`erv-atk.png` + cutout) — PASS. Barehanded lunge/swipe:
  one open hand raking forward, other fist cocked, body stretched into
  the lunge. No bottle, NO mist cloud (signature FX is code-drawn), no
  sunglasses. Minor flag: the swiping hand's claws render long and
  pronounced — reads as a claw swipe, which fits the pose, but Jessie
  should know it's claw-forward if he wants it softer.
- **RYAN hero** (`ryan-hero.png` + cutout) — PASS, ground-up TRUE
  FISHERMAN. Plain grey long-sleeve shirt, blue jeans, brown work boots,
  EMPTY bare hands, grounded coiled stance. NO tactical rig, NO wrench,
  NO fishing pole, no gloves, no title lettering (the old hero's gear and
  text are both gone). Identity from sheets/human-ryan-mckenzie.jpg +
  humans-art/ryan-hero.png: messy brown hair with grey temples, bright
  blue eyes, light stubble. Minor flag: the comic render reads a touch
  older/weathered than the photo — consistent with the previous hero's
  identity read.
- **RYAN atk** (`ryan-atk.png` + cutout) — PASS, his signature. Mid-swing
  BEATING with the fishing pole: two-handed grip, rod bent into a huge
  arc by the force of the swing, body twisted into it, plain fisherman
  clothes matching the hero exactly. The pole appears ONLY here, as
  ruled. Cutout note: the union key kept the full rod + line (see
  Technique notes for one cleanup).
- **JEFF hero** (`jeff-hero.png` + cutout) — PASS, ground-up TRUE
  GARDENER. White ribbed tank top, dark work pants, work boots, BARE
  work-worn fists, rooted wide stance. NO tool belt, NO glasses (the
  eclipse glasses from his photo and old art are gone), NO shears/tools,
  no gloves, and NO face writing (the photo's "3rd/DRACO" markings did
  not carry over). Identity from sheets/human-jeff-rhodes-straightlace.jpg
  + humans-art/jeff-hero.png: bald, grey mustache + small grey chin beard.
- **NONNA atk** — **NOT DELIVERED.** The chest-beam re-render (core opens,
  red beam firing forward, expression unchanged, flaming meatball retired)
  could not be generated in this pass — the image pipeline refused the
  request outright and produced no file. No nonna-atk.png and no
  nonna-atk-cutout.png exist in this folder. This is the one open item
  from the correction pass; it needs a fresh generation attempt in a
  later pass. The redraw-v1 flaming-meatball attack remains the standing
  art until then, and it is still a known mismatch with her ruled
  CHEST BEAM signature.

## Technique notes (honest flags)

- Two cutouts needed a targeted alpha cleanup beyond the standard
  pipeline: rembg filled enclosed/flat background areas with a solid
  RGB(40,40,40) mass — a slab between Ryan's legs in ryan-atk (behind the
  rod arc) and the enclosed gap inside Tank's raised arms in tank-atk.
  Both were removed with a narrow color+region mask (flat neutral dark
  only; verified on a green composite that jeans/boots/rod/arms were
  untouched). Both cutouts re-checked clean afterward.
- Tank's attack cutout keeps its ground-burst and floating debris by
  design (union key) — the dust at his feet is semi-transparent, like
  the v1 attack cutouts.
- Contact sheet: `contact-sheet.jpg` shows all 9 delivered cutouts,
  labeled, two rows on charcoal. Nonna is absent from it because her
  piece is missing (above), not by omission in the sheet build.
- Nothing has been deployed or swapped into the game. This folder is
  the review batch. Raw generations are kept in `raw/`.
