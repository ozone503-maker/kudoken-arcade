# DragonBonesJS — Rig Evaluation Verdict

**Job evaluated:** phone-browser 2D fighting game (plain HTML/JS, static files). Fighters are articulated rigs posed **procedurally every frame** (gesture-driven limbs, physics/contact model), with 19 characters as skins on a shared skeleton and per-character proportions. Target: mid-range Android browser, 60fps, two fighters.

**Source:** direct inspection of github.com/DragonBones/DragonBonesJS (master, commit 64b6c69) — core TypeScript source, model classes, factory, official Demos index, commit/issue history, Bundlephobia for the npm Pixi build. Inferences are marked *(inference)*.

---

## 1. Runtime procedural bone control — YES, real and documented

This is the strongest finding. DragonBones is **not** playback-only:

- Every bone exposes a public, code-writable **`offset` transform** (`TransformObject.offset`: x, y, rotation, skew, scaleX/Y), reached via the public `Armature.getBone(name)`. The engine's own doc example is literally: `bone.offset.scaleX = 2.0; bone.invalidUpdate();` (`Bone.ts`, `invalidUpdate()` docs).
- **Composition is structural** (`Bone._updateGlobalTransformMatrix`): a bone's final transform = bind-pose origin + **your offset** + the playing animation's pose, summed per frame. With `offsetMode` you choose how code input combines: `Additive` (default — code adds on top of animation), `None` (code offset ignored), or `Override` (code replaces origin+animation — full procedural takeover of that bone).
- **Blending authored + procedural is a first-class feature.** Animation states support layers, weights, fade in/out, additive states, and per-state **bone masks** (`AnimationState.addBoneMask(boneName, recursive)`) — e.g. an authored idle can own the legs/torso while a masked-out arm is driven procedurally, or code offsets ride on top of any playing animation.
- **Built-in two-bone IK.** `IKConstraint` implements analytic two-bone IK (`_computeB`, using bone lengths) plus a single-bone aim mode (`_computeA`). It reads its **target bone's live global position** each update — so moving a target bone from code (via its offset) bends the limb chain. This is exactly "fist follows a swipe trajectory / shin rises to check": point the target, the elbow/knee solves. Official demos include **InverseKinematics**, **BoneOffset**, and **EyeTracking** (bones tracking a pointer) — all runtime-procedural showcases.
- **Caveats (evidence-based):** (a) IK constraints are *authored in the exported data* (parsed by the factory into constraint objects); creating brand-new constraints purely from code is not a documented workflow *(inference: the classes are public, so it is likely possible but unsupported)*. (b) Physics/contact is **not in the box** — DragonBones has bounding-box data for hit-testing, but no physics engine, no collision response, no ragdoll. The contact model would be ours regardless of rig choice. (c) Code offsets apply during `advanceTime`; you drive them from your own loop before the clock advance *(inference from the update architecture + `invalidUpdate()`'s stated purpose)*.

## 2. Skins and per-character proportions — skins YES; proportions NO (per skin)

- A `SkinData` is only: a name + a map of **slot → display list** (artwork/meshes per slot). Skins are selected at build time (`factory.buildArmature(armatureName, dataName, skinName, …)`, with per-slot fallback to the default skin), and slot displays can also be replaced at runtime (official **ReplaceSkin** / **ReplaceSlotDisplay** demos). 19 characters as 19 skins on one skeleton is squarely the designed use case.
- **But bone geometry does not live in the skin.** `BoneData` — including the explicit **`length`** field and each bone's bind transform — lives in `ArmatureData`, shared by all skins of that armature. A skin **cannot** lengthen an arm or move a shoulder. 
- What the data model *does* offer for proportions: a whole-armature `scale` on `ArmatureData` (uniform size only), per-display transforms in the skin (bigger/smaller artwork on the same bones), and — the real route — **separate armature data sets per proportion class** sharing animations by name *(inference: animations are referenced by name per armature; nothing in the repo automates retargeting animations across different-proportioned armatures)*. A 7-foot robot and a small monkey can be related rigs, but they are two armature data sets, not two skins of one.

## 3. Backends, size, maintenance, license

- **Rendering:** DragonBones core renders nothing itself. The repo ships adapters for **PixiJS (4.x / 5.x / 8.x folders), Phaser, Egret, Hilo, Cocos Creator, Three.js**. There is **no plain-Canvas or DOM backend in the repo** — adopting DragonBones means adopting one of those engines (realistically Pixi, WebGL with canvas fallback) as the render layer. For a "plain HTML/JS" project that is a real architectural commitment, not a drop-in.
- **Bundle size:** the repo ships TypeScript source + build scripts (no committed prebuilt bundle). The current npm Pixi-v8 package (`dragonbones-pixijs` v1.0.5, per Bundlephobia) is **~421 kB minified / ~112 kB gzipped**, *on top of* PixiJS itself.
- **Maintenance: effectively dormant.** Commit history: steady work through 2019–2020, then near-silence — the two most recent commits are May 24, 2025 after a five-year gap (source headers now read "Copyright 2012–2025"). 68 issues sit open, newest opened Jun 2025, the bulk from 2020–2023. The README now steers authoring to a successor editor ("Highly suggest use LoongBones"). GitHub "releases" are ancient (V3.0.1 era); the 5.7-generation runtime is source/npm-distributed.
- **License: MIT** (repo LICENSE + file headers). No legal obstacle.

## 4. Mobile browser viability

- The project ships an official **PerformanceTest** demo (stress-testing many simultaneous armatures), and the codebase contains deliberate performance machinery: object pooling throughout, and **animation frame caching** (`ArmatureData.cacheFrames`) that bakes animation to cached matrices to cut per-frame CPU — at the cost of bypassing live bone updates, so it doesn't apply to procedurally posed bones *(source-observed behavior)*.
- No published mobile benchmarks, device matrices, or fps figures exist in the repo/docs I inspected, and no mobile-specific performance issues could be verified from the issue list (titles not retrievable in this pass). Two fighters is a trivial load next to what the PerformanceTest demo is built to show; the 60fps-on-mid-range-Android risk sits in the *render backend* (Pixi WebGL) and texture size, not in DragonBones' bone math *(inference)*.
- Practical mobile caveat: Pixi 4.x/5.x-era adapters are old; the maintained pairing is the Pixi 8.x adapter/npm package.

## 5. VERDICT: **FIT WITH CAVEATS** — as a rendering/skeleton layer only

**What fits the job as specified:** runtime procedural posing is genuine, documented, and demoed (offsets + Override mode + bone masks + built-in two-bone IK with code-moved targets); authored-idle-under-procedural-limb blending is a designed feature; 19 skins on one skeleton is the system's home turf; MIT license; load of two rigs is well within its demonstrated envelope.

**The caveats, in order of weight:**
1. **Proportions break the "one skeleton" premise.** Bone lengths/offsets are armature data, not skin data. Different-proportioned fighters = multiple armature data sets (with animation retargeting on us). Uniform `scale` and per-display art sizing only cover same-proportions-different-size characters.
2. **It brings an engine with it.** No standalone renderer — Pixi (or Phaser/Egret/Hilo/Cocos) becomes the game's render layer, plus ~112 kB gzip for the runtime alone. The current duet prototype is hand-rolled DOM/canvas; this replaces that layer wholesale.
3. **Authoring toolchain gravity.** Data (armatures, skins, IK constraints, animations) is designed to be authored in the DragonBones/LoongBones editor and exported as JSON/atlas. Hand-writing that JSON for 19 fighters is possible (the parser consumes plain JSON) but fights the tool's grain *(inference)*.
4. **Dormant upstream.** No meaningful maintenance since 2020 (two commits in May 2025). Any browser/engine drift bug is ours to patch — mitigated by MIT + readable TypeScript source.
5. **It is not a combat mechanism.** No physics, no contact solver, no ragdoll — by its own structure it is the skeleton + skinning + pose-composition layer. The mechanism Jessie specified (trajectories, contact points, momentum) must be built on top of *any* rig choice, including this one.

**If the caveats rule it out**, the repo's own structure points at the alternative: everything the job actually needs from DragonBones reduces to three small, self-contained pieces visible in its source — FK transform composition (parent matrix × local transform), one analytic two-bone IK solver (`IKConstraint._computeB` is ~140 lines of trigonometry), and slot/display skinning. Hand-rolled in vanilla JS against the existing prototype's own renderer, those pieces carry no engine dependency, no editor toolchain, no dormant upstream, and proportions become free variables (bone length is just a number in our own data) — at the cost of also hand-rolling mesh skinning and the animation-blending/mask system if those are ever wanted. That is an evaluation conclusion from the repo's structure, not a new design.
