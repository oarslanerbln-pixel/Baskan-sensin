#!/usr/bin/env node
// Narrator voice-over: renders the game's fixed Turkish lines with Gemini TTS into assets/vo/<hash>.mp3
// and writes assets/vo/index.json (the list of hashes the game can play). The game's Voice module hashes
// each line it is about to say with the same FNV-1a hash; a line with a file plays it, any other line
// (minister names, the random country name…) falls back to the device's own Turkish voice.
//
// Usage:
//   node tools/gen_voice.mjs --dry                 list how many lines/characters would be rendered
//   node tools/gen_voice.mjs [--limit N] [--voice Puck] [--model gemini-2.5-flash-preview-tts]
//   node tools/gen_voice.mjs --sample "Metin" --voice Charon   render one line to assets/vo/_sample-<voice>.mp3
//   node tools/gen_voice.mjs --prune               delete files no longer used by any line
// The API key is read from GEMINI_API_KEY, or added by the network proxy as an x-goog-api-key header.
// Already rendered lines are skipped, so the script can be stopped and resumed at any time.
import { readFileSync, writeFileSync, existsSync, mkdirSync, readdirSync, unlinkSync } from 'node:fs';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..'), out = resolve(root, 'assets/vo');
const arg = (k, d) => { const i = process.argv.indexOf('--' + k); return i < 0 ? d : process.argv[i + 1]; };
const flag = k => process.argv.includes('--' + k);
const VOICE = arg('voice', 'Puck'), MODEL = arg('model', 'gemini-2.5-flash-preview-tts'), LIMIT = +arg('limit', 1e9);
const STYLE = arg('style', 'Sıcak, esprili ve canlı bir masal anlatıcısı gibi, doğal bir Türkçeyle oku');

// ---- the same text normalisation and hash as Voice in index.html ----
export const clean = h => String(h).replace(/<[^>]+>/g, ' ').replace(/[\u{1F000}-\u{1FAFF}\u{2600}-\u{27BF}\u{FE0F}\u{200D}]/gu, '').replace(/\s+/g, ' ').trim();
export const hash = s => { let h = 0x811c9dc5; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 0x01000193); } return (h >>> 0).toString(16).padStart(8, '0'); };

