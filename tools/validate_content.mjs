#!/usr/bin/env node
// Content validator: checks every card in content/*.js against the deck schema
// and confirms index.html carries the same content (build_content.py was run).
// Usage: node tools/validate_content.mjs [--strict]   (--strict: warnings fail too)
import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { resolve, dirname, basename } from 'node:path';
import { fileURLToPath } from 'node:url';
import { Script } from 'node:vm';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const strict = process.argv.includes('--strict');
const errors = [], warns = [];
const err = (where, msg) => errors.push(`${where}: ${msg}`);
const warn = (where, msg) => warns.push(`${where}: ${msg}`);

// ---- schema ----
const FX = new Set(['cash', 'appr', 'econ', 'stab', 'unrest', 'rep', 'health', 'tech', 'mil', 'intel', 'soft', 'hard']);
const MIN = new Set(['eko', 'sag', 'ist', 'dis', 'egi', 'sav']);
const LANDS = { events: null, events_anadolu: 'anadolu', events_ada: 'ada', events_col: 'col' };
const NPCS = new Set(readdirSync(resolve(root, 'assets/npc')).map(f => basename(f, '.webp')));
const CARD_KEYS = new Set(['id', 'art', 'title', 'text', 'opts', 'npc', 'land', 'who', 'kind', 'rival', 'wx']);
const WEATHER = new Set(['storm', 'rain', 'sand', 'heat', 'snow', 'quake']);
const OPT_KEYS = new Set(['l', 'fx', 'd', 'ch', 'loy', 'loyAll', 'run', 'build']);
// lasting landmarks a decision can leave on the island: the keys of World's MARKS table in index.html
const MARKS = new Set([...(readFileSync(resolve(root, 'index.html'), 'utf8').match(/const MARKS = \{([^}]*)\}/) || ['', ''])[1].matchAll(/(\w+):/g)].map(m => m[1]));
const LIMITS = { title: 32, label: 34, text: 190 }; // what fits a 360 px phone card without wrapping badly

const isNum = v => typeof v === 'number' && Number.isFinite(v);
const isStr = v => typeof v === 'string' && v.trim().length > 0;

