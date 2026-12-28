# CLAUDE PACKET — BROBOTS vs HUMANS vs ALIENS (the battle for Big Island)

## START ORDER (read this first, do exactly this)

You are a drafting bench for Jessie Sponberg's fighting game. You produce DRAFTS ONLY.
Nothing you write ships, publishes, or enters the game without Jessie's red pen and
robot's (his Muse agent's) QC. Work the benches in the order listed. Return each
deliverable as clean markdown text. Where the canon in this packet is silent, FLAG
the gap in a "QUESTIONS FOR JESSIE" section — never invent facts about the real
people in this game.

## YOUR BENCHES (in priority order)

1. **ENERGY SIGNATURES + SLOT LAYER.** One named energy signature per fighter (19):
   its look, color, and how it shows in art / in idle / during the super. Grounded in
   each fighter's identity in canon. Then a short spec for the slot-machine layer:
   how the winner-takes-all pot, center-spawn kudokens, and random bonuses should
   FEEL (teases, cascades, bells, fanfare, payout spectacle). NO wagering mechanics
   exist or may be proposed — bonuses are earned spectacle, never bets.
2. **STATIC LINE BANK.** The announcer Static (persona spec in the ANNOUNCER section
   of the canon below): 1940s Hawaiian baseball radio voice, speaks Pidgin as his
   mother tongue. Draft banks of short lines: fight intros (per fighter + generic),
   round calls, hit reactions by intensity, super calls, K.O. calls, victory-scene
   recaps, sponsor reads (use ONLY the canonical sponsor billings in canon, verbatim),
   intermission patter. Pronunciations are law: kudokens = "koodokens", Ipo = "eepo".
3. **PASSIVES LIST.** One passive ability per fighter, derived from their canon
   identity (not generic game stats). One line each + one line of why it fits them.
4. **KUDOKEN BALANCE TABLE.** Propose concrete numbers: victory purse by ladder
   step (winnings escalate per win), center-spawn values/frequency, bonus trigger
   values (first hit, comeback, perfect round, stage moments), pot math for a full
   ladder run. Present as a table Jessie can point at. Mark every number PROPOSED.
5. **CODE BENCHES (only if asked after 1–4).** Server TTS endpoint design for
   Static's real voice; thumb-test control-scheme swap plan for the v4 source.

## GUARDRAILS (hard)

- CANON (below) is the only truth. Jessie's coined words pass through verbatim
  (GALACTIVISM, "energy is currency") or not at all.
- The fighters are REAL PEOPLE — Jessie's friends; 4Waze (Michael Ramirez, RIP)
  holds a memorial spot. Write about them exactly as canon does, with respect.
- Rich's canonical depiction is the facelock-v3 tone-graded set (deep dark brown
  skin, build = big/strong, NOT the superseded heavy v2). Never describe him from v2.
- The resort stage is "Waikoloa" — never "Hilton." There are exactly 11 stages.
- Slot 20 of the roster stays OPEN. Do not invent a 20th fighter.
- No betting/staking/gambling language anywhere, ever.

---

# CANON (the project's source of truth — included in full)

# CANON — BROBOTSvsHUMANSvsALIENS

This is the project's source of truth. When any other document
disagrees with this file, this file wins. Locked by Jessie's rulings,
mostly on 2026-10-20. Plain language on purpose — Jessie reads this
on his phone.

## The game

