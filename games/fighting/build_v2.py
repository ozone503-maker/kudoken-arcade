import base64, json, os, re, sys

BASE = os.path.expanduser('~/workspace/your_files/brobots-fighter')
ART = os.path.join(BASE, 'art')
IDS = ['ipo', 'erv', 'monkey', 'shockbot', 'nonna', 'buff', 'bull', 'tank']

# ---------- collect data URIs ----------
uris = {}
for fid in IDS:
    for suffix, key in [('', fid), ('-atk', fid + '-atk')]:
        p = os.path.join(ART, f'{fid}{suffix}.png')
        with open(p, 'rb') as fh:
            uris[key] = 'data:image/png;base64,' + base64.b64encode(fh.read()).decode()
    p = os.path.join(ART, f'stage-{fid}.jpg')
    with open(p, 'rb') as fh:
        uris['stage-' + fid] = 'data:image/jpeg;base64,' + base64.b64encode(fh.read()).decode()
print('URIs:', len(uris))

html = open(os.path.join(BASE, 'brobots-fighter-v1.html')).read()

def rep(old, new, count=1):
    global html
    assert html.count(old) >= 1, 'NOT FOUND: ' + old[:80]
    html = html.replace(old, new, count)

# ---------- 1. head: viewport + title + CSS ----------
rep('<meta name="viewport" content="width=device-width, initial-scale=1.0">',
    '<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">')
rep('<title>BROBOTS FIGHTER — Space Factory Showdown</title>',
    '<title>BROBOTS FIGHTER v2 — Space Factory Showdown</title>')
rep('html,body{margin:0;padding:0;background:#0b0b10;color:#d3dae0;font-family:"Courier New",monospace;}',
    'html,body{margin:0;padding:0;background:#0b0b10;color:#d3dae0;font-family:"Courier New",monospace;touch-action:none;overscroll-behavior:none;}')
rep('canvas{width:100%;height:auto;display:block;background:#14140f;border:2px solid #8e99a4;image-rendering:pixelated;}',
    'canvas{width:100%;height:auto;display:block;background:#14140f;border:2px solid #8e99a4;touch-action:none;-webkit-touch-callout:none;user-select:none;-webkit-user-select:none;}')
TOUCH_CSS = '''
  #stagewrap{position:relative;}
  #touchui{display:none;position:absolute;inset:0;pointer-events:none;z-index:5;}
  .tcl{position:absolute;bottom:8%;display:flex;flex-direction:column;gap:10px;}
  .tcl-left{left:12px;align-items:center;}
  .tcl-right{right:12px;align-items:center;}
  .trow{display:flex;gap:10px;justify-content:center;}
  .tbtn{pointer-events:auto;touch-action:none;-webkit-touch-callout:none;user-select:none;-webkit-user-select:none;
    background:rgba(8,10,14,0.52);border:2px solid rgba(211,218,224,0.65);color:#d3dae0;
    font-family:"Courier New",monospace;font-weight:bold;border-radius:50%;
    width:60px;height:60px;font-size:24px;line-height:1;padding:0;}
  .tbtn.act{border-radius:14px;width:76px;height:56px;font-size:12.5px;letter-spacing:0.5px;}
  .tbtn.on{background:rgba(79,227,174,0.5);border-color:#4fe3ae;color:#ffffff;}
  .tbtn.mini{position:absolute;top:12.5%;width:40px;height:40px;font-size:14px;border-radius:10px;}
  #tb-pause{left:calc(50% - 48px);}
  #tb-mute{left:calc(50% + 8px);}
'''
rep('  @media (max-width:640px){ #kbdonly{color:#ff9d94;font-weight:bold;} }',
    '  @media (max-width:640px){ #kbdonly{color:#ff9d94;font-weight:bold;} }' + TOUCH_CSS)

# ---------- 2. wrap canvas + touch overlay ----------
TOUCH_HTML = '''<div id="stagewrap">
<canvas id="game" width="960" height="540"></canvas>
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
rep('<canvas id="game" width="960" height="540"></canvas>', TOUCH_HTML)
rep('<span id="kbdonly">Best played with a keyboard.</span> Pick a fighter. Beat the ladder. Tank is waiting.',
    '<span id="kbdonly">On a phone, touch buttons appear during fights.</span> Pick a fighter. Beat the ladder. Tank is waiting.')

# ---------- 3. STAGES block -> painted art ----------
start = html.index('const STAGES = {')
endmark = '/* ---------------- fighter sprites'
end = html.index(endmark)
NEW_STAGES = '''/* ---------------- stages — painted art (v2) ---------------- */
function drawStageArt(c, id){
  const img = STAGE_ART[id];
  if (img && img._ok){ c.drawImage(img, 0, 0, W, H); return; }
  vgrad(c, 0, 0, W, H, [[0, '#101008'], [1, '#14140f']]);
  R(c, 0, FLOOR, W, H - FLOOR, '#23231c');
}
const STAGES = {
  tank:     function(c, t){ drawStageArt(c, 'tank'); },
  ipo:      function(c, t){ drawStageArt(c, 'ipo'); },
  erv:      function(c, t){ drawStageArt(c, 'erv'); },
  monkey:   function(c, t){ drawStageArt(c, 'monkey'); },
  shockbot: function(c, t){ drawStageArt(c, 'shockbot'); },
  nonna:    function(c, t){ drawStageArt(c, 'nonna'); },
  buff:     function(c, t){ drawStageArt(c, 'buff'); },
  bull:     function(c, t){ drawStageArt(c, 'bull'); }
};

