#!/usr/bin/env python3
"""BROBOTS FIGHTER v3 builder: patches v2 -> v3.
Changes: (1) touch deck in bottom ~quarter of the screen (below arena, never over it),
(2) wider arena on touch layout (canvas fills the arena zone), (3) fighters ~1.4x,
(4) SF2 six-button layout: PUNCH L/M/H + KICK L/M/H + SPECIAL + BLOCK.
Every replacement is anchored and asserted.
"""
import os, sys

BASE = os.path.expanduser('~/workspace/your_files/brobots-fighter')
SRC = os.path.join(BASE, 'brobots-fighter-v2.html')
DST = os.path.join(BASE, 'brobots-fighter-v3.html')

html = open(SRC).read()
n0 = len(html)

def rep(old, new, count=1):
    global html
    c = html.count(old)
    assert c >= count, 'NOT FOUND (%d): %s' % (c, old[:90])
    html = html.replace(old, new, count)

# ================= head: title + CSS =================
rep('<title>BROBOTS FIGHTER v2 — Space Factory Showdown</title>',
    '<title>BROBOTS FIGHTER v3 — Space Factory Showdown</title>')

si = html.index('<style>'); ei = html.index('</style>') + len('</style>')
NEW_CSS = '''<style>
  html,body{margin:0;padding:0;background:#0b0b10;color:#d3dae0;font-family:"Courier New",monospace;touch-action:none;overscroll-behavior:none;}
  #wrap{max-width:960px;margin:0 auto;padding:10px;}
  canvas{width:100%;height:auto;display:block;background:#14140f;border:2px solid #8e99a4;touch-action:none;-webkit-touch-callout:none;user-select:none;-webkit-user-select:none;}
  #note{text-align:center;font-size:13px;color:#9aa5b0;padding:8px 4px;line-height:1.6;}
  #note b{color:#4fe3ae;}
  @media (max-width:640px){ #kbdonly{color:#ff9d94;font-weight:bold;} }
  #stagewrap{position:relative;}
  /* ---- v3 touch deck: a control panel BELOW the arena. Nothing overlays the fight. ---- */
  #touchui{display:none;}
  .tbtn{pointer-events:auto;touch-action:none;-webkit-touch-callout:none;user-select:none;-webkit-user-select:none;
    background:rgba(22,26,34,0.94);border:2px solid rgba(211,218,224,0.65);color:#d3dae0;
    font-family:"Courier New",monospace;font-weight:bold;border-radius:50%;width:54px;height:54px;font-size:22px;line-height:1;padding:0;}
  .tbtn.abtn{font-size:13px;letter-spacing:0.5px;}
  .tbtn.act{border-radius:14px;width:86px;height:40px;font-size:12.5px;letter-spacing:0.5px;}
  .tbtn.mini{width:38px;height:38px;font-size:13px;border-radius:10px;}
  .tbtn.on{background:rgba(79,227,174,0.5);border-color:#4fe3ae;color:#ffffff;}
  .tcl{display:flex;flex-direction:column;gap:8px;align-items:center;justify-content:center;}
  .trow{display:flex;gap:8px;justify-content:center;align-items:center;}
  /* touch layout (coarse pointer): arena zone on top, deck in the bottom quarter */
  body.touch #wrap{max-width:none;width:100vw;height:100vh;height:100dvh;margin:0;padding:0;display:flex;flex-direction:column;}
  body.touch #stagewrap{flex:1 1 auto;min-height:0;display:flex;align-items:center;justify-content:center;background:#0b0b10;}
  body.touch canvas{width:auto;height:auto;max-width:100vw;max-height:100%;border:none;}
  body.touch #note{display:none;}
  body.touch #touchui{flex:0 0 auto;height:26dvh;min-height:178px;box-sizing:border-box;background:#101016;border-top:2px solid #8e99a4;
    flex-direction:row;align-items:center;justify-content:space-between;padding:6px 10px;gap:6px;}
</style>'''
html = html[:si] + NEW_CSS + html[ei:]

