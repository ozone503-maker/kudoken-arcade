# DINNY — SIGN CARD SHEET

**DRAFT — nothing here locks until Jessie's red pen approves it.**

Canon (Jessie, 2026-10-21): **Dinny doesn't talk.** He is a mute
announcer — a coqui frog in a pink suit, Erv's cousin, not a brobot —
who holds up sign cards ringside, silent-film style. No voice, no
dialogue, no speech bubbles anywhere in the game. He is the
**ring card guy** — "like the ref almost but there is no ref": he
presents rounds, K.O.s, the winner, and the stakes, and makes no
calls. His headline job between beats is the **pot card**
(`POT: {POT}`, the live match pot, flipping the moment it grows,
oversized and straining at 50+); event cards flip in over it and
back. Between matches he flashes the Moon Tea card. His humor is
physical: card flips, wobbles, an oversized pot card he strains
under when the pot hits 50+, and an occasional wrong-card gag
where he flashes the Moon Tea card first, then flips to the right
one. Moon Tea branding is printed on the cards' borders — he is
Moon Tea's spokesperson (Thorny Toad product, botanical face
spray, sold in the Fruity Puppy store) and he never speaks the plug.

The live copy lives in `dinny-cards.js` (same folder as the game
on the site) as `window.DINNY_CARDS`. This sheet mirrors it for
the red pen. Placeholders: `{N}` round number, `{NAME}` fighter,
`{POT}` pot total, `{AMT}` drop value, `{MOVE}` super name,
`{TOTAL}` purse + pot.

| Card | When it appears | Text |
|---|---|---|
| card_round | Round start | `ROUND {N}` |
| card_fight | Fight call | `FIGHT!` |
| card_ko | Knockout | `K.O.!` |
| card_drop | Center drop spawns | `KUDOKEN!` |
| card_claim | Drop claimed (claimer name shown small) | `+{AMT}` |
| card_gone | Drop despawns unclaimed | `GONE!` |
| card_pot | Pot milestones 10 / 25 / 50 | `POT: {POT}` |
| card_super | A fighter spends their one super | `{MOVE}!` |
| card_super_whiff | A spent super hits nothing | `WHIFFED!` |
| card_winner | Match end | `{NAME} WINS` |
| card_takes | Match end, winner's haul | `TAKES {TOTAL}` |
| card_moontea | Match intro, between rounds, wrong-card gag | `MOON TEA` |

Priority: K.O. / winner / takes cards outrank supers, which
outrank drops and pot, which outrank round and sponsor cards.
Cards show ~2.6 seconds, queue max 2.
