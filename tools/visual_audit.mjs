// Visual audit: opens each game screen at phone sizes and measures text contrast (WCAG),
// tiny text, small touch targets and horizontal overflow. Prints a summary and the worst offenders.
// Usage: node tools/visual_audit.mjs [--three /path/three.min.js] [--shots dir] [--json out.json]
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
const arg = k => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : null; };
const threePath = arg('--three'), shots = arg('--shots'), jsonOut = arg('--json');
if (shots) mkdirSync(shots, { recursive: true });
const html = readFileSync('index.html', 'utf8');
const VIEWS = [{ n: 'p360', w: 360, h: 640 }, { n: 'p390', w: 390, h: 844 }, { n: 'l844', w: 844, h: 390 }];

// Runs inside the page: measures every visible text node and button.
const AUDIT = () => {
  const lum = ([r, g, b]) => { const f = c => { c /= 255; return c <= .03928 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4; }; return .2126 * f(r) + .7152 * f(g) + .0722 * f(b); };
  const parse = s => { const m = s.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(',').map(Number); return { c: p.slice(0, 3), a: p.length > 3 ? p[3] : 1 }; };
  const bgOf = el => { let acc = null; for (let e = el; e && e.nodeType === 1; e = e.parentElement) { const cs = getComputedStyle(e); if (cs.backgroundImage !== 'none' && !/gradient/.test(cs.backgroundImage)) return null; const b = parse(cs.backgroundColor); if (b && b.a > 0) { if (!acc) acc = { c: b.c, a: b.a }; else { acc = { c: acc.c.map((v, i) => v * acc.a + b.c[i] * (1 - acc.a)), a: acc.a + b.a * (1 - acc.a) }; } if (acc.a > .95) return acc.c; } } return null; };
  const vis = e => { if (e.closest('[hidden]')) return false; const cs = getComputedStyle(e); if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) return false; const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && r.bottom > 0 && r.top < innerHeight; };
  const name = e => (e.id ? '#' + e.id : e.tagName.toLowerCase() + (e.className && typeof e.className === 'string' ? '.' + e.className.trim().split(/\s+/).slice(0, 2).join('.') : ''));
  const out = { lowContrast: [], tiny: [], smallTap: [], overflow: [], texts: 0 };
  const seen = new Set();
  document.querySelectorAll('body *').forEach(e => {
    if (!vis(e) || ['SCRIPT', 'STYLE', 'svg', 'path', 'CANVAS', 'IMG'].includes(e.tagName)) return;
    const own = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim().length > 1);
    const r = e.getBoundingClientRect();
    if (r.right > innerWidth + 1 || r.left < -1) { if (!e.closest('#labels')) out.overflow.push(name(e)); }
    const hiddenFace = e.closest('.rc') && !e.closest('.rc.up') && e.closest('.front'); // back side of an unrevealed card
    const letters = /[A-Za-zÇĞİÖŞÜçğıöşü0-9]/.test(e.textContent); // emoji-only text is an icon, not text
    if (own && !hiddenFace && letters) {
      out.texts++; const cs = getComputedStyle(e), fs = parseFloat(cs.fontSize), txt = e.textContent.trim().slice(0, 28);
      if (fs < 12) out.tiny.push(`${name(e)} ${fs}px "${txt}"`);
      const fg = parse(cs.color), bg = bgOf(e);
      if (fg && bg && !/text-shadow/.test('') ) { const L1 = lum(fg.c), L2 = lum(bg), cr = (Math.max(L1, L2) + .05) / (Math.min(L1, L2) + .05); const need = fs >= 18.5 || (fs >= 14 && +cs.fontWeight >= 700) ? 3 : 4.5; if (cr < need) { const k = name(e) + txt; if (!seen.has(k)) { seen.add(k); out.lowContrast.push({ el: name(e), txt, cr: +cr.toFixed(2), need, fs }); } } }
    }
    if ((e.tagName === 'BUTTON' || e.getAttribute('role') === 'button') && (r.width < 44 || r.height < 40)) out.smallTap.push(`${name(e)} ${Math.round(r.width)}×${Math.round(r.height)} "${e.textContent.trim().slice(0, 16)}"`);
  });
  out.lowContrast.sort((a, b) => a.cr - b.cr); out.overflow = [...new Set(out.overflow)];
  return out;
};

const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'] });
const report = {};
for (const V of VIEWS) {
  const page = await browser.newPage({ viewport: { width: V.w, height: V.h }, isMobile: true, hasTouch: true });
  await page.route('**/*', r => { const u = r.request().url();
    if (u.startsWith('http://game.local/')) return r.fulfill({ contentType: 'text/html', body: '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>' + html + '</body></html>' });
    if (threePath && u.includes('three.min.js')) return r.fulfill({ contentType: 'application/javascript', body: readFileSync(threePath) });
    return r.continue(); });
  await page.goto('http://game.local/'); await page.waitForSelector('#go');
  await page.evaluate(() => localStorage.setItem('baskan-sensin-meta-v1', JSON.stringify({ introSeen: true, coached: [0, 1, 2, 3], legacy: 0 })));
  await page.reload(); await page.waitForSelector('#go');
  const w = ms => page.waitForTimeout(ms);
  const vis = s => page.evaluate(s => { const e = document.querySelector(s); return !!(e && e.offsetParent !== null && !e.closest('[hidden]')); }, s);
  const click = async s => { if (await vis(s)) { await page.click(s, { timeout: 3000 }).catch(() => {}); return true; } return false; };
  const snap = async st => { await w(900); const a = await page.evaluate(AUDIT); report[`${V.n}/${st}`] = a; if (shots) await page.screenshot({ path: `${shots}/${V.n}-${st}.png` }); };
  await w(1200); await snap('menu');
  await click('#go'); await w(1500);
  for (let i = 0; i < 40 && !(await vis('.opt')); i++) { for (const s of ['#cSkip', '#iNext', '#cOk', '#rOk']) await click(s); await w(300); }
  await snap('card');
  await click('.opt'); await w(1400); await snap('result');
  for (let i = 0; i < 30 && !(await vis('.mchip')); i++) { await click('#cont'); await click('#cOk'); await click('.opt'); await w(400); }
  await snap('budget');
  for (let i = 0; i < 6; i++) await click('.mchip'); await w(600); await click('#bOk'); await w(1200);
  for (let i = 0; i < 20 && !(await vis('.mv')); i++) { await click('#cOk'); await click('#bOk'); await w(400); }
  await snap('duel');
  await click('.mv:not([disabled])'); await w(2500);
  await click('.outcome ~ .btn'); await w(1800); await snap('news');
  await page.close();
}
await browser.close();
const tot = k => Object.values(report).reduce((a, r) => a + (Array.isArray(r[k]) ? r[k].length : r[k]), 0);
console.log(`ekran ${Object.keys(report).length} · metin ${tot('texts')} · düşük kontrast ${tot('lowContrast')} · <12px ${tot('tiny')} · küçük dokunma ${tot('smallTap')} · taşma ${tot('overflow')}`);
for (const [k, r] of Object.entries(report)) console.log(`  ${k.padEnd(14)} kontrast ${String(r.lowContrast.length).padStart(3)}  küçük ${String(r.tiny.length).padStart(3)}  dokunma ${String(r.smallTap.length).padStart(2)}  taşma ${r.overflow.length}`);
if (jsonOut) writeFileSync(jsonOut, JSON.stringify(report, null, 1));
