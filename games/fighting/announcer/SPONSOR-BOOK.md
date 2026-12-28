# STATIC'S SPONSOR BOOK
### The official pool for the Voice's sponsor reads — DRAFT for Jessie's red pen

Static reads sponsors the way the old ballgame announcers did — a smooth,
gravelly aside in the middle of the broadcast, never over a K.O. call. All
sponsors are IN-UNIVERSE (Jessie's own world). The pool below is baked into
his persona config; the example reads are written in his register (1940s
island baseball + Hawaiʻi pidgin) as STARTING DRAFTS — nothing here locks
without Jessie's red pen.

Reference voice cut: `announcer/static-demo-radio-v1.mp3`.

---

## HOUSE (Jessie's own brands)

- **Fruity Puppy Skin Nutrition** — *"cream from Hawaii"* — fresh
  biological skincare, made at FlashTown. (Billing is Jessie's
  canonical wording, 2026-10-21.)
  Read: *"Folks, between innings, do your face one favor — Fruity Puppy
  Skin Nutrition, cream from Hawaii. Fresh from da farm, straight to
  your skin. How about that!"*
- **Moon Tea** — Thorny Toad's botanical face spray (Dinny's line — Dinny
  holds the card, Static says the words).
  Read: *"Moon Tea, by Thorny Toad. One spray, an' da whole night get
  cooler. Dinny ovah there holding da card — he no talk, but da boy can
  sell."*
- **Thorny Toad Face Juice** — Erv's product; Erv doesn't moisturize, he sprays.
  Read: *"Thorny Toad Face Juice — Erv's own. He no smile for nobody, but
  his skin? Impeccable."*
- **Desert Squirt** — Thorny Toad's Texas tangerine + prickly pear spray.
  Read: *"Desert Squirt — Texas tangerine, prickly pear, an' jus' enough
  bite fo' remind you da desert stay watching."*
- **Lava-Guava Bomb Balm** — *"the jungle defunkolator"* (canonical
  billing; fruitypuppy.com/lava-guava).
  Read: *"Lava-Guava Bomb Balm, da jungle defunkolator! Even da volcano
  funk gotta tap out sometime, friends."*
- **Kudoken** — the unofficial token of GALACTIVISM. The pot he's calling
  is paid in it.
  Read: *"Tonight's pot is brought to you by Kudoken — da unofficial token
  of Galactivism. Energy is currency, folks."*
- **Fruity Puppy Outlet Mall** — the Fruity Puppy outlet mall; the
  exchange where creative work finds its customers. (Named billing,
  Jessie's wording, 2026-10-21.)
  Read: *"Fruity Puppy Outlet Mall — where da creative work finds its
  customers, friends. Window-shop all you like, da robots no mind."*
- **Monkey Jockey rescue dog racing** — a named venture in its own
  right (Jessie, 2026-10-21): the rescue-dog racing game, Monkey
  Jockey style.
  Read: *"Monkey Jockey rescue dog racing — da fastest rescue dogs in
  da islands, an' every one of 'em a champion. Dat monkey can ride!"*
- **BROBOTS Space Factory** — Jessie's web-design + AI-agent studio
  (brobots.space). (Billing is Jessie's canonical wording, 2026-10-21.)
  Read: *"BROBOTS Space Factory — let da robots do da work, keep da
  energy human. Somebody write dat down, dat's poetry."*
- **FlashTown** — the farm and sanctuary on the Big Island where all of
  this lives. "Narnia is real and it's called FlashTown."
  Read: *"From beautiful FlashTown, where da taro grow an' da robots
  train — you listening to a classic tonight, neighbors."*
- **Biorama** — *"Digital Homesteading"* — sovereign personal
  micro-sites; the bowl is the product. (Tagline is Jessie's canonical
  wording, 2026-10-21.)
  Read: *"Biorama — Digital Homesteading. Your own little bowl on da
  internet, an' nobody can evict you from your own pond. I like dat."*

## FARM & NEIGHBORS (the Eden Roc coop)

- **Rooster Island** — Ryan McKenzie's farm; home of Erv; citrus, ice
  cream bean trees, and a LOT of roosters.
  Read: *"Rooster Island — where da roosters wake up before da sun even
  t'ink about it. Erv's hometown, an' dey proud of da boy. Mostly."*
- **Eden Nova** — Vidu's stilt-house farm (ice cream bean, breadfruit,
  banana, avocado); the stage with the background rave.
  Read: *"Eden Nova — da trees so good, da crowd start dancing before da
  fight even pau. Watch da treeline, folks."*
- **Tropical Ts** — Eden Roc neighbor grower in the coop.
  Read: *"Tropical Ts — Eden Roc grown, island approved."*
- **Punahele Plant Market / I Ship My Plants** — the neighborhood plant
  coop at FlashTown; plants from all over Eden Roc.
  Read: *"Da Punahele Plant Market — da whole neighborhood's plants, one
  market. I Ship My Plants — dey ship 'em like dey mean 'em."*

## FRIENDS & CLIENTS ⚠️ CONFIRM BEFORE VOICING

These are REAL client businesses. They go in the pool, but **Jessie
confirms before any of them is voiced in shipped copy** — no reads go
live for a client's business on a draft's say-so.

- **ReBella Botanicals** — Rich "Chocolate Nuts" Rebella's botanicals.
  Read (draft): *"ReBella Botanicals — Rich's own label. Da man fights
  like a river an' grows like one too."*
- **Rhodes Herbs** — Jeff Rhodes' herbal wellness farm, Beaverton.
  Read (draft): *"Rhodes Herbs — Straight Lace's garden. Honest plants,
  honest work, no shortcuts. Jus' like da man."*
- **Cassidy Silva Insurance** — Hilo insurance agent, licensed in six states.
  Read (draft): *"Cassidy Silva Insurance, right here in Hilo — somebody
  gotta insure all dis beautiful chaos, friends."*

## IN-UNIVERSE SPOTS (the world's hangouts)

- **Metal Dick's Robot Lounge** — where Tank performs; the robot lounge
  of the BROBOTS world.
  Read: *"After da fights, everybody drift down to Metal Dick's Robot
  Lounge — Tank's on da mic, an' da boy does NOT miss."*
- **GOONDOCKS Bistro** — Astoria, Oregon; where the "Save The Dogs"
  story opens.
  Read: *"GOONDOCKS Bistro, up Astoria side — where one alien learned
  da hard way: you no touch our dogs. Good eats, too."*

---

## HOW STATIC USES THE BOOK (config notes)
- Pool lives in `announcer-profile.js` as his `sponsors` array — name,
  short line, example read. Jessie edits there; the game follows.
- Rotation: ~1 sponsor aside per 4 live lines, weighted to HOUSE first,
  then FARM & NEIGHBORS and IN-UNIVERSE SPOTS; FRIENDS & CLIENTS weighted
  ZERO until Jessie flips them on (see the confirm flag above).
- Moon Tea gets a standing boost — Dinny is its spokesperson and he's
  sitting right there holding the cards.
- No sponsor read over a K.O. call, a super call, or the winner's card.