'''
html = html[:start] + NEW_STAGES + html[end:]

# ---------- 4. sprite call -> art renderer ----------
rep('  SPRITES[f.def.id](c, f, computePose(f));',
    '  drawFighterArt(c, f, computePose(f));')

# ---------- 5. playerInput merges touch ----------
OLD_PI = """function playerInput(){
  const i = blankInput();
  i.move = (keys.ArrowRight ? 1 : 0) - (keys.ArrowLeft ? 1 : 0);
  i.jump = !!pressed.ArrowUp;
  i.crouch = !!keys.ArrowDown;
  i.block = !!keys.KeyS;
  i.atkL = !!pressed.KeyA;
  i.atkH = !!pressed.KeyD;
  i.spc = !!pressed.KeyW;
  return i;
}"""
NEW_PI = """function playerInput(){
  const i = blankInput();
  i.move = (keys.ArrowRight || TCH.right ? 1 : 0) - (keys.ArrowLeft || TCH.left ? 1 : 0);
  i.jump = !!pressed.ArrowUp || TCH.hit.jump;
  i.crouch = !!keys.ArrowDown || TCH.down;
  i.block = !!keys.KeyS || TCH.block;
  i.atkL = !!pressed.KeyA || TCH.hit.light;
  i.atkH = !!pressed.KeyD || TCH.hit.heavy;
  i.spc = !!pressed.KeyW || TCH.hit.spc;
  return i;
}"""
rep(OLD_PI, NEW_PI)

# ---------- 6. step() clears touch edge flags with pressed ----------
rep('  for (const k in pressed) delete pressed[k];',
    '  for (const k in pressed) delete pressed[k];\n  TCH.hit.jump = TCH.hit.light = TCH.hit.heavy = TCH.hit.spc = false;')

# ---------- 7. art + touch script (inserted before the game script) ----------
ART_JS = r'''
/* ============================================================
   BROBOTS FIGHTER v2 — painted art + touch controls.
   Rendering/input layer only: engine, AI, numbers unchanged.
   ============================================================ */
const ART_URIS = __URIS__;
const ART = {}, ART_ATK = {}, STAGE_ART = {}, SILH = {};
function makeSilh(img, col){
  try {
    const cv = document.createElement('canvas');
    cv.width = img.naturalWidth; cv.height = img.naturalHeight;
    const g = cv.getContext('2d');
    g.drawImage(img, 0, 0);
    g.globalCompositeOperation = 'source-in';
    g.fillStyle = col; g.fillRect(0, 0, cv.width, cv.height);
    return cv;
  } catch (e) { return null; }
}
function regArt(store, key, uri, silhKey){
  const img = new Image();
  img.onload = function(){
    img._ok = true;
    if (silhKey){ SILH[silhKey + '_w'] = makeSilh(img, '#ffffff'); SILH[silhKey + '_r'] = makeSilh(img, '#ff5a4e'); }
  };
  img.src = uri;
  store[key] = img;
  return img;
}
(function loadArt(){
  for (const k in ART_URIS){
    if (k.indexOf('stage-') === 0) regArt(STAGE_ART, k.slice(6), ART_URIS[k], null);
    else if (k.indexOf('-atk') > 0) regArt(ART_ATK, k.slice(0, -4), ART_URIS[k], k);
    else regArt(ART, k, ART_URIS[k], k);
  }
})();
/* per-fighter on-screen height factor (local units = def.h * factor) */
const ART_SCALE = { ipo: 1.12, erv: 1.16, monkey: 1.10, shockbot: 1.12, nonna: 1.12, buff: 1.12, bull: 0.98, tank: 1.08 };
function drawFighterArt(c, f, P){
  const id = f.def.id;
  let img = ART[id], key = id;
  const ext = Math.max(P.ext, P.extH);
  const useAtk = ART_ATK[id] && (ext >= 0.9 || P.dashing || (P.casting && f.t >= 4 && f.t <= 20));
  if (useAtk){ img = ART_ATK[id]; key = id + '-atk'; }
  if (!img || !img._ok) return;
  let src = img;
  if (f.flash > 0){
    const s = SILH[key + (f.flash % 4 < 2 ? '_w' : '_r')];
    if (s) src = s;
  }
  const th = f.def.h * (ART_SCALE[id] || 1.12);
  const tw = th * (img.naturalWidth / img.naturalHeight);
  let lx = 0, ly = 0, sx = 1, rot = 0;
  if (f.state === 'walk'){ rot = P.walk * 0.05; ly = -Math.abs(Math.sin(f.animT * 0.32)) * 3; }
  if (P.dashing){ lx = 18; rot += 0.08; sx = 1.07; }
  else if (ext > 0){ lx = 15 * ext; sx = 1 + 0.06 * ext; }
  else if (ext < 0){ lx = 6 * ext; }
  if (P.casting && !P.dashing) lx = Math.max(lx, 6);
  if (P.block) lx -= 4;
  if (P.hurt) lx -= 3;
  if (P.win) ly = -Math.abs(Math.sin(f.animT * 0.18)) * 5;
  c.save();
  c.translate(lx, ly);
  if (rot) c.rotate(rot);
  if (sx !== 1) c.scale(sx, 1);
  c.drawImage(src, -tw / 2, -th, tw, th);
  c.restore();
}

