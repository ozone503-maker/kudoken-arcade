/* BROBOTS FIGHTER v3.3 — headless suite adapted to the 7-robot roster.
   Stubbed DOM/canvas/Image (real aspect ratios decoded from the embedded
   PNG/JPEG payloads), manual rAF pump, real engine throughout.
   Asserts: clean load, exactly 7 fighters everywhere (roster, select grid,
   stages, sprites, art), no trace of the cut fighter in code or data,
   ladder = 6 with Tank last, full arcade run to BROBOTS CHAMPION!,
   a versus match driven only by deck touches, zero exceptions. */
'use strict';
const fs = require('fs');
const vm = require('vm');

const FILE = process.argv[2] || '/home/hatch/workspace/your_files/brobots-fighter/brobots-fighter-v3.3.html';
const html = fs.readFileSync(FILE, 'utf8');

let PASS = 0, FAIL = 0; const failures = [];
function ok(cond, name){ if (cond){ PASS++; } else { FAIL++; failures.push(name); console.log('  FAIL:', name); } }
function section(s){ console.log('\n== ' + s); }

/* ---------- static checks on the shipped file ---------- */
section('static');
const codeOnly = html.replace(/"data:[^"]+"/g, '"data:..."');
ok(!/bull/i.test(codeOnly), 'no bull reference in code (URIs masked)');
ok(!/DUSTBOWL/.test(html), 'no DUSTBOWL stage name');
ok(html.includes('<title>BROBOTS FIGHTER v3.3'), 'title says v3.3');
ok(html.includes('ROOSTER ISLAND'), 'ROOSTER ISLAND still present');
ok(html.includes('climb the 6-bot ladder'), 'ladder caption says 6-bot');
ok(!html.includes('% 8') && !html.includes('i < 8'), 'no hardcoded select 8s');
const artKeys = [...html.matchAll(/"([a-z\-]+)": "data:/g)].map(m => m[1]);
ok(artKeys.length === 21, 'ART_URIS has exactly 21 images (got ' + artKeys.length + ')');
ok(!artKeys.some(k => k.includes('bull')), 'no bull art keys');

/* ---------- image dimension decoding (real aspect ratios) ---------- */
function dimsOf(uri){
  const buf = Buffer.from(uri.slice(uri.indexOf(',') + 1), 'base64');
  if (buf[0] === 0x89 && buf[1] === 0x50) return { w: buf.readUInt32BE(16), h: buf.readUInt32BE(20) }; // PNG IHDR
  let i = 2; // JPEG: scan for SOF0/SOF2
  while (i < buf.length - 9){
    if (buf[i] !== 0xFF){ i++; continue; }
    const m = buf[i + 1];
    if (m === 0xC0 || m === 0xC2) return { h: buf.readUInt16BE(i + 5), w: buf.readUInt16BE(i + 7) };
    i += 2 + buf.readUInt16BE(i + 2);
  }
  return { w: 100, h: 100 };
}

/* ---------- DOM stubs ---------- */
function makeCtx(log){
  const c = {
    fillStyle: '', strokeStyle: '', font: '', textAlign: '', textBaseline: '', lineWidth: 1, lineJoin: '', globalCompositeOperation: '',
    fillText(s, x, y){ log.texts.push({ s: String(s), x, y }); },
    strokeText(){}, fillRect(){}, strokeRect(){}, clearRect(){},
    beginPath(){}, arc(){}, ellipse(){}, moveTo(){}, lineTo(){}, closePath(){}, fill(){}, stroke(){},
    quadraticCurveTo(){}, bezierCurveTo(){}, clip(){}, setTransform(){}, roundRect(){},
    save(){}, restore(){}, translate(){}, rotate(){}, scale(){},
    drawImage(img){ log.draws.push(img && img._key ? img._key : 'canvas'); },
    createLinearGradient(){ return { addColorStop(){} }; }
  };
  return c;
}
function makeEl(id, log){
  const el = {
    id, style: {}, width: 0, height: 0, listeners: {},
    classList: { _s: new Set(), add(c){ this._s.add(c); }, remove(c){ this._s.delete(c); }, contains(c){ return this._s.has(c); } },
    addEventListener(t, f){ (this.listeners[t] = this.listeners[t] || []).push(f); },
    getBoundingClientRect(){ return { left: 0, top: 0, width: 960, height: 540 }; },
    fire(t, ev){ (this.listeners[t] || []).slice().forEach(f => f(ev)); },
    getContext(){ if (!this._ctx) this._ctx = makeCtx(log); return this._ctx; }
  };
  return el;
}

function loadGame(){
  const log = { texts: [], draws: [] };
  const els = {};
  const winListeners = {};
  let rafCb = null;
  const sandbox = {};
  sandbox.window = sandbox;
  sandbox.console = console;
  sandbox.navigator = { maxTouchPoints: 0, userAgent: 'node-harness' };
  sandbox.document = {
    getElementById(id){ if (!els[id]) els[id] = makeEl(id, log); return els[id]; },
    createElement(tag){ return makeEl(tag, log); },
    body: { classList: { add(){}, remove(){}, contains(){ return false; } } }
  };
  sandbox.Image = class {
    set src(uri){ this._uri = uri; const d = dimsOf(uri); this.naturalWidth = d.w; this.naturalHeight = d.h;
      queueMicrotask(() => { if (this.onload) this.onload(); }); }
    get src(){ return this._uri; }
  };
  sandbox.addEventListener = (t, f) => { (winListeners[t] = winListeners[t] || []).push(f); };
  sandbox.requestAnimationFrame = cb => { rafCb = cb; };
  sandbox.setInterval = () => 0;
  sandbox.setTimeout = () => 0;
  const ctx = vm.createContext(sandbox);
  const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]);
  if (scripts.length !== 2) throw new Error('expected 2 script blocks, got ' + scripts.length);
  const errors = [];
  try { vm.runInContext(scripts.join('\n;\n'), ctx, { filename: 'fighter-v3.3.js' }); }
  catch (e) { errors.push('load: ' + e.stack); }
  const R = expr => vm.runInContext(expr, ctx);
  let ts = 0;
  function pump(n){
    for (let i = 0; i < n; i++){
      ts += 16.7; // a hair over 1000/60 so the accumulator always steps exactly once
      const cb = rafCb; rafCb = null;
      if (!cb){ errors.push('rAF chain broke'); return; }
      try { cb(ts); } catch (e) { errors.push('frame: ' + e.stack); return; }
    }
  }
  function keyDown(code){ (winListeners.keydown || []).forEach(f => f({ code, repeat: false, preventDefault(){} })); }
  function keyUp(code){ (winListeners.keyup || []).forEach(f => f({ code, preventDefault(){} })); }
  function tap(code){ keyDown(code); pump(1); keyUp(code); }
  return { R, pump, keyDown, keyUp, tap, els, log, errors };
}
const touchEv = (ids) => ({ preventDefault(){}, stopImmediatePropagation(){}, changedTouches: ids.map(t => ({ identifier: t[0], clientX: t[1] || 0, clientY: t[2] || 0 })) });

