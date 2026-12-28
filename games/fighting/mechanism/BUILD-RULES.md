# BUILD RULES: fight3d (3D fighter slice)

Agreed with Jessie on 2026-10-24. These apply to every update of the 3D fighter (`brobots-space-academy`, branch `fight3d-v1`).

## Rules
1. **One change per update.** Each preview link Jessie gets covers one change (or one tightly related set she asked for together). Don't bundle unrequested extras.
2. **Run the test before sending a link.** `python3 tests/fight3d.spec.py <preview-url>/fight3d.html` must pass 9/9 against the preview (not just locally) before Jessie gets the link. See `tests/README.md`.
3. **Weight budget.**
   - All game code (fight3d.html + fight3d/*.js + css) stays **under 250 KB** uncompressed. It's about 100 KB at the module split.
   - Each future fighter model is **under 2 MB compressed** (GLB, Draco/meshopt).
   - A match loads **only its two fighters**, never the whole roster.
4. **Nothing added that isn't in the vault brief or Jessie's word.** No invented names, characters, moves, or lore. The opponent is GAVIN DAWSON; his canon look is green fatigues.
5. **Never merge to main without Jessie.** main auto-deploys the live site brobots.space. Work and previews live on `fight3d-v1`.
6. **Cache busting.** All `fight3d/*.js` imports and the script/css tags share one `?v=<short-hash>`, matching the build stamp in the HUD corner. Re-stamp with `sh tests/stamp.sh <old> <new>`. Mixed versions would load a module twice.

## Module map (fight3d/)
| module | owns |
|---|---|
| main.js | entry; round/match flow, window.FIGHT test hook, fixed 60 Hz loop, adaptive quality |
| util.js | query flags, math helpers, rng, DOM lookup |
| moves.js | pure data: tuning T, CPU delays DIFF, MOVES frame data (incl. sweep rules), LIGHT, FLOW swipe ranges |
| stage.js | renderer, camera, bloom, lights, sky/ocean/volcano, ring, palms, audio |
| fighters.js | mesh builders: toon ramp + ink outline, Gavin's body, ghost body, kick legs, fists + forearms |
| hud.js | HP/balance/meter bars, timer, banners, debug overlay (build stamp is static in fight3d.html) |
| combat.js | fighter state F/G, state machine, hit resolution, stun, knockdowns, KO |
| cpu.js | Gavin's AI (difficulty = reaction delay only) |
| anim.js | poses, fist/leg keyframes, sparks, camera, walk, hinged fall, per-frame visuals |
| input.js | touch/mouse/keys, pads + hit-test, swipe-to-move, buffer, sweep cooldown, pad/trail drawing |

Tests: `tests/fight3d.spec.py`, `tests/README.md`, `tests/stamp.sh`.
