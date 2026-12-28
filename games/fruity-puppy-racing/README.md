# Fruity Puppy Racing

A 3D kart racing game for phones, set on the Big Island of Hawaii, starring the characters from Fruity Puppy and Monkey Jockey.

## Base game

Cloned from Calex Cart, from the AI-Kids-Games repo by msoyaph, MIT license (see LICENSE-CALEX). Calex Cart is an original 3D kart racer for browser on computers, tablets, and phones: drift, boost, and glide, 20 bright tracks in 5 cups, items, Grand Prix, Versus, balloon Battle, Coin Rush, Time Trial with ghosts, and a driving school. Its karts, racers, tracks, and scenery are procedural low-poly geometry made in code, and it ships as one self-contained HTML file.

This repo reskins that source: physics, AI, and track geometry are kept, and racers, cups, track names, karts, and paints are changed to Fruity Puppy / Big Island versions.

## Build

```
cd game
npm ci
npm run build
```

Output is `game/dist/index.html`, a single file, about 1.25 MB. Play it sideways on a phone.

## Current build

`builds/fruity-puppy-racing-mid-v11.html` is the current playable build.

Drivers (11), each with a unique persona-matched kart:
- ShockBot — Shock Cruiser
- Nonna — Nonna Chrome
- Ipo — Puppy Zoomster
- Erv — Erv Sprayer
- Mystery Drone Pilot — Pilot Drone
- Monkey Jockey — MJ Racecar
- Dinny — Dinny Pink
- Fonk — Fonk Funk, a fire sprite from Lava-Guava Bomb Balm
- Tank — Tank Treads
- Ruch — DE Rig
- Metal Dick — Metal Lounge

Cups: FlashTown Cup, Kilauea Cup, Island Sky Cup, Big Island Legends Cup, Mauna Kea Cup.
Tracks include Kona Pier, Kona Town Rally, Fruity Puppy Lab, Kilauea Canyon Run, Kilauea Summit, Makuu Market Fair, Lava Ruins, Mauna Kea Pass, and more.

ShockBot's look carries a black mustache, Hawaiian shirt, leopard-print hat, sunglasses, headphones, and turquoise necklace.

## Art

`art/` holds new-bot character and kart art, 7 of 9 drivers so far: Monkey Jockey, Nonna, Fonk, Dinny, Mystery Drone Pilot, Ipo, ShockBot. Still missing: Erv and Tank.

`docs/new-bot-briefing.md` is the briefing for the art bot, including the gameplay camera angle: a third-person chase camera behind the kart, slightly above, looking down the track.

## Status

Private repo, nothing live. Builds are local single files for phone playtesting.
