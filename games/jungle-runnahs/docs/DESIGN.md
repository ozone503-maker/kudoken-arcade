# Jungle Smuggler: game design

## In Jessie's words (Dec 27, 2026)

> all the roads need to look like this.
>
> lots of abandoned cars too.
>
> but the driveways will be important bcuz each on is a gateway
>
> so the game as its evolving will be several of our characters operating different grow operations and processing facilities and selling goods of questionable ownership. each character will have their own car and plot of land and operation. and everyone is always buying or selling something. and its usually fruity puppy or thorny toad ingredients bcuz the demand is so high we have to process them.
> but also everyone has random jungle junk they buy and sell.
> ok so lets say I need papayas. there will be like 3 places in my neighborhood that will have them for sale for different prices. so I have to leave FlashTown in our jungle truck and make deals with neighbors/crew/characters etc same people, and drive around making money brokering and delivering goods. Including fruit and random jungle stuff. the money involved in kudokens. Also the other characters are driving around the neighborhood in their cars trying to smash me up and steal all my stuff so I have to run back to the safe house and stash my kudokens sometimes but keep enough to buy stuff as new specials are always popping up in the neighborhood facebook group.
> like someone is selling fish so we go buy it and hold onto it until someone needs to buy it or something like that. top down views, front view, 2 side views, and a rear view. also you can pick up other characters who tell you they know a guy who has something. It will be like a drug dealer game but with fighting and the agents competing against each other will be very spy vs spy and allies only for temporary style. honor among thieves.

## What that means for the build

- **World:** Eden Roc roads built from his own roadside photos: mowed grass shoulder with dirt ruts, ginger, uluhe and ohia walls, power lines, lots of abandoned cars. Every driveway is a gateway with an id (W.GATES, G-001 and up) that leads onto someone's plot.
- **Crew:** the 15 in the roster below. Each has a car, a plot of land behind a driveway, a safe house, and an operation (a grow or a processing facility).
- **Goods:** fruit (papaya, mountain apple, avocado, rambutan, lilikoi and more), Fruity Puppy ingredients, Thorny Toad ingredients, and random jungle junk (fish, parts, tools and so on). Demand for Fruity Puppy and Thorny Toad ingredients is always high.
- **Money:** Kudokens (KDU), play money. Carry some to buy, stash the rest at your safe house so it can't be stolen.
- **Markets:** the same good is for sale at 2 or 3 places in the neighborhood at different prices. Buy low, hold, deliver or resell high. Brokering and delivery both pay.
- **The feed:** a neighborhood Facebook-group style feed keeps posting new specials ("selling fish, today only") and wants ("need papayas").
- **Rivals:** the other crew drive around in their own cars, try to ram you and steal your cargo and the KDU you carry. Alliances are temporary. Spy vs spy, honor among thieves.
- **Riders:** pick up other characters on the road; they tell you they know a guy who has something, which opens a deal.
- **Cameras:** top down, front, left side, right side, rear (plus the current chase and hood).

## Build plan, in playable slices

1. **Trade loop:** crew plots behind driveways, goods with prices that differ by place, buy and sell at gates, carried KDU vs stashed KDU, a cargo hold with several goods.
2. **The feed:** neighborhood group posts that spawn specials and wants on a timer.
3. **Cameras:** front, left, right and rear added to the camera cycle.
4. **Rivals:** crew cars that drive the roads, chase you when you carry cargo or KDU, and steal on a hard hit.
5. **Riders:** characters to pick up who point you at a deal.
6. **Operations:** each character's grow or processing turning raw goods into Fruity Puppy and Thorny Toad products over time.

## More in Jessie's words (Dec 27, 2026)

> ok so listen. inside the original repo we used yesterday is all the fighting mechanics and character renders in 3D.
> so the game play is this, if the other characters run into with their cars you have to get out and fight them for your stuff. if you lose you lose it all and maybe you car. Lol. but thus will also be like Pac-Man where you just want to avoid the random ghosts patrolling Eden Roc looking to jack people.

## What that adds

- **Rams turn into fights:** when a rival crew car hits you, you get out and fight them on foot for your stuff, using the fight mechanics and 3D crew from the fighting game. Lose and you lose your cargo and the KDU you carry, maybe your truck. Win and you keep it, maybe take some of theirs.
- **Ghosts:** random jackers patrol Eden Roc like Pac-Man ghosts. Mostly you want to stay out of their way.
- The rivals slice (4) becomes: rival cars and ghost jackers on the roads, a ram starts a fight, the fight decides who keeps what.