function checkFx(where, fx) {
  if (fx == null) return;
  if (typeof fx !== 'object') return err(where, 'fx must be an object');
  for (const [k, v] of Object.entries(fx)) {
    if (!FX.has(k)) err(where, `unknown fx key "${k}"`);
    else if (!isNum(v)) err(where, `fx.${k} must be a number`);
    else if (Math.abs(v) > 20) warn(where, `fx.${k} = ${v} is unusually large`);
  }
}
function checkProb(where, p, { open = false } = {}) {
  if (p === undefined) return;
  if (typeof p === 'function') { // dynamic odds, e.g. G => clamp(G.v.tech / 90, .15, .9): sample weak and strong states
    for (const G of [mockWeak, mock]) { let v; try { v = p(G); } catch (e) { return err(where, `p(G) threw: ${e.message}`); } checkProb(where, v, { open }); }
    return;
  }
  if (!isNum(p) || p <= 0 || p > 1 || (open && p >= 1)) err(where, `p must be in (0, 1${open ? ')' : ']'}, got ${p}`);
}
function checkOpt(where, o) {
  if (!o || typeof o !== 'object') return err(where, 'option must be an object');
  for (const k of Object.keys(o)) if (!OPT_KEYS.has(k)) err(where, `unknown option key "${k}"`);
  if (!isStr(o.l)) err(where, 'option needs a label (l)');
  else if (o.l.length > LIMITS.label) warn(where, `label is ${o.l.length} chars (> ${LIMITS.label}): "${o.l}"`);
  checkFx(where, o.fx);
  if (o.d) {
    const d = o.d;
    if (!Number.isInteger(d.in) || d.in < 1 || d.in > 8) err(where, `d.in must be an integer 1..8, got ${d.in}`);
    if (!isStr(d.msg)) err(where, 'delayed effect needs a message (d.msg)');
    checkFx(where + ' d', d.fx); checkProb(where + ' d', d.p);
  }
  if (o.ch) {
    const c = o.ch; checkProb(where + ' ch', c.p, { open: true });
    if (c.p === undefined) err(where, 'chance needs p');
    for (const side of ['w', 'f']) {
      const s = c[side]; if (!s || typeof s !== 'object') { err(where, `chance needs ${side}`); continue; }
      if (!isStr(s.m)) err(where, `ch.${side} needs a message (m)`);
      checkFx(`${where} ch.${side}`, s.fx);
      if (s.run !== undefined && typeof s.run !== 'function') err(where, `ch.${side}.run must be a function`);
    }
  }
  if (o.loy !== undefined) {
    if (!o.loy || typeof o.loy !== 'object') err(where, 'loy must be an object');
    else for (const [k, v] of Object.entries(o.loy)) { if (!MIN.has(k)) err(where, `loy: unknown ministry "${k}"`); if (!isNum(v)) err(where, `loy.${k} must be a number`); }
  }
  if (o.loyAll !== undefined && !isNum(o.loyAll)) err(where, 'loyAll must be a number');
  if (o.run !== undefined && typeof o.run !== 'function') err(where, 'run must be a function');
  if (o.build !== undefined && !MARKS.has(o.build)) err(where, `build "${o.build}" is not a landmark (${[...MARKS].join(', ')})`);
}
function checkCard(where, c, { land, mock } = {}) {
  if (!c || typeof c !== 'object') return err(where, 'card must be an object');
  for (const k of Object.keys(c)) if (!CARD_KEYS.has(k)) err(where, `unknown card key "${k}"`);
  if (!isStr(c.art)) err(where, 'card needs art (emoji)');
  if (!isStr(c.title)) err(where, 'card needs a title');
  else if (c.title.length > LIMITS.title) warn(where, `title is ${c.title.length} chars (> ${LIMITS.title})`);
  let text = c.text;
  if (typeof text === 'function') { try { text = text(mock); } catch (e) { err(where, `text(G) threw: ${e.message}`); text = 'x'; } }
  if (!isStr(text)) err(where, 'card needs text');
  else { if (text.length > LIMITS.text) warn(where, `text is ${text.length} chars (> ${LIMITS.text})`); if (/undefined|NaN|\[object/.test(text)) err(where, `text renders badly: "${text}"`); }
  if (c.npc !== undefined && !NPCS.has(c.npc)) err(where, `npc "${c.npc}" has no portrait in assets/npc`);
  if (c.wx !== undefined && !WEATHER.has(c.wx)) err(where, `wx "${c.wx}" is not a weather (${[...WEATHER].join(', ')})`);
  if (c.who !== undefined && !MIN.has(c.who)) err(where, `who "${c.who}" is not a ministry`);
  if (land !== undefined && (c.land || null) !== land) err(where, `land is "${c.land}" but the file is for "${land}"`);
  if (!Array.isArray(c.opts) || c.opts.length < 2 || c.opts.length > 4) return err(where, `needs 2..4 options, has ${c.opts && c.opts.length}`);
  const labels = new Set();
  c.opts.forEach((o, i) => { checkOpt(`${where} opt${i + 1}`, o); if (o && labels.has(o.l)) err(where, `duplicate option label "${o.l}"`); labels.add(o && o.l); });
}

// ---- load ----
const read = n => readFileSync(resolve(root, 'content', `${n}.js`), 'utf8');
const mockRival = (k, n) => ({ k, name: `Rakip${n}`, leader: `Lider${n}`, rel: 0 });
const V = n => Object.fromEntries([...FX].map(k => [k, n]));
const mkG = n => ({
  rivals: [mockRival('pel', 1), mockRival('zum', 2), mockRival('buz', 3)],
  min: Object.fromEntries([...MIN].map(k => [k, { name: `Bakan-${k}`, loy: 60 }])),
  country: { core: 'Test', full: 'Test Cumhuriyeti' }, v: V(n), t: 3, cash: 5, appr: 50, rng: () => .5,
});
const mock = mkG(100), mockWeak = mkG(0);
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const ids = new Map();
let total = 0;
for (const [file, land] of Object.entries(LANDS)) {
  let deck;
  try { deck = new Function('clamp', `return [${read(file)}];`)(clamp); } catch (e) { err(`content/${file}.js`, `does not parse: ${e.message}`); continue; }
  deck.forEach((c, i) => {
    const where = `${file}#${c && c.id || i}`;
    if (!isStr(c && c.id)) err(where, 'card needs an id');
    else if (ids.has(c.id)) err(where, `duplicate id (also in ${ids.get(c.id)})`);
    else ids.set(c.id, file);
    checkCard(where, c, { land, mock }); total++;
  });
}
// neighbour arcs: 3 steps per leader, step 3 branches on relationship
let stories = {};
try {
  stories = new Function('rel', 'clamp', `return {${read('rival_stories')}};`)((R, n, msg) => { R.rel += n; return msg; }, clamp);
} catch (e) { err('content/rival_stories.js', `does not parse: ${e.message}`); }
for (const [k, steps] of Object.entries(stories)) {
  if (!Array.isArray(steps) || steps.length !== 3) { err(`rival_stories.${k}`, 'needs exactly 3 steps'); continue; }
  steps.forEach((fn, s) => {
    for (const rel of s === 2 ? [60, -60] : [0]) {
      const where = `rival_stories.${k}[${s + 1}]${s === 2 ? (rel > 0 ? ' friend' : ' rival') : ''}`;
      const R = { ...mockRival(k, 1), rel };
      let card; try { card = fn(mock, R, 0); } catch (e) { err(where, `threw: ${e.message}`); continue; }
      checkCard(where, card, { mock });
      if (card && card.kind !== 'rival') err(where, 'kind must be "rival"');
      (card && card.opts || []).forEach((o, i) => { if (typeof o.run === 'function') { try { const m = o.run(mock); if (m !== undefined && typeof m !== 'string') err(where, `opt${i + 1}.run must return a string`); } catch (e) { err(where, `opt${i + 1}.run threw: ${e.message}`); } } });
      total++;
    }
  });
}

// ---- index.html in sync with content/ ----
const html = readFileSync(resolve(root, 'index.html'), 'utf8');
for (const name of [...Object.keys(LANDS), 'rival_stories']) {
  const m = html.match(new RegExp(`/\\*@content:${name}\\*/\\n([\\s\\S]*?)\\n\\s*/\\*@end\\*/`));
  if (!m) { err('index.html', `missing /*@content:${name}*/ block`); continue; }
  const want = read(name).split('\n').filter(l => l.trim() && !l.trimStart().startsWith('//')).join('\n');
  if (m[1] !== want) err('index.html', `content "${name}" is stale: run python3 tools/build_content.py`);
}
// every inline <script> must at least compile (catches e.g. a // comment swallowing the rest of a one-line statement)
[...html.matchAll(/<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/g)].forEach((m, i) => {
  try { new Script(m[1], { filename: `index.html <script #${i + 1}>` }); }
  catch (e) { const line = html.slice(0, m.index).split('\n').length; err('index.html', `<script #${i + 1}> (starts at line ${line}) does not compile: ${e.message}`); }
});
// a trailing // comment that swallowed code: "x(); // note let y = 1;" compiles but silently drops y
// (quotes are allowed in the comment tail, so "x(); // note y('a'); z();" is caught too; URLs are skipped)
html.split('\n').forEach((line, i) => { const m = line.match(/[;}{)]\s*\/\/ (?!.*:\/\/)(.*)$/); if (m && (/;\s*(let|const|var|function|return|if|for|await)\b/.test(m[1]) || /\b[\w.$]+\([^)]*\);\s*(\S|$)/.test(m[1]))) err('index.html', `line ${i + 1}: code inside a // comment: "${m[1].slice(0, 80)}"`); });
for (const f of ['events', 'npc', 'rivals']) if (!existsSync(resolve(root, 'assets', f))) err('assets', `missing assets/${f}`);

// ---- report ----
console.log(`checked ${total} cards (${ids.size} deck ids, ${Object.keys(stories).length} neighbour arcs)`);
if (warns.length) { console.log(`\n${warns.length} warning(s):`); warns.forEach(w => console.log('  ⚠ ' + w)); }
if (errors.length) { console.log(`\n${errors.length} error(s):`); errors.forEach(e => console.log('  ✖ ' + e)); }
if (!errors.length && !warns.length) console.log('content OK');
process.exit(errors.length || (strict && warns.length) ? 1 : 0);
