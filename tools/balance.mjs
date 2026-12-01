// Balance bot: plays thousands of headless runs with different policies and prints outcome stats.
// Usage: node tools/balance.mjs [--n 400] [--three /path/to/three.min.js] [--cards]
//   --cards: per-event report of which option the smart policy picks (finds one-sided cards)
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import { readFileSync, existsSync } from 'node:fs';
const arg = (k, d) => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : d; };
const LOCAL_THREE = 'node_modules/three/build/three.min.js';
const N = +arg('--n', 400), threePath = arg('--three') || (existsSync(LOCAL_THREE) ? LOCAL_THREE : null), CARDS = process.argv.includes('--cards'), ASSERT = process.argv.includes('--assert');
const html = readFileSync(arg('--html', 'index.html'), 'utf8');
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl'] });
const page = await browser.newPage();
await page.route('**/*', r => { const u = r.request().url();
  if (u.startsWith('http://game.local/')) return r.fulfill({ contentType: 'text/html', body: '<!doctype html><html><head><meta charset="utf-8"></head><body>' + html + '</body></html>' });
  if (threePath && u.includes('three.min.js')) return r.fulfill({ contentType: 'application/javascript', body: readFileSync(threePath) });
  return r.abort(); });
await page.goto('http://game.local/'); await page.waitForFunction(() => window.BS && window.BS.Sim);