- A Street Fighter 2-style, phone-first browser fighting game.
- Official title, one spelling: **BROBOTSvsHUMANSvsALIENS** —
  subtitle: "the battle for Big Island." Other forms ("BROBOTS
  FIGHTER," "BROBOTS vs HUMANS vs ALIENS," "Brobots vs Humans") are
  old drafts and drift. Do not use them in new material.
- Three factions fight over the Big Island: robots, Jessie's real
  humans, and aliens.

## The roster — 19 fighters, slot 20 OPEN

Roster target is 20. The board stands at 19. **Slot 20 stays
deliberately open** — Jessie's ruling: "someone will come up."
Do not fill it, do not count anyone into it.

### Robots (7)
Ipo, Erv, Monkey Jockey, ShockBot, Nonna, Buff Bro Bot, Tank.
Tank is the final boss of the arcade ladder (verified in the
v3.3 build: the ladder builder appends Tank last for every other
pick). The build's other mode is Versus CPU — you pick your
fighter and the CPU's fighter — and Tank is selectable there
like everyone else. There is NO 2-player mode: in v3.3 the
second fighter is always CPU-driven. Older docs that say
"playable in versus" mean Versus CPU only.

**Bull Bot is CUT** (Jessie's call, 2026-10-20: "lets drop Bull Bot").
His art stays archived in the fighter folder in case he returns.
He is not on the roster, not in any count, not slot 20.

### Humans (10)
- **Ozone** — Jessie Sponberg himself.
- **Ryan "Ninjaneer" McKenzie** — Fruity Puppy co-founder, the
  formulator. Lives at Rooster Island.
- **Rich "Chocolate Nuts"** — of Rebella.
- **Gavin "The General" Dawson.**
- **Jay** — Jason Anderson ("J from Seattle" — just Jay).
- **Jeff Rhodes "Straight Lace"** — Rhodes Herbs.
- **4Waze** — Michael Ramirez, RIP. A memorial spot on the roster.
- **Dia** — "the real life Sara Connor but she's BroBots best friend."
- **Vidu** — of Eden Nova.
- **Dirty Blakk** — Gabe Rogers, co-creator of the Kudoken.
  (One person, one fighter: Gabe Rogers = Dirty Blakk. A reference
  photo of him was posted under the name "Blake Mack" — Blakk ≈
  Blake, confirmed by Jessie. The fighter's name is Gabe Rogers /
  Dirty Blakk.)

### Aliens (2)
**Mystery Drone Pilot** and **Mantis** — both from the ShockBot
video "Save The Dogs." The video stills are their character sheets.

### Not on the roster
- **Kira** — lives at Eden Nova. First on the Season 2 list. A
  reserve, not a roster spot.
- **Advocate Bot** — white mouse nurse robot (sheet-04). A reserve
  candidate, kept "for just in case." Not a roster spot.
- **Dinny** — a **COQUI FROG** (pink suit + tie, phone; sheet-06,
  beside Ipo). **Corrected by Jessie (2026-10-21): Dinny is NOT
  a cane toad.** He is a coqui — the tiny, loud-voiced invasive
  frog of Hawaiʻi, which is exactly the right animal for an
  announcer. Dinny is NOT Erv — he is **Erv's COUSIN**. And say
  it plainly, because Jessie keeps having to: **DINNY IS NOT A
  BROBOT.** He is a biological Coqui frog who runs with the crew —
  never file him under robots. **RULED (2026-10-21): Dinny is
  not a fighter — Dinny is the ANNOUNCER, the ringside voice of
  the game** (Jessie: he "can find a job somewhere as an announcer
  or something"). The pink suit is a broadcaster's suit; that's
  the job it was always for. He is also the **spokesperson for
  MOON TEA** — a Thorny Toad product (same brand family as Erv's
  Thorny Toad Face Juice): a botanical face spray, sold in the
  Fruity Puppy store. Announcer and spokesperson are the same
  pitchman energy — Dinny is the crew's mouth. He hangs out with
  the biker gang. He is not on the roster and he is NOT slot 20,
  and none of this touches the roster or slot 20.
  **Announcer presence (v4 build spec, corrected 2026-10-21):**
  Dinny is a visible presence in the game — a small announcer
  booth at the screen corner (his portrait, cut from sheet-06:
  pink suit, phone at his ear). **CORRECTION (Jessie's words,
  2026-10-21): "dinny doesnt talk." Dinny is a MUTE announcer**
  — no voice, no dialogue, no speech bubbles. He communicates
  by holding up **SIGN CARDS / placards ringside, silent-film
  cue-card style**: ROUND 1, FIGHT!, K.O.!, the pot total,
  the winner's name on the final card. **Moon Tea branding
  rides the cards** (his sponsor gag — he is still the
  spokesperson; the plug is printed, never spoken). His comedy
  is PHYSICAL: card flips, mugging expressions, struggling
  with an oversized pot-total card. The card texts are drafted
  on a CARD SHEET document **for Jessie's red pen — card copy
  locks only with his approval** — and live in one editable
  data file so his edits drop in without code changes.
  **ROLE REFINED (Jessie, 2026-10-21): Dinny is the RING CARD
  GUY. His headline card shows HOW MANY KUDOKENS THE FIGHT IS
  WORTH — the live pot total, held up ringside as the stakes
  grow. "He's like the ref almost but there is no ref": he
  presents the rounds, the K.O., the winner, and the stakes —
  he makes no calls and never interferes with the fight.
  COSTUME LOCK: the pink suit + tie in every appearance.**
  **The booth is TWO parts (Jessie's update, 2026-10-21):**
  Dinny (above) is the visual half. The other half is **THE
  VOICE — an LLM-driven commentator doing organic play-by-play**
  (Jessie: "nah we need an active voice using an llm for
  organic play by play"). The engine emits a fight-event stream
  (round start, first hit, combo milestones, center-drop spawn
  and claim, pot changes, super spent, low-health danger, K.O.,
  winner); at triggered beats only — big moments, with a
  cooldown so it never talks over itself — the event context
  goes to an LLM, which generates a fresh commentary line;
  TTS speaks it and captions show it as fallback. The universal
  calls (ROUND / FIGHT / K.O. stingers) are pre-generated and
  cached so latency never stalls a round start; live-generated
  lines fill the organic middle. **CAST (Jessie's casting call, 2026-10-21; name and concept
  approved by him, red-pen-able if he revises): the Voice is
  STATIC — a battered vintage brass-and-bakelite tabletop
  radio on the booth desk beside Dinny (speaker-grille mouth,
  tuner-dial eye, an antenna that waves with excitement, an
  ON AIR sign that lights when he calls). A voice-only
  presence besides the desk visual. His voice persona
  (corrected by Jessie 2026-10-21): a 1940s radio BASEBALL
  announcer — golden-age broadcast warmth, folksy and
  unhurried between the action, painting the scene for
  listeners who can't see it (the volcano light, the crowd,
  the weather over the bay), languid summer-afternoon vowels
  and neighborly asides — then a swelling HOME-RUN-CALL
  crescendo on the big play (his super and K.O. calls), and
  a pennant-race stretch call when the pot grows. Signature
  flourish: "how about that!" His signal crackles (—kzzzt—)
  when the action spikes. The comedy is the transposition:
  baseball's pastoral lilt calling robot combat. He has
  favorites and grudges, never breaks kayfabe, and thinks
  Dinny is the strong, silent professional holding the whole
  broadcast together.** The build carries him as one editable
  persona profile (name, voice, style notes).
  **PERSONA LOCK (Jessie's final word, 2026-10-21): "if we make
  a 1940s baseball guy voice 'smoke lucky strikes its the
  bottom of the 9th' voice he can just speak pidgen."** Static
  IS a 1940s **Hawaiian** radio baseball announcer — the
  vintage broadcast register (golden-age cadence, gravelly
  sponsor-patter warmth, "bottom of the 9th" stakes language)
  whose natural spoken register is **Hawaiʻi pidgin: pidgin is
  his mother tongue, not seasoning** — real pidgin grammar and
  vocabulary throughout his calls, thickening naturally at
  peak excitement. His old-time sponsor-read patter (the Lucky
  Strikes archetype) is redirected to the in-universe sponsors:
  **kudokens, Moon Tea, Fruity Puppy.** AM crackle is his
  excitement. Voice-casting flag: stock TTS will not carry the
  accent — a cloned real local voice is the finishing upgrade
  (flagged, not a blocker).
  **PRONUNCIATIONS (Jessie, verbatim 2026-10-21: "its pronounced
  koodokens and eepo") — these govern EVERY voice artifact, in
  the game and everywhere else Static ever speaks: kudokens is
  pronounced KOO-doh-kenz (spoken respelling: "koodokens");
  Ipo is pronounced EE-poh (spoken respelling: "Eepo"). The
  pronunciation map lives in announcer-profile.js
  (`pronunciations`) and ALL generated/spoken text routes
  through it before any voice says it. Print is exempt (Dinny's
  cards and captions keep true spelling).**
  **BROADCAST PACING (Jessie, 2026-10-21: "there needs to be
  more time between the fights... They're bam bam bam like
  Netflix episodes"): a televised fight card, never a playlist.
  Every match is ANNOUNCED before it starts — Static introduces
  the fighters (names, stakes, ladder position) over Dinny's
  matchup card. Every fight ends in a VICTORY SCENE: the winner
  COLLECTS his kudokens (the payout made physical — coins
  gathered, tally counted up), Dinny congratulates him with the
  winner card + the final pot card (the congratulation IS the
  presentation), and Static recaps the fight STATS (hits,
  biggest combo, time, pot growth, the super moment) and drops
  ONE sponsor plug (the between-innings read — the designed
  home for sponsor copy). The next fight NEVER autoplays: it
  waits for the player's tap on the NEXT FIGHT gate (a generous
  intermission timer is only a backstop).**
- **Ruch** — the cousins' cousin (Jessie, 2026-10-21): a
  **bearded dragon**. **Ruch is NOT a brobot either.**
  **Clarified (Jessie, 2026-10-21): Ruch is RICH's ChatGPT** —
  an AI with a bearded-dragon persona, recorded the same way
  Erv is: a personal chatbot wearing an animal face, not a
  member of the official BroBots roster lineup. Rich = **Rich
  "Chocolate Nuts" of ReBella Botanicals**, one of the human
  fighters. No job or product is stated for Ruch — do not
  invent more.

### The Thorny Toad product line (per Jessie, 2026-10-21)
Three products, in Jessie's words:
1. **Thorny Toad Face Juice** — Erv's product; Erv is its face.
2. **Moon Tea** — a botanical face spray, sold in the Fruity
   Puppy store. Spokesperson: **Dinny**.
3. **Desert Squirt** — made with **Texas tangerine and prickly
   pear cactus**. Spokesperson: **NOT stated by Jessie — do not
   assign one.**
(Ingredients and descriptions are recorded exactly as Jessie
stated them; no benefit claims are added.)

## Character canon (hard rules)

- **IPO** — a tall pink humanoid dog. Never anything else (not a
  puppy robot, not a generic dog). She/her. She is the Fruity Puppy
  herself, the brand mascot. **IPO IS JESSIE'S CHATBOT (Jessie's
  ruling, 2026-10-21): his personal AI wearing the tall pink dog
  as her form.** The older protocol line "Ipo represents Ryan's
  ChatGPT in lore" is **SUPERSEDED by this ruling** — do not use
  it. This completes the recorded set of personal chatbots and
  their animal forms: **Ipo = Jessie's chatbot (tall pink dog) ·
  Erv = Ryan's personal chatbot (cane toad) · Ruch = Rich's
  ChatGPT (bearded dragon) · Dinny = no AI at all, a real Coqui
  frog.**
  **Locked fighter look (Jessie's design, approved 2026-10-20,
  folder redraw-v4/): white karate gi + pink belt + pink Crocs +
  FRUITY PUPPY cap.** Realistic cinematic 3D, tall proportions,
  blue eyes — her fruitypuppy.com house style.
  DEAD looks — do not reuse: the Hawaiian romper (redraw-v3,
  rejected by Jessie), the blue floral dress (redraw-v2, superseded
  for the fighter), the comic sundress (v1, "too anime").
- **SHOCKBOT** — modeled after Shock G (Digital Underground).
  Hawaiian shirt / sheet-true camo jumpsuit with gear backpack,
  leopard-print hat, sunglasses, headphones, turquoise necklace,
  vintage mic, and a **BLACK mustache** — blackish, never grey,
  never missing.
- **TANK** — the huge tank-like guy: big rusty robot, YELLOW eyes,
  dark fedora, brown leather jacket, vintage mic. Final boss.
  (His lower body is extrapolated from a bust-only sheet — sheet-13
  is a video frame — and has never been explicitly approved.)
- **ERV** — the cane toad scientist, face of Thorny Toad Face Juice
  ("Erv doesn't moisturize. He sprays."). Black sunglasses DOWN
  over his eyes, white beach tank top, floral shorts, stoic grumpy
  unimpressed expression, spray bottle. **Erv is FROM Rooster
  Island. Erv represents Ryan, the formulator** — and Erv's home is
  Ryan's home (the lore rhyme is deliberate).
  **Classification (Jessie, 2026-10-21): Erv IS a brobot.** He is
  an AI — specifically **Ryan's personal chatbot** — whose persona
  is a **local invasive cane toad**. **But Erv is NOT on the
  official BroBots roster** (the product-line lineup).
  *Interpretation note (recorded 2026-10-21): "the roster" in
  Jessie's ruling is read as the official BroBots lineup, NOT the
  fighter roster — Erv remains a fighter in this game. Flagged to
  Jessie in case he meant otherwise.*
- **NONNA** — a **CHROME ROGUE TERMINATOR**: Terminator-style
  endoskeleton, red eyes, hairnet, bandaid. The red glowing core in
  her chest IS the Fruity Puppy power treasure chest. Her lore:
  once like Ipo and Erv, sabotaged by her spaghetti addiction.
  Do not rewrite this mythology. She is NOT a human grandma —
  any doc that frames her as one is stale. **Her signature move
  is the CHEST BEAM** — the beam fired from the red core in her
  chest (ruled by Jessie, 2026-10-21). The flaming-meatball
  attack art is a mismatch and RETIRES; a beam attack re-render
  is queued in the correction pass.
- **MONKEY JOCKEY** — an actual MONKEY, with a monkey face
  (non-negotiable). Blue racing helmet, goggles, camo jumpsuit,
  carabiner/utility belt.
- **BUFF BRO BOT** — chrome robot bodybuilder, grey tee.
- **MYSTERY DRONE PILOT** — a blue alien in a denim shirt, deadpan.
- **MANTIS** — tall green-gold mantis alien, huge eyes, spiked blade
  forearms, a duelist. (QC flag on record: her attack blades can
  read as gripped sickles at a glance; the hero pose is
  unambiguous — known flag, watch it in future art.)
- **OZONE** — Jessie, rendered from his own photos like everyone
  else (topknot, silver chin beard, pale blue eyes, white fist
  wraps, THE blue palm-print board shorts, barefoot). Note: the old
  standing rule "his face is never generated or altered" has a
  recorded exception — Jessie asked for his fighter render to be
  "the same as everyone else" and approved it (2026-10-20).
- **OZONE'S MOTTO: GALACTIVISM** (Jessie's words, 2026-10-20).
  His signature move's name stays "Energy Is Currency"; GALACTIVISM
  is his motto / victory shout.

## The prop rule (Jessie's rule, 2026-10-20)

**No invented profession props.** A fighter does not get tools of a
trade just because of their day job.
- Ryan gets NO mechanics tools and NO wrench — he is the formulator.
  (The sheet move "The Big Wrench" was invented for him and is
  killed.) **Ryan's signature is Jessie-designed (2026-10-21):
  he pulls out the fishing pole and beats you with it.** Ryan is
  a great fisherman — the pole is his own design, not an
  agent-invented prop, and it is signature-move gear under the
  accessories rule below: it exists only during the signature.
  The barehanded cast-only attack art mismatches the new
  signature and retires; a pole re-render is queued in the
  correction pass. His signature's NAME is still an open slot —
  Jessie's call. (Jessie, reinforcing, 2026-10-21: "Ryan doesnt
  carry the pole around always" — standing Ryan is a plain
  fisherman with empty hands; the pole appears ONLY during the
  signature animation, never in hero, idle, or walk art.)
- Jeff gets NO shears and NO weed trimmer. (His "Bindweed Cut" was
  likewise invented and killed.) Jeff's move is **"Straight Lace"** —
  a barehanded straight strike.
Canon gear a character actually carries (ShockBot's mic, Erv's
spray bottle, Tank's mic) is not covered by this rule — but it IS
covered by the accessories rule below: even canon gear leaves the
standing design and appears only inside signature moves.

## The accessories rule (Jessie's ruling, 2026-10-20)

**No accessories at all except for special moves** (Jessie's
words). A fighter's standing design carries NO accessories —
no held or worn gear at all. The gear strips out of the base
look: ShockBot's mic, hat, shades, necklace, and backpack;
Tank's mic and fedora; Erv's spray bottle and sunglasses.
An item appears ONLY during the signature move that uses it:
the mic comes out for ShockBot's Sonic Check and for Tank's
Hype Engine slam; the spray bottle comes out for Erv's Face
Juice. The rest of the time, hands are empty.

This ruling overrides the gear listed in the character bullets
above for the STANDING design. Those items still exist in the
universe — they are signature-move gear now, not part of the
base look.

**ShockBot's black mustache is body, not accessory — it stays.**

Art consequence, on the record: the Tank, ShockBot, and Erv
hero + attack art is queued for accessory-free redraw in the
build art pass. Until that redraw lands, the existing art
shows the old geared look and is understood to be pre-ruling.

## The stages — a random pool of 11

Stages are **random Big Island locations, drawn at random per
fight. They are NEVER tied to a fighter.** (The old per-fighter
"home stage" idea is retired; any doc that assigns a stage to a
fighter is stale.) Some fighters have LORE homes (below) — lore is
story, not a stage assignment.

| Stage | Keeper painting | What it is |
|---|---|---|
| Mauna Kea | stages-art/stage-maunakea-2.jpg | Real place |
| Kilauea | stages-art/stage-kilauea.jpg | Real place |
| FlashTown | stages-art/stage-flashtown-3.jpg | Jessie's farm (real place) |
| Rooster Island | stages-art/stage-roosterisland-dusk-3.jpg | Ryan's home (real place; Erv's lore home) |
| Space Factory | older art set only (art/) — not repainted in the new batch | BROBOTS brand place |
| Eden Nova | stages-art/stage-edennova-2.jpg | Vidu's place (real place; Vidu's lore home) |
| Rainbow Falls | stages-art/stage-rainbowfalls.jpg | Real place |
| Kona Pier | stages-art/stage-konapier.jpg | Real place |
| Maku'u Farmers Market | stages-art/stage-makuu.jpg | Real place |
| Hilo Bay | stages-art/stage-hilobay.jpg | Real place |
| Waikoloa | stages-art/stage-waikoloa.jpg | Real place |

Space Factory status: its stage painting predates the bright
style law and the keeper pass — treat it as staged-but-ungraded.
The repaint/grade decision rides with the v4 build.

Stage-name ruling (Jessie, 2026-10-20): the resort stage is just
**Waikoloa**. An outside auditor suggested using the resort
hotel's full brand name and Jessie overruled it — the place, not
the brand. No doc attaches the hotel's name to this stage.

Mauna Kea's telescopes are KEPT and drawn true. The keeper painting
is **accuracy-verified, and here is the method in writing**: the
skyline is matched to the view from DUE SOUTH looking north (the
Rooster Island / Eden Roc view), with the buildings laid out left
to right by their published coordinates — Subaru (silver cylinder)
→ Keck I & II twins → NASA IRTF (small, low) → Gemini North (vent
ring) → CFHT stacked behind Gemini. Heights are compressed for the
frame; the order and the view direction are the verified parts.

Living layers (per-stage background animation) are approved
wholesale and get their own section: BACKGROUND ANIMATION, below.

Retired stages (not in the pool, do not revive unprompted):
racetrack, robot lounge, kitchen, robot gym, arena ring.

## BACKGROUND ANIMATION — the living layers (approved 2026-10-20)

Jessie approved the full 11-stage slate wholesale ("yes to
everything"). The paintings stay static; a code-drawn animated
layer sits on top of each — canvas/CSS only, NO video, inside the
phone-light asset budget. Several layers double as bonus-kudoken
triggers (see "Kudoken — the winner earns, and bonuses rain").

- **Mauna Kea** — clouds drifting below the summit; occasionally
  the mystery drone crosses the sky (high, small, slow — reads as
  sky traffic, never an attack). *Bonus trigger: the crossing can
  drop kudokens.*
- **Kilauea** — lava cracks pulse with the glow, embers rise,
  heat shimmer over the floor, the lava lake occasionally bubbles.
- **FlashTown** — pond ripples, taro leaves swaying, the waterfall
  sparkles, cats wander the pavilion deck.
- **Rooster Island** — roosters strut and peck in the background
  and SCATTER when a heavy hit lands (*bonus trigger*); the 'io
  (Hawaiian hawk) circles overhead.
- **Space Factory** — welding sparks, a conveyor hauling bot
  parts, warning lights sweeping, a crane arm swinging overhead.
- **Eden Nova** — a background RAVE at the treeline: fire
  spinners, a DJ under the tarp, the party crowd bouncing — and
  the whole rave ERUPTS on a K.O. (*bonus trigger: the crowd
  throws kudokens*).
- **Rainbow Falls** — the falls streak down, mist rises, and the
  rainbow swells and fades with the spray.
- **Kona Pier** — waves lap the pilings, boats bob, a distant
  outrigger passes, sun glitter on the water.
- **Maku'u Farmers Market** — people drift between the stalls,
  canopy flags flutter, dust hangs in the light.
- **Hilo Bay** — slow rollers come in, Coconut Island palms sway,
  and a rain band sweeps across the bay and passes.
- **Waikoloa** — lagoon water shimmers, the waterfall feature
  flows, torches flicker, dolphins arc in the lagoon.

## The tourist funnel — DECIDED (closed 2026-10-21)

Jessie's ruling, in his words: **"the 11 places are the funnel.
No other places will be made now."**

The 11 stages ARE the funnel: the game points at real Big Island
places — and the real businesses and people in them — and kudoken
flows along the same path. The alternative reading — reusing the
five retired fictional stages (racetrack, robot lounge, kitchen,
robot gym, arena ring) AS the funnel — is REJECTED, in the same
ruling that keeps those stages retired. No new places get built
for the funnel. This item is CLOSED.

## Style laws (Jessie's rulings, 2026-10-20)

- **BRIGHT, SATURATED, bold cartoon colors that pop off a phone.**
  "Lets not get too watercolor-y about shit." Soft painterly /
  watercolor drift is a defect, not a style. (Some Oct-20 stage
  paintings trend painterly and may need a saturation grade pass.)
- **COMBAT READ: the art must read as HEAVY COMBAT, BRUCE LEE
  STYLE** — coiled Jeet Kune Do energy, bladed stances, cocked
  fists, dust kicking up, impact in the body language. Posed
  standees fail the bar: "You would NEVER guess it was heavy combat
  Bruce li style."

## The engine art contract

What a fighter needs to be buildable — and all that it needs:
**one hero pose + one attack pose + one cutout per fighter.**
That is the documented art set for all 19. Signature-move effects
(the mist cone, the shockwave, the beam, the water, the coin) are
**code-drawn in the build, not separate art assets**, and movement /
reaction animation is the engine working the sprites. No plan may
list per-signature paintings or idle/walk/KO pose sets as missing
art — they are not part of the contract.

Art status against the contract: complete for all 19 fighters
(robots redraw-v1 + Ipo redraw-v4, humans humans-art — attack poses
rendered 10/10 on 2026-10-20, aliens aliens-art). Ryan's and Jeff's
attack art was re-rendered prop-free the same night under the prop
rule above.

Open minor art notes (known flags, not blockers): Erv's attack
cutout carries a faint soft halo where the mist fades; ShockBot's
attack render keeps a teal speed-swoosh at his feet. (Two more
flags live with their fighters: Tank's extrapolated lower body
and Mantis's sickle-reading blades, both in Character canon.)

**Correction pass — queued art (from the 2026-10-20/21 rulings):**
- accessory-free heroes + attacks for Tank, ShockBot, and Erv
  (the accessories rule);
- TRUE heroes for Ryan (the fisherman — his current hero still
  wears the invented tactical rig) and Jeff (the gardener);
- Nonna's attack re-rendered to the CHEST BEAM (the flaming
  meatball retires);
- Ryan's attack re-rendered to the fishing-pole signature
  (the cast-only art retires).
When the pass lands, the size chart re-renders off the corrected
art.

## Live game state (read this before describing the game)

The live build, **v3.3 at brobots.space/fighter.html, is a
PRE-CANON build.** It still runs the old sprites — human-grandma
Nonna, unclothed Ipo, tailed Monkey Jockey — and predates the canon
lock (the Bull Bot cut, the sheet-true redraws, the random stage
pool). The locked canon lands with the **v4 integration**, which
has NOT been given its go yet. Never describe the live build as if
it already matches this canon.

**Canonical live URL: brobots.space/fighter.html.** The controls
council docs write it as brobots.space/fighter — that shorthand
is not the live path.

## Poster status

**There is NO approved final poster.**
- v1 (composite lineup of approved art): rejected — a class photo,
  fighters not in the same place.
- v2 (single painted brawl): the concept worked; the painting has
  three named defects — Gavin/Jeff/4Waze fused into one figure,
  Monkey Jockey given a human face, Tank's face behind the title
  line.
- v3 (Jessie's concept — 4Waze vs Tank duel, corners, crowd):
  painted scene generations were refused by the image pipeline
  FOUR times in total (full cast ×2, reduced 8-principal, focused
  2-fighter duel). A cutout composite was built and Jessie REJECTED
  it as amateur clip art ("Its not a carnival"). A final repair run
  on v2's painting failed: the edit pass regenerated the whole
  canvas, un-fused the trio but erased seven other fighters.
- **The poster chapter is CLOSED by Jessie's call** ("Last run then
  we get back to building"). Jessie's standing direction for any
  future poster: ONE original focused painting (the 4Waze vs Tank
  duel), heavy-combat Bruce Lee read. It does not exist yet, and no
  plan may assume it can simply be generated — see the refusals.

## Logo — LOCKED (the Northstar)

**THE LOGO IS LOCKED.** Jessie, 2026-10-21 ~01:36 HST, verbatim:
"ok lock that in permanent thats our logo. We can expand on it if
we need but thats the Northstar."

The logo is the hand-recreated title treatment **BROBOTS vs
HUMANS vs ALIENS**: Anton lettering — chrome BROBOTS, gold-orange
HUMANS, acid-green ALIENS gradients with gloss and bevel on the
faces, white "vs" marks, and a hard down-left Marvel-style block
shadow — on transparency, 3562×298. Canonical file:
`logo/LOGO-FINAL-brobots-vs-humans-vs-aliens.png` (working copy
in `~/workspace/your_files/brobots-fighter/logo-final/`). Its
source is the build script `build_logo.py`, filed beside it —
expansions and tweaks re-render from the script, but the locked
render is the Northstar reference and does not change without
Jessie's word.

History, all superseded by the lock: the three v1 directions
(arcade stack, badge, speed slant) REJECTED by Jessie
(2026-10-21 — "the logo sucks bad"); the nested-heads candidates
built under his follow-up brief (a robot head inside a human
head inside an alien head — a hierarchy of creation, the island
understated); and the photo-extraction cut from the trailer
frame, which Jessie rejected — the volcano stayed fused through
the lettering and the cut was soft. The mark began as the
trailer's own title card: Jessie ruled "this is our logo" on
that frame, then ordered it recreated manually, exactly — same
gradients, same colors, same lettering — hand-built clean. The
recreation is what is locked above.

## Fighter uniqueness — six layers (Jessie's design, 2026-10-21)

Jessie's question: "how are we going to ensure uniqueness between
players?" Every fighter is built from a data sheet where every
layer differs:

1. **BODY** — height / reach / health / walk-speed / jump-arc from
   the LOCKED SIZE CHART (Tank huge = long reach, heavy, slow;
   Monkey Jockey tiny = fastest, lightest; Erv small; Ipo tall).
   The chart IS the balance skeleton.
2. **NORMAL MOVES** — distinct strike range / speed / recovery per
   fighter. Same verbs (move, strike, block, jump, super),
   different numbers and shapes (Mantis blades = longest strike;
   Ipo's bounce = a unique dive angle).
3. **SUPER** — already unique per fighter: 19 different supers.
4. **ONE PASSIVE** each, derived from canon identity only — small
   rule-bends (the pattern: Pilot's drone hovers as an extra
   aerial presence; ShockBot's strikes carry sound-wave chip;
   Erv leaves the ground slippery). The v4 build implements a
   proposed passive per fighter, **flagged in the build report
   for Jessie's red pen — proposals, not locks, until he marks
   them.**
5. **CPU BRAIN** profile per fighter (previous section) — even
   mirror matches against the CPU feel different.
6. **AUDIO character** per fighter (Tank's hits = car door,
   ShockBot's = mic feedback, Nonna's = servo + core hum).

**Anti-clone rule: beyond the basic verb set, no two fighters
share the same sheet numbers.** Faction body plans (toad / dog /
terminator / humans / aliens) guarantee silhouette uniqueness
on top.

## CPU brains — state machines with dials (Jessie's design, 2026-10-21)

Jessie's question: "each victory the purse gets bigger and the
opponents get harder — how are we going to program the opponents
how to fight and how good they are at it?" The answer built into
v4: every opponent is a **state machine** driven by a per-fighter
**brain profile** — a data-driven table of dials, tunable without
code changes:

- **reaction_ms** — the AI perceives the player's actions through
  a delay queue; lower = sharper reads.
- **aggression** — probability weight for attacking over waiting
  or positioning.
- **block_rate** — chance to block an incoming strike when able.
- **combo_depth** — hits chained off a landed opener (1 = poke
  only, 3 = full string).
- **mistake_rate** — chance of a panic whiff, bad jump, or dropped
  block: the human crack in the armor.
- **super discipline** — early ladder fires the one super wildly;
  late ladder saves it for a kill confirm or a whiff punish.
- **coin_greed** — how much it values center kudoken drops and
  bonus pickups: low ignores them, high dives and takes risks.

Personalities are dial settings, per canon character: Tank =
patient counter-puncher (low aggression, high block, brutal
punish); ShockBot = rangy taunter (distance, pokes, showboats);
Nonna = relentless pressure (high aggression, walks forward);
Erv = defensive keep-away; Ipo = bouncy rushdown (jump-ins, fast
strings). The rest extrapolate from their canon personalities.

**Difficulty curve = ladder position scaling the dials**
(reactions faster, blocks up, mistakes down, discipline and
greed smarter) — **NOT health sponges: health bars stay fair,
the brain gets sharper.** Final-boss Tank gets the top dial set
plus one boss privilege: he reads the player's super state and
baits it. CPU cost stays trivial — a decision tick every
~120–200ms per fighter.

## Signatures — one super per match (ruled 2026-10-21)

Jessie's ruling, in his words: **"I think everyone should get
one super move per match."** Each fighter's signature (per
the signature sheet) IS their super, and it fires **ONCE per
match** — a match is the whole bout across all its rounds; the
super does NOT refresh between rounds. No meter, no cooldown:
one shot, spent when used. **A whiffed super is still spent**
— gone for the match, which is the risk that prices the move.
The UI shows availability plainly: a super indicator by the
health bar, LIT until spent, dark after. This ruling resolves
design question 1 on the signature sheet (meter vs cooldown —
neither; it's one per match). Question 3 (a Tank boss-only
extra) is still open; question 2 (whiff punishability) is
answered in part — the whiff costs the super itself.

## Kudoken — the winner earns, and bonuses rain

**There is no gambling in this game.** Jessie's model: **only the
winner gets kudokens** — winning a fight earns a victory purse.
Nobody wagers, nobody stakes their own kudoken, there is no
robot-run book, and there are no betting pots. If a CPU-vs-CPU
FIGHT CARD exists, it is **free spectating only**, with no stakes.

**Winner takes everything (Jessie's ruling, 2026-10-21):
"Winner takes everything, even grabbed coins."** Every kudoken
claimed during a match — center-ground grabs, living-layer
bonus triggers, moment bonuses — accumulates into the **match
pot**, not into anyone's balance. At match end the **winner
takes the entire pot plus the victory purse; the loser receives
nothing** — coins you grabbed and then lost the fight over go
to the fighter who beat you. Grabbing is raising the stakes,
not banking. The pot shows on screen as a visible counter that
grows during the fight, and Dinny calls the swells from
ringside, so both players always know what the fight is worth.

The earn model rolls out in phases: a local/play balance first,
then real-kudoken earning later through the game's existing
earn path. **Purse amounts and tuning are TBD — Jessie's call.**
Do not invent numbers.

**Escalation structure (ruled 2026-10-21): winnings INCREASE
with each successive fight** — the deeper you go, the more a
win pays — **plus feat bonuses for quick bouts "and such"**
(other feat bonuses set at build tuning). The structure is
locked; the amounts are still TBD — Jessie's call.

Universe context (context only, not a game mechanic): this game's
earning plugs into kudoken's wider three-path distribution —
(1) earn via games (this fighter, Monkey Jockey, Fly Hawaiʻi
Island), (2) buy at the marketplace, (3) a free chunk for
onboarding businesses. All three paths feed wallets that spend
across Jessie's universe. This game is path 1's front door.

**Bonus kudoken:** on top of the purse, small kudoken rewards are
won frequently and at random during play — "bonus kudokens being
won all the time for random shit" (Jessie's words). Mechanics are
real; amounts are TBD, Jessie's call. Examples:
- stage-animation triggers — the mystery drone's crossing can drop
  kudokens at Mauna Kea; scattering roosters can drop them at
  Rooster Island; when the Eden Nova rave erupts on a K.O., the
  crowd throws kudokens;
- fight moments — first hit, a comeback, a perfect round;
- pure random island generosity — sometimes the crowd just throws
  some.

Design intent, in one line: **the island is abundant, not scarce —
bonuses make kudoken feel alive between purses.**

**Mid-fight center drops (Jessie's mechanic, 2026-10-21):
"what if in the middle of the fight random kudokens appear on
the ground directly between players and they have to fight to
get it."** Ruled into the v4 build: at random moments during a
bout, bonus kudokens appear ON THE GROUND AT CENTER STAGE,
directly between the two fighters, and the first fighter to
claim the spot takes them — into the match pot (see "Winner
takes everything" above: grabbed coins pay out only to the
match winner). A contested pickup both players can see coming
and fight over. Play-balance tuning (agent's
calls at build time, adjustable): first drop no earlier than
~8 seconds into a round, then every ~9–16 seconds, one active
drop at a time, none in a round's final 5 seconds; a drop is
claimed by STANDING on the spot briefly (~0.4s channel — a hit
knocks you off it and cancels the claim, which is what makes
it a fight); an unclaimed drop despawns after ~6 seconds.
A drop gleams so it reads on a phone, with a pickup animation
on claim, and Dinny calls both beats from ringside ("KUDOKEN
ON THE GROUND!" / the claim / the despawn). Center drops are
part of this same bonus system — same pool of play kudokens as
the drone, rooster, and rave triggers, not a separate currency.

**Holder benefit (Jessie's ruling, 2026-10-21): "we will give
random trips here to people who hold kudokens in their wallets"**
— kudoken holders get random trips to FlashTown, the real place,
given away as a holder benefit. Mechanics TBD at build time —
Jessie's design.

History, kept honest: an earlier betting design existed, was
planned last, and was **retired by Jessie's winner-earns ruling on
2026-10-20**. The legal-check gate that hung over real-kudoken
staking goes with it — a winner's prize is not wagering.
(Gabe's signature "Flip the Kudoken" is a character move with a
coin prop — it is not a gambling mechanic.)

## Consent — Jessie's record to keep

The roster are Jessie's people, included in the game **at his
direction**. Per-person consent confirmations are **Jessie's to
record here** — until a name is checked, its consent status is
"included at Jessie's direction, confirmation not yet recorded."

**Jessie's confirmation (2026-10-21), in his words: "It seems
good."** Recorded as his go on this checklist as it stands.

- [x] Ozone — Jessie himself
- [x] Ryan McKenzie
- [x] Rich "Chocolate Nuts"
- [x] Gavin Dawson
- [x] Jay (Jason Anderson)
- [x] Jeff Rhodes
- [x] 4Waze — Michael Ramirez, RIP (memorial spot — the
      confirmation here is a family/estate consideration, Jessie's
      call entirely)
- [x] Dia
- [x] Vidu
- [x] Gabe Rogers (Dirty Blakk)
- Shock G note: ShockBot is modeled on Shock G, a real, deceased
  artist. That likeness is inherited from Jessie's long-standing
  ShockBot character; recorded here so it is never invisible.

## Still open — Jessie's calls (as of 2026-10-21)

- **The signature sheet's design questions** — question 1
  (meter vs cooldown) RESOLVED 2026-10-21 by the one-super-
  per-match ruling (see "Signatures — one super per match");
  question 2 (whiff punishability) answered in part by the
  same ruling (a whiff spends the super); question 3 (a Tank
  boss-only extra) still open — answered "i dont know" in the
  2026-10-21 ruling burst.
- **Kudoken amounts** — purse and bonus numbers and the
  escalation steps. The structure is ruled (see the Kudoken
  section); the numbers are Jessie's call.
- **Sheet-09** — the missing character sheet (the file on disk
  is a download error page, not an image; its content is
  unknown). Needs a re-send from Jessie if he has it.
- **The v4 go** — the canon integration build has NOT been
  given its go. Open.

## The vault

The production repo is **github.com/ozone503-maker/brobots-fighter
and it is PRIVATE** — on purpose: it holds reference photos of real
people. Do not make it public, and do not describe it as
public-readable. The live game code lives in the separate
brobots-space-academy repo.

---

## ADDENDUM — 2026-10-21 morning: FACE LOCKS + SLOT/ENERGY DIRECTIVE

**Face-lock program (Jessie feeding true photos, one fighter at a time).** The FACE CARDS are the canonical identity anchors for all future generation:
- 4Waze: `facelock-v2/4waze-facecard-v2.png` (+ heroes A/B in same folder) — bald, bandana ON head, GREY salt-and-pepper chin goatee.
- Rich: `facelock-v3/` — the `v3t` files (tone-graded) are canonical. Rulings behind them: the close-up's low neck angle exaggerated his weight; build = v2 minus ~50 lbs (big, strong, athletic-heavy; boat + pier photos are the proportion truth); skin = deep dark brown. The whole `facelock-v2/` Rich set is SUPERSEDED (see rich-v2-superseded.md).
- Ryan: `facelock-v2/ryan-facecard.png` — wide pale-blue eyes, intensity in the eyes, no scowl.
- Gavin: `facelock-v2/gavin-facecard-v2.png` — beard grey concentrates at the CHIN, darker at the edges; hero B pants olive (`gavin-hero-v2-b.png`).
- Dia: `facelock-v2/dia-facecard.png` — her real mature face (the old hero was a glamorized stranger); tattoo on her RIGHT shoulder per her photo.
- Ozone: `facelock-v2/ozone-facecard-clean.png` (topknot). RULING: his in-game hero (long hair down) was already PERFECT — the long hair is a true look of his (3 long-hair-era photos in `sheets/` as features refs). Hero does not change.
- Gabe, Jeff, Vidu: confirmed great as-is by Jessie — no lock needed. Roster faces CLOSED.

**Slot-machine + energy directive (Jessie, 2026-10-21):** the game carries Las Vegas slot-machine aspects — bonuses, awards, bells and whistles — as the PRESENTATION of the winner-takes-all pot/bonus economy (still NO wagering, ever). Every fighter carries a visible ENERGY theme/signature running through art, video, and play ("energy is currency" as literal design). A 19-signature sheet + slot-layer spec will be drafted for Jessie's red pen before building.

## ADDENDUM — 2026-10-21 08:51: JAY (Jessie's words)
- **Outfit lock: Jay ALWAYS wears a white t-shirt and shorts.** (His current hero art predates this ruling — outfit correction pass owed.)
- **Fighting identity: DIRTY.** His signature super is **the knee to the face** — "or anything dirty." Jay's whole kit reads underhanded: cheap shots, shortcuts, no honor code.
- Place note: Jessie said "Jay from California" in this ruling; the roster record says Jay (Jason Anderson) is "J from Seattle." Unresolved — Jessie's to confirm; do not silently change either.


---

# SIGNATURE MOVES SHEET

SIGNATURE MOVES — BROBOTS vs HUMANS vs ALIENS
DRAFT v1 — for Jessie's red pen. Nothing here is final until he marks it.

Every fighter gets ONE signature — the move that's theirs alone.
The one the crowd waits for. The one that could only belong to them.

STYLE LAW FOR THE ART: every signature's ART follows the
heavy-combat Bruce Lee read (coiled, bladed, impact in the body
language) even when the mechanic itself is utility. Ozone's shout
is drawn as a charge-up coil, not a statue yelling. The one
deliberate exception: the Mystery Drone Pilot's stillness — his
deadpan calm IS the flex while the drone does the violence.

————————————————————

ROBOTS

IPO — THE POUNCE
She launches full-length across the screen, all that height and freshness
landing at once. A rushing grab that covers ground nobody expects her to cover.

ERV — FACE JUICE
He sprays Thorny Toad Face Juice point-blank. It does not moisturize.
A cone of green mist that staggers you and eats your guard while you wipe your eyes.

MONKEY JOCKEY — SLICK TRACK
Drops a banana peel and an oil slick behind him at racing speed.
Step in it and you slide — right into the follow-up he's already winding up.

SHOCKBOT — SONIC CHECK
A blast off the vintage mic, pure rhythm as a weapon.
A sound wave that pushes you back and resets the tempo of the whole fight.
RANGED: the wave does the traveling, not him — sound fired from the mic, from across the screen.

NONNA — THE CORE OPENS [RULED 2026-10-21: CHEST BEAM CONFIRMED]
The treasure chest in her chest flares red and fires.
One devastating beam, no expression change. She was making spaghetti. You interrupted.
[RESOLVED: Jessie ruled chest beam. The flaming-meatball attack art is retired; beam re-render queued.]

BUFF BRO BOT — BRO SLAM
A leaping double-fist slam that lands like a dropped engine block.
The shockwave travels along the ground — jump it or eat it.

TANK — HYPE ENGINE
The final boss grabs the mic and works the crowd into a frenzy.
Then he slams it down and cracks the ground — a physical shockwave you feel in your boots, and the louder it gets, the harder he swings.
MELEE, not sonic: the mic is a hammer, not a speaker. Sound attacks are ShockBot's lane, not his.

————————————————————

HUMANS

OZONE — ENERGY IS CURRENCY
A barefoot rallying shout to the island itself.
No damage — it charges him. Every second he holds it, he gets faster and stronger.
His motto, and his victory shout: GALACTIVISM.

RYAN "NINJANEER" — (name: Jessie's call)
Ryan is a great fisherman — that's the fighter (Jessie's words).
[RULED 2026-10-21: the signature is NOT the cast. When it fires, he pulls
out the fishing pole and beats you with it. The pole exists only for this
move — his one special-move item. He does not finesse you. He beats you
with the pole like you owe it money.]

RICH "CHOCOLATE NUTS" — RIVER SHOULDERS
He grins, drops his head, and the river runs through him.
A charging shoulder tackle that does not stop for blocks. You move or you move.

GAVIN "THE GENERAL" — CALLED STRIKE
He points. The formation he called a second ago lands.
A delayed strike from off-screen — he fights one move ahead of you, always.

JAY — EASY DOES IT
That smile never moves. Neither do his feet, until yours do.
A counter: whatever you threw comes back at you, smoother than you threw it.

JEFF RHODES — STRAIGHT LACE
Jeff is a gardener — he works earth with his hands, and he fights like it:
rooted, patient, nothing wasted. (No shears, no tools — Jessie's rule.
The gardener is in his stance, not in props.)
One clean, straight strike down the middle, driven from the ground up.
It doesn't hit the hardest — it just never misses its line. Chip damage, honest work.

4WAZE — THE GUARDIAN
His ink stands watch so he doesn't have to.
A spectral warden strikes beside him — a legacy hit, landed for everyone who came before.

DIA — SHE PLANNED THIS
The trap was set before the round started.
A hidden snare at her feet: cross it and her counter fires automatically. She checked the exits first too.

VIDU — EDEN CALLS
Barefoot on his own ground, he calls the land in.
A drone sweeps low out of the treeline while water rises under your feet — the island fights with him.
The drone is only the spotter: it marks you. The water and the land do the hitting.

DIRTY BLAKK — FLIP THE KUDOKEN
Gabe Rogers is an electrician — he works live current with those hands.
The giant coin goes up spinning with a crackle on it. Heads: it lands on you like a safe.
Tails: chaos — random havoc, could be worse for you, could be worse for him. He flips anyway.

————————————————————

ALIENS

MYSTERY DRONE PILOT — HANDS FREE
He doesn't move. He barely blinks.
The drone does a dive-bomb run across the screen while he watches, hand on hip, mildly interested.
His drone is the weapon itself — it's the one that hits you. He just watches.
His stillness is deliberate (see the style law up top): the deadpan calm is the flex; the drone does the violence.

MANTIS — CROSSED BLADES
The duelist's signature: both forearm blades uncrossed at full speed.
A blinding dash-slash straight through you — she's already re-crossed them before you fall.

————————————————————

QUESTIONS FOR THE RED PEN

1. Do signatures cost meter (earn it by fighting, spend it on the big one)
   or run on a cooldown (free, but you wait between uses)?

2. Should a whiffed signature leave you wide open — high risk, high reward —
   or stay safe so people actually use them?

3. Tank is the final boss. Does he get his signature PLUS one boss-only extra,
   or does everyone stay equal?

Circle what you hate. The rest ships.
SIGNATURE MOVES — BROBOTS vs HUMANS vs ALIENS
DRAFT v1 — for Jessie's red pen. Nothing here is final until he marks it.

Every fighter gets ONE signature — the move that's theirs alone.
The one the crowd waits for. The one that could only belong to them.

STYLE LAW FOR THE ART: every signature's ART follows the
heavy-combat Bruce Lee read (coiled, bladed, impact in the body
language) even when the mechanic itself is utility. Ozone's shout
is drawn as a charge-up coil, not a statue yelling. The one
deliberate exception: the Mystery Drone Pilot's stillness — his
deadpan calm IS the flex while the drone does the violence.

————————————————————

ROBOTS

IPO — THE POUNCE
She launches full-length across the screen, all that height and freshness
landing at once. A rushing grab that covers ground nobody expects her to cover.

ERV — FACE JUICE
He sprays Thorny Toad Face Juice point-blank. It does not moisturize.
A cone of green mist that staggers you and eats your guard while you wipe your eyes.

MONKEY JOCKEY — SLICK TRACK
Drops a banana peel and an oil slick behind him at racing speed.
Step in it and you slide — right into the follow-up he's already winding up.

SHOCKBOT — SONIC CHECK
A blast off the vintage mic, pure rhythm as a weapon.
A sound wave that pushes you back and resets the tempo of the whole fight.
RANGED: the wave does the traveling, not him — sound fired from the mic, from across the screen.

NONNA — THE CORE OPENS [RULED 2026-10-21: CHEST BEAM CONFIRMED]
The treasure chest in her chest flares red and fires.
One devastating beam, no expression change. She was making spaghetti. You interrupted.
[RESOLVED: Jessie ruled chest beam. The flaming-meatball attack art is retired; beam re-render queued.]

BUFF BRO BOT — BRO SLAM
A leaping double-fist slam that lands like a dropped engine block.
The shockwave travels along the ground — jump it or eat it.

TANK — HYPE ENGINE
The final boss grabs the mic and works the crowd into a frenzy.
Then he slams it down and cracks the ground — a physical shockwave you feel in your boots, and the louder it gets, the harder he swings.
MELEE, not sonic: the mic is a hammer, not a speaker. Sound attacks are ShockBot's lane, not his.

————————————————————

HUMANS

OZONE — ENERGY IS CURRENCY
A barefoot rallying shout to the island itself.
No damage — it charges him. Every second he holds it, he gets faster and stronger.
His motto, and his victory shout: GALACTIVISM.

RYAN "NINJANEER" — (name: Jessie's call)
Ryan is a great fisherman — that's the fighter (Jessie's words).
[RULED 2026-10-21: the signature is NOT the cast. When it fires, he pulls
out the fishing pole and beats you with it. The pole exists only for this
move — his one special-move item. He does not finesse you. He beats you
with the pole like you owe it money.]

RICH "CHOCOLATE NUTS" — RIVER SHOULDERS
He grins, drops his head, and the river runs through him.
A charging shoulder tackle that does not stop for blocks. You move or you move.

GAVIN "THE GENERAL" — CALLED STRIKE
He points. The formation he called a second ago lands.
A delayed strike from off-screen — he fights one move ahead of you, always.

JAY — EASY DOES IT
That smile never moves. Neither do his feet, until yours do.
A counter: whatever you threw comes back at you, smoother than you threw it.

JEFF RHODES — STRAIGHT LACE
Jeff is a gardener — he works earth with his hands, and he fights like it:
rooted, patient, nothing wasted. (No shears, no tools — Jessie's rule.
The gardener is in his stance, not in props.)
One clean, straight strike down the middle, driven from the ground up.
It doesn't hit the hardest — it just never misses its line. Chip damage, honest work.

4WAZE — THE GUARDIAN
His ink stands watch so he doesn't have to.
A spectral warden strikes beside him — a legacy hit, landed for everyone who came before.

DIA — SHE PLANNED THIS
The trap was set before the round started.
A hidden snare at her feet: cross it and her counter fires automatically. She checked the exits first too.

VIDU — EDEN CALLS
Barefoot on his own ground, he calls the land in.
A drone sweeps low out of the treeline while water rises under your feet — the island fights with him.
The drone is only the spotter: it marks you. The water and the land do the hitting.

DIRTY BLAKK — FLIP THE KUDOKEN
Gabe Rogers is an electrician — he works live current with those hands.
The giant coin goes up spinning with a crackle on it. Heads: it lands on you like a safe.
Tails: chaos — random havoc, could be worse for you, could be worse for him. He flips anyway.

————————————————————

ALIENS

MYSTERY DRONE PILOT — HANDS FREE
He doesn't move. He barely blinks.
The drone does a dive-bomb run across the screen while he watches, hand on hip, mildly interested.
His drone is the weapon itself — it's the one that hits you. He just watches.
His stillness is deliberate (see the style law up top): the deadpan calm is the flex; the drone does the violence.

MANTIS — CROSSED BLADES
The duelist's signature: both forearm blades uncrossed at full speed.
A blinding dash-slash straight through you — she's already re-crossed them before you fall.

————————————————————

QUESTIONS FOR THE RED PEN

1. Do signatures cost meter (earn it by fighting, spend it on the big one)
   or run on a cooldown (free, but you wait between uses)?

2. Should a whiffed signature leave you wide open — high risk, high reward —
   or stay safe so people actually use them?

3. Tank is the final boss. Does he get his signature PLUS one boss-only extra,
   or does everyone stay equal?

Circle what you hate. The rest ships.

## PACKET AMENDMENT (2026-10-21 — read before any further drafting)
- 4Waze's epithet is "The Ghost Rider" (he was a biker). "Da Guardian" is rejected and banned.
- NEW HARD RULE: never invent titles, epithets, or nicknames for the real people in this game. If canon gives none, use the name alone.
