# Spin test page

Sunday afternoon, December 27, 2026. Lives at jumphawaii.space/spin-test/. The live game is not touched: this folder has its own `index.html` and `game.js`, its own save, no tournaments and no Kudoken.

**Controls:** hold BACK or FRONT to tuck and spin, let go to stretch out and slow down. Where you let go is where you land. Short taps fix your line. Poses and twist are one tap and have to finish. Cannonball any time to bail. HEAD and FEET buttons are gone because the spin decides which end goes in.

**Scoring:** the Red Bull way. Five judges score the whole jump 0 to 10 in halves, mostly on the landing, each with their own taste. High and low cards drop, the other three add up, times difficulty.

**Difficulty:** starts at 1.0. Pose +.1 (repeats 0), twist +.3 (repeat .15), flip +.5, half flip into a dive +.2, both directions +.1. Duds and cannonballs only get half the bonus. Three moves count, four on a great leap.

**1,000 plays, bots running this page's own code**

| Player | Average | Middle 80% |
|---|---|---|
| Button masher | 12 | 0 to 22 |
| First timer | 22 | 5 to 38 |
| Average | 35 | 24 to 45 |
| Skilled | 50 | 42 to 59 |
| Pro | 58 | 48 to 66 |

**Sample jumps at the Gorge:** touch nothing 23.5, one back flip 42.8, double back 57, double back plus twist 64.4, triple back 67.5, four flips is a neck breaker, hold the button all the way down 18.

**Numbers to tune by feel,** all near `const SPIN` in `game.js`: `SPIN` how fast a tuck turns, `DOWN` how fast stretching stops it, `LEAN` the drift off the rock, `COAST` the spin left after letting go.
