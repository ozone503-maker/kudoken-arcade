# How the Combat Mechanism Actually Works — Extraction from Two Open-Source Physics Fighters

*Read end-to-end from source, 2026-10-22. Two repos, two opposite schools:*

- **machin-stickman-battle** (github.com/javimosch/machin-stickman-battle) — a 2D ragdoll fighter in a custom language (MFL, compiled to C via raylib). ~660 lines total. The "physics *is* the hitbox" school.
- **Stick-Combat** (github.com/Mr-Ahmadi/Stick-Combat) — a vanilla-JavaScript browser stick fighter, no dependencies, ~5,200 lines. The traditional "authored hitbox + frame data" school, done thoroughly.

*Anything below that was inferred rather than read is marked **[inferred]**. Anything neither repo contains is listed as **missing** at the end — nothing has been designed to fill those gaps.*

---

## Part 1 — machin-stickman-battle: the active ragdoll

### 1.1 The body: 7 points and 7 bones

A fighter is not a picture and not a rectangle. It is **7 point masses**:

| Point | Starts (relative to body centre) |
|---|---|
| Head | straight above, −90 |
| Chest | −55 |
| Hip | −10 |
| Left hand | −40 sideways, −45 up |
| Right hand | +40 sideways, −45 up |
| Left foot | −17 sideways, +40 down |
| Right foot | +17 sideways, +40 down |

Each point stores only its current position and its previous position. **Velocity is never stored — it *is* the gap between the two positions.** To push a point, you move its "previous position" backwards; the point then travels. That one trick (called Verlet integration) is the whole physics engine's foundation.

The points are wired by **7 distance constraints ("bones")**, each with a rest length (measured at spawn) and a stiffness from 0 to 1:

- Head–chest (1.0, fully stiff), chest–hip (1.0)
- Chest–left hand (0.5), chest–right hand (0.5) — the arms are **single segments, shoulder-to-hand. There is no elbow point.**
- Hip–left foot (0.85), hip–right foot (0.85) — the legs are **single segments, hip-to-foot. There is no knee point.**
- Head–hip (0.4) — a soft diagonal brace that keeps the spine from folding double.

Every frame, the engine runs **12 relaxation passes**: each bone, in turn, pulls its two points toward the rest length (splitting the correction between them, scaled by stiffness), then every point is clamped inside the arena (floor at a fixed height, two walls). Gravity is a constant added to every point's fall each frame; speeds are hard-capped (26 px/frame) so nothing can explode.

**The drawing is the body.** The renderer just draws lines along the bones and a circle on the head point. There is no separate animation — if the physics moves, the picture moves, identically.

### 1.2 Staying upright: the "muscle" is a spring toward a pose

A limp ragdoll would collapse. This one is an **active ragdoll**: every frame, each body point is gently pulled ("nudged") a small fraction of the way toward where it would be in a fighting stance. The pull strength (*k*) is the muscle strength — it is deliberately weak (0.06–0.22 per frame), so hits can knock the pose around and it springs back.

The balance routine, each frame:

1. Find the **feet centre** (midpoint of the two feet).
2. **Feet** are pulled toward a commanded "stance centre" ±17, at floor level (k = 0.16).
3. **Hip** is pulled up to standing height (150 above the floor), centred over the feet (k = 0.12) — **but only while at least one foot is near the ground.** Knocked airborne, the hip gets no lift. No levitation.
4. **Chest** is pulled to a point above the hip whose horizontal position is biased strongly toward the feet centre — this is the actual balance correction: the torso is forever being re-centred over the feet (k = 0.16).
5. **Head** follows the chest, damped (k = 0.16).
6. **Hands** are pulled to guard positions in front of the chest: lead hand forward and level, rear hand closer and higher (k = 0.06 — the softest pull, so the guard is easy to knock aside and drifts back).

**Balance can genuinely fail.** If the chest drifts more than **74 px** horizontally from the feet centre, the fighter is declared *fallen*: stance muscles switch off, the body collapses under gravity with only a weak curl, and once it settles on the ground a timer runs; after ~22 settled frames an **automatic get-up** runs — feet are pulled back under the hip, the hip is lifted, the chest is straightened — and when the hip is near standing height and the chest is roughly over it, the fighter is standing again and the stance centre re-centres under wherever it ended up.