const out = await page.evaluate(N => {
  const { Sim } = window.BS; const KS = ['eko', 'sag', 'ist', 'dis', 'egi', 'sav'];
  let r = 12345; const rnd = () => ((r = (r * 1103515245 + 12345) & 0x7fffffff) / 0x7fffffff); // bot's own rng, separate from the sim
  const W = { appr: 2, cash: 1.4, econ: .8, stab: .8, unrest: -.9, rep: .5, health: .5, tech: .4, mil: .3, intel: .2, soft: .6, hard: .3 };
  const val = fx => { if (!fx) return 0; let s = 0; for (const k in fx) if (typeof fx[k] === 'number') s += (W[k] ?? .3) * fx[k]; return s; };
  const optVal = o => { let s = val(o.fx); if (o.ch) { const p = typeof o.ch.p === 'number' ? o.ch.p : .5; s += p * val(o.ch.w && o.ch.w.fx) + (1 - p) * val(o.ch.f && o.ch.f.fx); if (o.ch.f && o.ch.f.over) s -= (1 - p) * 200; } if (o.d) s += .6 * val(o.d.fx) * (o.d.p ?? 1); if (o.loyAll) s += o.loyAll * .05; return s; };
  const P = {
    random: { card: c => Math.floor(rnd() * c.opts.length), alloc: G => { for (let i = 0; i < G.tokens; i++) G.alloc[KS[Math.floor(rnd() * 6)]]++; }, move: G => { const m = Object.keys(Sim.MOVES).filter(k => Sim.canAfford(G, k)); return m[Math.floor(rnd() * m.length)]; } },
    smart: { card: c => c.opts.reduce((b, o, i) => optVal(o) > optVal(c.opts[b]) ? i : b, 0),
      alloc: G => { let left = G.tokens - (G.cash < 2 ? 1 : 0); const byNeed = KS.slice().sort((a, b) => G.min[a].loy - G.min[b].loy);
        for (const k of byNeed) { const d = Math.min(G.min[k].demand, left); if (G.min[k].loy < 55 && d > 0) { G.alloc[k] += d; left -= d; } }
        const pri = G.v.unrest > 55 ? ['sag', 'egi', 'eko'] : G.appr < 45 ? ['sag', 'egi', 'eko'] : ['eko', 'sag', 'dis', 'ist']; let i = 0; while (left-- > 0) G.alloc[pri[i++ % pri.length]]++; },
      move: G => { const D = Sim.duelView(G), M = Sim.MATRIX, h = G.mvHist || [], R = G.rivals[D.ri];
        const known = D.showChosen ? [D.hand[D.chosen]] : D.hand.filter((c, i) => D.reveal[i]); const pool = known.length ? known : Object.keys(M);
        const ev = k => pool.reduce((a, c) => a + M[c][k], 0) / pool.length - (k !== 'geri' && h[0] === k && h[1] === k ? 1 : 0) + (k === 'gozdagi' && R.rel <= -25 ? 1 : 0) - (k === 'gozdagi' ? .4 : 0) - (k === 'casus' ? (1 - G.v.intel / 100) * 1.2 : 0) - (k === 'ekonomi' ? .2 : 0);
        return Object.keys(Sim.MOVES).filter(k => Sim.canAfford(G, k)).sort((a, b) => ev(b) - ev(a))[0]; } },
    hawk: { card: c => 0, alloc: G => { for (let i = 0; i < G.tokens; i++) G.alloc[i % 2 ? 'sav' : 'eko']++; }, move: G => ['gozdagi', 'ekonomi', 'geri'].find(k => Sim.canAfford(G, k)) } };
  const pick = {}, mvUse = {}, kindUse = {};
  const play = (seed, pol, land) => { const G = Sim.create(seed, 'yok', land); let elec = 0; const votes = [];
    while (!G.over && G.t < 40) { const { cards } = Sim.beginTurn(G); for (const c of cards) { const ci = pol.card(c); if (pol === P.smart) kindUse[c.kind] = (kindUse[c.kind] || 0) + 1; if (pol === P.smart && c.kind === 'event') { const e = pick[c.id] || (pick[c.id] = { title: c.title, n: 0, opts: c.opts.map(o => ({ l: o.l, k: 0, v: +optVal(o).toFixed(1) })) }); e.n++; e.opts[ci].k++; } Sim.choose(G, c, ci); if (G.over) break; } if (G.over) break; pol.alloc(G); const mv = pol.move(G); if (pol === P.smart) mvUse[mv] = (mvUse[mv] || 0) + 1; const rep = Sim.resolve(G, mv); if (rep && rep.election) { votes.push(rep.election.vote); if (rep.election.won) elec++; } }
    return { t: G.t, over: G.over || 'cap', score: Sim.score(G), term: G.term, elec, appr: G.appr, votes }; };
  const avgV = (rs, i) => { const a = rs.map(x => x.votes[i]).filter(x => x != null); return a.length ? +(a.reduce((p, q) => p + q, 0) / a.length).toFixed(1) : null; };
  const stat = rs => { const n = rs.length, by = {}; rs.forEach(x => by[x.over] = (by[x.over] || 0) + 1); const sc = rs.map(x => x.score).sort((a, b) => a - b);
    return { n, turns: +(rs.reduce((a, x) => a + x.t, 0) / n).toFixed(1), ends: Object.fromEntries(Object.entries(by).map(([k, v]) => [k, Math.round(v / n * 100) + '%'])), elec1: Math.round(rs.filter(x => x.elec >= 1).length / n * 100) + '%', elec2: Math.round(rs.filter(x => x.elec >= 2).length / n * 100) + '%', scoreMed: sc[n >> 1], scoreP90: sc[Math.floor(n * .9)], vote1: avgV(rs, 0), vote2: avgV(rs, 1), vote3: avgV(rs, 2), earlyDeath: Math.round(rs.filter(x => x.t <= 6 && x.over !== 'secim').length / n * 100) + '%' }; };
  const res = {}; const seeds = Array.from({ length: N }, (_, i) => 'BAL' + i);
  for (const [name, pol] of Object.entries(P)) res[name] = stat(seeds.map(s => play(s, pol, null)));
  for (const l of ['anadolu', 'ada', 'col']) res['smart·' + l] = stat(seeds.map(s => play(s, P.smart, l)));
  const pct = o => { const n = Object.values(o).reduce((a, b) => a + b, 0); return Object.fromEntries(Object.entries(o).sort((a, b) => b[1] - a[1]).map(([k, v]) => [k, Math.round(v / n * 100) + '%'])); };
  return { res, pick, moves: pct(mvUse), kinds: pct(kindUse) };
}, N);
for (const [k, v] of Object.entries(out.res)) console.log(k.padEnd(15), JSON.stringify(v));
console.log('akıllı · düello hamleleri', JSON.stringify(out.moves));
console.log('akıllı · kart türleri   ', JSON.stringify(out.kinds));
if (CARDS) {
  // "Dilemma gap": value of best option minus second best. Large gap = no real decision.
  const rows = Object.entries(out.pick).map(([id, e]) => { const v = e.opts.map(o => o.v).sort((a, b) => b - a); return { id, ...e, gap: +(v[0] - v[1]).toFixed(1) }; }).sort((a, b) => b.gap - a.gap);
  const flat = rows.filter(r => r.gap >= 8);
  console.log(`\nKart analizi: ${rows.length} kart · ortanca ikilem farkı ${rows[rows.length >> 1].gap} · fark ≥ 8 olan (tek taraflı) ${flat.length} kart`);
  for (const r of flat) console.log(`  ${r.id.padEnd(11)} fark ${String(r.gap).padStart(4)}  ` + r.opts.map(o => `${o.l.slice(0, 20)} (${o.v})`).join(' | '));
}
await browser.close();
if (ASSERT) {
  // Balance guardrails (ROADMAP F1 targets). CI fails if a content or sim change drifts outside them.
  const pct = (row, k) => parseInt((out.res[row].ends || {})[k] || '0', 10);
  const RULES = [
    ['random', 'efsane', 0, 5, 'rastgele oyun üç dönem kazanmamalı'],
    ['smart', 'efsane', 32, 52, 'akıllı oyun kurgusal ülkede ≈ %40'],
    ['smart·anadolu', 'efsane', 42, 64, 'açılan ülkeler ödül: ≈ %50'],
    ['smart·ada', 'efsane', 42, 64, 'Mercan Adaları ≈ %50'],
    ['smart·col', 'efsane', 42, 64, 'Serapya ≈ %50'],
  ];
  let bad = 0; console.log('\nDenge eşikleri:');
  for (const [row, k, lo, hi, why] of RULES) { const v = pct(row, k), ok = v >= lo && v <= hi; if (!ok) bad++; console.log(`  ${ok ? '✓' : '✖'} ${row.padEnd(14)} ${k} ${String(v).padStart(3)}%  hedef ${lo}–${hi}%  (${why})`); }
  const top = Object.values(out.moves)[0]; const share = parseInt(top || '0', 10); const okMv = share <= 60; if (!okMv) bad++;
  console.log(`  ${okMv ? '✓' : '✖'} düelloda en sık hamle %${share}  hedef ≤ 60%  (tek hamle stratejisi olmasın)`);
  process.exit(bad ? 1 : 0);
}