/* ---------------- touch controls ---------------- */
const TCH = { left: false, right: false, down: false, block: false, hit: { jump: false, light: false, heavy: false, spc: false } };
const _touchMap = {}; /* touch identifier -> element */
function bindBtn(id, on, off){
  const el = document.getElementById(id);
  if (!el) return;
  function start(e){
    e.preventDefault();
    try { initAudio(); } catch (err) {}
    for (let i = 0; i < e.changedTouches.length; i++) _touchMap[e.changedTouches[i].identifier] = el;
    el.classList.add('on'); on();
  }
  function end(e){
    for (let i = 0; i < e.changedTouches.length; i++){
      if (_touchMap[e.changedTouches[i].identifier] === el) delete _touchMap[e.changedTouches[i].identifier];
    }
    let still = false;
    for (const k in _touchMap) if (_touchMap[k] === el) still = true;
    if (!still){ el.classList.remove('on'); off(); }
  }
  el.addEventListener('touchstart', start, { passive: false });
  el.addEventListener('touchend', end, { passive: false });
  el.addEventListener('touchcancel', end, { passive: false });
  el.addEventListener('mousedown', function(e){ e.preventDefault(); el.classList.add('on'); on(); });
  el.addEventListener('mouseup', function(){ el.classList.remove('on'); off(); });
  el.addEventListener('mouseleave', function(){ if (el.classList.contains('on')){ el.classList.remove('on'); off(); } });
  el.addEventListener('contextmenu', function(e){ e.preventDefault(); });
}
bindBtn('tb-left',  function(){ TCH.left = true; },  function(){ TCH.left = false; });
bindBtn('tb-right', function(){ TCH.right = true; }, function(){ TCH.right = false; });
bindBtn('tb-down',  function(){ TCH.down = true; },  function(){ TCH.down = false; });
bindBtn('tb-block', function(){ TCH.block = true; }, function(){ TCH.block = false; });
bindBtn('tb-up',    function(){ TCH.hit.jump = true; }, function(){});
bindBtn('tb-light', function(){ TCH.hit.light = true; }, function(){});
bindBtn('tb-heavy', function(){ TCH.hit.heavy = true; }, function(){});
bindBtn('tb-spc',   function(){ TCH.hit.spc = true; }, function(){});
bindBtn('tb-pause', function(){ pressed.KeyP = 1; }, function(){});
bindBtn('tb-mute',  function(){ pressed.KeyM = 1; }, function(){});
/* canvas taps drive the same mouse state the menus already use */
(function(){
  const cv = document.getElementById('game');
  if (!cv) return;
  let lastTouchAt = 0;
  function pos(t){
    const r = cv.getBoundingClientRect();
    return { x: (t.clientX - r.left) * (960 / r.width), y: (t.clientY - r.top) * (540 / r.height) };
  }
  cv.addEventListener('touchstart', function(e){
    e.preventDefault(); lastTouchAt = Date.now();
    try { initAudio(); } catch (err) {}
    const p = pos(e.changedTouches[0]);
    mouse.x = p.x; mouse.y = p.y; mouse.clicked = true;
  }, { passive: false });
  cv.addEventListener('touchmove', function(e){
    e.preventDefault();
    const p = pos(e.changedTouches[0]);
    mouse.x = p.x; mouse.y = p.y;
  }, { passive: false });
  cv.addEventListener('mousedown', function(e){
    if (Date.now() - lastTouchAt < 700){ e.stopImmediatePropagation(); e.preventDefault(); }
  }, true);
  cv.addEventListener('contextmenu', function(e){ e.preventDefault(); });
})();
/* show the pad only during fights, only on touch-capable devices */
(function(){
  const ui = document.getElementById('touchui');
  if (!ui) return;
  const capable = ('ontouchstart' in window) || (navigator.maxTouchPoints > 0);
  setInterval(function(){
    const on = capable && (typeof G !== 'undefined') && G.screen === 'fight';
    ui.style.display = on ? 'block' : 'none';
  }, 200);
})();
'''
art_script = '<script>\n' + ART_JS.replace('__URIS__', json.dumps(uris)) + '\n</script>\n'
rep("<script>\n'use strict';", art_script + "<script>\n'use strict';")

out = os.path.join(BASE, 'brobots-fighter-v2.html')
with open(out, 'w') as fh:
    fh.write(html)
print('WROTE', out, os.path.getsize(out), 'bytes =', round(os.path.getsize(out) / 1048576, 2), 'MB')
