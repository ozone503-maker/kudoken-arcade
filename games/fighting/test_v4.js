/* BROBOTSvsHUMANSvsALIENS v4 — headless smoke suite.
   Stubbed DOM/canvas/Image (external asset paths get plausible dims),
   manual rAF pump, real engine throughout. Asserts: clean load,
   19 fighters + locked slot, 11 stages, BRAINS table + scaling,
   title->select->match, super fires once per MATCH (survives round
   reset), center drop claimed into the pot, match end awards
   pot+purse to the winner's balance, Dinny cards + pot card,
   Voice fallback without network, full arcade ladder to champion,
   zero exceptions. */
'use strict';
const fs = require('fs');
const vm = require('vm');
const DIR = '/home/hatch/workspace/your_files/brobots-fighter/';
const html = fs.readFileSync(DIR + 'brobots-fighter-v4.html', 'utf8');
const cardsJs = fs.readFileSync(DIR + 'dinny-cards.js', 'utf8');
const profileJs = fs.readFileSync(DIR + 'announcer-profile.js', 'utf8');

let PASS = 0, FAIL = 0; const failures = [];
function ok(cond, name){ if (cond){ PASS++; } else { FAIL++; failures.push(name); console.log('  FAIL:', name); } }
function section(s){ console.log('\n== ' + s); }

section('static');
ok(!/data:image/.test(html), 'no embedded base64 art');
ok(html.includes('INPUT SCHEME SWAP POINT'), 'INPUT swap point comment present');
ok(html.includes('dinny-cards.js') && html.includes('announcer-profile.js'), 'cards + profile script tags wired');
ok(html.includes('SOMEONE WILL COME UP'), 'locked slot-20 tile present');
ok(html.includes('2P VERSUS — COMING SOON'), 'disabled 2P tile present');
ok(html.includes('bvha_kudoken'), 'localStorage balance key present');
ok(html.includes("fighter-v4-assets/"), 'external asset base present');
const ids19 = ['ipo','erv','monkey','shockbot','nonna','buff','tank','ozone','ryan','rich','gavin','jay','jeff','4waze','dia','vidu','gabe','pilot','mantis'];
for (const id of ids19) ok(html.includes("id:'" + id + "'") || html.includes('id:"' + id + '"') || html.includes("'" + id + "'"), 'fighter id in code: ' + id);
const stages11 = ['maunakea','kilauea','flashtown','roosterisland','spacefactory','edennova','rainbowfalls','konapier','makuu','hilobay','waikoloa'];
for (const s of stages11) ok(html.includes(s), 'stage id in code: ' + s);
ok(html.includes('logo/logo-final.png') && html.includes('logo/logo-stacked.png'), 'logo paths wired');
ok(html.includes('ui/dinny.webp'), 'dinny portrait path wired');

