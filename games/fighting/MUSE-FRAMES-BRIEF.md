# BROBOTSvsHUMANSvsALIENS: pose frames for every fighter

Muse, we're switching from cut-out body parts to full-body pose frames. Each fighter needs one full-body image per pose below. Use the fighter's own parts kit (sheets/<name>-parts/ in ozone503-maker/brobots-fighter), especially the full-body image, as the reference for face, body and outfit. Jeff's frames are in sheets/jeff-frames/ as the example of the look we want (see its README).

## Fighters
Buff Bro Bot, Erv, Gavin, Ipo, Jay, Monkey Jockey, Nonna, Ozone, Rich, Ryan, ShockBot, Tank.
Jeff only needs 6 more: a new upper.png and dodge.png (his current ones are too weak), plus jab_r.png, hook_r.png, upper_r.png and kick_r.png.

## The 20 poses for each fighter
Every pose is the whole body, head to feet, facing the camera (front view, slightly turned is fine). The fighter's left side moves are listed first. The last four are the same moves thrown with the other arm or leg, drawn for real, not flipped, so pockets, logos, tassels and hair stay on the correct side.

1. stance: fighting guard, fists up by the chin, feet about shoulder width, knees only slightly bent
2. walk A: mid-step forward, guard up, front foot lifted
3. walk B: mid-step, the other foot lifted, guard up
4. jab: left arm fully straight out toward the camera side, right fist guarding the chin
5. hook: left arm bent at 90 degrees swinging across at head height, body clearly twisted into it
6. uppercut: left fist driving upward from the hip to above the chin, elbow bent, knees dipped and body rising into it (not just a raised fist)
7. knee chamber: left knee lifted straight up in front, thigh level with the hip, shin hanging straight down below the knee
8. front kick: left leg kicked straight forward at belly height, toes up
9. round kick chamber: right knee lifted and turned sideways, hips starting to rotate
10. round kick: right leg extended sideways at head height, body leaning away, standing foot planted in the same spot
11. block: both forearms up in front of the face, elbows tucked, chin down
12. dodge: whole upper body leaning hard to one side, about 30 degrees, head well off center, feet planted
13. hit: snapped back from a punch, head turned, one arm flung out, off balance
14. falling: halfway to the floor, knees buckling, arms out
15. down: lying flat on the floor on the back, seen from straight on at floor level (not from above)
16. getting up: on one knee, one hand on the floor, pushing up
17. jab, other arm (mirror of 4 thrown with the right arm)
18. hook, other arm (mirror of 5)
19. uppercut, other arm (mirror of 6)
20. front kick, other leg (mirror of 8)

## Rules for every image
- Same person in every frame: copy the face, hair, skin, build and every outfit detail from the kit's full-body image. Write the outfit out word for word in every prompt (for example "navy blazer, white shirt, gray dress slacks, black belt with silver buckle, brown shoes") so nothing appears, disappears or changes color between frames. If the kit has no belt, never add one.
- Photo-real style, matching the parts kit and the Jeff frames.
- Plain flat background in one solid color that doesn't appear on the fighter (pure green #00FF00 is best), no floor shadow, no props, no text.
- Whole body in frame with a little space around it. Never crop feet, fists, hats or hair.
- Camera at the fighter's chest height, the same distance in every frame, so the fighter is the same size in every image. For the floor poses, keep the camera low, at floor level.
- Fists and feet at normal real-life size. Tank keeps his bigger fists.
- Feet on the same ground line in every standing frame.
- At least 1024 px tall, PNG.

## Delivery
Put each fighter's frames in sheets/<name>-frames/ in ozone503-maker/brobots-fighter, named exactly:
stance.png, walk.png, walk2.png, jab.png, hook.png, upper.png, chamber.png, kick.png, rchamber.png, rkick.png, block.png, dodge.png, hit.png, midfall.png, down.png, getup.png, jab_r.png, hook_r.png, upper_r.png, kick_r.png
Then zip the folder as sheets/<name>-frames/<name>-frames.zip. Do one fighter at a time and finish all 20 before starting the next. Order: Jeff's 6, then Ozone, Ryan, Gavin, Tank, Ipo, then the rest.