# ================= body: move touch UI out of the arena into a deck =================
OLD_TOUCH = '''<canvas id="game" width="960" height="540"></canvas>
<div id="touchui">
  <div class="tcl tcl-left">
    <button class="tbtn" id="tb-up">&#9650;</button>
    <div class="trow">
      <button class="tbtn" id="tb-left">&#9664;</button>
      <button class="tbtn" id="tb-down">&#9660;</button>
      <button class="tbtn" id="tb-right">&#9654;</button>
    </div>
  </div>
  <div class="tcl tcl-right">
    <div class="trow">
      <button class="tbtn act" id="tb-light">LIGHT</button>
      <button class="tbtn act" id="tb-heavy">HEAVY</button>
    </div>
    <div class="trow">
      <button class="tbtn act" id="tb-spc">SPECIAL</button>
      <button class="tbtn act" id="tb-block">BLOCK</button>
    </div>
  </div>
  <button class="tbtn mini" id="tb-pause">| |</button>
  <button class="tbtn mini" id="tb-mute">&#9834;</button>
</div>
</div>'''
NEW_TOUCH = '''<canvas id="game" width="960" height="540"></canvas>
</div>
<div id="touchui">
  <div class="tcl tcl-left">
    <div class="trow">
      <button class="tbtn" id="tb-up">&#9650;</button>
    </div>
    <div class="trow">
      <button class="tbtn" id="tb-left">&#9664;</button>
      <button class="tbtn" id="tb-down">&#9660;</button>
      <button class="tbtn" id="tb-right">&#9654;</button>
    </div>
  </div>
  <div class="tcl tcl-mid">
    <button class="tbtn mini" id="tb-pause">| |</button>
    <button class="tbtn mini" id="tb-mute">&#9834;</button>
  </div>
  <div class="tcl tcl-right">
    <div class="trow">
      <button class="tbtn abtn" id="tb-pl">LP</button>
      <button class="tbtn abtn" id="tb-pm">MP</button>
      <button class="tbtn abtn" id="tb-ph">HP</button>
    </div>
    <div class="trow">
      <button class="tbtn abtn" id="tb-kl">LK</button>
      <button class="tbtn abtn" id="tb-km">MK</button>
      <button class="tbtn abtn" id="tb-kh">HK</button>
    </div>
    <div class="trow">
      <button class="tbtn act" id="tb-spc">SPECIAL</button>
      <button class="tbtn act" id="tb-block">BLOCK</button>
    </div>
  </div>
</div>'''
rep(OLD_TOUCH, NEW_TOUCH)

rep('<b>CONTROLS</b> — Move: &#8592; &#8594; &nbsp; Jump: &#8593; &nbsp; Crouch / Low Block: &#8595; &nbsp; <b>A</b> Light &nbsp; <b>D</b> Heavy &nbsp; <b>W</b> Special &nbsp; <b>S</b> Block &nbsp; <b>P</b> Pause &nbsp; <b>M</b> Mute<br>',
    '<b>CONTROLS</b> — Move: &#8592; &#8594; &nbsp; Jump: &#8593; &nbsp; Crouch: &#8595; &nbsp; <b>Punch</b> A / S / D = Light / Med / Heavy &nbsp; <b>Kick</b> Z / X / C = Light / Med / Heavy &nbsp; <b>W</b> Special &nbsp; <b>SPACE</b> Block &nbsp; <b>P</b> Pause &nbsp; <b>M</b> Mute<br>')
rep('<span id="kbdonly">On a phone, touch buttons appear during fights.</span>',
    '<span id="kbdonly">On a phone, the arcade deck appears below the arena during fights.</span>')

# ================= script 1: touch state, buttons, kick pose, deck show/hide =================
rep('''   BROBOTS FIGHTER v2 — painted art + touch controls.
   Rendering/input layer only: engine, AI, numbers unchanged.''',
    '''   BROBOTS FIGHTER v3 — deck below the arena, bigger fighters, six-button layout.
   Rendering/input layer: art + touch deck. Engine changes live in the engine script.''')