## The roster (Dec 27, 2026)

> ok the characters will be Jessie, ryan, Vidu, Dirty Blakk, Jeff, Shockbot, Tank, Dia,  Buffbot bro, Erv, Ipo, Mystery Drone Pilot, Monkey Jockey, and Fonk.

And Maxwell Edison stays in ("put him in!!!"). Fifteen players, each with a car, a plot behind a driveway, a safe house and an operation:

Jessie, Ryan, Vidu, Dirty Blakk, Jeff, ShockBot, Tank, Dia, Buff Bro, Erv, Ipo, Mystery Drone Pilot, Monkey Jockey, Fonk, Maxwell Edison.

## Pop the trunk (Dec 27, 2026)

> then we need a "pop the trunk" feature to see what inventory people have. each potential item needs a small index card.
> the value of things go up and down though.

- **Pop the trunk:** open your own trunk any time, and another player's trunk when you meet, deal or win a fight, to see what they carry.
- **Index cards:** every item in the game has a small card: picture, name, what it is, and its price in KDU right now.
- **Moving prices:** values go up and down over time and from place to place, so the same papaya is cheap one hour and dear the next.

## Where the fight and the 3D crew come from

- **Fight code and rigged 3D:** ozone503-maker/brobots-space-academy, branch fight3d-v1, folder fight3d/ (three.js fighter: combat state machine, moves, CPU, input) plus fighter-art/ryan3d/ryan.glb (rigged 3D Ryan) and fighter-art/rig/ frame sets for Jessie (ozone), Ryan, Jeff, Ipo, Erv, Tank, ShockBot, Buff Bro and Monkey Jockey. Read only; that repo's main auto-deploys brobots.space and is never touched.
- **The rest of the crew art:** ozone503-maker/brobots-fighter, branch fight3d-v1, sheets/ frame sets for Dia, Dirty Blakk, Vidu, Maxwell, Mystery Drone Pilot (pilot) and the others. Fonk has no fighter art yet.
- Copies go into dirty-fruit; nothing is pushed back to either fighter repo.

## Slice plan (updated)

1. **Trade loop:** 15 crew plots behind driveways, goods with moving prices that differ by place, buy and sell at gates, carried vs stashed KDU, pop the trunk with item index cards.
2. **The feed:** neighborhood group posts that spawn specials and wants.
3. **Cameras:** front, left, right and rear added to the cycle.
4. **Rivals and ghosts:** crew cars and Pac-Man style ghost jackers on the roads; a ram starts an on-foot fight using the fighter code; lose and you lose your cargo, carried KDU, maybe your truck.
5. **Riders:** characters to pick up who know a guy.
6. **Operations:** each grow or processing op turns raw goods into Fruity Puppy and Thorny Toad products over time.

## Road bosses (Dec 27, 2026)

> you know what? theres 26 roads in eden roc lets put a crew character on each road. In the middle and depending on if we are on good terms with that person their road is either friendly or unfriendly for travel. like if its friendly theres no impediments amd we cruise fast to our destination. If it's unfriendly we might get confronted and either taxed or beat up and robbed depending how many guy we have and how many they have.  but you have to pay you goons to protect you on the so you can fit them into your car or truck depending on which character you pick.

- **One boss per road:** a crew character stands in the middle of each road they run.
- **Standing:** good terms make their road friendly: no impediments, cruise fast. Bad terms make it unfriendly: you may get stopped and either taxed, or beaten and robbed, depending on how many goons you have against how many they have.
- **Goons:** you pay goons to ride with you for protection. How many fit depends on the car or truck of the character you pick (bosses.js CARS seats).
- **The map:** the 26 roads are Eden Roc's numbered side roads (see the roster section below and bosses.js).

Slice plan addition: **Road bosses** comes after the rivals slice: boss on the road, standing per boss, friendly cruise vs stop and tax or rob, goons you hire and seat by car.

## The whole roster on the numbered roads (Dec 27, 2026)

> lets fill the road with other homies. gavin rich mantis 4waze who am I missing?

> Jason and Jay are the same people. yeah put Dave and Skippy in there. Put the entire roster in there please. See how close we get.

> Vidu in on 3 and me Erv Ryan and Ipo are all on 17.

> Ryan acrually lives across the street at Rooster Island. They grow the ice cream beans.  Irv maks thorny toad and always needs ingredients.

