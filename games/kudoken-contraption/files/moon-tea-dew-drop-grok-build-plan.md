# MOON TEA DEW DROP — Build Plan for Grok

**Author:** Muse, for Jessie Sponberg
**Builder:** Grok
**Date:** 2026-12-05
**Status:** Plan only. Muse is NOT building this version. Grok builds it. Jessie's playtest on his phone is the only gate that moves it forward.

---

## START HERE — Grok, read this first

Build **Moon Tea Dew Drop**: a portrait phone game where a glowing dew drop drips through a moonlit forest and has to land in a glass bottle at the bottom.

**The one thing that matters most:** the visual beauty carries this game. It must really look like Jessie's photos (listed below). The dew drops must feel alive and reflective. The leaves must seem real. If it looks flat, drawn with code shapes, or Atari-like, it has failed — no matter how well it plays.

**Deliverable:** a playable build Jessie can open and play on his phone, portrait, no desktop editor needed. Send it back as a playable file / link. Jessie playtests, then tells you what to fix.

**Mechanics reference (not art reference):** `kudoken-contraption-sandbox-v16.html` — the working prototype. Its physics, grid, parts, and modes are correct. Its art is NOT. Replace all of it.

---

## 1. The game in 30 seconds

- Portrait phone board, **10 columns × 20 rows** (400 × 800 play area).
- A dew drop drips from a moonlit leaf, **top-left**.
- The player places forest parts on the grid to guide it.
- It has to land in a **glass bottle at the bottom**.
- The fun model is the board game **Mousetrap**: a chain reaction. One thing triggers the next thing. If one link is off, the whole run fails. When it works, it's satisfying to watch it run.

## 2. Art direction — this is the job

### The look: Jessie's photos, not a cartoon
- **Setting:** FlashTown pond at night, Hawaiʻi. Deep purple night sky, a bright moon, fireflies, glowing pond water, lush jungle ferns and leaves, warm little lights in the dark. Caption on one photo: **"MOST PURPLE · BOTTOM OF THE NIGHT"**. That is the palette: purple, violet, teal pond water, warm gold light, dark green jungle.
- **Moon Tea label style:** neon purple/pink lettering, glow-in-the-dark, starry night, lush jungle leaves, fireflies. "MOON TEA — POLISH POTION — PRODUCT OF HAWAII". Rich, saturated, glowing — never flat, never pale, never grey.
- **Structure reference only (not art style):** the Donkey Kong Mine Cart Adventure Playset photo — a wooden track / scaffold / rails / vine contraption you can build a path through. Borrow the *idea* (wooden rails, vines, ladders, a cart track winding down), not the Donkey Kong characters or the toy look.

### The dew drop — must feel alive and reflective
- Not a flat purple circle. Not a gold coin.
- A real drop: teardrop shape, **reflective** — it should reflect the moon, the purple sky, and the leaves around it. Bright highlight, deep violet core, a glint that moves as it falls.
- It should feel **alive**: a slight wobble / stretch as it falls and lands, a shimmer, a ripple when it hits a leaf or a bottle. It is water, not a ball.
- When it lands in a bottle, the bottle's liquid should rise / glow a little.

### The leaves — must seem real
- Real fern and jungle leaves: visible veins, slightly curled edges, water beads on them, light catching one edge, shadow under the other. Not a green triangle or a green line.
- Leaves are the ramps and slides of this game. A player should believe a drop could actually roll down one.

### Dinny
- **Dinny is the toad in the pink suit** from the Moon Tea label. Erv's cousin. **Dinny is Moon Tea — not Thorny Toad, not a brobot, not a robot.**
- He is a **moving part**: place him on the board, and when the dew drop hits him he hops and flicks it on to the next link with his tongue. He should look like the label toad — green-brown toad, pink suit, pink tie, confident, a little smug — not a green circle with eyes.

### Everything else, same rule
- Bottles: real glass — transparent, thick base, highlight stripe, purple liquid inside that glows faintly.
- Mushroom: real mushroom, red/pink cap, gills underneath, dewy.
- Lily pad: real pad on dark pond water, with a ripple.
- Log / branch / vine: real wood and vine, bark texture, moss.
- Fireflies: real glowing points of light with halos, not yellow dots.
- Moon: real glowing moon, not a white circle.

**Rule for every asset:** if it could be a photo or a richly rendered illustration from Jessie's world, use that. If it has to be drawn in code as a flat shape, do not ship it that way.

## 3. Reference photos — use these, do not guess the look

Jessie sent these five images in this chat on 2026-12-05. Grok should be given them with this plan:

1. `workspace/user/files/904_0_i4c4.jpg` — Fruity Puppy site, FlashTown pond at dusk. Jungle pond, ferns, warm lights, house in the trees. The world.
2. `workspace/user/files/906_1_rj7h.jpg` — Same pond at night, purple sky, moon, and a purple pond with palms reflected. Caption: "MOST PURPLE · BOTTOM OF THE NIGHT". The palette and the mood.
3. `workspace/user/files/913_2_58qa.jpg` — Moon Tea Polish Potion label, photoreal version. Toad in pink suit, big moon, starry purple sky, jungle, fireflies. Dinny's look.
4. `workspace/user/files/922_3_6o01.jpg` — Moon Tea label, neon version. Pink neon lettering, green neon jungle border, "THORNY TOAD / SMALL BATCH / PRODUCT OF HAWAI'I / fruitypuppy.com". The glow-in-the-dark style.
5. `workspace/user/files/903_4_nabi.jpg` — Donkey Kong Mine Cart Adventure Playset. Wooden track, rails, ladders, vines, a mine cart. Structure reference only.

Also: the real Moon Tea bottle photo is saved at `~/workspace/ipo-product-photos/moon-tea-bottle.jpg` (Dinny, "MOON TEA POLISH POTION").

## 4. Mechanics — exact, from the working prototype

Do not redesign these. Build them, beautifully.

- **Board:** 10 wide × 20 tall grid. Every part snaps to a grid square. Parts are small — most are 1 square, the long ones (vine, log, branch) are 2 squares.
- **Drop:** tap DRIP DEW. A dew drop falls from the Moon Leaf, top-left, with real gravity.
- **Goal:** land it in a glass bottle. Bottom bottles, left to right: **10 / 5 / 5 / 10**. Two high bottles, **25 each**, up on the board — you have to be creative / fling the drop up to reach them.
- **Parts (forest name — physics role):**
  - Fern — ramp / slide, drop rolls down it.
  - Lily Pad — spinning wheel, flings the drop as it spins.
  - Mushroom — spring, bounces the drop.
  - Fireflies — fan, blows the drop in the direction they face.
  - Vine — belt, carries the drop along.
  - Log — seesaw, tips when the drop lands on one end.
  - Moon — magnet, pulls the drop toward it.
  - Dinny — crank / flinger, the moving toad. Spins / hops and flicks the drop when hit.
  - Branch — lever / catapult plank, flings the drop up when stepped on.
- **Modes (all three, keep them all):**
  - **Sandbox:** unlimited parts, unlimited drops. Just build and watch.
  - **Challenge:** 5 drops per round, max 8 parts, the two 25 bottles move side to side, a black-hole hazard eats drops, 2 fixed walls to route around, streak multiplier.
  - **Chain (the Mousetrap mode):** parts sleep until the dew drop hits them — lily pad, Dinny, fireflies, vine and moon do nothing until triggered, then fire for a couple of seconds. Each *different* part hit is a link (show LINK 1, 2, 3… and a green check on linked parts). A bottle pays **its value × the number of links**. A 25-bottle after a 4-link chain pays 100. A straight drop into a bottle with no links pays just the bottle value.
- **Controls:** pick a part at the top, tap the board to place it. Move / Edit mode to drag, rotate, or delete a part. Rotate flips a fern's slope, turns fireflies 90°, or swaps a long part horizontal ↔ vertical. Dinny / lily pad rotate reverses spin direction.
- **Physics:** real gravity, bounce, friction, speed cap so drops don't fly off the screen. Side and top walls bounce the drop back in. A drop that misses everything is a miss.

## 5. What good looks like — acceptance test

Jessie will play it on his phone and judge it by eye. It passes when:
1. It opens on his phone, full board visible, no black strip, no scrolling to find the game.
2. The first screen looks like his pond photos — purple night, moon, glowing water — not a flat coloured background.
3. The dew drop looks alive and reflective, and the leaves look real.
4. Dinny looks like the Moon Tea toad.
5. A chain run is fun to watch: parts wake up one by one, the drop flicks from link to link, and it lands in a bottle.
6. Nothing in it looks like Atari, clip-art, or a flat code drawing.

## 6. What NOT to do

- Do not draw the game with flat canvas shapes / primitives as the final art. That is exactly what v1–v16 did, and Jessie rejected it.
- Do not change the mechanics, the grid, the bottle values, or the chain rule to make the art easier.
- Do not invent new copy, new characters, or new products. Dinny is Moon Tea. Erv is Thorny Toad (not in this game). Ipo is not in this game.
- Do not credit Muse on anything player-facing. This is Jessie's game.
- Do not publish or push anything live. Deliver the playable build to Jessie for his playtest.

## 7. Open — do NOT decide these for Jessie

- **Win condition:** not decided. For now, catching bottles just scores. Do not invent a win screen or a level system.
- **Points vs real kudokens:** not decided. Score is points for now. Do not wire a wallet or real tokens.
- **"Better machines" / new parts:** only the 9 parts above. Do not add new part types without Jessie saying so.

## 8. Handover

- Grok builds it, sends the playable build back to Jessie.
- Jessie playtests on his phone. His verdict is the only gate.
- If he says the art still isn't right, Grok fixes the art — do not rebuild the mechanics to compensate.
- Muse's role from here is the plan and the mechanics reference only, unless Jessie asks Muse back in.