(async function main(){
  /* ================= instance 1: data + select + arcade ================= */
  const g = loadGame();
  await new Promise(r => setTimeout(r, 30)); // flush image onloads
  section('load + data');
  ok(g.errors.length === 0, 'no load errors' + (g.errors[0] ? ' — ' + g.errors[0] : ''));
  const F = g.R('FIGHTERS.map(f => f.id)');
  ok(JSON.stringify(F) === JSON.stringify(['ipo', 'erv', 'monkey', 'shockbot', 'nonna', 'buff', 'tank']), 'roster = 7 robots in order (got ' + F.join(',') + ')');
  ok(g.R('FIGHTERS.length') === 7, 'FIGHTERS.length === 7');
  ok(g.R("Object.keys(SPRITES).sort().join(',')") === F.slice().sort().join(','), 'SPRITES has exactly the 7 ids');
  ok(g.R("Object.keys(STAGES).sort().join(',')") === F.slice().sort().join(','), 'STAGES has exactly the 7 ids');
  ok(g.R("Object.keys(ART).length") === 7 && g.R("Object.keys(ART_ATK).length") === 7 && g.R("Object.keys(STAGE_ART).length") === 7, 'art stores hold 7 each');
  ok(g.R("FIGHTERS.every(f => ART[f.id] && ART[f.id]._ok && ART_ATK[f.id] && ART_ATK[f.id]._ok && STAGE_ART[f.id] && STAGE_ART[f.id]._ok)"), 'every fighter + stage image loaded ok (no missing art)');
  ok(g.R("Object.keys(SILH).some(k => /bull/i.test(k))") === false, 'no bull silhouettes built');
  ok(g.R("ART_SCALE.bull") === undefined && g.R("Object.keys(ART_SCALE).length") === 7, 'ART_SCALE scrubbed');

  section('ladder shape');
  const lad = g.R("buildLadder(defById('ipo')).map(d => d.id)");
  ok(lad.length === 6, 'ladder has 6 opponents (got ' + lad.length + ')');
  ok(lad[lad.length - 1] === 'tank', 'Tank is last on the ladder');
  ok(!lad.includes('bull'), 'ladder contains no bull');
  const ladTank = g.R("buildLadder(defById('tank')).map(d => d.id)");
  ok(ladTank.length === 6 && !ladTank.includes('tank'), 'player-Tank ladder = the other 6 (unchanged behavior)');
  ok(g.R("buildLadder(defById('shockbot')).slice(-1)[0].id") === 'tank', 'Tank last for shockbot too');

  section('select screen');
  g.pump(3);
  ok(g.R('G.screen') === 'title', 'boots to title');
  g.tap('Enter');
  ok(g.R('G.screen') === 'select' && g.R('G.mode') === 'arcade', 'Enter -> arcade select');
  g.log.texts.length = 0; g.pump(1);
  const cellLabels = g.log.texts.filter(t => t.y === 244 || t.y === 406).map(t => t.s);
  ok(cellLabels.length === 7, 'select grid draws exactly 7 fighter cells (got ' + cellLabels.length + ': ' + cellLabels.join('/') + ')');
  g.tap('ArrowLeft');
  ok(g.R('G.sel.cur') === 6, 'cursor wraps 0 -> 6 (last fighter) with Left');
  g.tap('ArrowRight');
  ok(g.R('G.sel.cur') === 0, 'cursor wraps 6 -> 0 with Right');
  g.tap('ArrowDown');
  ok(g.R('G.sel.cur') === 4, 'cursor Down moves one row (+4)');

  section('full arcade run');
  g.tap('ArrowUp'); // back to cur 0 = ipo
  g.R('G.sel.cur = 0');
  g.tap('Enter');
  ok(g.R('G.screen') === 'fight', 'confirm starts the first ladder match');
  ok(g.R('G.p2.def.id') === lad[0], 'first opponent is ladder[0] (' + lad[0] + ')');
  const fought = [];
  let frames = 0;
  while (frames < 600000){
    g.pump(1); frames++;
    if (g.R('G.screen') === 'fight'){
      const opp = g.R('G.p2.def.id');
      if (!fought.length || fought[fought.length - 1] !== opp) fought.push(opp);
      g.R('if (G.p1) { G.p1.hp = G.p1.maxhp; }'); // scaffolding: player topped up
      if (g.R('G.phase') === 'fight'){
        g.R('G.p2.hp = Math.min(G.p2.hp, 1)');    // scaffolding: opponent trimmed
        g.R('G.p1.x = G.p2.x - 70');
        g.keyDown('KeyA'); g.pump(1); frames++; g.keyUp('KeyA');
      }
    }
    if (g.R('G.screen') === 'end' && g.R('G.end && G.end.title') === 'BROBOTS CHAMPION!') break;
    if (g.R('G.screen') === 'end' && g.R('G.end && G.end.title') === 'GAME OVER') break;
  }
  ok(g.R('G.end && G.end.title') === 'BROBOTS CHAMPION!', 'arcade run ends with BROBOTS CHAMPION! (got ' + g.R('G.end && G.end.title') + ')');
  ok(JSON.stringify(fought) === JSON.stringify(lad), 'fought the ladder in order, Tank last: ' + fought.join(' -> '));
  ok(g.errors.length === 0, 'zero exceptions across the whole arcade run' + (g.errors[0] ? ' — ' + g.errors[0] : ''));

  /* ================= instance 2: versus by deck touches only ================= */
  const v = loadGame();
  await new Promise(r => setTimeout(r, 30));
  section('versus via touch deck');
  v.pump(3);
  v.tap('ArrowDown'); // menu -> VERSUS CPU
  v.tap('Enter');
  ok(v.R('G.screen') === 'select' && v.R('G.mode') === 'versus', 'versus select reached');
  const cv = v.els['game'];
  cv.fire('touchstart', touchEv([[1, 205, 185]])); v.pump(2); // tap cell 0 (ipo)
  ok(v.R('G.sel.phase') === 'cpu' && v.R('G.sel.p1.id') === 'ipo', 'canvas tap picked Ipo for P1');
  // multi-touch: hold right on the deck, tap LK with a second finger
  v.els['tb-right'].fire('touchstart', touchEv([[11]]));
  ok(v.R('TCH.right') === true, 'deck: holding tb-right sets TCH.right');
  v.els['tb-kl'].fire('touchstart', touchEv([[12]]));
  ok(v.R('TCH.hit.kl') === true, 'deck: second finger tb-kl registers while right is held');
  v.els['tb-kl'].fire('touchend', touchEv([[12]]));
  v.els['tb-right'].fire('touchend', touchEv([[11]]));
  ok(v.R('TCH.right') === false, 'deck: releasing tb-right clears TCH.right');
  cv.fire('touchstart', touchEv([[2, 569, 347]])); v.pump(2); // tap cell 6 (tank)
  ok(v.R('G.screen') === 'fight' && v.R('G.p2.def.id') === 'tank' && v.R('G.stageId') === 'tank', 'canvas tap picked Tank as CPU; fight on his stage');
  v.els['tb-pause'].fire('touchstart', touchEv([[13]])); v.pump(2);
  ok(v.R('G.paused') === true, 'deck pause button pauses');
  v.els['tb-pause'].fire('touchstart', touchEv([[14]])); v.pump(2);
  ok(v.R('G.paused') === false, 'deck pause button resumes');
  // fight it out with deck touches only
  v.els['tb-right'].fire('touchstart', touchEv([[21]])); // hold walk toward Tank
  let vf = 0;
  while (vf < 600000){
    v.pump(1); vf++;
    if (v.R('G.screen') === 'fight' && v.R('G.phase') === 'fight'){
      v.R('G.p1.hp = G.p1.maxhp; G.p2.hp = Math.min(G.p2.hp, 1); G.p1.x = G.p2.x - 70');
      v.els['tb-pl'].fire('touchstart', touchEv([[22]])); v.pump(1); vf++;
      v.els['tb-pl'].fire('touchend', touchEv([[22]]));
    }
    if (v.R('G.screen') === 'end') break;
  }
  v.els['tb-right'].fire('touchend', touchEv([[21]]));
  ok(v.R('G.screen') === 'end' && /^IPO WINS!/.test(v.R('G.end && G.end.title') || ''), 'touch versus completes, Ipo wins (got ' + v.R('G.end && G.end.title') + ')');
  ok(v.errors.length === 0, 'zero exceptions in touch versus' + (v.errors[0] ? ' — ' + v.errors[0] : ''));

  console.log('\n==== v3.3 suite: ' + PASS + ' passed, ' + FAIL + ' failed ====');
  if (FAIL) { console.log('failures:', failures); process.exit(1); }
})().catch(e => { console.error('HARNESS ERROR', e); process.exit(2); });