> Ipo makes Fruity Puppy next door to Flashtown where Jessie lives.
> money Jockey lives on the end of 16 and fixes cars and trades for new tires.

> theres a lot of pot holes in eden roc.

> Mantis lives at 26 and the mantis space ships are in his yard and the forest behind him.

- **24 players:** Jessie, Ryan, Ipo, Erv, Vidu, Dirty Blakk, Jeff, Dia, Maxwell Edison, ShockBot, Tank, Buff Bro, Mystery Drone Pilot, Monkey Jockey, Fonk, Gavin, Rich, Mantis, 4Waze, Jay, Spaghetti Nonna, Dave, Skippy, Dinny.
- **Road numbers:** Eden Roc's side roads are Road 1 to Road 26 (bosses.js ROAD_NUMBERS). Road 2 Nene, 8 Ahi and 11 Painui match real listings and the association; Road 17 Punahele matches FlashTown; the rest follow the order. Road 1 as Maile Street is inferred.
- **Road 17 (Punahele):** FlashTown (Jessie), Ipo's Fruity Puppy kitchen next door, Rooster Island across the street (Ryan, grows ice cream beans), Erv's Thorny Toad works (always needs Thorny Toad ingredients, pays extra for them).
- **Road 3 (Akala):** Vidu. **Road 16 (Alapua):** Monkey Jockey's garage at the end: patches tires and trades for new ones. **Road 26 (Punawai):** Mantis, with Mantis spaceships in his yard and the forest behind (shapes stand in until there's ship art).
- **Potholes:** a lot more on every road, paved ones included. Hard hits wear your tires; under 40% the truck slows and Ipo sends you to Monkey Jockey.
- **Bosses:** one per road (bosses.js ROAD_BOSS), Jessie and Dirty Blakk run a second road each.

## Properties, vehicles and the group (Dec 27, 2026)

> so the roster all needs a purpose for their property thats relevant and then a particular vehicle. we can use the same vehicles for a lot of characters and just change the colors.

> because this all needs to link with the rest of our cannon so you've done a great job.
> Fonk sells Lava Guava Bomb Balm, Dia tells fortunes and give you good deals, and tells you who is secretly against you bcz you dont know if the road turns red until you get close to the house unless Dia gives you some tips. some of the other people we can fill in as we identify needs.
> but like mystery drone pilots property will link to his game. same with Monkey Jockey. Vidu is where you can get your car painted. Jeff makes tinctures and always needs fruit.

> yes keeping the cannon in mind. some of the other characters can just sell fruit if we cant get them jobs

> and the deals pop up randomly in the eden roc fb group like "I have a generator for sale first come first serve" and you habe to get there before other characters who you can see on your map. This might involve fighting.

> and then whatever you buy you keep and you can always sell to Dinny. so like here's an example. one person says in the fb group "i need to buy lilikoi i pay 5lb" well on the map 3 places pop up with different prices of lilikoi.

> and the random stuff for sale will make it cool.

**Properties (trade.js OPS):**
- Jessie: FlashTown fruit farm and safe house (stash). Ryan: Rooster Island across Road 17, ice cream beans. Ipo: Fruity Puppy kitchen next door, buys the cream's ingredients, sells jars. Erv: Thorny Toad works, always needs Thorny Toad ingredients and pays extra.
- Monkey Jockey: lives on Road 18 (his track is Road 17) and his property links out to the Monkey Jockey game. Mystery Drone Pilot: drone delivery and trunk spying; his property links out to his game (address still to come). Mantis: spaceship yard on Road 26.
- Fonk: Lava Guava Bomb Balm. Dia: fortunes and good deals (her prices run cheaper); her cards give real market tips today, and once road standing is in she tells you which houses are secretly against you, since a road only shows red when you get close. Vidu: paint shop for your truck. Jeff: tinctures on Road 19, always needs fruit.
- Dave and Skippy: fishing. Dinny: general store, buys anything as the fallback, at a low price, and fronts Moon Tea. Rich: botanicals and oils. Spaghetti Nonna: kitchen, buys fruit, sells plates. Tank: armored transport, rents goons. ShockBot: tires on the corner of Road 16, plus his music studio, buys junk speakers. Buff Bro: gym, fruit protein, and tires on Road 5.
- Gavin, Jay, 4Waze, Dirty Blakk and Maxwell sell fruit until they get jobs.

**Vehicles (bosses.js VEHICLES, CARS):** six bases, recolored per person: beater pickup, open Jeep, box van, flatbed, ATV or scooter, armored truck. Dave and Skippy pull trailers.

