# Başkan Sensin

![Başkan Sensin](assets/kapak.jpg)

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

UI (v3.5, "Gece Mavisi & Altın"): midnight-navy deckled paper panels with ivory ink and gold-leaf accents, gold-foil tape, serif headings and numbers (Playfair Display), body text in Baloo 2. Each unlockable land retints the panels (Mercan Adaları: night teal + coral, Serapya: espresso + gold); Anadolu keeps its marble theme. Building labels collapse to icon + stars outside the budget phase.

`design/stil-katalogu.html` holds the 15 explored styles (#07 was chosen).

## Geliştirme
```bash
npm ci                       # three 0.128.0 + Playwright (testler CDN'e bağlı değil)
npm run validate             # kart şeması + index.html'in content/ ile güncelliği
npm run build                # content/*.js → index.html (tek dosya kalır)
npm run balance:check        # 300 tohum × 6 politika, denge eşikleri
npm run test:smoke           # determinizm + swiftshader ile baştan sona tam oyun
npm test                     # validate + smoke
npm run serve                # http://localhost:8080
```
İlk kez Chromium gerekiyorsa: `npx playwright install chromium`.

Her push ve PR'da GitHub Actions (`.github/workflows/ci.yml`) aynı adımları koşturur; duman testinin ekran görüntüleri iş akışı artefaktı olarak saklanır. Değişiklikler [CHANGELOG.md](CHANGELOG.md) dosyasında.

### Mağaza sürümü (Capacitor 8)
Aynı tek dosya oyun, iOS ve Android uygulaması olarak paketlenir (`android/`, `ios/`).
```bash
npm run app:sync       # www/ paketini üretir (three.js ve yazı tipleri gömülü, internetsiz açılır) + cap sync
npm run app:android    # Android Studio'da açar   ·  npm run app:apk  → debug APK (Android SDK gerekir)
npm run app:ios        # Xcode'da açar (macOS gerekir)
```
- Uygulamada gerçek titreşim (Haptics), sistem paylaşım menüsü (Share), durum çubuğu ve açılış ekranı yerel eklentilerle çalışır; tarayıcıda aynı kod eski davranışına düşer.
- Simge ve açılış ekranı kaynakları `resources/`; boyutlar `npx @capacitor/assets generate --assetPath resources …` ile üretildi.
- CI her PR'da debug APK derler ve iş akışı artefaktı olarak yükler.
- Mağazaya göndermek için: Android'de imzalama anahtarı (keystore) ve Play Console hesabı; iOS'ta Apple Developer hesabı, Xcode'da imzalama ve App Store Connect.

### Grafik kalitesi
Ayarlar → 🖼️ Grafik: Otomatik / Düşük / Orta / Yüksek. Otomatik mod kare hızını ölçer ve takılmada bir kademe iner (`World.setQuality`, `World.quality()`).

See [ROADMAP.md](ROADMAP.md).

## İçerik düzenleme
- Olay kartları `content/events.js` (temel) ve `content/events_anadolu.js` (Anadolu) dosyalarındadır; alan açıklamaları dosyanın başında.
- Düzenledikten sonra `python3 tools/build_content.py` çalıştır: kartlar `index.html` içine gömülür (oyun tek dosya kalır).
- Ardından `npm run validate`: bilinmeyen etki anahtarı, yinelenen kimlik, aralık dışı olasılık, eksik mesaj, uzun etiket gibi hataları satır satır bildirir.
- Denge kontrolü: `npm run balance` (1000 oyun) · eşik denetimi `npm run balance:check` · tek taraflı kartlar `npm run balance:cards`.