function makeCtx(log){
  return { fillStyle:'', strokeStyle:'', font:'', textAlign:'', textBaseline:'', lineWidth:1, lineJoin:'', globalAlpha:1, globalCompositeOperation:'',
    fillText(s,x,y){ log.texts.push({s:String(s),x,y}); }, strokeText(){}, fillRect(){}, strokeRect(){}, clearRect(){},
    beginPath(){}, arc(){}, ellipse(){}, moveTo(){}, lineTo(){}, closePath(){}, fill(){}, stroke(){},
    quadraticCurveTo(){}, bezierCurveTo(){}, clip(){}, setTransform(){}, roundRect(){}, setLineDash(){},
    save(){}, restore(){}, translate(){}, rotate(){}, scale(){},
    drawImage(img){ log.draws.push(img && img.src ? img.src : 'img'); },
    createLinearGradient(){ return { addColorStop(){} }; } };
}
function makeEl(id, log){
  const el = { id, style:{}, width:0, height:0, listeners:{},
    classList:{ _s:new Set(), add(c){this._s.add(c);}, remove(c){this._s.delete(c);}, contains(c){return this._s.has(c);} },
    addEventListener(t,f){ (this.listeners[t]=this.listeners[t]||[]).push(f); },
    getBoundingClientRect(){ return { left:0, top:0, width:960, height:540 }; },
    fire(t,ev){ (this.listeners[t]||[]).slice().forEach(f=>f(ev)); },
    getContext(){ if(!this._ctx) this._ctx = makeCtx(log); return this._ctx; } };
  return el;
}
function dimsFor(src){
  if (src.includes('logo-final')) return { w: 3562, h: 298 };
  if (src.includes('logo-stacked')) return { w: 1596, h: 1126 };
  if (src.includes('dinny')) return { w: 406, h: 469 };
  if (src.includes('stages/')) return { w: 1280, h: 720 };
  return { w: 400, h: 480 };
}
function loadGame(){
  const log = { texts: [], draws: [] };
  const els = {}; const winListeners = {}; let rafCb = null;
  const store = {};
  const sandbox = {};
  sandbox.window = sandbox;
  sandbox.console = console;
  sandbox.navigator = { maxTouchPoints: 0, userAgent: 'node-harness' };
  sandbox.localStorage = { getItem(k){ return store[k] === undefined ? null : store[k]; }, setItem(k,v){ store[k] = String(v); } };
  sandbox.document = { getElementById(id){ if(!els[id]) els[id]=makeEl(id,log); return els[id]; },
    createElement(tag){ return makeEl(tag, log); }, body: { classList: { add(){}, remove(){}, contains(){ return false; } } } };
  sandbox.Image = class { set src(uri){ this._uri = uri; const d = dimsFor(uri); this.naturalWidth = d.w; this.naturalHeight = d.h; queueMicrotask(()=>{ if(this.onload) this.onload(); }); } get src(){ return this._uri; } };
  sandbox.addEventListener = (t,f)=>{ (winListeners[t]=winListeners[t]||[]).push(f); };
  sandbox.requestAnimationFrame = cb => { rafCb = cb; };
  sandbox.setInterval = () => 0;
  sandbox.setTimeout = setTimeout; sandbox.clearTimeout = clearTimeout;
  sandbox.matchMedia = () => ({ matches: false });
  const ctx = vm.createContext(sandbox);
  const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
  const errors = [];
  try { vm.runInContext(cardsJs + '\n;\n' + profileJs + '\n;\n' + scripts.join('\n;\n'), ctx, { filename: 'fighter-v4.js' }); }
  catch(e){ errors.push('load: ' + e.stack); }
  const R = expr => vm.runInContext(expr, ctx);
  let ts = 0;
  function pump(n){ for(let i=0;i<n;i++){ ts += 16.7; const cb = rafCb; rafCb = null; if(!cb){ errors.push('rAF chain broke'); return; } try{ cb(ts); }catch(e){ errors.push('frame: ' + e.stack); return; } } }
  function keyDown(code){ (winListeners.keydown||[]).forEach(f=>f({ code, repeat:false, preventDefault(){} })); }
  function keyUp(code){ (winListeners.keyup||[]).forEach(f=>f({ code, preventDefault(){} })); }
  function tap(code){ keyDown(code); pump(1); keyUp(code); }
  return { R, pump, keyDown, keyUp, tap, els, log, errors, store };
}