rep("const TCH = { left: false, right: false, down: false, block: false, hit: { jump: false, light: false, heavy: false, spc: false } };",
    "const TCH = { left: false, right: false, down: false, block: false, hit: { jump: false, pl: false, pm: false, ph: false, kl: false, km: false, kh: false, spc: false } };")

rep("""bindBtn('tb-light', function(){ TCH.hit.light = true; }, function(){});
bindBtn('tb-heavy', function(){ TCH.hit.heavy = true; }, function(){});""",
    """bindBtn('tb-pl', function(){ TCH.hit.pl = true; }, function(){});
bindBtn('tb-pm', function(){ TCH.hit.pm = true; }, function(){});
bindBtn('tb-ph', function(){ TCH.hit.ph = true; }, function(){});
bindBtn('tb-kl', function(){ TCH.hit.kl = true; }, function(){});
bindBtn('tb-km', function(){ TCH.hit.km = true; }, function(){});
bindBtn('tb-kh', function(){ TCH.hit.kh = true; }, function(){});""")

# kicks reuse the attack pose with a leg-forward stretch + lean
rep("""  if (P.casting && !P.dashing) lx = Math.max(lx, 6);""",
    """  if (P.kick && ext > 0){ lx = 17 * ext; sx = 1 + 0.10 * ext; rot -= 0.07 * ext; ly -= 2 * ext; }
  if (P.casting && !P.dashing) lx = Math.max(lx, 6);""")

# deck is a flex row in the page flow; coarse-pointer devices get the touch layout
rep("""  const capable = ('ontouchstart' in window) || (navigator.maxTouchPoints > 0);
  setInterval(function(){
    const on = capable && (typeof G !== 'undefined') && G.screen === 'fight';
    ui.style.display = on ? 'block' : 'none';
  }, 200);""",
    """  const capable = ('ontouchstart' in window) || (navigator.maxTouchPoints > 0);
  if (capable && window.matchMedia && matchMedia('(pointer: coarse)').matches) document.body.classList.add('touch');
  setInterval(function(){
    const on = capable && (typeof G !== 'undefined') && G.screen === 'fight';
    ui.style.display = on ? 'flex' : 'none';
  }, 200);""")

# ================= engine: fighter scale =================
rep("""function defById(id){ for (let i = 0; i < FIGHTERS.length; i++) if (FIGHTERS[i].id === id) return FIGHTERS[i]; return FIGHTERS[0]; }""",
    """/* ---- v3: fighters ~1.4x bigger. Body + reach scale with the art; walk gets +15%
   so the big bodies don't feel sluggish. spdBase keeps v2's attack-timing ratios. ---- */
const FSCALE = 1.4;
for (let _fi = 0; _fi < FIGHTERS.length; _fi++){
  const _fd = FIGHTERS[_fi];
  _fd.spdBase = _fd.spd;
  _fd.h = Math.round(_fd.h * FSCALE);
  _fd.w = Math.round(_fd.w * FSCALE);
  _fd.reach = Math.round(_fd.reach * FSCALE);
  _fd.spd = Math.round(_fd.spd * 1.15 * 100) / 100;
}
function defById(id){ for (let i = 0; i < FIGHTERS.length; i++) if (FIGHTERS[i].id === id) return FIGHTERS[i]; return FIGHTERS[0]; }""")

# ================= engine: six-button attack model =================
rep("""const ATK = {
  light: { su: 5,  ac: 4, rc: 9,  dmg: 4.2, stun: 11, kb: 1.6 },
  heavy: { su: 11, ac: 5, rc: 17, dmg: 9.0, stun: 18, kb: 5.0 }
};""",
    """/* SF2 six-button model: tiers scale like v2's light->heavy (med = geometric midpoint);
   kicks trade speed for reach (+30%) and a touch more damage (+12%) vs punches. */
const ATK = {
  light: { su: 5,  ac: 4, rc: 9,  dmg: 4.2, stun: 11, kb: 1.6 },
  med:   { su: 7,  ac: 4, rc: 12, dmg: 6.2, stun: 14, kb: 2.8 },
  heavy: { su: 11, ac: 5, rc: 17, dmg: 9.0, stun: 18, kb: 5.0 }
};
const LIMB = {
  punch: { rf: 1.0, suM: 1.0,  rcM: 1.0,  dmgM: 1.0,  kbM: 1.0 },
  kick:  { rf: 1.3, suM: 1.2,  rcM: 1.15, dmgM: 1.12, kbM: 1.15 }
};
const TIER_RF = { light: 1.0, med: 1.15, heavy: 1.3 };""")

