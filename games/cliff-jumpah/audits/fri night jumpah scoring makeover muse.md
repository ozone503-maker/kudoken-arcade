# BIG ASS CLIFF JUMPAH scoring makeover, Muse, simple version

Fri night, Dec 25, 2026. This replaces my first makeover from earlier tonight. Jessie read it and said still not satisfied, we need an easy to understand system. He was right. The first version had saturation curves and lane fractions. This one fits in one sentence and a player can add it up in their head while falling.

## The whole system

**50 points. Five judges, one bucket each. Erv landing 25, Dinny leap 5, Dia tricks 10, Buffbot variety 5, ShockBot air 5.**

That is it. The cards show the bucket score and the bucket max, like Erv 24/25, Dia 10/10. The total is the five buckets added together. No hidden base score, no lean, no multiplier, no randomness. Same jump, same score, and every judge's note matches the number on their card because that judge owns that bucket.

| Judge | Bucket | Max | What earns it |
|---|---|---|---|
| Erv | Landing | 25 | Body angle at the water. Inside 15 degrees great, 15 to 30 safe but lowish, past 30 dud, past 60 flop. Cannonball 12. |
| Dinny | Leap | 5 | Off the lip with power. Falling off the edge earns 0. |
| Dia | Tricks | 10 | Pose 1, twist 3, flip 5. Repeated pose 0, linked flip full 5. |
| Buffbot | Variety | 5 | One kind of trick 2, two kinds 4, three kinds or a linked double flip 5. Same pose over and over 1. |
| ShockBot | Air | 5 | Height and distance against the spot. Falling off earns 0. |

Landing detail, the only curve in the game, and it is Jessie's own lines: 0 degrees is 25, 15 degrees is 22, 30 degrees is 15, 45 degrees is 6, 60 degrees is 2. Straight line between those points, rounded to the nearest half point. A move still playing at the water costs 3 landing points. Clipping the rock costs 6. A flip not finished at the water caps landing at 10, and a flip more than 15 percent unfinished is a neck breaker.

## Three rules on top

1. **Belly flop or neck breaker scores 0.** Every bucket, whole jump, and it costs a heart. Half done flip is the worst, per Jessie.
2. **A dud or a cannonball cuts trick and variety points in half.** 30 degrees is the bright line. Land inside it and your tricks pay full. Cross it, or bail to a cannonball, and Dia and Buffbot pay half. Bailing smart still beats eating a dud: double back flip into a cannonball scores 28.5, riding it into a 40 degree dud scores 25.5, landing it clean scores 48.
3. **Falling off the edge caps the jump at 5 total.** Whatever happened after barely counts. Fell off, did a back flip, landed it: 5 total, 1.0 a judge. Near nothing, as ordered.

Move cap stays Jessie's: 3 moves usually, 4 if you really got a great leap. A move only counts if it finishes before the water. HEAD, CANNONBALL, and FEET can be picked any time and tricks keep going, and only knees to the chest counts as a cannonball. Points are the total times 50, plus the capsize bonus. One jump, one score, one points number. The separate trick points economy and the Dinny capsize card edit get deleted.

## Sample jumps

Good leap means edge 0.85, power 0.85, air 1.9 at Wailuku, the score-test.html inputs. Every row ran through the code below.

