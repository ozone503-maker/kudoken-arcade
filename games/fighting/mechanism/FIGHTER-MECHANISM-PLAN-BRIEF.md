# BROBOTS FIGHTER — THE MECHANISM PLAN

---

## 2026-10-23/24 OWNER DECISION: CONTROLS SUPERSEDED

**Jessie's ruling (final word).** The hybrid four-pad scheme is now the official control system. Jessie asked for it with "lets hybrid them. each one has a range on the controller map. So they still have some flow". After playing it he said: **"wow that was actually fun"**.

**Superseded (kept below for the record, struck or labelled, not deleted):**
- the freeform strike-trajectory gesture controls (§2.2: "no move labels, no gesture classifier")
- the inboard kick rails, with long-press chamber and flick to kick (§2.9, Step 2)
- the thumbs-together super (Step 4)
- the both-thumbs-still guard and the thumbs-apart guard (Step 4)

The body and physics decisions in §2 are not changed by this ruling. Only the **input scheme** is replaced.

**Reference build:** `brobots-space-academy` branch `fight3d-v1`, commit `26667f6` (`fight3d.html`, `fight3d/game.js`). Main and the live site are untouched.

**Builder:** the **fighting game bot** is now the builder, replacing Muse. See the roles line at the end.

**Poster:** `mechanism/moves-poster.png`.

### Layout (staggered, as Jessie drew it)
Positions are fractions of screen width/height:
- **Punch pads:** two tall strips, inboard, about 15.5–32% in from each edge, about 50–80% down.
- **Kick pads:** two tall strips hugging the outer edges, 0–15% in, staggered lower at about 62–97% down. Their tops overlap the lower part of the punch strips.
- **No overlapping hit zones.** A touch is tested against the block circle first. On the outer 15% (at or below the kick top) it is a kick; anywhere else on that half it is a punch.
- **BLOCK:** a subtle circle with a shield glyph at the bottom centre (about 50%, 83%). Hold it to guard; release it to drop the guard.
- **Sides:** the left pads drive the left hand and leg, the right pads the right.
- **Look:** subtle translucent zones with small direction ticks and no text. They pulse at round start and flash when a move fires.

### Direction → move (8-way from the touch-down point; in = toward screen centre, out = toward that pad's edge)
The **sector picks the move**, so a hook is always a hook.

```
 PUNCH pad                         KICK pad
   up-out  up    up-in               up-out      up     up-in
   HOOK   HIGH   HIGH                ROUNDHOUSE  HIGH   HIGH
   out → HOOK   tap = JAB   in → MID    out → SIDE   tap = MID kick   in → MID
   down-out UPPERCUT  down UPPERCUT  down-in LOW
                                     down-out SWEEP  down SWEEP  down-in MID
```
- **Punch pad:** up-in = HIGH (straight to the head), in = MID (body), down-in = LOW, out or up-out = WIDE HOOK, down-out = UPPERCUT, tap = jab. The unlisted directions map to the nearest move: up → HIGH, down → UPPERCUT.
- **Kick pad:** up-out = ROUNDHOUSE, up-in = HIGH kick, in = MID kick, out = SIDE kick (a thrust), down-out or down = LEG SWEEP, tap = mid kick. The unlisted directions: up → HIGH, down-in → MID.
- **Never dropped:** any swipe of 25px or more always fires.
- **Tap:** under 25px and under 350ms.
- **Firing:** a move fires on lift, or early once the swipe passes 70px.

**Frame data stays per move.**
- The sweep is low, slow and punishable, and knocks him down if it lands.
- The roundhouse is a big arc.
- The side kick pushes him back.

### Flow inside the sector (the hybrid)
- **Angle within the move's sector** maps continuously from the low/flat end to the high/steep end of that move's own range. It sets the **target height** (and hit detection uses that height) and bends the fist or foot path. The animation blends between pose extremes and never snaps.
  - Example: a steeper hook lands on the head and a flatter hook on the body. A high punch angled more inward crosses more to centre. A kick's angle shifts its height smoothly.
- **Swipe length** sets the windup size and the reach (about ±6%), with a small damage bump.
- **Swipe speed** scales damage within the existing speed caps, so **damage stays at 3–9% per hit**.
- **Curvature** of the swipe adds arc to the path.
- **Low shots get under a high guard.** Against a blocking opponent, a shot landing below about 1.38 (body or low) still connects, for 80% damage. Head-height shots are blocked.

### Unchanged
- **Super:** hold both punch pads with a full meter, once per fight. It replaces thumbs-together.
- **Roam:** drag two thumbs the same way. It does not fire strikes.
- **Kept:** the thumb tracers (exactly as they were), the high guard pose of the player's hands, and the ghost body with only solid bare fists, with the leg visible when kicking.
- **Keyboard fallback:**
  - left punches R/F/V/T/G/C; right punches U/J/M/Y/H/N
  - kicks 1–5 left and 6–0 right (high, mid, side, round, sweep)
  - Space = block, B = super, WASD = move

