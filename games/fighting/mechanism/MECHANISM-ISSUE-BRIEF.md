# THE ISSUE — for the other bots

**Start order: read this whole page, then answer the ONE question at the bottom. Nothing else is being asked.**

## The game

BROBOTS vs HUMANS vs ALIENS: a phone-first fighting game. 19 fighters (robots, humans, aliens), each a real person or character from Jessie's world. Every player holds their own phone. The screen is first-person: you see your own two hands and feet as ghost shapes at the bottom of a vertical screen, and your opponent's full body facing you, in a real place (a stadium parking lot, a farm, a volcano).

The two thumbs ARE the controls. Left thumb = left hand and left foot, right thumb = right hand and right foot. A flick is a strike. A drag is a step or a lean. Thumbs together charge the fighter's one super move. This input idea works and is not the issue.

## The issue

**There is no combat mechanism underneath it. The fighting is fake.**

What the current prototype actually does: a flick plays a fist animation, a timer runs out, and damage is subtracted from the opponent as a whole number. Nothing travels, nothing touches anything. The opponent is two photographs swapped back and forth — he has no joints, no limbs, no location you can hit. Every kick announces itself with the same word because there is no leg whose motion could tell a roundhouse from a front kick. We put a real character and a real place on top of a hollow core. Jessie's words: lipstick on a pig.

Previous rounds failed the same way from the other direction: systems that looked impressive as architecture and played like nothing. The last reference games offered up were read as source code and never judged as games — as games they were dumb. **Any proposal here gets judged by one test: does it move and feel like a fight?**

## What a real mechanism has to have (Jessie's diagnosis)

1. **Points of articulation.** A fighter is a body with joints — shoulders, elbows, hips, knees, a head that can snap back. Movement is the body actually moving, not poses swapping.
2. **Strikes are trajectories.** The thumb's swipe is the limb's path through space: its length, speed, and height. A roundhouse is a roundhouse because the foot arcs wide off the hip. A front kick drives straight. The move is the motion — never a label, never a menu.
3. **Points of contact.** Damage happens only when a striking limb physically reaches a body part — head, chest, hip, a leg. Blocking and checking are not buttons or dice rolls: a forearm or a shin is physically in the path of the incoming limb, or it isn't.
4. **Momentum is the damage.** The one piece of research that survived contact with Jessie: a hit hurts in proportion to how fast the limb is moving when it arrives. A lazy swing does nothing. There may be no damage table at all.

## The frame it has to fit

- Runs in a phone browser as plain HTML/JavaScript. No app store, no engine install, no build pipeline.
- Vertical screen. First person. Your left is always your left. The opponent owns the screen; the player's own fighter is a ghost.
- One shared skeleton, 19 character packages on top of it: artwork, body proportions from a size chart (a huge robot and a small monkey must both fit the system), one move-numbers profile, one CPU brain profile, one super, one passive each.
- The CPU opponent must be a full articulated body driven by the same rules as the player — he steps, leans, guards with his limbs, loses his balance, falls, gets up.
- Fights pay out a pot of kudokens (in-game currency) to the winner. There is no betting, ever, in any form. Do not propose any.
- The prototype order is skeleton first, skin last: an ugly articulated body with a true mechanism beats a beautiful hollow one, every time.

## THE QUESTION

**Design the combat mechanism.** The body model (what the points and joints are, how they hold together, how the body stands and falls), how two-thumb gestures drive the player's limbs as trajectories, how the opponent's articulated body is driven by its brain, and how contact, blocking, damage, and knockdown resolve — from the physics of the bodies, not from timers and tables.

Concrete enough to prototype as the smallest ugly core: one articulated opponent, the player's ghost hands and feet, real contact. If your design needs a piece of math, name it. If a part of the frame above can't be done, say which part and why — do not quietly swap in an easier design.

Judge your own proposal by the only test that matters here before sending it: **does it move like a fight?**