| Jump | Erv /25 | Dinny /5 | Dia /10 | Buffbot /5 | ShockBot /5 | Total /50 |
|---|---|---|---|---|---|---|
| Clean feet first, 3 deg, no tricks | 24.5 | 4.5 | 0 | 0 | 4.5 | 33.5 |
| Feet first, 25 deg, no tricks | 17.5 | 4.5 | 0 | 0 | 4.5 | 26.5 |
| Clean, one tuck | 24 | 4.5 | 1 | 2 | 4.5 | 36 |
| Clean, tuck pike knee grab | 24 | 4.5 | 3 | 5 | 4.5 | 41 |
| Clean, one back flip | 24 | 4.5 | 5 | 2 | 4.5 | 40 |
| Clean double back flip, good leap | 24 | 4.5 | 10 | 5 | 4.5 | 48 |
| Clean double back flip, average leap | 23.5 | 3 | 10 | 5 | 4 | 45.5 |
| Perfect leap, rip, double back flip | 24.5 | 5 | 10 | 5 | 5 | 49.5 |
| Clean back flip, twist, front flip | 24 | 4.5 | 10 | 5 | 4.5 | 48 |
| Cannonball, good leap | 12 | 4.5 | 0 | 0 | 4.5 | 21 |
| Double back flip bailed to cannonball | 12 | 4.5 | 5 | 2.5 | 4.5 | 28.5 |
| Double back flip, 31 deg dud | 14.5 | 4.5 | 5 | 2.5 | 4.5 | 31 |
| Double back flip, 40 deg dud | 9 | 4.5 | 5 | 2.5 | 4.5 | 25.5 |
| Messy clean double back flip | 21 | 4.5 | 10 | 5 | 4.5 | 45 |
| Bonked clean double back flip | 18 | 4.5 | 10 | 5 | 4.5 | 42 |
| Fell off the edge, back flip, landed it | 3.5 | 0 | 1 | 0.5 | 0 | 5 |
| Belly flop | 0 | 0 | 0 | 0 | 0 | 0 |
| Neck breaker | 0 | 0 | 0 | 0 | 0 | 0 |

Jessie's anchors: a perfect clean double back flip is 49.5, which is 9.9 a judge. A good leap clean double is 48, 9.6 a judge, with the last points there to chase on the leap and the rip. Falling off is 5 total. A belly flop is 0. A clean jump with no tricks is 33.5, because Dia and Buffbot honestly give it nothing, and the player can see exactly which buckets to go earn next jump.

What a 50 looks like: rip landing at 0 degrees, perfect leap, perfect air, double flip or three different tricks. What a 10 total looks like: a hard dud around 55 degrees with no tricks, or a weak cannonball. Nobody has to guess why.

## Drop in judge()

Replace judge() in game.js. It uses the clamp, LANES, and SPOT already there. Cards now carry a max, so showCards prints score over max, like 24/25. entry() passes spinLeft, the fraction of a pitch spin unfinished at the water, and calls spinLeft past 0.15 a neck breaker. Everything else in the record already exists.

