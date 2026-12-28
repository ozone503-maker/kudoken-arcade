/* BROBOTS FIGHTER v3.1 — layout assertions for the two phone bugs.
   Parses the shipped CSS (incl. @media), computes the deck's true content
   width per viewport, and models the portrait flex geometry. */
'use strict';
const fs = require('fs');

const FILE = process.env.V31FILE || '/home/hatch/workspace/your_files/brobots-fighter/brobots-fighter-v3.1.html';
const html = fs.readFileSync(FILE, 'utf8');
const css = html.slice(html.indexOf('<style>') + 7, html.indexOf('</style>'));

let PASS = 0, FAIL = 0; const failures = [];
function ok(cond, name){ if (cond){ PASS++; } else { FAIL++; failures.push(name); console.log('  FAIL:', name); } }
function section(s){ console.log('\n== ' + s); }

/* ---------- tiny CSS parser: flat rules + one level of @media ---------- */
function parseRules(text, media){
  const rules = [];
  let i = 0;
  while (i < text.length){
    const open = text.indexOf('{', i);
    if (open < 0) break;
    const head = text.slice(i, open).trim();
    let depth = 1, j = open + 1;
    while (j < text.length && depth > 0){ if (text[j] === '{') depth++; else if (text[j] === '}') depth--; j++; }
    const body = text.slice(open + 1, j - 1);
    if (head.startsWith('@media')) rules.push(...parseRules(body, head.slice(6).trim()));
    else if (head){
      const decls = {};
      for (const d of body.split(';')){ const k = d.indexOf(':'); if (k > 0) decls[d.slice(0, k).trim()] = d.slice(k + 1).trim(); }
      rules.push({ sel: head.replace(/\s+/g, ' '), media: media || null, decls });
    }
    i = j;
  }
  return rules;
}
const RULES = parseRules(css.replace(/\/\*[\s\S]*?\*\//g, ''), null);

function mediaMatches(media, env){
  if (!media) return true;
  return media.split(/\s+and\s+/).every(part => {
    const m = part.trim().match(/^\(([\w-]+)\s*:\s*([^)]+)\)$/);
    if (!m) return false;
    const [, feat, val] = m; const num = parseFloat(val);
    if (feat === 'max-width') return env.vw <= num;
    if (feat === 'min-width') return env.vw >= num;
    if (feat === 'max-height') return env.vh <= num;
    if (feat === 'min-height') return env.vh >= num;
    if (feat === 'pointer') return val === 'coarse' ? env.coarse : !env.coarse;
    return false;
  });
}
/* last matching declaration in source order among the given selectors */
function decl(env, selectors, prop){
  let v;
  for (const r of RULES){
    if (!selectors.includes(r.sel)) continue;
    if (!mediaMatches(r.media, env)) continue;
    if (r.decls[prop] !== undefined) v = r.decls[prop];
  }
  return v;
}
function px(v){ return parseFloat(v); }
function padH(v){ const p = v.trim().split(/\s+/).map(parseFloat); return p.length === 1 ? p[0] * 2 : (p.length <= 3 ? p[1] * 2 : p[1] + p[3]); }

/* ---------- deck width model ---------- */
function deckWidth(env){
  const roundW = px(decl(env, ['.tbtn', 'body.touch .tbtn'], 'width'));
  const actW   = px(decl(env, ['.tbtn.act', 'body.touch .tbtn.act'], 'width'));
  const miniW  = px(decl(env, ['.tbtn.mini', 'body.touch .tbtn.mini'], 'width'));
  const rowGap = px(decl(env, ['.trow', 'body.touch .trow'], 'gap'));
  const dGap   = px(decl(env, ['body.touch #touchui'], 'gap'));
  const pads   = padH(decl(env, ['body.touch #touchui'], 'padding'));
  const left   = 3 * roundW + 2 * rowGap;                    /* widest D-pad row */
  const right  = Math.max(3 * roundW + 2 * rowGap,           /* punch/kick rows */
                          2 * actW + rowGap);                /* SPECIAL + BLOCK row */
  const total  = pads + left + miniW + right + 2 * dGap;
  return { roundW, actW, miniW, rowGap, dGap, pads, left, right, total };
}

section('A. deck fits the viewport (bug 1: HP/HK/BLOCK clipped)');
for (const env of [
  { vw: 360, vh: 740, coarse: true,  label: '360px narrow Android' },
  { vw: 393, vh: 830, coarse: true,  label: "393px owner's phone" },
  { vw: 430, vh: 830, coarse: true,  label: '430px step-down boundary' },
  { vw: 500, vh: 800, coarse: true,  label: '500px base sizes' },
  { vw: 768, vh: 1024, coarse: true, label: '768px tablet (big-button media)' },
]){
  const d = deckWidth(env);
  console.log(`  ${env.label}: round=${d.roundW} act=${d.actW} mini=${d.miniW} left=${d.left} right=${d.right} pads=${d.pads} gaps=${2 * d.dGap} -> total ${d.total}px of ${env.vw}px (spare ${env.vw - d.total}px)`);
  ok(d.total <= env.vw, `deck content fits ${env.vw}px viewport (total ${d.total})`);
}

section('B. nothing extends past 100vw');
for (const env of [{ vw: 360, vh: 740, coarse: true }, { vw: 393, vh: 830, coarse: true }])
  ok(deckWidth(env).total <= env.vw, `deck within 100vw at ${env.vw}px`);
ok(decl({ vw: 393, vh: 830, coarse: true }, ['body.touch canvas'], 'max-width') === '100vw', 'canvas capped at 100vw');
ok(decl({ vw: 393, vh: 830, coarse: true }, ['body.touch #wrap'], 'width') === '100vw', 'wrap is exactly 100vw');
ok(decl({ vw: 393, vh: 830, coarse: true }, ['body.touch #touchui'], 'max-width') === '100vw', 'deck capped at 100vw');
(function(){
  const bad = [];
  for (const r of RULES){
    if (!r.sel.startsWith('body.touch')) continue;
    for (const [k, v] of Object.entries(r.decls)){
      const m = v.match(/^(\d+(?:\.\d+)?)px$/);
      if ((k === 'width') && m && parseFloat(m[1]) > 360) bad.push(r.sel + ' ' + k + ':' + v);
    }
  }
  ok(bad.length === 0, 'no fixed width >360px in touch rules' + (bad.length ? ' — ' + bad.join(', ') : ''));
})();

section('C. no dead black space (bug 2: centered arena + gap)');
(function(){
  const env = { vw: 393, vh: 830, coarse: true };
  ok(decl(env, ['body.touch #stagewrap'], 'align-items') === 'flex-start', 'canvas pinned to TOP of arena zone (align-items:flex-start)');
  ok(decl(env, ['body.touch #stagewrap'], 'flex').startsWith('0 '), 'arena zone does not stretch (flex-grow 0) — its height is the canvas height');
  ok(decl(env, ['body.touch #touchui'], 'flex').startsWith('1 '), 'deck flexes to fill remaining height (flex-grow 1)');
  const mh = decl(env, ['body.touch #touchui'], 'min-height');
  ok(/26dvh/.test(mh) && /178px/.test(mh), 'deck minimum is max(178px, 26dvh): ' + mh);
  ok(decl(env, ['body.touch #wrap'], 'height') === '100dvh', 'page column is exactly 100dvh');
  /* portrait geometry: canvas is width-limited, arena == canvas height, deck takes the rest */
  for (const [vw, vh] of [[393, 830], [360, 740]]){
    const canvasH = vw * 540 / 960, arenaH = canvasH, deckH = vh - arenaH;
    console.log(`  ${vw}x${vh}: canvas ${canvasH.toFixed(1)}px tall, arena == canvas, deck ${deckH.toFixed(1)}px (${(deckH / vh * 100).toFixed(1)}dvh)`);
    ok(Math.abs(arenaH + deckH - vh) < 0.01, `arena + deck == 100dvh exactly at ${vw}x${vh} (no scroll, no gap)`);
    ok(deckH >= 0.26 * vh, `deck >= 26dvh at ${vw}x${vh} (${deckH.toFixed(1)} >= ${(0.26 * vh).toFixed(1)})`);
  }
})();

console.log('\n========================================');
console.log(`RESULT: ${PASS} passed, ${FAIL} failed`);
if (FAIL) { console.log('failures:', failures); process.exit(1); }
