# THE BOOTH — Dinny + STATIC

The announcer booth in BROBOTSvsHUMANSvsALIENS v4 is TWO parts.
Neither character speaks for the other.

## Dinny — the ring card guy (MUTE)

Canon (Jessie, 2026-10-21): **Dinny doesn't talk.** No voice, no
dialogue, no speech bubbles, ever. He is a coqui frog — Erv's
cousin, NOT a brobot — in a **pink suit + tie (costume lock, every
appearance)**, and he is the game's **ring card guy**: "like the
ref almost but there is no ref." He PRESENTS — rounds, FIGHT!,
K.O.!, the winner, the stakes — he makes no calls and never
interferes.

- His headline job is the **pot card**: `POT: {N}`, the live match
  pot, held more or less constantly ringside (booth bug,
  bottom-left, portrait `fighter-v4-assets/ui/dinny.webp`). The
  card flips when the pot changes; at 50+ it goes oversized and
  he visibly strains under it. Event cards (ROUND / FIGHT! /
  K.O.! / KUDOKEN! / +{AMT} / GONE! / {MOVE}! / WHIFFED! /
  {NAME} WINS / TAKES {TOTAL}) flip in OVER the pot card, then
  flip back to it between beats. Between matches he flashes the
  **MOON TEA** sponsor card — he is Moon Tea's spokesperson
  (Thorny Toad botanical face spray, Fruity Puppy store) and the
  branding is printed on the cards themselves; he never speaks
  the plug. A ~10% wrong-card gag (Moon Tea first, then the right
  card) is his visual humor, plus flips and wobbles.
- Card copy is data-driven: `dinny-cards.js` beside the game
  (`window.DINNY_CARDS`). Red-pen sheet: `DINNY-CARDS.md`.
  Priority: K.O./winner/takes > super > drops/pot > round/sponsor.
  Queue max 2, card life ~2.6s. The HUD pot counter stays for
  readability; Dinny's card is the in-world presentation of the
  same number and they are kept in sync exactly.

## STATIC — The Voice (CAST by Jessie, 2026-10-21 — FINAL LOCK)

A battered vintage brass-and-bakelite tabletop radio on the booth
desk beside Dinny: speaker-grille mouth, tuner-dial eye, antenna
that waves with excitement, ON AIR sign lit while a line plays.
Drawn code-side as a small radio bug; besides that he is a
voice-only presence. Dinny holds the cards; Static never speaks
for the cards, and Dinny never gets dialogue.

**Voice:** a 1940s **Hawaiian** radio **baseball** announcer
(Jessie corrected an earlier steer: baseball, not boxing). The
vintage broadcast register — golden-age cadence, gravelly
sponsor-patter warmth, "bottom of the 9th" stakes language — and
his natural spoken register is **Hawaiʻi Pidgin**: his mother
tongue, NOT seasoning. Real pidgin grammar and vocabulary
throughout every line (da kine constructions, "eh", "brah",
"shoots" — 1940s island pidgin, warm not caricature), thickening
naturally at peak excitement (supers, K.O.s, big pot swings).
Between beats: warm folksy scene-painting (volcano light, crowd,
weather over the bay). Big plays: home-run-call crescendo. Pot
growth: pennant-race stretch call. Signal crackle (—kzzzt—) is
his excitement, not a fault (the game adds a tiny WebAudio noise
crackle under spike lines). He has favorites and grudges, never
breaks kayfabe, and believes Dinny is the strong, silent
professional holding the broadcast together. **Sponsor patter:**
old-time radio sponsor reads redirected to in-universe sponsors
only — kudokens, Moon Tea, Fruity Puppy — worked into roughly
1 in 4 live lines, never over a K.O. call.

**Casting flag (for Jessie): stock TTS voices will NOT carry the
pidgin accent** — the shipped config uses the best-available warm
male en-US voice (rate 0.98, pitch 0.95) and the captions carry
the register in text. A cloned real local voice is the finishing
upgrade for the audio; future work, not a blocker.

## How The Voice works (as built)

- **Event stream:** round_start, fight_start, first_hit,
  combo_milestone (3+ hit string), drop_spawn (Dinny's card beat
  only), drop_claim, pot_milestone (10/25/50), super_spent,
  super_whiffed, low_health (crossing 25% HP, once per fighter
  per match), ko, match_end (winner + purse + pot).
- **Stingers** (ROUND {n}, FIGHT!, K.O.!) are served instantly
  from a local bank and spoken via TTS — they never wait on the
  network.
- **Live lines:** organic beats POST a compact context
  `{event, p1, p2, hp1, hp2, pot, round, extra}` to
  `COMMENTARY_ENDPOINT` (default `/api/commentary`, implemented
  in `api/commentary.js` in the site repo — Vercel AI Gateway
  pattern like `api/chat.js`/`api/tutor.js`, model env-driven
  via `COMMENTARY_MODEL`, max_tokens ~70). The returned
  one-sentence line is spoken via TTS and shown as a broadcast
  **caption** (captions always render — also the fallback when
  audio is off/unavailable).
- **Discipline:** 6–8s cooldown between live lines, max 1
  request in flight, 2.5s abort timeout, in-memory cache keyed by
  event + context bucket. On ANY failure — including the endpoint
  being absent (404 disables the live tier silently) — a local
  fallback line fires, written in Static's pidgin register so a
  network failure never breaks character. The game never stalls
  or errors visibly because of commentary. Only game state is
  sent — no user data.
- **Persona file:** `announcer-profile.js` beside the game
  (`window.ANNOUNCER_PROFILE` — name STATIC, TTS prefs, and the
  full styleNotes persona paragraph) is the ONE place Jessie
  red-pens the voice; it rides along with each live-line request
  and also assembles the endpoint's system prompt (with hard
  rules: one sentence, name the fighters, no profanity beyond
  mild island slang, never mention being an AI).
- **Mute:** C key toggles commentary (also shown in the pause
  overlay); M toggles all sound. If `speechSynthesis` is missing,
  captions only.
- **Sponsor pool:** baked into `announcer-profile.js` as
  `sponsors` (mirroring `announcer/SPONSOR-BOOK.md` — roster,
  weights, draft reads). HOUSE at full weight (Fruity Puppy,
  Moon Tea with a standing boost, Thorny Toad Face Juice, Desert
  Squirt, Lava-Guava Bomb Balm, Kudoken, BROBOTS, FlashTown,
  Biorama), FARM & NEIGHBORS and IN-UNIVERSE SPOTS at medium
  weight (Rooster Island, Eden Nova, Tropical Ts, Punahele Plant
  Market / I Ship My Plants, Metal Dick's Robot Lounge,
  GOONDOCKS Bistro), and FRIENDS & CLIENTS at weight ZERO with
  `enabled: false` (ReBella Botanicals, Rhodes Herbs, Cassidy
  Silva Insurance — real clients; Jessie confirms before
  voicing). The game picks a weighted sponsor on ~1 in 4 eligible
  live lines (never K.O./super beats) and passes the name to
  `/api/commentary`, which validates it against its own mirrored
  allowlist and instructs the model to name that entry verbatim —
  no invented sponsors, ever.