**Getting hit weakens the muscles.** While a fighter is in hit-stun, its muscle strength is multiplied by **0.45** — so a stunned fighter is easier to topple, and a second hit on a wobbling fighter is what actually puts it down. Falling is never scripted; it is what happens when the drift check fails.

### 1.3 How a punch is produced

A punch is two things at once:

1. **An impulse.** The hand point is given an instant velocity: **14 px/frame toward the opponent and 10 up**. (Applied by shoving the hand's previous position backwards — see §1.1.)
2. **A pose retarget.** For the first 9 frames of the punch, the muscle target for that hand switches from its guard spot to a point **62 px in front of the chest**, and the pull stiffens (k = 0.22 instead of 0.06). The arm muscle drags the hand out to full extension — as far as the chest–hand bone allows — and then, when the retarget expires, drags it back to guard.

Each hand has its own **22-frame cooldown**. There is exactly one punch trajectory in the game: the same horizontal-plus-up impulse for both hands. What differs between any two punches is the state of the body when it's thrown — leaning, airborne, mid-stagger — because the hand's real speed is the impulse *plus* whatever the body was already doing.

**Walking** works the same philosophy: the commanded stance centre steps sideways (2.4 px/frame) and the hip gets a small lean impulse (0.35/frame) in that direction; the feet then step after the stance centre via their muscle pull. Hold a direction too hard and the lean accumulates until the chest passes the 74 px limit — you walk yourself over. **Jumping** is an impulse (17 up) applied to hip and both feet, only if a foot is near the ground.

The two fighters also can't overlap: if their hips come within 66 px, hips and chests are pushed apart positionally ("soft body collision").

### 1.4 Contact and damage: momentum is the only judge

Once per frame, after physics and balance, the game checks all **8 striking points** (both hands and both feet of each fighter) against the opponent's **3 target points (head, chest, hip)**. A strike lands when **all** of these are true:

- The striking point is **moving faster than 9 px/frame** (its speed is the distance between its current and previous positions).
- It comes **within 36 px** of a target point.
- The victim is not in the protected part of hit-stun (see below).

Then:

- **Damage = (speed − 9) × 0.9**, rounded down, minimum 1. There is no per-move damage number anywhere in the game. A bare punch impulse (14) gives roughly 4–5 damage before body motion is added **[arithmetic from the constants]**; the speed cap (26) caps any single hit at about 15. The README's "~10 per clean hit" is what a punch totals when the body's own motion adds to the hand.
- **Knockback** is an impulse pushed into the *struck point*, along the direction from the striking point to the target point, sized by the striking speed × 0.6, with a fixed upward bias. The **head always also gets 60% of that push** — heads snap back on body shots.
- **The attacker's striking point has its velocity zeroed** — its momentum is *spent*. One swing can only ever produce one hit.
- The victim gets **12 frames of stun** (muscles weakened per §1.2). While the victim's stun counter is above 5, further hits are ignored entirely — a brief built-in protection against one swing registering repeatedly.

Feet are striking points too, but note: **no kick move exists.** Nothing in the input or the AI ever deliberately drives a foot fast at the opponent; feet only score hits incidentally (falls, jumps). *[Read from action.src/input.src/ai.src: the only actions are walk, jump, left punch, right punch.]*

### 1.5 The AI

The AI module is 22 lines: face the opponent; if stunned, do nothing; if more than 96 px away, walk toward; otherwise punch with whichever hand is off cooldown (left first); hop on a fixed frame schedule. It calls **the exact same action functions the human's keys call** — there is one set of verbs (walk/jump/punch as impulses and stance changes), and every controller, human or machine, speaks it.

**Honesty note on wiring:** in the currently shipped main loop, this AI is *not* actually driving anyone. The build is a training scene: fighter 2 is a passive dummy (stands, balances, gets hit, falls, gets up; its HP silently resets at zero), and fighter 1 is driven by a near-identical auto-demo until a human presses a key. There is no K.O./round flow wired up — the K.O. banner function in the renderer is never called, and the win counters never move. The combat mechanism above is fully implemented; the match around it is a scaffold.

---

## Part 2 — Stick-Combat: the authored-hitbox school, done thoroughly

This repo's README calls it "physics-based," but the word means something different here: gravity and knockback velocities on a rigid body — **not** a simulated body.

### 2.1 The body: one rectangle, and a drawing on top

For physics and collision, a fighter is **one rigid box, 28 × 52 px**, with a position, a velocity, gravity (0.58/frame², capped fall speed 20), ground friction (×0.80) and air friction (×0.88), running at 4.6 px/frame, jumping at −14.2. It collides with platforms (solid, drop-through, breakable) and arena walls. There are no joints, no constraints, no limb positions anywhere in the physics.

The stick figure you see is **drawn fresh each frame** by a pose function: each state (idle, run, jump, hurt, block, each attack) supplies hand-picked numbers — arm angles, leg angles, lean, head tilt — and a shared body renderer draws single-segment arms and legs at those angles. The drawn fist's position is cosmetic. It has **no relationship to whether a hit lands.** Animation frames are just a state name plus a frame counter cycling at a per-state speed.

### 2.2 How a hit is produced: frame data and a rectangle

Attacks are a **data table**. Each of the four attacks (light, heavy, special, air) has authored numbers:

| Attack | Damage | Startup | Active | Recovery | Stun | Range | Hitstop |
|---|---|---|---|---|---|---|---|
| Light | 8 | 4f | 5f | 8f | 12f | 58 | 4f |
| Heavy | 20 | 10f | 6f | 16f | 22f | 62 | 8f |
| Special | 24 | 6f | 8f | 18f | 28f | 135 | 10f |
| Air | 10 | 5f | 5f | 10f | 15f | 60 | 5f |

When you press the button, a timer runs: during **startup** nothing can hit; during **active** frames the fighter projects a **hitbox rectangle** in front of itself (width ≈ 0.8 × the listed range, nearly full body height); during **recovery** it's defenceless. If that rectangle overlaps the opponent's body box during active frames, the hit lands. A per-attack hit-set guarantees one swing hits a given target once. Damage is the table number — identical every time, however the swing travelled.

On a clean hit: the defender takes the damage, knockback is **added to its velocity** (fixed per-move x/y values, flipped by facing), it is stunned for the table's frames, gains 22 frames of invulnerability, **both fighters freeze for the move's "hitstop" frames**, and the attacker gains special meter (+9; a special costs 30). Consecutive hits landed within 90 frames of each other build a **combo counter that scales damage up to 2×** (+8% per extra hit). Blocked hits don't build combo.

### 2.3 Guard and parry: the repo's real design work

Holding guard (grounded only, never mid-attack or mid-dash) makes you slow (×0.34 movement), locks out all attacks — and:

- **Parry:** if a hit lands within the **first 8 frames of a fresh guard press**, it is negated completely. The attacker eats a **30-frame stun** and loses its combo; the defender gains meter (+22) and a guard-meter refund (+18). The window is armed by the *press edge*, not by holding — so block-stun can't re-arm it.
- **Block:** any later, the hit is absorbed: chip damage = damage × 0.30, knockback × 0.40, stun × 0.50 — and the guard meter (100) drains by 2.2 per point of incoming damage.
- **Pierce:** heavy attacks multiply chip and drain by 1.35, specials by 1.9 — turtling against big attacks loses.
- **Guard break:** meter at zero shatters the guard: **46-frame stun**, and guard can't be raised again until the meter regenerates (0.55/frame, while not guarding) back to 30.

There is also a dash (8 frames, 12 of them invulnerable, 42-frame cooldown), a double jump, breakable platforms (3 HP, only heavy/special hitboxes break them), falling-meteor obstacles that deal a fixed 7 damage on proximity, ring-out by falling off the world, a 99-second round clock, and best-of rounds. A killing blow triggers a slow-motion finish with a zooming camera.

### 2.4 Input: one abstraction, four sources

Everything is translated into **named actions** — left, right, jump, light, heavy, special, dash, block, pause — with two questions per player: *is it held?* and *was it just pressed?* Keyboard, gamepad, on-screen touch buttons, and the AI all answer those same two questions:

- **Touch** is a set of DOM buttons that write directly into the keyboard's key-state table, with careful plumbing: presses are reference-counted per pointer (two fingers on one button release cleanly), pointers are captured, and everything releases on blur/hide so keys can't stick.
- **The AI** builds a fake input object with the identical interface, so the fighter code cannot tell a brain from a keyboard.

**Characters as data:** the character presets in this repo are *cosmetic only* — a colour and a costume style ('street', 'shadow', 'cyber', 'royal'). Every fighter shares the one global stat/move table. There are no per-character numbers, no per-character brain settings on the fighter itself, and no unique move.

### 2.5 The AI

A state machine (approach / attack / retreat / dodge / jump-approach / guard) that re-decides on a **reaction interval** — every 36, 24, or 8 frames depending on difficulty — and aims where the target *will be* (position + velocity × lead time). It picks attacks from situation tables (punish a recovering opponent, crack a low guard with piercing attacks, spend meter when the target is nearly dead, etc.).

The notable design: **difficulty is expressed as timing, not stats.** Three difficulty levels are three columns of numbers — reaction time, aggression, dodge/guard probabilities — and for guarding specifically: an easy AI raises its guard the moment it sees an attack start (so by impact, the parry window has lapsed and it merely blocks); a hard AI *waits* until the frames-to-impact fit inside the parry window, and parries. Same body, same numbers — the difference is purely when it acts.

---

## Part 3 — Transfer to our design

Our target (brobots.space/duet.html): phone-first, **first person**. The player's two thumbs on the glass *are* their hands and feet — a flick is a strike, a drag is a step or lean. The opponent is a full body facing the camera. Characters are data packages (art + numbers + brain + one super + one passive) on one shared skeleton. Strikes must read by their motion — a roundhouse is a wide hip arc, a teep is a straight drive — never by labels. No betting mechanics anywhere (neither repo contains any; there is nothing to strip).

### From machin-stickman-battle

| Mechanism | Verdict |
|---|---|
| Point-mass body + distance-constraint bones, drawn from the same points | **Transfers with adaptation.** This is a working blueprint for the *opponent's* body: his points live in the plane facing the camera. How his distance from the camera is represented (scaling the whole body) is not something either repo addresses — **[inferred gap, see Missing]**. For the player, only the hands and feet exist as points — the thumbs drive them; there is no player torso in either repo's model to copy. |
| Verlet impulses (push a point by shifting its previous position) | **Transfers directly** as the strike primitive: a flick has a speed and direction, and this is exactly how you'd hand that speed to a fist or foot point. The punch's impulse-plus-pose-retarget (§1.3) is the pattern: input provides the snap, the muscle provides the extension and the return to guard. |
| Muscle/stance springs (weak pulls toward pose targets) | **Transfers with adaptation.** For the opponent, this *is* his guard, his stance, his recovery — already proven. For the player's hands, the same spring is what brings a hand back to guard after a flick ends **[adaptation: the repos only ever spring a full body's limbs]**. |
| Balance check, muscle weakening under stun, falling, automatic get-up | **Transfers with adaptation — opponent only.** He can stagger, topple, and get up emergently, and "hit him while he's wobbling" falls out of the ×0.45 muscle rule for free. It does not transfer to the player: in first person there is no visible player body to fall. |
| Momentum hit detection (limb speed ≥ threshold + within radius of head/chest/hip; damage = (speed − threshold) × scale) | **Transfers directly.** The math never mentions the camera: a striking point's speed, and its distance to three body points. This is the core mechanism the target design asks for — the opponent's head/chest/hip are the same three target points, and the player's striking points are the thumb-driven hands/feet. |
| Knockback as an impulse into the struck point (+ head snap) | **Transfers directly** (opponent side). |
| Spending the striker's momentum on hit (one swing = one hit); stun-window re-hit protection | **Transfers directly.** |
| Walking = move the stance centre + lean impulse | **Transfers with adaptation.** It's the opponent's locomotion wholesale. For the player, "drag = step/lean" is the same idea (a stance/distance target that the body follows) driven by a drag instead of a held key — but the drag gesture itself exists in neither repo (see Missing). |
| Controllers (human, AI, demo) all calling one set of action verbs | **Transfers directly** as architecture: one verb set, many drivers. This is also what makes a per-character "brain" package possible — the brain is just another driver. |
| Fixed 60 Hz step; 12 relaxation passes | **Transfers directly** (engineering constants, proven stable at this body size). |