**The Eden Roc group:** posts pop up at random.
- For sale, first come first serve: random Puna junk from neighbors (generators, catchment tanks, chickens, roosters, coolers of fish, surfboards, ATV parts, lava rock, ohia logs, a boat with no motor and more) or a crew special. One or two crew race you for it on the real roads; you see them on your map. First there gets it. If you're both there, you have a few seconds to buy before they grab it, and once fighting is in, arriving together means a fight.
- Wanted, like "I need lilikoi, I pay 5 a lb": three places that sell it light up on your map with their prices, so you buy low and deliver for the margin.
- Raw goods go by the pound, made goods and junk by the piece. Whatever you buy stays in your trunk until you sell it.

## Tires and damage (Dec 27, 2026)

> and theres a tire meter if you drive on potholes or shitty roads so you have to get tires. Let's have Shockbot selling tires on the corner of 16 instead of monkey jockey. Put money Jockey on 18 even though his track is 17. Put Jeff on 19. buff bot bro can sell tires on 5 too. each car will have a damage rating. 💔  when you get down to one you need a replacement but all the tires will go bad at different rates.

- **Tire meter:** four tires, four hearts each, each wearing at its own rate. Potholes, gravel and driving off the road chew them up; paved roads are easier. At one heart a tire needs replacing and the truck slows; a flat slows it hard.
- **Car damage:** five hearts, knocked off by hard hits. Body work at the tire shops.
- **Tire shops:** ShockBot on the corner of Road 16 and Buff Bro on Road 5. Swap any one tire for a new one, or put on a tire you bought and carried.
- **Moves:** Monkey Jockey to Road 18, Jeff to Road 19, ShockBot to the corner of Road 16, Buff Bro to Road 5. Road bosses follow where people live (bosses.js).

## Dialog (Dec 27, 2026)

> no we man we need a SHITLOAD of dialog.

- data/dialog.js holds the bank: every character has a voice (heavy pidgin for Dave, Skippy and Jay; medium local for Ryan, Ipo and the neighbors; no pidgin for Rich from Oregon; grumpy Erv; smug Dinny; villain Nonna; Fonk, the robots, the aliens, Dia, Monkey Jockey, goons and ghost jackers) plus their own lines.
- Moments: friendly and unfriendly greetings, buying, selling, lowballing, walking away, road tax, threats, fight taunts, wins and losses, rams, rider tips, goon chatter, ghost jackers, and group posts.
- Live now: greetings when you open a deal, a line when you buy or sell, and the openers on group posts. Tax, fight, ram, rider and ghost lines come in with those slices.
- Grok keeps it growing with grok/sun afternoon jungle smuggler grok dialog brief.md.

## More jobs and links (Dec 27, 2026, his words)

> flyhawaii.space

Mystery Drone Pilot's property links to Fly Hawaii.

> Jay can fix cars. 4waze fixes motorcycles but we never use em. Dirty Blakk sells cannabis. Maxwell Edison hmmmm

> Dinny sells power stuff too. it will be an extention of his store in fishhawaii.space game. that game will launch from Skippy and Dave's properties too.

> Grok does all the renders of Muses images.

## Where it plays

> we dont have a home for it yet so lets put it on one of the flyhawaii.space pages. make it /dirty-fruit

It plays at flyhawaii.space/dirty-fruit. dirty-fruit stays the source: after changes here, run `sh scripts/copy-to-flyhawaii.sh /path/to/flyhawaii` and push flyhawaii master, which deploys.

## Phone test fixes (Dec 27, 2026, his words)

> it wont stay in second gear. We dont need gears. just gas and map. The map button overlays the whole grid on the phone. If you haven't noticed eden roc is gridded out like a ladder. we dont have mailboxes in the jungle. we do have boulders on the side kf the road and abandon cars. the whole game looks like Atari. the car looks like shit and it goes toooo slow. no action. It's slower than a covered wagon and looks like a computer game.

> Since the car doesn't move we can replace it with actual photography

> and there's no pther characters anywhere

> like we can have realistic overhead photos of all other traffic on the roads. Like a child's rug with toy cars

