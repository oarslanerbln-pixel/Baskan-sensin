#!/usr/bin/env node
// Builds the store-app web bundle in www/: the same single-file game, with three.js served from the app
// itself instead of the CDN, and the Google Fonts it uses self-hosted from @fontsource (latin + latin-ext,
// which covers Turkish), so the app starts and looks the same offline. Run before `npx cap sync`.
import { readFileSync, writeFileSync, mkdirSync, copyFileSync, rmSync, existsSync, cpSync } from 'node:fs';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
const root = resolve(dirname(fileURLToPath(import.meta.url)), '..'), www = resolve(root, 'www');
rmSync(www, { recursive: true, force: true }); mkdirSync(www, { recursive: true });
const CDN = '<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>';
let html = readFileSync(resolve(root, 'index.html'), 'utf8');
if (!html.includes(CDN)) { console.error('three.js CDN tag not found in index.html'); process.exit(1); }
// fonts: same families and weights as the Google Fonts link in index.html
const FONTS = [['baloo-2', ['400', '500', '600', '700', '800']], ['caveat-brush', ['400']], ['playfair-display', ['700', '900', '700-italic']], ['nunito', ['400', '600', '800']]];
mkdirSync(resolve(www, 'fonts'), { recursive: true }); let css = '';
for (const [pkg, ws] of FONTS) for (const w of ws) {
  const dir = resolve(root, 'node_modules/@fontsource', pkg), src = readFileSync(resolve(dir, w + '.css'), 'utf8');
  for (const block of src.split(/\n(?=\/\* )/)) { if (!/-(latin|latin-ext)-\d+-(normal|italic) \*\//.test(block)) continue;
    css += block.replace(/url\(\.\/files\/([^)]+?)\.woff2\) format\('woff2'\)(, url\([^)]+\) format\('woff'\))?/g, (m, f) => { copyFileSync(resolve(dir, 'files', f + '.woff2'), resolve(www, 'fonts', f + '.woff2')); return `url(fonts/${f}.woff2) format('woff2')`; }) + '\n'; } }
writeFileSync(resolve(www, 'fonts.css'), css);
const GF = /<link rel="preconnect" href="https:\/\/fonts\.googleapis\.com">\n?<link rel="stylesheet" href="https:\/\/fonts\.googleapis\.com[^>]*>/;
if (!GF.test(html)) { console.error('Google Fonts link not found in index.html'); process.exit(1); }
html = html.replace(GF, '<link rel="stylesheet" href="fonts.css">');
html = html.replace(CDN, '<script src="three.min.js"></script>').replace(/<link rel="artifact-thumbnail"[^>]*>\n?/, '');
if (!/^<!doctype html>/i.test(html.trimStart())) html = '<!doctype html>\n<html lang="tr"><head><meta charset="utf-8">\n' + html + '\n</body></html>';
writeFileSync(resolve(www, 'index.html'), html);
copyFileSync(resolve(root, 'node_modules/three/build/three.min.js'), resolve(www, 'three.min.js'));
// narrator voice-over (tools/gen_voice.mjs), played from assets/vo/ next to the page
const vo = resolve(root, 'assets/vo');
if (existsSync(vo)) cpSync(vo, resolve(www, 'assets/vo'), { recursive: true, filter: f => !/[\\/]_sample-/.test(f) });
console.log('www/ ready:', (html.length / 1024).toFixed(0) + ' KB index.html + three.min.js');