rep("""function startAttack(f, kind){
  const d = ATK[kind];
  const sf = clamp(3.1 / f.def.spd, 0.72, 1.35);
  f.atk = { kind: kind, su: Math.max(3, Math.round(d.su * sf)), ac: d.ac, rc: Math.round(d.rc * sf), dmg: d.dmg * f.def.pow * f.dmgM, stun: d.stun, kb: d.kb };
  f.t = 0; f.hasHit = false; f.atkPh = 'startup';
}""",
    """function startAttack(f, kind){
  const limb = kind.charAt(0) === 'k' ? 'kick' : 'punch';
  const tier = kind.charAt(1) === 'l' ? 'light' : (kind.charAt(1) === 'm' ? 'med' : 'heavy');
  const d = ATK[tier], L = LIMB[limb];
  const sf = clamp(3.1 / (f.def.spdBase || f.def.spd), 0.72, 1.35);
  f.atk = { kind: kind, limb: limb, tier: tier, rf: TIER_RF[tier] * L.rf,
    su: Math.max(3, Math.round(d.su * sf * L.suM)), ac: d.ac, rc: Math.round(d.rc * sf * L.rcM),
    dmg: d.dmg * L.dmgM * f.def.pow * f.dmgM, stun: d.stun, kb: d.kb * L.kbM };
  f.t = 0; f.hasHit = false; f.atkPh = 'startup';
}""")

rep("""function atkBox(f){
  const heavy = f.atk && f.atk.kind === 'heavy';
  const reach = f.def.reach * (heavy ? 1.3 : 1);
  return { x: f.face > 0 ? f.x + 8 : f.x - 8 - reach, y: f.y - f.def.h * 0.88, w: reach, h: f.def.h * 0.55 };
}""",
    """function atkBox(f){
  const reach = f.def.reach * (f.atk ? f.atk.rf : 1);
  return { x: f.face > 0 ? f.x + 8 : f.x - 8 - reach, y: f.y - f.def.h * 0.88, w: reach, h: f.def.h * 0.55 };
}""")

# hit feedback learns the 'med' tier (specials keep the old heavyweight treatment)
rep("  spark(contactX, contactY, kind === 'light' ? '#ffffff' : '#ffd23f', kind === 'light' ? 7 : 13);",
    "  spark(contactX, contactY, kind === 'light' ? '#ffffff' : (kind === 'med' ? '#ffe9a8' : '#ffd23f'), kind === 'light' ? 7 : (kind === 'med' ? 10 : 13));")
rep("  G.hitstop = Math.max(G.hitstop, kind === 'light' ? 3 : 5);",
    "  G.hitstop = Math.max(G.hitstop, kind === 'light' ? 3 : (kind === 'med' ? 4 : 5));")
rep("  if (kind === 'light') sfx.hit(); else { sfx.heavy(); G.shake = Math.max(G.shake, kind === 'heavy' ? 4 : 7); }",
    "  if (kind === 'light') sfx.hit(); else if (kind === 'med'){ sfx.hit(); G.shake = Math.max(G.shake, 2); } else { sfx.heavy(); G.shake = Math.max(G.shake, kind === 'heavy' ? 4 : 7); }")
# applyHit is called with the attack's tier for normal strikes
rep("      applyHit(f, foe, a.dmg, a.stun, a.kb, a.kind, false); f.hasHit = true;",
    "      applyHit(f, foe, a.dmg, a.stun, a.kb, a.tier, false); f.hasHit = true;")