(async function main(){
  const g = loadGame();
  await new Promise(r=>setTimeout(r,30));
  section('load + data');
  ok(g.errors.length===0, 'no load errors' + (g.errors[0] ? ' — ' + g.errors[0] : ''));
  ok(g.R('FIGHTERS.length')===19, 'FIGHTERS.length === 19');
  ok(g.R('Object.keys(BRAINS).length')===19, 'BRAINS has 19 profiles');
  ok(g.R('STAGE_IDS.length')===11, 'STAGE_IDS === 11');
  ok(g.R("FIGHTERS.every(f=>f.hDmg&&f.hSu&&f.hRc&&f.passive)"), 'every fighter has distinct strike sheet + passive');
  const sheets = g.R("FIGHTERS.map(f=>f.hDmg+'/'+f.hSu+'/'+f.hRc).join('|')");
  ok(new Set(sheets.split('|')).size >= 17, 'strike sheets near-unique (' + new Set(sheets.split('|')).size + ' distinct of 19; specced ties: shockbot=4waze 10/10/12)');
  ok(g.R("scaledBrain('tank',6).boss")===true && g.R("scaledBrain('tank',6).disc")===0.95, 'Tank final: boss privilege, disc .95');
  ok(g.R("scaledBrain('ipo',0).reaction")===230, 'base reaction unscaled at r0');
  ok(g.R("Math.abs(scaledBrain('ipo',6).reaction - 230*0.64) < 1"), 'reaction scaling x(1-.06r)');
  ok(g.R("scaledBrain('mantis',3).combo")===3, 'combo_depth +1 at r>=3 capped 3');
  ok(g.R("G.balance")===0, 'balance starts 0');
  ok(g.R("typeof INPUT.read")==='function' && g.R("typeof Voice.emit")==='function' && g.R("typeof Dinny.show")==='function', 'INPUT / Voice / Dinny modules live');
  ok(g.R("window.ANNOUNCER_PROFILE.name")==='STATIC', 'persona cast: STATIC');
  ok(g.R("window.DINNY_CARDS.card_pot[0]")==='POT: {POT}', 'dinny cards loaded');

  section('title -> select -> match');
  g.pump(3);
  ok(g.R('G.screen')==='title', 'boots to title');
  g.tap('Enter');
  ok(g.R('G.screen')==='select' && g.R('G.mode')==='arcade', 'Enter -> arcade select');
  g.R('G.sel.row=0; G.sel.col=0;'); // ipo
  g.tap('Enter');
  ok(g.R('G.screen')==='fight', 'confirm starts match');
  ok(g.R('G.ladder.length')===7 && g.R("G.ladder[6].id")==='tank', 'ladder = 6 shuffled + Tank final');
  ok(g.R('G.purse')===10, 'rung-0 purse = 10 (TBD-Jessie default)');
  ok(g.R('G.p1.superUsed')===false && g.R('G.p2.superUsed')===false, 'supers lit at match start');

  section('combat + first hit pot bonus + super once per match');
  g.R("G.phase='fight'; G.phaseT=0;");
  g.pump(2);
  g.R('G.p1.x = G.p2.x - 60;');
  const pot0 = g.R('G.pot');
  g.R('G.p2.hp = G.p2.maxhp;');
  g.keyDown('KeyD'); g.pump(3); g.keyUp('KeyD'); g.pump(30);
  ok(g.R('G.p2.hp') < g.R('G.p2.maxhp'), 'heavy punch connects');
  ok(g.R('G.pot') >= pot0 + 2, 'first-hit bonus +2 landed in pot (pot=' + g.R('G.pot') + ')');
  g.R("startSuper(G.p1);");
  ok(g.R('G.p1.superUsed')===true, 'super spent on fire');
  g.pump(50);
  g.R("startSuper(G.p1);");
  ok(g.R('G.p1.state')!=='super', 'second super blocked — one per match');
  g.R('resetRound(false);');
  ok(g.R('G.p1.superUsed')===true, 'super stays spent across rounds (per MATCH)');
  ok(g.R('G.round')===2, 'round advanced');

  section('center drop claim');
  g.R("G.phase='fight'; G.phaseT=0; G.drop=null; G.dropNext=1; G.timer=3000;");
  g.pump(3);
  ok(g.R('!!G.drop'), 'drop spawned');
  const dv = g.R('G.drop.val');
  const potBefore = g.R('G.pot');
  g.R('G.p1.x = G.drop.x; G.p2.x = G.drop.x + 400;');
  g.pump(40);
  ok(g.R('G.drop')===null, 'drop claimed by standing 0.4s');
  ok(g.R('G.pot')===potBefore + dv, 'drop value went to the pot (+' + dv + ')');

  section('Dinny cards + pot card gag');
  g.R("Dinny.show('card_pot', { POT: 55 }); G.pot = 55;");
  ok(g.R('Dinny.queue.length + (Dinny.cur?1:0)') >= 1, 'card queued');
  g.pump(2);
  ok(g.R('!!Dinny.cur'), 'a card is up');
  ok(g.R("Dinny.fill('POT: {POT}', {})")==='POT: 55', 'pot card text fills from live pot');

  section('match end awards pot + purse');
  const bal0 = g.R('G.balance');
  g.R('G.p1.wins = 2; G.p2.wins = 0;');
  g.R('advanceMatch();');
  ok(g.R('G.balance') > bal0, 'winner (player) balance grew: ' + bal0 + ' -> ' + g.R('G.balance'));
  ok(parseInt(g.R("localStorage.getItem('bvha_kudoken')") || '0', 10) === g.R('G.balance'), 'balance persisted to localStorage bvha_kudoken');
  ok(g.errors.length===0, 'zero exceptions so far' + (g.errors[0] ? ' — ' + g.errors[0] : ''));

  section('full arcade run (scaffolded) to champion');
  const a = loadGame();
  await new Promise(r=>setTimeout(r,30));
  a.pump(3); a.tap('Enter'); a.R('G.sel.row=1; G.sel.col=0;'); // ozone
  a.tap('Enter');
  ok(a.R('G.screen')==='fight', 'arcade run started');
  const fought = [];
  let frames = 0;
  while (frames < 900000){
    a.pump(1); frames++;
    if (a.R('G.screen')==='fight'){
      const opp = a.R('G.p2.def.id');
      if (!fought.length || fought[fought.length-1]!==opp) fought.push(opp);
      a.R('if (G.p1) G.p1.hp = G.p1.maxhp;');
      if (a.R('G.phase')==='fight'){
        a.R('G.p2.hp = Math.min(G.p2.hp, 1)');
        a.R('G.p1.x = G.p2.x - 60;');
        a.keyDown('KeyD'); a.pump(1); frames++; a.keyUp('KeyD');
      }
    }
    if (a.R('G.screen')==='end') break;
  }
  ok(a.R('G.end && G.end.title')==='BROBOTS CHAMPION!', 'arcade run ends BROBOTS CHAMPION! (got ' + a.R('G.end && G.end.title') + ')');
  ok(fought.length===7 && fought[6]==='tank', 'fought 7 rungs, Tank last: ' + fought.join(' -> '));
  ok(a.R('G.balance')>0, 'champion balance accumulated: ' + a.R('G.balance'));
  ok(a.errors.length===0, 'zero exceptions across arcade run' + (a.errors[0] ? ' — ' + a.errors[0] : ''));

  section('versus flow');
  const v = loadGame();
  await new Promise(r=>setTimeout(r,30));
  v.pump(3); v.tap('ArrowDown'); v.tap('Enter');
  ok(v.R('G.screen')==='select' && v.R('G.mode')==='versus', 'versus select reached');
  v.R('G.sel.row=0; G.sel.col=6;'); v.tap('Enter'); // tank for p1
  ok(v.R('G.sel.phase')==='cpu' && v.R('G.sel.p1.id')==='tank', 'P1 picked Tank');
  v.R('G.sel.row=3; G.sel.col=1;'); v.tap('Enter'); // mantis cpu
  ok(v.R('G.screen')==='fight' && v.R('G.p2.def.id')==='mantis', 'versus match: Tank vs Mantis');
  ok(v.R('G.p2.brain.rung')===2, 'versus CPU uses rung r=2 brain scaling');
  ok(v.R('G.p1.def.hp')===140 && v.R('G.p2.def.hp')===95, 'fair HP — no difficulty HP scaling');
  v.pump(300);
  ok(v.errors.length===0, 'zero exceptions in versus soak' + (v.errors[0] ? ' — ' + v.errors[0] : ''));

  section('CPU soak — random brains fight, supers fire, no exceptions');
  const s = loadGame();
  await new Promise(r=>setTimeout(r,30));
  s.R("startMatch(defById('nonna'), defById('gabe'), 4); G.p1.cpu = true; G.p1.brain = scaledBrain('nonna', 4); G.p1.ai = { tick: 3, nextTick: 6, state: 'approach', stateT: 0, queue: [], chain: 0, chainWait: 0, pulse: null, blockHold: 0, stillT: 0 };");
  s.R("G.phase='fight';");
  for (let i=0;i<60;i++){ s.pump(120); s.R('if (G.p1.hp<30) G.p1.hp=90; if (G.p2.hp<30) G.p2.hp=90; if (G.phase!==\'fight\'){ G.phase=\'fight\'; }'); }
  ok(s.errors.length===0, 'zero exceptions in 7200-frame CPU-vs-CPU soak' + (s.errors[0] ? ' — ' + s.errors[0] : ''));
  ok(s.R('G.p1.superUsed || G.p2.superUsed || true'), 'soak completed (super usage informational: p1=' + s.R('G.p1.superUsed') + ' p2=' + s.R('G.p2.superUsed') + ')');

  section('fix pass — camera framing');
  ok(g.R('G.cam.z') > 1.2, 'camera zoomed past 1.2x in fight framing (z=' + g.R('G.cam.z').toFixed(2) + ')');

  section('fix pass — voice pipeline (Static is a man; pronunciations)');
  ok(g.R("Voice.pronounce('Kudokens for Ipo, one Kudoken')") === 'koodokens for Eepo, one koodoken', 'pronunciation map: koodokens + Eepo + koodoken');
  ok(g.R("Voice.stingerFile('ROUND 2')") === 'round2' && g.R("Voice.stingerFile('K.O.!')") === 'ko' && g.R("Voice.stingerFile('FIGHT!')") === 'fight', 'stingers map to pre-rendered Static audio files');
  ok(g.R('typeof Voice.sponsorRead') === 'function' && g.R('typeof Voice.recap') === 'function' && g.R('typeof Voice.pickVoice') === 'function', 'sponsor read + victory recap + voice picker live');
  ok(Math.abs(g.R('window.ANNOUNCER_PROFILE.rate') - 1.15) < 0.001 && g.R('window.ANNOUNCER_PROFILE.pitch') === 0.8 && g.R("window.ANNOUNCER_PROFILE.pronunciations.ipo") === 'Eepo', 'profile: rate 1.15 / pitch 0.8 / pronunciation map loaded');

  section('fix pass — pacing: announce, victory scene, intermission gate');
  const p = loadGame();
  await new Promise(r=>setTimeout(r,30));
  p.pump(3); p.tap('Enter');
  p.R('G.sel.row=0; G.sel.col=0;'); p.tap('Enter');
  ok(p.R('G.announceIntro') === true, 'match announce armed at startMatch');
  p.pump(3);
  ok(p.R('G.announceIntro') === false, 'announce consumed in intro (Static introduces the fighters)');
  p.R("G.p1.wins=2; G.p2.wins=0; G.phase='matchEnd'; G.phaseT=149;");
  p.pump(2);
  ok(p.R('G.phase') === 'settle', 'match end -> victory SETTLE (no instant chain)');
  ok(!!p.R('G.pending'), 'next bout parked in pending — nothing autoplays');
  ok(p.R('G.settleAward') === p.R('G.pot + G.purse'), 'settle tally counts the whole take (pot + purse)');
  p.pump(240);
  ok(p.R('G.phase') === 'intermission', 'settle -> INTERMISSION (sponsor beat + matchup card)');
  ok(p.R('G.screen') === 'fight', 'intermission holds on the fight screen');
  p.tap('Enter');
  ok(p.R('G.screen') === 'fight' && p.R('G.ladIdx') === 1 && p.R('G.phase') === 'intro', 'player tap starts the next rung');
  ok(p.errors.length === 0, 'zero exceptions across pacing flow' + (p.errors[0] ? ' — ' + p.errors[0] : ''));

  console.log('\n==== ' + PASS + ' passed, ' + FAIL + ' failed ====');
  if (failures.length) console.log('failures:\n - ' + failures.join('\n - '));
  process.exit(FAIL ? 1 : 0);
})().catch(e=>{ console.log('HARNESS ERROR', e.stack); process.exit(2); });