### From Stick-Combat

| Mechanism | Verdict |
|---|---|
| Authored hitbox rectangles + fixed per-move damage and frame-data tables | **Does not transfer.** This is the label school the target design rejects: a hit registers because a timer opened a rectangle, and it deals the table number no matter how the strike travelled. Importing the tables would reintroduce exactly that. |
| Procedural pose-table drawing (limb angles per state, disconnected from collision) | **Does not transfer** for the opponent. It's the inverse of machin's rule — decoration over a box. The opponent must be the machin way: the drawing *is* the body. |
| Guard/parry timing design (8-frame parry window on a fresh press; block = chip × 0.30 + meter drain; pierce multipliers; guard break at empty meter) | **Transfers with adaptation.** The *rules and numbers* are input-agnostic and fully worked out — a complete example of parry-vs-block-vs-break economics. But in this repo the parry is judged against a rectangle hit; in the target design the judgement has to be made against an actual incoming limb (machin's §1.4 test), and "guard" has to be a thumb posture rather than a held button. The timing/meter design transfers; its hit test does not. |
| Hitstop (both fighters freeze a few frames on contact) | **Transfers directly.** Pure presentation timing; it doesn't care what produced the hit. (Only in this repo — machin has none.) |
| Combo damage multiplier (up to 2× within a 90-frame window) | **Does not transfer as written.** It is a multiplier on fixed table damage; it belongs to the fixed-damage model. |
| Named-action input abstraction (held / just-pressed; keyboard, gamepad, touch, AI indistinguishable) | **Transfers directly** as architecture — it's what lets a brain package and a human drive the same fighter. |
| Touch *buttons* | **Do not transfer** as the control scheme — they are discrete presses feeding the key table, the opposite of continuous thumb position/velocity. Only the plumbing transfers: per-pointer reference counting, pointer capture, release-everything-on-blur. |
| AI state machine + difficulty-as-timing tables (reaction interval; guard early = block, guard late = parry) | **Transfers with adaptation.** The decision layer — when to approach, attack, guard, dodge, and *when* to guard relative to impact — maps onto the opponent wholesale, and the difficulty-as-timing philosophy transfers directly. Its chosen actions must then be executed through machin-style impulses and pose targets, not button attacks. |
| Match scaffolding (countdown, round clock, best-of, KO handling, slow-motion finish) | **Transfers with adaptation** as scaffolding — machin has almost none of it wired. Ring-out-by-falling does not apply to a first-person single-plane fight. |
| Character presets | **Partial match only.** The *pattern* — one engine, fighters defined by a data table — transfers. The *contents* don't reach our package: these presets are colour + costume only. Per-character numbers, brains, supers, and passives are in neither repo (see Missing). |

### Missing in both repos — stated plainly

- **Gesture input.** Neither repo reads a flick or a drag. Stick-Combat has keys, gamepad, and on-screen *buttons*; machin has keys. Continuous thumb position and velocity — the target design's entire control scheme — exists in neither.
- **A first-person representation.** Both games are side-view 2D. A body that faces the camera, a distance-to-camera axis, and a player who is a pair of hands/feet rather than a full body: none of it is in either repo.
- **Deliberate kicks, and strike variety generally.** machin's feet *can* score hits but no kick action exists; its one punch impulse gives every punch the same trajectory shape. Stick-Combat's attacks are four buttons with tables — a "heavy" doesn't travel differently from a "light" in any simulated sense, and there are no kicks at all. A roundhouse (wide hip arc) versus a teep (straight drive) as *different motions with different physics* is in neither repo.
- **Elbows and knees.** Both bodies use single-segment arms and legs. No mid-limb articulation exists in either.
- **Blocking with the body.** machin holds a guard *pose*, but its combat test never checks whether a guard hand or shin intercepts a strike — only head/chest/hip can be hit, and a strike that reaches them lands regardless of what limb was in the way. Stick-Combat's guard is a state flag plus a meter, not geometry. A check or block that works because a limb was physically *there* is in neither repo.
- **Per-character packages.** No per-character numbers, no unique move, no super, no passive in either repo. Stick-Combat's "special" is a shared third attack button with bigger numbers and a meter cost — not a per-character super.
- **Anything to do with the player being hit as a body** (player balance, player knockdown) — both repos are symmetric side-view; the first-person player's side of the exchange has no source here.

---

*Sources: full source trees of both repos as cloned 2026-10-22 — machin: physics.src, fighter.src, action.src, combat.src, ai.src, input.src, game.src, render.src, README.md; Stick-Combat: src/entities/player.js, src/entities/ai.js, src/game/game.js, src/config/combat.js, src/config/presets.js, src/core/input.js, src/game/touch-controls.js, src/world/arena.js, src/entities/platform.js, README.md.*
