# Başkan Sensin

Mobile-first, low-poly 3D country-management strategy game (Turkish UI). Fictional countries, fictional leaders.

**F0 prototype:** a single file, `index.html` (Three.js r128 from cdnjs + HTML/CSS UI + WebAudio). Open it in any browser; it is also published as a Claude Artifact link for phones.

## Turn loop (60–90 s)
1. **Olay** — event cards, delayed consequences, minister agenda (leak, resignation, coup, proposals)
2. **Bütçe** — drag revenue stamps (pul) onto 6 ministry buildings
3. **Diplomasi** — one foreign-policy move; intel reveals the rival's cards
4. **Sonuç** — newspaper, diorama reacts; elections every 6 turns, 3 terms per run

## Architecture (inside `index.html`)
| Module | Role |
|---|---|
| `Sim` | Pure, deterministic, seed-based simulation (8 hidden variables). No DOM. |
| `Sound` | WebAudio synth SFX + procedural music loop |
| `Tw` | Promise-based tweens |
| `World` | Three.js diorama, particles, camera, riso print post-process |
| `Game` | UI flow, meta-progression (localStorage), history book |

## Visual language: "Kâğıt Kesik" (pop-up book)
The country is a pop-up book made of coloured paper stock. Stacked paper island layers, wavy paper sea rings, cut-out buildings with real window holes over a glowing back layer, white cut edges, a paper backdrop with hills, a sun and clouds on sticks. Houses, trees and people are paper dolls that spring up.

Animation: the book unfolds at game start; the city grows outward with the economy; funded buildings squash and stretch; each phase has its own camera framing; every turn moves from morning to evening (windows light up); coups bring stick-puppet tanks; diplomacy moves fly as paper birds, jets and coins.

UI: deckled paper sheets on coloured underlays, washi tape, stickers, sticky-note toasts, tea-glass loyalty meters, a textbook-style history book. Fonts: Lilita One, Fredoka, Caveat Brush.

`design/stil-katalogu.html` holds the 15 explored styles (#07 was chosen).

## Test
```bash
NODE_PATH=$(npm root -g) node tests/smoke.mjs --three path/to/three.min.js --shots /tmp/shots
```
The test checks determinism (same seed + same choices give the same history), prints a balance table for naive and smart bot policies, and auto-plays a full run through to the history book with zero console errors. `--three` serves a local three.js copy when the CDN is unreachable.

See [ROADMAP.md](ROADMAP.md).

## İçerik düzenleme
- Olay kartları `content/events.js` (temel) ve `content/events_anadolu.js` (Anadolu) dosyalarındadır; alan açıklamaları dosyanın başında.
- Düzenledikten sonra `python3 tools/build_content.py` çalıştır: kartlar `index.html` içine gömülür (oyun tek dosya kalır).
- Denge kontrolü: `node tools/balance.mjs --n 1000 --three <three.min.js>` (rastgele / akıllı / şahin / Anadolu politikalarıyla 1000 oyun).
