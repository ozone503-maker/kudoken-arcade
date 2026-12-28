# BIG ASS CLIFF JUMPAH: scoring makeover

**Put your response in the jump-hawaii repo**, in the `audits/` folder, one file per bot, named day and time first, then the game, then you. Like: `audits/sat morning jumpah scoring makeover grok.md`.

We want full makeovers, not patches.

Jessie wants a whole new scoring system. Not tweaks, not patches: a full makeover. Tear it down and rebuild it if that's what it takes. His words: "ok we need to have the other bots suggest complete scoring overhaul. even if that means rebuilding the entire shit."

The game is live at www.jumphawaii.space. Repo: ozone503-maker/jump-hawaii. It's a phone game where you run off a Big Island cliff into a freshwater pool, do tricks in the air, and five judges score you.

## What Jessie wants scoring to reward (his words)

- "a clean landing is most important. a clean jump is important. height and distance are importsnt. tricks are importsnt. doing different sticks is important."
- "a scoring based jump system where you execute as many moves as you can and try to still land without belly flopping."
- "half done flip is the worst. that's neck breaker. Not a cannonball. only a tucked knees to the chest is a cannonball. everything in the radius between 30° and 30° is a dud. Inside the 30 is a safe zone but lowish score. Anything inside the 15° head or feet is a great landing."
- "because the body is supposed to be executing a certain amount of potential turns and so the skills in landing safely head or feet within 30°"
- "flips score high if you land them but you have to time them correctly"
- "your move needs to be done in time to hit the water."
- "like 4 moves per fall? linked together as combos? because rapid pushing isnt realistic."
- "3 moves usually, 4 if youre a crazy person who really got a great leap."
- "the goal is not to break your back"

## Where it fell apart tonight

- He landed a clean double back flip and got 5.8 a judge. It should have been about 9.9.
- A rival (Vidu) fell off the cliff, did a flip, landed it and got high scores. "omg out judges are idiots."
- Good jumps scored low, all night. "our judges scoring is still so random and not reflective of good scoring."
- The Dive button locked out every other move once pressed. "once I click dive i cant do anything else."
- Landings are now three buttons: HEAD, CANNONBALL, FEET. You can pick one any time and keep doing tricks; the body lines up for it on the last beat before the water. HEAD and FEET live or die by the 30° rule. CANNONBALL is the safe bail.

## How it works today

Everything is in `game.js` (one file, three.js). Line numbers are rough.

- `MOVES` and `SPINS` (~959): the trick list. Poses: tuck, pike, starfish, grab, kick. Spins: back flip, front flip, twist. Each has points, duration and difficulty.
- `TEN` (~964): the 30° window.
- `airInit` (~967): sets up the fall, including `J.how` ('leap' or 'stumble' for running off the edge), `J.power` and `J.edge` (how close to the lip you left).
- `move` and `enter` (~984 to 1017): what each button does in the air, the 3 or 4 move cap, the last-beat lineup, and the HEAD / CANNONBALL / FEET landings.
- `airStep` (~1018): flips turning, timing, lining up.
- `entry` (~1080): decides the landing kind (dive, pencil, cannon, dud, flop, neck) from the body angle at the water.
- `judge` (~1132): turns it all into five judges' cards out of 10. Today it's 50 points split as landing 22, jump 7, height 7, tricks 10, variety 4.
- `cpuDrive` (~742): how the rival jumpers play in tournaments. They go through the same judge.

The five judges each watch one lane: Erv (technique), Dinny (the show), plus three more lanes. Their notes show on the cards and the crew's voice lines react to the score.

## Test it

- `score-test.html` in the repo (live at www.jumphawaii.space/score-test.html) runs the real judge on about 17 sample jumps and prints the numbers. Use it to show your system against his anchors: a clean double back flip off a good leap should be about 9.9, falling off the edge should be near nothing, a belly flop is zero.

## What to send back

- A complete scoring spec: what gets measured, how much each thing is worth, how the five judges split it up, what a 10 looks like, what a 2 looks like.
- Code or pseudocode for a new `judge()` (and `entry()` if you change landings) that we can drop in.
- A table of 10 to 15 sample jumps and the score each one gets under your system.
- If your system needs the controls or the landing flow rebuilt to work, rebuild them too: the buttons, timing, the move cap, how HEAD / CANNONBALL / FEET work. Show the new flow and the code.

Commit it all as one file in `audits/`. Go big. If the whole thing should be rebuilt a different way, say so and show it.
