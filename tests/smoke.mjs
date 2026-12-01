// Smoke test: loads the game headless, checks determinism and auto-plays a full run.
// Usage: node tests/smoke.mjs [--three /path/to/three.min.js] [--shots dir]
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import { readFileSync, mkdirSync, existsSync } from 'node:fs';
import { resolve } from 'node:path';

const arg = k => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : null; };
const LOCAL_THREE = 'node_modules/three/build/three.min.js';
const threePath = arg('--three') || (existsSync(LOCAL_THREE) ? LOCAL_THREE : null), shots = arg('--shots');
if (shots) mkdirSync(shots, { recursive: true });
const html = readFileSync(resolve('index.html'), 'utf8');

const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'] });
const page = await browser.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1 });
const errors = [];
page.on('pageerror', e => errors.push('pageerror: ' + e.message));
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|Failed to load resource/.test(m.text())) errors.push('console: ' + m.text()); });
await page.route('**/*', r => {
  const u = r.request().url();
  if (u.startsWith('http://game.local/')) return r.fulfill({ contentType: 'text/html', body: '<!doctype html><html><head><meta charset="utf-8"></head><body>' + html + '</body></html>' });
  if (threePath && u.includes('three.min.js')) return r.fulfill({ contentType: 'application/javascript', body: readFileSync(threePath) });
  if (u.includes('fonts.g')) return r.abort();
  return r.continue();
});
await page.goto('http://game.local/');
await page.waitForSelector('#go');

// 1) Determinism: same seed + same policy => identical state; different seed => different.
const det = await page.evaluate(() => {
  const { Sim } = window.BS;
  const run = (seed, smart) => {
    const G = Sim.create(seed, 'yok'); const ks = ['eko', 'sag', 'ist', 'dis', 'egi', 'sav'];
    while (!G.over && G.t < 18) {
      const { cards } = Sim.beginTurn(G);
      for (const c of cards) {
        // "sensible" policy: cheapest option by cash; falls back to option 0
        let best = 0; c.opts.forEach((o, i) => { if (((o.fx && o.fx.cash) || 0) > ((c.opts[best].fx && c.opts[best].fx.cash) || 0)) best = i; });
        Sim.choose(G, c, smart ? best : 0); if (G.over) break;
      }
      if (G.over) break;
      const spend = smart && G.cash < 2 ? G.tokens - 1 : G.tokens;
      for (let i = 0; i < spend; i++) G.alloc[ks[i % 6]]++;
      const mv = ['diplo', 'ekonomi', 'gozdagi', 'casus', 'geri'].find(k => Sim.canAfford(G, k));
      Sim.resolve(G, mv);
    }
    return JSON.stringify({ t: G.t, over: G.over, v: G.v, appr: G.appr, cash: G.cash, log: G.log.length, score: Sim.score(G) });
  };
  const seeds = ['ALPHA', 'BETA', 'GAMMA', 'DELTA', 'GUN-2026-11-29'];
  const res = seeds.flatMap(s => [[s + ' naive', run(s, false)], [s + ' smart', run(s, true)]]);
  // replay check: record a smart run, rebuild it from the action log, compare
  const G1 = Sim.create('REPLAY', 'yok'), turns = []; const ks = ['eko', 'sag', 'ist', 'dis', 'egi', 'sav'];
  while (!G1.over && G1.t < 10) { const { cards } = Sim.beginTurn(G1); const T = { c: [], a: null, m: null }; for (const c of cards) { T.c.push(0); Sim.choose(G1, c, 0); if (G1.over) break; } if (G1.over) break; for (let i = 0; i < G1.tokens - 1; i++) G1.alloc[ks[i % 6]]++; T.a = { ...G1.alloc }; T.m = ['diplo', 'ekonomi', 'geri'].find(k => Sim.canAfford(G1, k)); Sim.resolve(G1, T.m); turns.push(T); }
  const G2 = Sim.replay('REPLAY', 'yok', turns.filter((_, i) => i < turns.length));
  const sig = G => JSON.stringify({ t: G.t, v: G.v, a: G.appr, c: G.cash, m: G.mission && G.mission.t, md: G.missionsDone });
  const A1 = Sim.create('ANA', 'yok', 'anadolu'); const an = A1.country.full === 'Misafirperver Anadolu Cumhuriyeti' && A1.nazar === true;
  return { an, same: run('ALPHA') === run('ALPHA'), diff: run('ALPHA') !== run('BETA'), replay: sig(G1) === sig(G2), res };
});
console.log('determinism same:', det.same, 'different seeds differ:', det.diff, 'replay matches:', det.replay, 'anadolu ok:', det.an);
det.res.forEach(([s, r]) => { const o = JSON.parse(r); console.log(`  ${s.padEnd(22)} turns=${o.t} end=${o.over} appr=${o.appr.toFixed(0)} score=${o.score}`); });

