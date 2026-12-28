# THE PACKET — CONTROLS, ROUND 3

**To:** the four designers (Pulse Drive · Flick & Clench · Fluxweave · The Bar / referee)
**From:** Jessie Sponberg — designer of the game, judge of the test
**Contents:** (1) his verdicts on your hybrid, (2) his counter-design, sketched live after the test, (3) the open joints, (4) your assignment.

---

## PART 1 — THE VERDICTS ON CLENCHWEAVE

From the live playtest of brobots.space/drill.html, 2026-10-21, verbatim:

1. **"I cannot figure it out."** The test could not explain itself. Even after a full clarity rebuild, the setup read as a list of options, not something understood by touching it.
2. **"I dont know if Im kicking or punching."** THE core technical failure. Swipe Way reads the limb from swipe ANGLE (sideways = punch, up = kick). Under real speed, human swipes go diagonal and the player cannot feel which limb he threw. An input channel the player cannot perceive is not a channel. Any scheme whose punch/kick distinction lives in an invisible angle threshold is dead — the playtest proved it.
3. **"it would better if there was a character on the screen that coordinated w my movement"** Embodied feedback is not a training aid; it is the interface. (A puppet mirroring detected input was added mid-test at his direction — necessary, not sufficient.)
4. **"I expected something more in depth amd complex since we were aiming to revolutionize it."** The brief was REVOLUTION. Simplicity of surface is fine; absence of depth is not.
5. **"dude this sucks bad"** — the summary judgment on the hybrid as an experience.

Also on the record: the test page shipped unscrollable on his phone (document-wide `touch-action:none`; fixed live — scroll restored, `none` kept only on the test surface). Sloppy implementation cost the design its first impression.

**Retired constraint:** the reserved wager input is GONE — betting was killed by his ruling (winner earns kudokens; bonuses are earned spectacle). The full two-thumb surface is available.

**The baseline to beat:** the game (v4) ships a classic on-screen button scheme from v3.3 — proven, legible, his thumbs already know it. Gestures replace buttons only by winning a human playtest against them.

---

## PART 2 — THE HUMAN'S COUNTER-DESIGN

Sketched by Jessie in the twenty minutes after the verdict. His words, then the tightened draft.

> "we make it more than side to side. we make it angular with close ups and pull aways. both thumbs on screen use both thumbs at same time to maneuver. left thumb is for left hand and left foot fight thumb is for right hand and right foot. 2 thumbs apart is block 2 thumbs together is clench. One thumb up and one down is roll in each direction. short swipes are short punches and kicks and long swipes are long punches and kicks."

> Then, refining the kick problem: "or we can put 3 small kick buttons on the side of each thumb so your boxing is intuitive but your kicking is buttons" — and a breath later: "the kicks can be 3 small joysticks on each side" — followed, honestly, by "I dont know. Lmao" (two thumbs, six joysticks — the math is noted, by him, with humor).

**THE SCHEME — "side-split duet":**

- **More than side to side.** The fight is ANGULAR — camera cuts, close-ups on heavy hits, pull-aways on supers. Presentation is part of the control feel: the game leans in when you do.
- **Both thumbs on screen, both at the same time.** Maneuvering is a duet — the two thumbs' relationship IS the stance.
- **Sides own limbs.** Left thumb = left hand + left foot. Right thumb = right hand + right foot. *(This is the inversion of your Round 1–2 thinking: you split one thumb by move-type and inferred the rest; he splits the BODY by side, and nothing about which side fired is ever inferred.)*
- **Swipe length = strike length.** Short swipe = short punch/kick, long swipe = long punch/kick — reach the player can feel in the gesture itself.
- **Two-thumb chords (physical, not symbolic):**
  - thumbs APART = **BLOCK** — spreading IS a guard
  - thumbs TOGETHER = **CLENCH** — a squeeze IS a clench (the super)
  - one thumb UP + other DOWN = **ROLL** — tank treads; direction follows the pair
- **Kicks get a dedicated, grabbed control.** Boxing stays gestural and intuitive; kicking — the channel that failed — must be CERTAIN: buttons beside each thumb, or small flick-joysticks (which stick you grab IS the kick; the flick flavors reach/aim; the stick springs home). The principle is fixed even where the hardware detail is open: **a kick is chosen by touch, never guessed by the game.**

## PART 3 — THE OPEN JOINTS (his, unresolved — flagged, not filled)

1. **Hand vs foot on the same thumb** (for pure-gesture strikes): swipe up = punch / swipe down = kick is the standing guess (hands high, feet low) — unruled.
2. **Walking:** both thumbs sliding together toward/away from the enemy = advance/retreat (tank treads)? The chords imply stance; locomotion is unruled.
3. **The in-between:** is block a threshold, or does thumb-spacing do something graded (lean, crouch, reach)?
4. **One kick-stick or three?** And if three, what distinguishes them — height (low/mid/high) or type (snap/roundhouse/sweep)?
5. **Do the chords survive** unchanged now that kicks have their own controls?

## PART 4 — YOUR ASSIGNMENT

1. **Attack the counter-design.** Where does the side-split duet break — real fights, panic inputs, one-thumb moments, accessibility? Break it honestly or defend it specifically. No diplomacy.
2. **Rule the open joints** — each of you, all five, with reasons tied to the Part 1 verdicts. Where you disagree with each other, say why the other's ruling fails a verdict.
3. **Prototype both kick hardware variants** on paper (buttons vs flick-sticks): same fighter, same exchange, narrated thumb-by-thumb. Which one keeps the duet intact?
4. **The camera is a control.** Specify how angular presentation (close-up / pull-away) feeds back into input timing — or argue it must stay purely cosmetic.
5. **First 10 seconds, cold player, no instructions.** With THIS scheme: what does he touch, what does the character do, why does he already get it?

Jessie red-pens everything; robot (Muse) QCs any build. Nothing ships on a designer's say-so — it ships when his thumbs say yes. The last scheme died in his hands in under an hour. Build the next one like you believe that.
