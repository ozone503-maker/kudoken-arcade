# BIG ASS CLIFF JUMPAH: Grok scoring makeover

Response to `grok/fri night jumpah scoring overhaul brief.md`.

Jessie wants a full rebuild that actually rewards clean landings, finished flips, height, and variety, and stops rewarding falling off the edge or half-done flips. Current system (land 22 / jump 7 / height 7 / tricks 10 / variety 4) is close on paper but fails in practice (clean double back ~5.8 instead of ~9.9, fell-off landings scored high, judges feel random).

## Design principles (Jessie's words)

1. Clean landing is most important. ≤15° head or feet = great. 15–30° = safe but lowish. >30° = dud. Half-done flip at entry = neck breaker (worst). Cannonball (knees tucked to chest only) = safe bail.
2. Clean jump / takeoff matters (edge + power; fell off the edge almost zeros the score).
3. Height and distance matter.
4. Tricks matter — flips score high only if you finish them and still land clean.
5. Doing different tricks (variety) matters.
6. Goal is execute as many moves as you can (usually 3, 4 on a great leap) and still land without breaking your back. Moves must finish before the water.

## New point budget (out of 50, same display scale)

| Component       | Max | What it measures |
|-----------------|-----|------------------|
| Landing         | 28  | Angle + kind (head/feet/cannon/dud/neck/flop). Dominates. |
| Takeoff         | 8   | Edge closeness + power. Zero if ran off. |
| Height/Distance | 7   | Air time + power. |
| Tricks          | 5   | Finished moves only. Flips = 2 each, others = 1, half on repeats (except flips). Cap 5. |
| Variety         | 2   | Unique tricks + flip combos. |
| **Total**       | **50** | |

Landing breakdown (the 28):
- Perfect (≤15° head or feet, rip): 28
- Clean (15–30° head/feet): 18–26 scaled by how close to 15°
- Cannonball (true tuck): 12
- Dud (>30°): 4
- Neck (incomplete flip) or flop: 0
- Ran off the edge: multiply entire score by 0.15 after everything else

Judges all start from the same objective total. Each leans ±0.4 max toward their lane so cards feel different without becoming random.

## Controls / flow changes (needed for the system to work)

- Remove the Dive lockout. HEAD / CANNONBALL / FEET can be chosen any time in the air.
- On the last beat before water the body lines up for the chosen landing (or the natural angle if none chosen).
- Move cap stays 3 (4 only on high power + good edge). Rapid button mash does nothing extra.
- Incomplete flip at water = neck, score 0.

## Pseudocode for new `judge()` + `entry()`

```js
function entry(r) {
  // returns kind: 'perfect' | 'clean' | 'cannon' | 'dud' | 'neck' | 'flop'
  // and errD (degrees off vertical)
  // neck if any flip still rotating when hitting water
  // cannon only if knees-to-chest tuck was the active pose
}

function judge(r) {
  const landPts = {
    perfect: 28,
    clean: 18 + 8 * (1 - (r.errD - 15) / 15), // 26 at 15°, 18 at 30°
    cannon: 12,
    dud: 4,
    neck: 0,
    flop: 0
  }[r.kind] || 0;

  const takeoff = r.ranOff ? 0 : 8 * (0.55 * r.edge + 0.45 * Math.min(1, r.power));
  const height  = 7 * Math.min(1, r.power * 0.6 + r.air / (sp.air * 0.9) * 0.4);

  // tricks: only finished moves
  let trick = 0, seen = {};
  for (const m of r.mv) {
    const base = (m.kind === 'back' || m.kind === 'front') ? 2 : 1;
    const rep = (seen[m.name] = (seen[m.name] || 0) + 1);
    trick += (rep > 1 && m.kind !== 'back' && m.kind !== 'front') ? base * 0.5 : base;
  }
  trick = Math.min(5, trick);

  const uniq = new Set(r.mv.map(m => m.name)).size;
  const flips = r.mv.filter(m => m.kind === 'back' || m.kind === 'front').length;
  const vary = Math.min(2, uniq * 0.4 + (flips >= 2 ? 0.8 : 0));

  let total = landPts + takeoff + height + trick + vary;
  if (r.ranOff) total *= 0.15;
  if (r.kind === 'neck' || r.kind === 'flop') total = 0;

  // five cards from same base, tiny lean
  const base10 = total / 5;
  // Erv leans landing, Dinny takeoff, Dia tricks, Buffbot variety, ShockBot height
  return { total, cards: [...] };
}
```

## Sample jumps under this system (wailuku spot)

| Jump | Landing | Takeoff | Height | Tricks | Variety | Total /50 | Per judge |
|------|---------|---------|--------|--------|---------|-----------|-----------|
| Clean feet ≤15°, no tricks, good leap | 28 | 7.5 | 6.5 | 0 | 0 | 42 | 8.4 |
| Clean head-first ≤15°, no tricks | 28 | 7.5 | 6.5 | 0 | 0 | 42 | 8.4 |
| Clean 25°, no tricks | 22 | 7.5 | 6.5 | 0 | 0 | 36 | 7.2 |
| Clean double back flip (anchor) | 28 | 7.5 | 6.5 | 4 | 1.2 | 47.2 | **9.4** |
| Clean double back + twist | 28 | 7.5 | 6.5 | 5 | 1.6 | 48.6 | 9.7 |
| Cannonball, good leap | 12 | 7.5 | 6.5 | 0 | 0 | 26 | 5.2 |
| Dud 40° after double back | 4 | 7.5 | 6.5 | 4 | 1.2 | 23.2 | 4.6 |
| Neck (flip still turning) | 0 | — | — | — | — | 0 | 0 |
| Belly flop | 0 | — | — | — | — | 0 | 0 |
| Fell off edge, landed clean double back | ~4.2 | 0 | ~1 | ~0.6 | ~0.2 | ~6 | 1.2 |
| Weak takeoff, clean feet | 28 | 2 | 2.5 | 0 | 0 | 32.5 | 6.5 |

Clean double back now lands in the 9.4–9.7 range. Fell-off is near zero. Neck/flop are zero. Variety and finished flips still pay, but never override a bad landing.

## What to drop in

Replace `judge()` and the landing decision inside `entry()` / `airStep` with the logic above. Update the three landing buttons so they never lock other moves. Cap moves at 3 (4 only when power > 0.8 && edge > 0.7).

This system is strict on the things Jessie called most important and stops the "judges are idiots" outcomes. Ready for Claude to wire in once Jessie signs off.
