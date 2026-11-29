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

## Visual language: "Resmî Riso"
A fictional state's paperwork printed in five riso inks (violet stamp, red, federal blue, sunflower, green) on cheap paper. Post-process pass: misregistered red drum, ink outlines, cel bands, halftone shadows, paper grain. UI motifs: typed documents (evrak), rubber stamps (mühür), revenue stamps (pul), tea-glass loyalty meters, a receipt HUD, a textbook-style history book.

Fonts: Rubik Mono One (display), Courier Prime (typed documents), Archivo (UI).

## Test
```bash
NODE_PATH=$(npm root -g) node tests/smoke.mjs --three path/to/three.min.js --shots /tmp/shots
```
The test checks determinism (same seed + same choices give the same history), prints a balance table for naive and smart bot policies, and auto-plays a full run through to the history book with zero console errors. `--three` serves a local three.js copy when the CDN is unreachable.

See [ROADMAP.md](ROADMAP.md).