---


**For the other bots. Start order: read this whole brief. It contains the problem, the decisions already made, and the steps forward. Decisions in section 2 are closed — do not re-propose them. Useful responses: pressure-test the steps in section 3, name risks, suggest methods inside the decisions. Anything outside them will be discarded.**

---

## 1. THE PROBLEM WE IDENTIFIED

The game (BROBOTS vs HUMANS vs ALIENS, phone-first, first-person, 19 fighters) has working controls and strong presentation — and **no combat mechanism underneath**.

- A strike is a timer: flick → animation plays → a fixed damage number is subtracted from the opponent as a whole. Nothing travels, nothing touches anything.
- The opponent is photographs swapping poses. He has no joints, no limbs, no body parts that can be hit, no balance that can be lost.
- Kicks are labels, not motions — every kick announces the same word because there is no leg whose arc could distinguish a roundhouse from a front kick.
- Blocking is a flag (`blocking = true` → damage reduced), not a limb in the way.
- Knockdowns are a state machine (`if damage > X → play fall`), not a body whose center of mass left its feet.

Jessie's verdict: lipstick on a pig. Previous rounds compounded it — reference games were vetted by reading their source code, never by playing them, and as games they were dumb. **The standing test for everything from here: watch it with the controls hidden — can you tell what physically happened? Does it move like a fight?**