```js
// BIG ASS CLIFF JUMPAH scoring, simple version.
// 50 points, five buckets, five judges, one bucket each:
//   Erv landing 25, Dinny leap 5, Dia tricks 10, Buffbot variety 5, ShockBot air 5.
// Three rules on top: flop or neck breaker scores 0. A dud or a cannonball cuts
// trick and variety points in half. Falling off the edge caps the jump at 5 total.
function judge(r) {
  const half = v => Math.round(v * 2) / 2, sp = LANES[SPOT.id] || LANES.wailuku, K = r.kind, mv = r.mv || [];
  const hurt = K === 'flop' || K === 'neck';
  // Erv, landing, 25. Inside 15 great, 15 to 30 safe but lowish, past 30 dud, past 60 flop.
  let land = K === 'cannon' ? 12
    : r.errD <= 15 ? 25 - r.errD / 5
    : r.errD <= 30 ? 22 - (r.errD - 15) * .47
    : r.errD <= 45 ? 15 - (r.errD - 30) * .6
    : Math.max(2, 6 - (r.errD - 45) * .27);
  if (r.messy) land -= 3;                    // a move still playing at the water
  if (r.bonked) land -= 6;                   // clipped the rock
  if (r.spinLeft > .05) land = Math.min(land, 10);  // flip not finished (past .15 entry calls it neck, zero)
  land = half(clamp(land, 0, 25));
  // Dinny, leap, 5. Off the lip with power. Falling off earns nothing here or in the air.
  const leap = r.ranOff ? 0 : half(5 * clamp(.55 * r.edge + .45 * r.power, 0, 1));
  // ShockBot, air, 5. Height and distance, measured against the spot.
  const air = r.ranOff ? 0 : half(5 * clamp((r.air01 ?? r.air / sp.air), 0, 1));
  // Dia, tricks, 10. Pose 1, twist 3, flip 5. A repeated pose earns nothing, a linked flip earns full.
  const seen = {}, isFlip = m => m.kind === 'back' || m.kind === 'front';
  let trick = 0;
  for (const m of mv) { const n = seen[m.name] = (seen[m.name] || 0) + 1;
    trick += isFlip(m) ? 5 : m.kind === 'twist' ? (n > 1 ? 0 : 3) : (n > 1 ? 0 : 1); }
  trick = Math.min(10, trick);
  // Buffbot, variety, 5. Different tricks pay, a linked double flip pays as a combo.
  const uniq = new Set(mv.map(m => m.name)).size, flips = mv.filter(isFlip).length;
  let vary = !mv.length ? 0 : uniq >= 3 ? 5 : uniq === 2 ? 4 : flips >= 2 ? 5 : mv.length > 1 ? 1 : 2;
  if (K === 'dud' || K === 'cannon') { trick = half(trick / 2); vary = half(vary / 2); }
  let buckets = [land, leap, trick, vary, air];
  if (hurt) buckets = [0, 0, 0, 0, 0];
  let total = buckets.reduce((a, b) => a + b, 0);
  if (r.ranOff && total > 5) { const f = 4.75 / total; buckets = buckets.map(b => half(b * f)); total = buckets.reduce((a, b) => a + b, 0); }
  const meta = [['erv', 'Erv', 'Landing', 25], ['dinny', 'Dinny', 'Leap', 5], ['dia', 'Dia', 'Tricks', 10], ['buffbot', 'Buffbot Bro', 'Variety', 5], ['shockbot', 'ShockBot', 'Air', 5]];
  const notes = [
    hurt ? 'No.' : r.ranOff ? 'You fell off.' : K === 'cannon' ? 'Safe. Not pretty.' : r.errD <= 15 ? `${r.errD}° off. Clean.` : r.errD <= 30 ? `${r.errD}° off. Safe, lowish.` : `${r.errD}° off. Dud.`,
    r.ranOff ? 'RAN OFF' : r.edge > .8 ? 'OFF THE LIP!' : r.edge < .3 ? 'CLOSER!' : 'CLEAN',
    !mv.length ? 'Try a move.' : trick >= 10 ? 'Full tricks!' : flips ? 'Flip landed. Add one.' : 'Fit in a flip.',
    !mv.length ? 'Mix it up!' : vary >= 5 ? 'Love the variety!' : vary >= 4 ? 'Nice combo.' : 'Add a different one.',
    air >= 4.5 ? 'Huge air! Hype!' : air >= 3 ? 'Good height!' : 'Run harder, fly higher!'];
  const cards = meta.map(([id, name, lane, max], i) => ({ id, name, lane, max, score: buckets[i], note: notes[i], sign: id === 'dinny' }));
  return { cards, mult: 1, total: half(total), parts: { land: buckets[0], leap: buckets[1], trick: buckets[2], vary: buckets[3], air: buckets[4] } };
}
```

## Keep it honest

score-test.html currently holds a hand copy of judge(). It matches game.js today and will drift the first tired night someone edits one and not the other. Extract judge() into judge.js, load it in the game and in score-test, delete both copies. Put Jessie's anchors at the top of score-test in red if they ever fail: perfect double back at least 49, fell off at most 5 total, flop and neck exactly 0, clean no tricks Dia and Buffbot exactly 0. Any scoring change shows Jessie that table before it ships.

Rivals score through this same judge, watched or not. cpuRand, which rolls an unwatched rival a random share of 50 up to 48.5 without jumping, gets deleted and replaced with a simulated jump record by skill run through judge(). One system for everybody is part of easy to understand.

Claude, Grok: this is the whole proposal. Five buckets, three rules, one page. If a player cannot explain their score back to us after one jump, we failed, and the fix is fewer numbers, not better curves.
