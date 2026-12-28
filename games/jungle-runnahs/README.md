# Jungle Smuggler: Eden Roc

FlashTown truck, real volcano roads of Eden Roc on the Big Island. Haul Fruity Puppy jars and fresh fruit through ohia and hapuu fern jungle, over cinder lanes, lava heaves and potholes. Drive smooth or the jars break.

Built on the Night Driver skeleton (ozone503-maker/night-driver): same title screen layout, SMOOTH and mode pills, wallet pill, crew line, thumb on top steering wheel, REV, BRAKE, GAS and SHIFT pads, 5 speed gearbox with auto shift and clean shift bonus. Ipo rides along in the crew line slot where Ruch sits in Night Driver.

Game loop: load 12 jars at FlashTown on Punahele Street, pick up fruit at an Eden Roc stand, and run each load either to a crew safe house or out to town. Town runs hand off at the top of South Kopua Road, the road out of Eden Roc toward Mountain View: one stop for the Post Office, one for the Saturday market at Hilo Coffee Mill. Every lap a different crew member gets a drop. Payouts in KDU. Hard bumps crack jars and bruise fruit.

## Crew and safe houses

24 players, each with a car, a house behind their driveway and an operation (trade.js OPS). Houses sit on Eden Roc's numbered roads (bosses.js ROAD_NUMBERS):

- Road 17 Punahele: Jessie (FlashTown farm), Ipo (Fruity Puppy kitchen, next door), Ryan (Rooster Island, across the street, ice cream beans), Erv (Thorny Toad works)
- Road 1 Maile: Tank · 2 Nene: Dave · 3 Akala: Vidu · 4 Moano: Skippy · 5 Amakihi: Buff Bro (gym, tires) · 7 Kolea: Dinny · 8 Ahi: Maxwell Edison
- 9 Maliekai: Spaghetti Nonna · 11 Painui: Dia · 12 Alani: Gavin · 14 Kaimana: Rich · 16 Alapua corner: ShockBot (tires, music studio)
- 18 Ohelo: Monkey Jockey (his track is Road 17) · 19 Naia: Jeff · 20 Mahina: 4Waze · 21 Pilo: Fonk · 22 Ahiukau: Jay · 23 Kopaa: Mystery Drone Pilot
- 24 Wailele: Dirty Blakk · 26 Punawai: Mantis, with his spaceships in the yard and the forest behind
- Fonk has no art yet and shows his initial.

Safe houses are game spots on real streets, not anyone's real address. Art in art/crew/ (512 px webp cut from the brobots-fighter cutouts; Maxwell from his stance frame, Ryan and Jeff from the redraw-v5 cutouts, the Drone Pilot and Mantis from aliens-art, Gavin, Rich, Jay and 4Waze from humans-art; Dave, Skippy and Dinny from fish-hawaii).

## Trading

Every crew driveway, every fruit stand and 22 neighbor gates (yellow dots on the map) trade. Stop at one and tap DEAL. Each good is sold at several places and bought at several others, for different prices, and prices drift up and down over time; buying pushes a place's price up, selling pushes it down. Money is Kudokens (KDU): you carry some, and you can stash the rest at FlashTown. POP THE TRUNK shows what you carry and every item's index card with today's street price. Trunk holds 30. Goods and prices: trade.js. Screens: tradeui.js.

Views: CHASE (default), HOOD, TOP. Bright daylight by default; the RAIN button turns on Puna rain and wet roads. Minimap top right, tap it for the full map. The map is Eden Roc and its edges only.

## World data

- Roads: real roads from OpenStreetMap (Eden Roc lanes, Ohia Ave, Palainui Ave, Kahikopele St, South Kopua Rd, Volcano Rd HI 11 on the northwest edge), pulled Dec 25 2026, clipped to Eden Roc. Roads © OpenStreetMap contributors, ODbL. Pikake St and Volcano Rd have no joining lane inside the map in the OSM data.
- Elevation: SRTM 30 m grid (OpenTopoData), 16 x 15 points covering Eden Roc.
- Places: FlashTown (11-1827 Punahele St). The 6 fruit stands are game spots on real streets.
- About 680 post-and-pier homes with catchment tanks placed along the lanes, each with a mailbox at the lane, most with a fence by the driveway, half with an old pickup parked in the yard.

## Look

- Ground, road and bark photo textures from Poly Haven, CC0: leafy_grass (ground), asphalt_02 (paved roads), brick_gravel (cinder lanes and shoulders), bark_brown_02 (trunks, fences). 1k jpgs in art/tex.
- Sky lighting: Poly Haven rooitou_park HDRI (CC0), via the pmndrs drei-assets repo, art/sky_park_1k.hdr.
- Every road is built from Jessie's own Eden Roc photos (art/photo, see CREDITS.md): a mowed grass shoulder with dirt tire ruts, then walls of kahili ginger, uluhe and ohia from his shots, power poles and wires down one side, and abandoned cars half swallowed by the ginger along the shoulders.
- Every driveway is a gateway: a chain-link gate a few meters in, a clear dirt turn-in, and an id in W.GATES (G-001 and up, with the road name). Pulling up to a gate shows its id and fires a 'gateway' event; what each one opens is still to come.
- Yards hold real photo cutouts of old pickups, his boat on its trailer, his ATV and the Jeep. Your truck wears a real rusty paint panel and tailgate. Uluhe, hapuu, ginger and taro cutouts are free Commons photos.
- Loulu, lava rock and the mossy lava jungle floor are still the Rainforest Run art from Monkey Jockey (art/jungle).
- Big roads are paved asphalt; the Eden Roc lanes are dark basalt gravel (art/tex/gravel, a regrade of brick_gravel). Potholes you see are the same ones the truck drops into.
- Ohia, albizia, banana and yard grass are leaf cards drawn in code. Sun shadows follow the truck. The render scale drops step by step if a phone can't hold about 40 fps.

## Files

- index.html: page, HUD, title screen (the live scene shows behind the title)
- game.js: three.js scene, truck, cockpit, controls, jobs
- trade.js: goods, crew operations, trading spots, moving prices (no DOM)
- tradeui.js: DEAL panel, POP THE TRUNK, FlashTown stash, the Eden Roc group
- rivals.js: road graph and crew racing you to a deal
- bosses.js: Road 1 to 26 numbers, road bosses, vehicles
- models.js and models/: drop-in .glb models
- data/dialog.js: the dialog bank
- scripts/copy-to-flyhawaii.sh: copies the game into flyhawaii so it plays at flyhawaii.space/dirty-fruit
- grok/, muse/: briefs for Grok and Muse
- docs/DESIGN.md: the game design in Jessie's words and the slice plan
- world.js: roads, elevation, terrain, jungle placement, truck physics (no DOM, runs in Node for tests)
- data.js: packed road and elevation data
- three.js 0.160.0 loads from jsdelivr

Keyboard: arrows or WASD, Space brakes, R reverse, E and Q shift, C view, M map, T back to road.

## Crew status board

- Claude Dec 25 2026: first build on the Night Driver skeleton with the real Eden Roc world. Tested headless (pedals, wheel, gearbox, cameras, map, deliveries), not yet on a phone GPU.
- Claude Dec 25 2026, later: crew roster with safe houses, map cut to Eden Roc, town drop-offs moved to the top of South Kopua Road. Tested headless (every stop reachable by road, full job loop through all six crew), not yet on a phone GPU.
- [ ] Jessie phone playtest verdict
