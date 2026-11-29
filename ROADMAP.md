# Yol Haritası

## F0 — Oynanabilir prototip ✅ (bu sürüm)
- Tek dosya Three.js + HTML/CSS; tam tur akışı, 25 olay kartı, 6 bakan (gündem, sızıntı, istifa, darbe, öneri)
- Gecikmeli sonuçlar, seçim baskısı (6 tur/dönem, 3 dönem), soft/hard power (gözdağı itibarı yakar)
- İstihbaratın kart açtığı diplomasi düellosu; roguelite koşu + miras puanı ile 5 açılabilir yetenek
- Deterministik seed; "Günün Ülkesi" tohumu (tarih tabanlı) şimdiden var
- Parçacıklar, ekran sarsıntısı, mühür/kâğıt animasyonları, WebAudio SFX + prosedürel müzik
- Paylaşılabilir "tarih kitabı" (metin olarak kopyalama)
- "Resmî Riso" görsel dili + baskı post-process shader'ı

## F1 — İçerik ve denge
- Olay destesini koddan veriye taşı (JSON/YAML; tablo → derleme betiği). Hedef: 80+ kart, ülke tipine göre alt desteler
- **Denge botu:** Sim'i başsız (Node) koşturup binlerce tohumda politika karşılaştırması; CSV → grafik. (Smoke testteki naive/smart tablosunun büyümüş hâli)
- Bakan kişilik derinliği: bakanlar arası ittifak/kavga, kabine değiştirme kartları
- Onboarding: ilk tur yönlendirmeli öğretici

## F2 — Günün Ülkesi + skor tablosu
- Tohum = tarih; herkes aynı ülkeyi oynar
- **Önerilen yöntem (sim deterministik olduğu için):** istemci yalnızca `seed + eylem günlüğü` gönderir, sunucu Sim'i yeniden oynatıp skoru kendisi hesaplar → hile koruması bedava gelir
- Arka uç: Supabase (Postgres + Edge Function ile replay doğrulama) veya Artifact paylaşımlı DB yeteneği (prototip için)
- Tarih kitabını PNG kart olarak üret (canvas) ve paylaş

## F3 — Görsel üretim hattı
- Blender → glTF; `gltf-transform` ile meshopt/Draco sıkıştırma; CC0 setlerden (Kenney, Quaternius) yararlanıp riso paletine yeniden boyama
- **Önerilen araç değişikliği:** Three.js'i ES modül + Vite + TypeScript ile kur, tek dosya çıktısı için `vite-plugin-singlefile` kullan (Artifact uyumu korunur). Post-process için `pmndrs/postprocessing` (EffectComposer'dan hızlı, mobil dostu)
- Ses: elle yazılmış synth yerine **ZzFX/ZzFXM** (koddan üretilen, çok küçük boyutlu SFX + müzik). jsfxr ile tasarla, ZzFX dizisi olarak sakla

## F4 — Mağaza sürümü
- **Öneri: önce Capacitor.** Arayüz zaten HTML/CSS ağırlıklı; kod tabanı aynı kalır, iOS/Android paketleri + yerel paylaşım/titreşim eklentileri gelir
- Godot 4'e geçiş yalnızca 3D hedefleri büyürse (çok daha büyük diorama, karmaşık animasyon); riso shader GDShader'a birebir taşınabilir
- Bulut kayıt, başarımlar, yerelleştirme (TR/EN)

## Teknik borç / notlar
- three r128 (cdnjs'deki son UMD derlemesi). F3'te modül tabanlı güncel sürüme geçilecek
- CI: GitHub Actions'ta swiftshader ile Playwright smoke testi
