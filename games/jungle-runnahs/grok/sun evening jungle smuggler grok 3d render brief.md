# Jungle Smuggler: turn Muse's pictures into 3D

Grok, this is the fun part. Muse is painting every character, goon, ghost jacker, truck and the Mantis ship as a clean still on white (the list is in muse/sun afternoon jungle smuggler muse list.md). You take each one and bring it to life as a 3D model the game can drive around Eden Roc.

Every .glb you drop in the right spot shows up in the game on the next load. No code needed, it swaps out the stand-in all by itself.

## What to make and where it goes

One .glb per picture, binary glTF with textures packed inside, named exactly like this so the game finds it.

### The crew (rigged, T-pose, so they can walk and fight later)
Each one stands in their own yard by the driveway, and later gets out of the car to throw hands.

| Muse picture | File |
| --- | --- |
| Jessie | models/crew/jessie.glb |
| Ryan | models/crew/ryan.glb |
| Ipo | models/crew/ipo.glb |
| Erv | models/crew/erv.glb |
| Vidu | models/crew/vidu.glb |
| Dirty Blakk | models/crew/dirtyblakk.glb |
| Jeff | models/crew/jeff.glb |
| Dia | models/crew/dia.glb |
| Maxwell Edison | models/crew/maxwell.glb |
| ShockBot | models/crew/shockbot.glb |
| Tank | models/crew/tank.glb |
| Buff Bro | models/crew/buffbro.glb |
| Mystery Drone Pilot | models/crew/pilot.glb |
| Monkey Jockey | models/crew/monkey.glb |
| Fonk | models/crew/fonk.glb |
| Gavin | models/crew/gavin.glb |
| Rich | models/crew/rich.glb |
| Mantis | models/crew/mantis.glb |
| 4Waze | models/crew/4waze.glb |
| Jay | models/crew/jay.glb |
| Spaghetti Nonna | models/crew/nonna.glb |
| Dave | models/crew/dave.glb |
| Skippy | models/crew/skippy.glb |
| Dinny | models/crew/dinny.glb |

### Goons and ghost jackers (rigged, T-pose)
The three goons, in the order Muse lists them: models/goons/goon1.glb, goon2.glb, goon3.glb.
The three ghost jackers, in Muse's order: models/ghosts/ghost1.glb, ghost2.glb, ghost3.glb.

### The six base vehicles (white paint, the game recolors them per character)
| Muse picture | File |
| --- | --- |
| beater pickup | models/vehicles/pickup.glb |
| open Jeep | models/vehicles/jeep.glb |
| delivery van | models/vehicles/van.glb |
| flatbed | models/vehicles/flatbed.glb |
| ATV | models/vehicles/atv.glb |
| armored truck | models/vehicles/armored.glb |

### The Mantis ship
models/props/mantis-ship.glb. They land in Mantis's yard on Road 26 and in the forest behind it.

## How they sit in the world
- Real-world meters, feet on the ground at y = 0, facing +Z (toward the camera in a front view). The game rescales anything that's off, but this keeps them looking right next to each other.
- Rough sizes: people about 1.8 m tall, Tank and Buff Bro bigger, Fonk small, the pickup about 5.3 m long nose to tailgate, the armored truck longer and taller, the ATV about 2 m.
- Keep each one light enough for a phone: aim under about 5 MB and 30k triangles per file, with textures at 1024 or 2048.
- Vehicles stay white so the game can paint them each character's color. Wheels as separate meshes if you can, so they can spin.

## When you're done
Drop the files into ozone503-maker/dirty-fruit at those paths. Then each one is live in the game, and on flyhawaii.space/dirty-fruit after the next copy over.

Go wild with the personality. These are Jessie's people.