// ---- collect every line whose final text is known ahead of time ----
function collect() {
  const html = readFileSync(resolve(root, 'index.html'), 'utf8');
  const lines = new Set(), add = t => { const c = clean(t); if (c.length > 1) lines.add(c); };
  const RIVALS = [...html.matchAll(/\{ id: '(\w+)', name: '([^']+)', leader: '([^']+)'/g)].map(m => ({ id: m[1], name: m[2], leader: m[3] }));
  const perms = []; for (const a of RIVALS) for (const b of RIVALS) for (const c of RIVALS) if (a !== b && b !== c && a !== c) perms.push([a, b, c]);
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const throws = new Proxy({}, { get: () => { throw new Error('dynamic'); } });
  const mkG = rivals => ({ rivals: rivals.map(r => ({ ...r, rel: 0, mil: 50 })), min: throws, country: throws, v: {}, t: 3, cash: 5, appr: 50, rng: () => .5 });
  // text that depends only on which neighbours are in the game: render it for every line-up
  const each = (f, use) => { if (typeof f === 'string') return use(f); if (typeof f !== 'function') return; for (const p of perms) { let s; try { s = f(mkG(p)); } catch (e) { return; } if (typeof s === 'string') use(s); } };
  for (const file of ['events', 'events_anadolu', 'events_ada', 'events_col']) {
    const deck = new Function('clamp', `return [${readFileSync(resolve(root, 'content', file + '.js'), 'utf8')}];`)(clamp);
    for (const c of deck) {
      add(c.title); each(c.text, add);
      for (const o of c.opts || []) if (o.d && typeof o.d.msg === 'string') add(o.d.msg);
    }
  }
  add('Gecikmeli Sonuç');
  const stories = new Function('rel', 'clamp', `return {${readFileSync(resolve(root, 'content/rival_stories.js'), 'utf8')}};`)((R, n, m) => m, clamp);
  for (const [id, steps] of Object.entries(stories)) {
    const R = RIVALS.find(r => r.id === id); if (!R) continue;
    for (const p of perms) { const i = p.indexOf(R); if (i < 0) continue; const G = mkG(p);
      for (const step of steps) { let c; try { c = step(G, G.rivals[i], i); } catch (e) { continue; } if (c) { add(c.title); if (typeof c.text === 'string') add(c.text); } } }
  }
  // the opening slides: their fixed headings and paragraphs, the role/character blurbs, the six ministry titles,
  // the 24 possible minister names and the fixed names of the unlockable lands
  const a = html.indexOf('function intro()'), introSrc = html.slice(a, html.indexOf('const show = ()', a));
  for (const m of introSrc.matchAll(/<(h2|p)(?: class="[^"]*")?>([^<$]+)<\/\1>/g)) add(m[2]);
  for (const m of introSrc.matchAll(/'(Gücünü geleneklerinden alırsın|Bu topraklar sana özel)'/g)) add(m[1]);
  for (const k of ['ROLE', 'QUIP']) { const m = introSrc.match(new RegExp(`const ${k} = \\{([^}]*)\\}`)); if (m) for (const v of m[1].matchAll(/: '([^']+)'/g)) add(v[1]); }
  for (const m of html.matchAll(/\{ k: '\w+', name: '([^']+)', icon:/g)) add(`${m[1]} Bakanı`);
  const names = html.match(/const NAMES = \{([\s\S]*?)\};/); if (names) for (const m of names[1].matchAll(/'([^']+)'/g)) add(m[1]);
  for (const m of html.matchAll(/spirit: '([^']+)', core: '[^']+', full: '([^']+)'/g)) { add(m[1]); add(m[2]); }
  // anything else worth a narrator voice (one line each, # for comments)
  const extra = resolve(root, 'content/vo_lines.txt');
  if (existsSync(extra)) readFileSync(extra, 'utf8').split('\n').map(l => l.trim()).filter(l => l && !l.startsWith('#')).forEach(add);
  return [...lines];
}

// ---- Gemini TTS ----
async function tts(text) {
  const url = `https://generativelanguage.googleapis.com/v1beta/models/${MODEL}:generateContent`;
  const body = { contents: [{ parts: [{ text: `${STYLE}: ${text}` }] }], generationConfig: { responseModalities: ['AUDIO'], speechConfig: { voiceConfig: { prebuiltVoiceConfig: { voiceName: VOICE } } } } };
  const headers = { 'content-type': 'application/json', 'x-goog-api-key': process.env.GEMINI_API_KEY || 'proxy-injects-key' };
  for (let a = 0; ; a++) {
    const r = await fetch(url, { method: 'POST', headers, body: JSON.stringify(body) });
    if (r.ok) {
      const j = await r.json(), part = j.candidates?.[0]?.content?.parts?.find(p => p.inlineData);
      if (!part) throw new Error('no audio in response: ' + JSON.stringify(j).slice(0, 300));
      const rate = +((part.inlineData.mimeType || '').match(/rate=(\d+)/) || [0, 24000])[1];
      return { pcm: Buffer.from(part.inlineData.data, 'base64'), rate };
    }
    const msg = (await r.text()).slice(0, 400);
    if ((r.status === 429 || r.status >= 500) && a < 6) { const w = Math.min(60, 5 * 2 ** a); console.warn(`  ${r.status}, retry in ${w}s`); await new Promise(z => setTimeout(z, w * 1000)); continue; }
    throw new Error(`HTTP ${r.status}: ${msg}`);
  }
}
function toMp3({ pcm, rate }, file) {
  // trim leading/trailing silence, gentle loudness match, 48 kbps mono mp3 (plays everywhere, incl. iOS WebView)
  const r = spawnSync('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', '-f', 's16le', '-ar', String(rate), '-ac', '1', '-i', '-',
    '-af', 'silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,loudnorm=I=-18:TP=-1.5:LRA=11',
    '-ar', '24000', '-c:a', 'libmp3lame', '-b:a', '48k', file], { input: pcm });
  if (r.status) throw new Error('ffmpeg: ' + r.stderr);
}

async function main() {
  mkdirSync(out, { recursive: true });
  if (flag('sample')) { const t = arg('sample'); const f = resolve(out, `_sample-${VOICE}.mp3`); toMp3(await tts(clean(t)), f); console.log('wrote', f); return; }
  const lines = collect(), want = new Map(lines.map(l => [hash(l), l]));
  if (want.size !== lines.length) console.warn('hash collision — rename a line');
  const todo = [...want].filter(([h]) => !existsSync(resolve(out, h + '.mp3')));
  console.log(`${lines.length} lines (${lines.reduce((s, l) => s + l.length, 0)} chars), ${todo.length} to render with ${MODEL} / ${VOICE}`);
  if (flag('dry')) { todo.slice(0, 15).forEach(([h, l]) => console.log(' ', h, l)); return; }
  if (flag('prune')) { for (const f of readdirSync(out)) { const h = f.replace(/\.mp3$/, ''); if (f.endsWith('.mp3') && !f.startsWith('_') && !want.has(h)) { unlinkSync(resolve(out, f)); console.log('removed', f); } } }
  let n = 0;
  for (const [h, l] of todo.slice(0, LIMIT)) {
    try { toMp3(await tts(l), resolve(out, h + '.mp3')); console.log(`${++n}/${Math.min(todo.length, LIMIT)} ${h} ${l.slice(0, 60)}`); }
    catch (e) { console.error(`failed ${h}: ${e.message}`); if (/HTTP 4(00|01|03)/.test(e.message)) break; }
  }
  const have = [...want.keys()].filter(h => existsSync(resolve(out, h + '.mp3'))).sort();
  writeFileSync(resolve(out, 'index.json'), JSON.stringify({ voice: VOICE, model: MODEL, lines: have }) + '\n');
  console.log(`index.json: ${have.length}/${want.size} lines have a voice file`);
}
if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) main().catch(e => { console.error(e); process.exit(1); });