// 2) UI autoplay through a whole run.
if (shots) await page.screenshot({ path: shots + '/0-title.png' });
await page.evaluate(() => { const d = document.querySelector('#custom'); if (d) d.open = true; });
await page.fill('#seed', 'SMOKE1');
await page.click('#go');
let steps = 0, shot = 1; const seen = new Set();
while (steps++ < 1500) {
  await page.waitForTimeout(120);
  const state = await page.evaluate(() => {
    const q = s => document.querySelector(s); const vis = e => e && !e.disabled && e.offsetParent !== null;
    if (q('#bNew') && !q('#overlay').hidden) return 'book';
    if (vis(q('#cSkip'))) { q('#cSkip').click(); return 'skip'; }
    if (vis(q('#rOk'))) { q('#rOk').click(); return 'report'; }
    if (vis(q('#iNext'))) { q('#iNext').click(); return 'intro'; }
    if (vis(q('#cOk'))) { q('#cOk').click(); return 'coach'; }
    for (const s of ['#eOk', '#bNext', '#cont', '.outcome ~ .btn', '.opt']) { const e = q(s); if (vis(e)) { e.click(); return s; } }
    if (vis(q('#bOk'))) { const G = window.BS.Game.G; const left = G.tokens - Object.values(G.alloc).reduce((a, b) => a + b, 0); if (left > 0) { const ks = ['eko', 'sag', 'ist', 'dis', 'egi', 'sav']; const k = ks[(G.t + left) % 6]; q(`.mchip[data-k=${k}]`).click(); return 'alloc'; } q('#bOk').click(); return 'budget-ok'; }
    const mv = [...document.querySelectorAll('.mv')].find(vis); if (mv) { mv.click(); return 'move'; }
    return 'wait';
  });
  if (shots && !seen.has(state) && ['.opt', 'alloc', 'move', '#bNext', '#eOk'].includes(state)) {
    seen.add(state); await page.waitForTimeout(state === 'move' ? 2600 : 500); await page.screenshot({ path: `${shots}/${shot++}-${state.replace(/[^a-z]/gi, '')}.png` });
  }
  if (state === 'move') await page.waitForTimeout(2500);
  if (state === 'book') break;
}
const end = await page.evaluate(() => ({ t: window.BS.Game.G?.t, over: window.BS.Game.G?.over, book: !!document.querySelector('.book') }));
if (shots) { await page.waitForTimeout(400); await page.screenshot({ path: shots + '/9-book.png' }); }
console.log('autoplay steps:', steps, 'end:', end);
// Leaderboard anti-cheat rests on this: the stored action log of a finished run replays to the same score.
const ver = await page.evaluate(() => { const { Sim, Game } = window.BS, G = Game.G, R = Sim.replay(G.seedStr, G.perk, Game.runLog(), G.land || null);
  return { live: Sim.score(G), replay: Sim.score(R), over: [G.over, R.over], t: [G.t, R.t], ok: Sim.score(G) === Sim.score(R) && G.over === R.over && G.t === R.t }; });
console.log('board replay check:', JSON.stringify(ver));
// 3) Every land look builds, switches back and forth and renders without errors.
const lands = await page.evaluate(async () => {
  const { Sim, World } = window.BS; const seen = [];
  const wx = ['storm', 'sand', 'snow', 'quake', 'heat'];
  for (const [i, l] of ['ada', 'col', null, 'anadolu', 'col'].entries()) { World.setCountry(Sim.create('LOOK-' + l, 'yok', l)); World.unfold(); World.weather(wx[i]); await new Promise(r => setTimeout(r, 1500)); seen.push((l || 'kurgusal') + '/' + wx[i]); }
  World.weather(null);
  return seen.join(' → ');
});
if (shots) await page.screenshot({ path: shots + '/10-lands.png' });
console.log('land looks:', lands);
console.log('errors:', errors.length ? errors : 'none');
await browser.close();
process.exit(det.same && det.diff && det.replay && det.an && end.book && ver.ok && !errors.length ? 0 : 1);
