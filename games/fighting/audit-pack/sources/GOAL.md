# BROBOTSvsHUMANSvsALIENS — the battle for Big Island

Goal ID: goal_78d9a76d14e8
Goal slug: brobotsvshumansvsaliens-the-battle-for-big-island

## Description
A Street Fighter 2-style phone-first fighting game starring his own brand characters, now titled 'BROBOTSvsHUMANSvsALIENS — the battle for Big Island' with robots, real humans, and aliens fighting over the island. Jessie locked the roster and canon — Nonna is the chrome rogue Terminator, the Mystery Drone Pilot is the blue alien, Advocate Bot is the reserve, Dinny the pink-suited Coqui frog is the announcer (ruled 2026-10-21 — not a fighter) — and filed real reference photos for all ten humans; the winner of a fight earns kudokens, and bonus kudokens are won frequently for random in-play moments — no gambling, ever (the old betting design was retired by Jessie's ruling, 2026-10-20).

## Roster clarification

Advocate Bot and Dinny are named alongside the roster above for context — **neither holds a roster spot.** Advocate Bot is a reserve candidate; Dinny's role is RULED (2026-10-21): he is the announcer, the ringside voice — not a fighter, not slot 20. The roster is 19 fighters, and slot 20 stays open by Jessie's ruling ("someone will come up"). Full canon: `~/workspace/your_files/brobots-fighter/canon/CANON.md`.

## v4 build notes

- **Phone asset budget:** the v4 build loads 19 fighters, 11 stages, and animated living layers in a phone browser — art ships as external WebP files with per-match lazy loading (only the two fighters in the match + the drawn stage load), never one giant embedded page.
- **Signature FX are code-drawn** in the build (mist cones, shockwaves, beams, water), not separate art assets. The art contract per fighter is hero + attack + cutout — complete for all 19.
- **Background animation (living layers)** is part of the v4 build: all 11 stages get their approved code-drawn living layer — the full per-stage slate lives in CANON.md, section "BACKGROUND ANIMATION — the living layers (approved 2026-10-20)". Several layers double as bonus-kudoken triggers (drone crossing, rooster scatter, Eden Nova rave eruption).

## Kudoken earn model (Jessie's ruling, 2026-10-20)

- **No gambling.** No wagering, no stakes, no robot-run book, no betting pots. Any CPU-vs-CPU FIGHT CARD is free spectating only.
- **The winner earns kudoken** — a victory purse for winning a fight. Local/play balance first; real-kudoken earning later through the game's existing earn path. **Amounts and tuning are TBD — Jessie's call.** Escalation structure (ruled 2026-10-21): **winnings increase with each successive fight**, plus feat bonuses for quick bouts "and such" (other feats set at build tuning); the numbers are still TBD.
- **Bonus kudoken** are won frequently and at random during play, on top of the purse: stage-animation triggers (the mystery drone's crossing can drop kudokens at Mauna Kea; scattering roosters can drop them at Rooster Island; the Eden Nova rave erupts on a K.O. and the crowd throws kudokens), fight moments (first hit, comeback, perfect round), and pure random island generosity (the crowd just throws some). Mechanics are real; amounts TBD — Jessie's call. Design intent: **the island is abundant, not scarce — bonuses make kudoken feel alive between purses.**
- History: an earlier betting design existed, was planned last, and was retired by Jessie's winner-earns ruling on 2026-10-20. The legal-check gate goes with it — winner prizes aren't wagering.