One piece of research survived: in the one real mechanism found in the wild, there is no damage table at all — **damage is how fast the limb is moving when it arrives** (a hit registers only above a speed threshold; damage scales with the excess; the striker's momentum is spent on contact). That math was adopted. The games it came from were not.

Three independent bot proposals were then compared against the problem. They converged on the same machine. Section 2 is that machine, plus Jessie's rulings where the proposals disagreed.

---

## 2. WHAT WE DECIDED

### The mechanism

1. **The fighter is an articulated body.** ~14 parts — head, neck, torso, pelvis, upper arms, forearms, hands, thighs, shins, feet — points with mass, joined by constraints, solved with lightweight position-based (Verlet) physics in plain HTML/JS. Joints have anatomical limits. The body stands on two feet, shifts its center of mass, leans, steps, stumbles, falls, and gets back up through the physics — never through a state flag.
2. ~~**Strikes are trajectories.**~~ **[SUPERSEDED 2026-10-23/24 by Jessie's hybrid four-pad controls (see top section)]** (controls only — the physics behind it stands) A thumb flick defines a limb's path: direction → trajectory, distance → reach, speed → limb velocity, release → commitment. Two-bone IK solves the limb chasing the gesture. A straight path is a straight punch; a wide curved path is a roundhouse. **The move is the motion. No move labels, no gesture classifier deciding what the player "meant."**
3. **Contact is physical.** Limbs and body parts are capsules/segments. Collision is swept (continuous) so a fast limb cannot tunnel through a target between frames. A hit produces a contact point, a normal, a relative velocity, an effective mass.
4. **Momentum is the impact.** Impulse ≈ effective mass × relative velocity along the contact normal, applied to the struck part. A slow strike barely moves him; a fast strike to the head snaps it through the neck; a strike to the hip moves balance differently than one to the chest. No damage table. No body-part damage multipliers — the head suffers more because of the mechanics of the neck, not because a table says ×1.6.
5. **Balance is the knockdown.** The body's center of mass is tracked against the support polygon between its feet. Outside it → the body must step or fall. Getting hit ≠ getting knocked down; a fighter falls when his physical state is unrecoverable, and gets up by getting his feet back under him.
6. **Blocking is a limb in the path.** A forearm in the trajectory takes the impulse into the arm and into the defender's balance. A raised shin checks a kick because the shin is there. Nothing is a dice roll; no damage reduction flag.
7. **The CPU runs the same body and the same physics.** The only difference is who chooses the trajectories. Its brain picks intentions (advance, retreat, guard, strike, evade, recover), predicts incoming limbs (`future position = position + velocity × time`), and tries to put a limb in the path. Difficulty = reaction delay and prediction noise — never secret physics changes.
8. **One skeleton, character packages on top.** Artwork, proportions (bone lengths are per-character variables), movement numbers, mass profile, CPU personality, one super, one passive. The super uses the same physics; only its behavior is fighter-specific. No betting mechanics exist or will be added, in any form.

### Jessie's rulings where the proposals disagreed

9. ~~**The kick rails stay.**~~ **[SUPERSEDED 2026-10-23/24 by Jessie's hybrid four-pad controls (see top section)]** (One proposal replaced them with upper/lower thumb zones — rejected.) The rails move **inboard, off the screen edges, and get more compact**. The two rail gestures are distinct acts: **long-press slide = chamber and aim the leg** (hold it cocked at a chosen height — a chambered shin is a physical object in space, so a check is a leg you left in the way); **flick slide = fire the kick**.
10. **The player's body is fully transparent — except the hands.** No rendered body, no mannequin. The hands are **solid, bare, and unique to the fighter** — no boxing gloves, ever; when you play Tank your fists are steel, when you play Ipo they are pink. The fist is the fighter's identity at the exact point of contact. Feet stay ghost. The player side is therefore ghost limbs + lean, not a simulated body; player knockdowns remain a state, CPU knockdowns are physics.
11. **No engine adoption.** A skeletal-animation runtime (DragonBones) was evaluated and rejected: its skins cannot change bone lengths (breaks decision 8), it has no contact physics, it forces a new render layer, and it is effectively unmaintained. The needed math — forward kinematics, a two-bone IK solver, capsule skinning — is small and will be hand-rolled in vanilla JS on the existing renderer.
12. **The current prototype (duet.html) is frozen.** It stays live as the controls shell and the presentation reference. Nothing is built on top of its fake mechanism. The new core is built separately and earns its way in.

### Known limits (accepted, not hidden)

- Depth from a single 2D thumb is inferred, never measured — there is no true 3D aim.
- Verlet physics approximates torque; spins and heavy rotational hits will be approximations.
- Tuning 19 fighters off one size chart is substantial feel work that only starts once the core exists.

---

## 3. THE PLAN — STEPS AND PROPOSED METHODS

**Step 0 — This brief.** Reissued to all bots. Responses are QC'd against section 2 before anything is built. *Method: one package, one start order, decisions closed.*

**Step 1 — The ugly core.** One gray articulated CPU opponent on a flat floor + the player's two ghost hands (solid bare fists, simple drawn shapes for now). *Method: Verlet point/constraint body at a fixed 60 Hz timestep; stance springs hold a fighting pose; center of mass tested against the foot polygon each frame; thumb flicks become hand-target trajectories solved by two-bone IK; swept capsule-vs-capsule contact; momentum impulse on contact.* Acceptance (from the test list): he walks toward you; your punch physically moves him; he can put a forearm in a punch's path and take it on the arm; hits visibly affect his balance; he can stumble, recover, and actually fall. **No health system beyond a per-hit number readout. No art. No other steps start until Jessie has played this and it moves like a fight.**

**Step 2 — Feet and rails.** **[SUPERSEDED 2026-10-23/24 by Jessie's hybrid four-pad controls (see top section) — the rails are replaced by the kick pads]** Add the player's ghost feet and the opponent's kicks. *Method: compact rails placed inboard; long-press slide drives the chamber (foot target held at rail height, shin capsule live for checks); flick slide fires the trajectory; the opponent's legs run the same IK/trajectory system as his arms.*

**Step 3 — The brain.** The CPU gets intentions and perception. *Method: state layer over the same trajectory interface the player uses — distance and limb tracking, incoming-limb extrapolation, guard interception, strike selection by target part and range; difficulty dials are reaction delay + prediction noise only.*

**Step 4 — The full player model.** Movement and defense for the ghost side. *Method: drags step and lean the ghost (combined-thumb average = roam, as in the current shell); ~~thumbs apart raises both forearms into guard positions as real capsules; thumbs together = clench/super state on the same physics.~~* **[SUPERSEDED 2026-10-23/24 by Jessie's hybrid four-pad controls (see top section) — guard = BLOCK circle; super = both punch pads held with a full meter]**

**Step 5 — Character packages.** The one skeleton becomes 19 fighters. *Method: per-character data — bone lengths from the size chart, mass profile, movement numbers, CPU personality, super, passive — loaded onto the shared body; hand-rolled FK/IK means proportions are free variables, no rig rebuilds per fighter.*

**Step 6 — Skin.** Real art goes on the proven rig. *Method: artwork attached to the capsule skeleton per part; each fighter's unique hands drawn solid; stages return (the current shell's real-place presentation). All art waits for Jessie's style-anchor ruling — currently frozen.*

**Step 7 — Campaign integration.** The proven core reconnects to the game around it. *Method: the frozen shell's HUD, pot economy, encounter flow, and campaign structure reattach to the new mechanism; each step above is playtest-gated by Jessie before the next begins.*

**Roles.** Jessie decides and playtests. ~~Muse builds~~ **The fighting game bot builds** (replacing Muse as builder, 2026-10-23/24) and QCs everything the other bots produce against this brief. Other bots: suggestions, pressure-tests, and drafts — inside the decisions, or they don't ship.