- No gears: gas, brake, reverse and steering only. Faster pickup and top speed; the chase view widens with speed.
- The map is a panel over the top of the screen, the road stays in view, roads drawn bold with Roads 1 to 26 numbered on the ladder.
- No mailboxes. Basalt boulders on the shoulders, twice the abandoned cars.
- His truck in the chase view is a real photo from behind (a 1983 Jeep J-10, CC0, lettering painted out).
- Nine crew trucks drive the real roads with name tags, plus the ones racing to a group post. They show as real truck photos from the side you see them. Bumping one hurts the truck.
- Crew stand at their gates, bigger, with name tags.
- Overhead toy-car photos: no free top-down truck photos found yet, so the six overhead shots are on the Muse list.

## The phone feels the road (Dec 28, 2026, his words)

> the roads are bumpy and so the phone needs to respond.

- The phone vibrates as you drive: a quick ticking on cinder gravel, dirt and jungle that speeds up with you, a thump on every pothole and heave, a hard jolt when you land, and a long double hit when you crash or a crew truck rams you. Smooth paved roads stay quiet unless they break up.
- The camera and the photo truck kick by the same amount.
- Vibration works in Chrome on Android. iPhone browsers don't allow it.

## Wild dogs and the thumb map (Dec 28, 2026, his words)

> and theres wild dogs running all over

> its medium confusing but getting better. There needs to be a large map overlay accessible w you thumb near the gas.

- Packs of 2 to 5 loose dogs hang around the road shoulders all over Eden Roc, real dog photos cut out and recolored into different coats. A pack up ahead sometimes breaks across the road in front of you, one dog after another. They scatter out of your way; cut it close and you lose speed, the phone buzzes and Ipo yells about it.
- A MAP button sits right on top of the GAS pad. Tap it to open the big Eden Roc map over the top of the screen and tap again to close, or hold it and let go to close. The small map from the round minimap still works.

## The five games and the movie feel (Dec 28, 2026, his words)

> all of them. but also this should play like a movie with lots of punch ins like a modern GTA at least one video for each person's base location and then a bunch of action shorts.
> bjt first see about the implementations. The goal of this game is to highlight the characters and location for our universe and to put kufokens into people's wallets.

- Smuggler's Run: when you carry Kudoken or goods, every minute or two a crew truck comes after your load (red ring on the maps). If they ram you they take about a third of the Kudoken on you and a couple of items. Lose them by getting 300 m clear and you earn 25 KDU. Stash at FlashTown and nobody chases you.
- GTA 1 and 2: VIEW: TOY CARS, straight down, north up, pulling higher the faster you go.
- Crazy Taxi: a big green arrow floats over the truck pointing at your job or the deal you put on the map, flashing when you're close.
- Drug Wars: market news every couple of minutes. One item booms (paid about double everywhere) or crashes (sold for less than half) for about two minutes.
- Pac-Man: four jackers in dark trucks, red, pink, blue and orange, patrol Eden Roc. They take turns scattering and hunting, each cutting you off its own way (straight at you, ahead of you, from the side, and one that backs off up close). They only hunt you when you're carrying. Caught, you lose more than half the Kudoken on you and half your trunk.
- Movie: art/video/base/<crew id>.mp4 plays the first time you pull up to that character's place each session, and art/video/action/<moment>-1.mp4 (up to -3) plays on chases, rams, jacks, ghosts, races, big deals, the stash, wrecks, dogs and market news. Until a video is there, the game does its own camera punch-in with letterbox bars, slow motion and a title card.
- Kudoken stay in-game money in the game itself.


## Top-down over the real aerial photos (Dec 28)

Jessie picked option 1: the game is drawn straight down over the free 2021 aerial photos of Eden Roc, GTA 2 style, with the truck and all traffic as overhead pictures. The 3D camera views are gone; the dash, wheel and GAS, BRAKE and REV pads stay. His words on the photos: "we dont need to be invasive. We are building an augmented reality." No Maxar, no sharpening, the cloud over FlashTown stays.

- Every crew member's truck starts parked at their own place and heads out from there on their own time, visits another crew member, a stand or somewhere down the road, then goes home and parks again.
- Running into a crew truck, or a jacker catching you while you're carrying, means you both get out and fight for your stuff. PUNCH on the right, hold BLOCK on the left. They wind up before they swing (red !): block it, or hit them during the wind-up for a counter. Win and they leave KDU in the dirt. Lose and you lose it all: the KDU on you, the trunk and the load, and about a third of the time the truck too (you're dropped back at FlashTown with a beat-up truck). The stash at FlashTown is always safe.
- Video slots for the fight: art/video/action/fight-1.mp4, fight-win-1.mp4, fight-lose-1.mp4.
