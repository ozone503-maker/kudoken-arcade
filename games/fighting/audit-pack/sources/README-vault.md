# BROBOTS FIGHTER — Production Vault

**BROBOTSvsHUMANSvsALIENS — the battle for Big Island**

This repo is the art and production vault for the BROBOTS fighting game:
every fighter portrait, attack pose, cutout, stage painting, poster
attempt, logo work, and the design documents — all in one backed-up place.

The playable game itself lives in the **brobots-space-academy** repo
(brobots.space/fighter.html). Nothing in this repo deploys anywhere.
This is the workshop, not the storefront.

Vault created 2026-10-20; topped up the same night with the logo set,
the canon file, the audit pack, the human attack poses, and the
corrected docs.

## Source of truth

**`canon/CANON.md` is the project's single source of truth.** If any
other document in this vault disagrees with it — older briefs, drafts,
this README — CANON.md wins. Read it before building, drawing, or
auditing anything.

## The roster — 19 fighters, slot 20 open

Three factions fighting over the Big Island. The board stands at 19.
Slot 20 stays deliberately empty — someone will come up.

**ROBOTS (7)**
Ipo · Erv · Monkey Jockey · ShockBot · Nonna · Buff Bro Bot · Tank
(Tank is the final boss of the arcade ladder. The build's other
mode is Versus CPU — you pick your fighter and the CPU's fighter —
and Tank is selectable there like everyone else. There is no
2-player mode; v3.3 is single-player only. Bull Bot was cut 2026-10-20;
his art stays archived in `art/` in case he returns.)

**HUMANS (10)**
Ozone (Jessie Sponberg) · Ryan "Ninjaneer" McKenzie · Rich "Chocolate Nuts" ·
Gavin "The General" · Jay (Jason Anderson) · Jeff Rhodes "Straight Lace" ·
4Waze (Michael Ramirez, RIP — memorial spot) · Dia · Vidu (Eden Nova) ·
Dirty Blakk (Gabe Rogers, co-creator of the Kudoken)

**ALIENS (2)**
Mystery Drone Pilot · Mantis — both from the ShockBot video "Save The Dogs."

## The stages — official pool of 11

Stages are RANDOM Big Island locations, drawn per fight, never tied to a
fighter: Mauna Kea · Kilauea · FlashTown · Rooster Island · Space Factory ·
Eden Nova · Rainbow Falls · Kona Pier · Maku'u Farmers Market · Hilo Bay ·
Waikoloa.

## Folder map

- `canon/` — **CANON.md, the source of truth** (see above): locked
  roster, per-character canon, stage keepers, style laws, live-game
  status, poster status, and the consent checklist.
- `sheets/` — the canon character sheets (sheet-00 to sheet-13) and the
  human reference photos every portrait was painted from. `INDEX.md`
  inside explains each sheet (sheet-09's content is still unknown —
  its on-disk file is a failed download, not an image). Read this
  before redrawing anybody.
- `humans-art/` — hero portraits for all 10 humans, painted from their
  real photos, PLUS attack poses and cutouts for all 10 — the art
  contract (hero + attack + cutout) is now complete for every fighter.
  Ryan's and Jeff's attacks are the final clean versions: barehanded,
  dressed like themselves, no invented props (Jessie's rule).
- `aliens-art/` — Mystery Drone Pilot and Mantis: heroes, attacks, cutouts.
- `logo/` — the game logo work: three directions (arcade stack, badge,
  speed slant), a one-color stamp version of the badge, proofs, and
  `build_logos.py`. No final pick locked yet — Jessie pulled the badge
  off the poster ("weird circle things"); see CANON.md.
- `audit-pack/` — the external-audit package (v2): canon, claims,
  shipped-vs-promised ledger, known contradictions, a ready-to-paste
  audit prompt, and the response to the first outside audit. `sources/`
  holds copies of the audited documents.
- `redraw-v1/` — the 7 robots regenerated sheet-true: heroes, attacks,
  cutouts, plus `REDRAW-NOTES.md` and the raw generations in `raw/`.
- `redraw-v2/` — Ipo in the blue floral dress. Superseded for the fighter.
- `redraw-v3/` — Ipo in the Hawaiian romper. REJECTED by Jessie — dead,
  do not reuse.
- `redraw-v4/` — Ipo's LOCKED fighter look: white karate gi, pink belt,
  pink Crocs, FRUITY PUPPY cap. Approved. This is the one.
- `stages-art/` — the stage paintings. Keepers: `stage-maunakea-2.jpg`
  (telescope skyline accuracy-verified, drawn true to the view from due
  south), `stage-flashtown-3.jpg` (wide fighting floor, fruit-farm flora),
  `stage-roosterisland-dusk-3.jpg` (near dusk, big ice cream bean trees,
  Hawaiian hawk in the sky), `stage-edennova-2.jpg` (bold rainbow).
  Reference photos the stages were painted from live here too.
- `poster/` — poster attempts v1–v3 plus proofs. **Honest status:
  there is NO approved final poster.** v1 was a composite lineup;
  v2 is an original painted brawl with three named defects (three
  humans fused into one figure, Monkey Jockey's face, Tank behind the
  title line); v3 (composite, Jessie's 4Waze-vs-Tank blocking) was
  rejected as clip-art. New scene generations of the poster were
  refused by the image pipeline four times, and the repair run is
  recorded in `work/v3-production-notes.md`. `work/` holds the
  reference boards and build pieces.
- `art/` — the original in-game art set: fighter sprites and the first
  stage paintings (including the Space Factory stage and Bull Bot).
- `art-raw/` — raw generations the processed art was cut from.
- Root level: playable game builds (`brobots-fighter-v*.html`,
  `clenchweave-drill.html`), the build scripts that assemble them,
  and the design docs:
  - `signature-moves-v1.md` — one signature move per fighter, draft
    for Jessie's red pen. Current state: Ozone's motto GALACTIVISM is
    in; invented props (Ryan's wrench, Jeff's shears) were removed by
    Jessie's ruling — Jeff's move is "Straight Lace," Ryan's move name
    is an open slot (his call); the Tank/ShockBot sonic split and the
    Vidu/Pilot drone split are written in; Nonna's art/move mismatch
    is flagged in her entry, awaiting his pen.
  - `2027-controls-brief.md` and `2027-controls-round2.md` — the
    CLENCHWEAVE gesture-controls council documents. Both are stamped
    SUPERSEDED IN PART (they predate canon locks: Bull Bot's cut, the
    random stage pool, chrome-Terminator Nonna). CANON.md wins.

## House rules that live in this vault

- Ipo is a tall pink humanoid dog. Never anything else.
- ShockBot's mustache is BLACK. Nonna is a chrome Terminator with a
  hairnet and a glowing red chest core. Erv wears his sunglasses DOWN.
- Prices, canon, and copy are Jessie's call. Drafts get his red pen
  before anything ships.