# projectiles scale up with the bodies they launch from
rep("if (f.def.id === 'nonna') p = { kind: 'meatball', x: f.x + f.face * 30 - 13, y: f.y - f.def.h * 0.8, w: 26, h: 26,",
    "if (f.def.id === 'nonna') p = { kind: 'meatball', x: f.x + f.face * 42 - 18, y: f.y - f.def.h * 0.8, w: 36, h: 36,")
rep("else p = { kind: 'sonic', x: f.x + f.face * 32 - 18, y: f.y - f.def.h * 0.72, w: 36, h: 22,",
    "else p = { kind: 'sonic', x: f.x + f.face * 45 - 25, y: f.y - f.def.h * 0.72, w: 50, h: 31,")
rep("p = { kind: 'spray', x: f.face > 0 ? f.x + 30 : f.x - 30 - 84, y: f.y - 54, w: 84, h: 48,",
    "p = { kind: 'spray', x: f.face > 0 ? f.x + 42 : f.x - 42 - 118, y: f.y - f.def.h * 0.63, w: 118, h: 67,")
rep("p = { kind: 'wave', x: f.x + f.face * 40 - 24, y: FLOOR - 28, w: 48, h: 28,",
    "p = { kind: 'wave', x: f.x + f.face * 56 - 33, y: FLOOR - 39, w: 67, h: 39,")
rep("spark(f.x + f.face * 34, FLOOR - 4, '#c9b18a', 10);",
    "spark(f.x + f.face * 48, FLOOR - 4, '#c9b18a', 10);")
rep("const box = { x: f.face > 0 ? f.x : f.x - 58, y: f.y - f.def.h * 0.82, w: 58, h: f.def.h * 0.66 };",
    "const box = { x: f.face > 0 ? f.x : f.x - 81, y: f.y - f.def.h * 0.82, w: 81, h: f.def.h * 0.66 };")

# ================= engine: input =================
rep("function blankInput(){ return { move: 0, jump: false, crouch: false, block: false, atkL: false, atkH: false, spc: false }; }",
    "function blankInput(){ return { move: 0, jump: false, crouch: false, block: false, pL: false, pM: false, pH: false, kL: false, kM: false, kH: false, spc: false }; }")
rep("""  i.block = !!keys.KeyS || TCH.block;
  i.atkL = !!pressed.KeyA || TCH.hit.light;
  i.atkH = !!pressed.KeyD || TCH.hit.heavy;
  i.spc = !!pressed.KeyW || TCH.hit.spc;""",
    """  i.block = !!keys.Space || TCH.block;
  i.pL = !!pressed.KeyA || TCH.hit.pl;
  i.pM = !!pressed.KeyS || TCH.hit.pm;
  i.pH = !!pressed.KeyD || TCH.hit.ph;
  i.kL = !!pressed.KeyZ || TCH.hit.kl;
  i.kM = !!pressed.KeyX || TCH.hit.km;
  i.kH = !!pressed.KeyC || TCH.hit.kh;
  i.spc = !!pressed.KeyW || TCH.hit.spc;""")

rep("""      if (inp.atkL) startAttack(f, 'light');
      else if (inp.atkH) startAttack(f, 'heavy');""",
    """      if (inp.pL) startAttack(f, 'pl');
      else if (inp.pM) startAttack(f, 'pm');
      else if (inp.pH) startAttack(f, 'ph');
      else if (inp.kL) startAttack(f, 'kl');
      else if (inp.kM) startAttack(f, 'km');
      else if (inp.kH) startAttack(f, 'kh');""")
rep("""      if (inp.atkL && !f.atk) startAttack(f, 'light');
      else if (inp.atkH && !f.atk) startAttack(f, 'heavy');""",
    """      if (inp.pL && !f.atk) startAttack(f, 'pl');
      else if (inp.pM && !f.atk) startAttack(f, 'pm');
      else if (inp.pH && !f.atk) startAttack(f, 'ph');
      else if (inp.kL && !f.atk) startAttack(f, 'kl');
      else if (inp.kM && !f.atk) startAttack(f, 'km');
      else if (inp.kH && !f.atk) startAttack(f, 'kh');""")

# step(): clear the new touch edge-flags too
rep("  TCH.hit.jump = TCH.hit.light = TCH.hit.heavy = TCH.hit.spc = false;",
    "  TCH.hit.jump = TCH.hit.pl = TCH.hit.pm = TCH.hit.ph = TCH.hit.kl = TCH.hit.km = TCH.hit.kh = TCH.hit.spc = false;")

# ================= engine: AI uses the full six + scaled distance bands =================
rep("if (foe.atk && dist < 200 && Math.random() < ai.blockP * 0.24)",
    "if (foe.atk && dist < 280 && Math.random() < ai.blockP * 0.24)")
rep("    if (dist > 330){", "    if (dist > 462){")
rep("    } else if (dist > 150){", "    } else if (dist > 210){")
rep("""      else if (roll < atkP * 0.55){ ai.pulse = 'atkL'; ai.plan = 'idle'; ai.pt = 4; }
      else if (roll < atkP){ ai.pulse = 'atkH'; ai.plan = 'idle'; ai.pt = 4; }""",
    """      else if (roll < atkP){
        const ar = Math.random(), kbias = dist > 168 ? 0.18 : 0; /* outer pocket: lean on the longer kicks */
        ai.pulse = ar < 0.27 - kbias ? 'pL' : (ar < 0.47 - kbias ? 'pM' : (ar < 0.58 - kbias ? 'pH' : (ar < 0.76 ? 'kL' : (ar < 0.90 ? 'kM' : 'kH'))));
        ai.plan = 'idle'; ai.pt = 4;
      }""")
rep("""    else if (ai.pulse === 'atkL') inp.atkL = true;
    else if (ai.pulse === 'atkH') inp.atkH = true;
    else if (ai.pulse === 'spc') inp.spc = true;""",
    """    else if (ai.pulse === 'spc') inp.spc = true;
    else inp[ai.pulse] = true; /* six-button pulses share the input field names */""")
rep("  if (f.y < FLOOR - 30 && dist < 130 && ai.airAtk){ inp.atkL = true; ai.airAtk = false; }",
    "  if (f.y < FLOOR - 30 && dist < 182 && ai.airAtk){ inp[['pL', 'pM', 'kL'][irnd(0, 2)]] = true; ai.airAtk = false; }")

# ================= engine: pose learns limbs/tiers =================
rep("""    if (f.atk.kind === 'light') P.ext = v; else P.extH = v;""",
    """    P.ext = v;
    if (f.atk.tier === 'heavy') P.extH = v;
    if (f.atk.limb === 'kick') P.kick = true;""")
rep("const P = { walk: 0, crouch: f.state === 'crouch', block: (f.state === 'block' || f.state === 'blockstun'), hurt: f.state === 'hitstun', win: f.state === 'win', ext: 0, extH: 0, casting: false, dashing: false, t: f.t, animT: f.animT };",
    "const P = { walk: 0, crouch: f.state === 'crouch', block: (f.state === 'block' || f.state === 'blockstun'), hurt: f.state === 'hitstun', win: f.state === 'win', ext: 0, extH: 0, kick: false, casting: false, dashing: false, t: f.t, animT: f.animT };")

# ================= engine: on-screen controls text =================
rep("txt(c, 'ENTER pick · ARROWS move · A light · D heavy · W special · S block', W / 2, 478, 13, '#7d8791');",
    "txt(c, 'ENTER pick · ARROWS move · PUNCH A/S/D · KICK Z/X/C · W special · SPACE block', W / 2, 478, 13, '#7d8791');")
rep("statBar(c, 'SPD', cur.spd / 4.4, 590, py + 32);",
    "statBar(c, 'SPD', cur.spd / 5.1, 590, py + 32);")

# ================= sanity: no stale references =================
for stale in ['atkL', 'atkH', 'TCH.hit.light', 'TCH.hit.heavy', 'tb-light', 'tb-heavy']:
    assert stale not in html, 'STALE REF LEFT: ' + stale

open(DST, 'w').write(html)
print('v3 written: %d bytes (v2 was %d)' % (len(html), n0))
