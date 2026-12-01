# Yol Haritası

## F0 — Oynanabilir prototip ✅ (bu sürüm)
- Tek dosya Three.js + HTML/CSS; tam tur akışı, 25 olay kartı, 6 bakan (gündem, sızıntı, istifa, darbe, öneri)
- Gecikmeli sonuçlar, seçim baskısı (6 tur/dönem, 3 dönem), soft/hard power (gözdağı itibarı yakar)
- İstihbaratın kart açtığı diplomasi düellosu; roguelite koşu + miras puanı ile 5 açılabilir yetenek
- Deterministik seed; "Günün Ülkesi" tohumu (tarih tabanlı) şimdiden var
- Parçacıklar, ekran sarsıntısı, mühür/kâğıt animasyonları, WebAudio SFX + prosedürel müzik
- Paylaşılabilir "tarih kitabı" (metin olarak kopyalama)
- "Resmî Riso" görsel dili + baskı post-process shader'ı

## F0.5 — Görsel dil seçimi + animasyon cilası (sıradaki adım)
- `design/stil-katalogu.html`: 15 stil önerisi. Bir ya da iki stil seçilip oyuna uygulanacak (shader + UI motifleri)
- Animasyon geçişi, stil seçildikten sonra o stile göre yapılacak (iki kez emek harcamamak için):
  - **Sahne koreografisi:** her faz için kamera hareketi (olay → bakanlığa yakın plan, düello → iki ada arası "split" çekim, sonuç → kuş bakışı)
  - **Binalar canlı:** yatırımda inşaat iskelesi + vinç ve "pop" büyüme; ihmalde çatlak, söndürülmüş ışıklar
  - **Halk:** kalabalık yolu dolduran küçük figürler (yürüyen, bayrak sallayan, pankart taşıyan), arabaların ekonomiye göre trafiği
  - **Bakan karakterleri:** 2D/3D büst, konuşma balonu, istifa/darbe sahnesinde kısa sinematik (tanklar, kapı kırılması)
  - **Squash & stretch, anticipation, overshoot** easing kütüphanesi; kart çevirme, mühür vurma ve pul fırlatma için fizikli yay (spring) tween
  - **Seçim gecesi:** sandık açılışı, il il dolan harita, havai fişek / domates yağmuru
  - **Gün döngüsü:** sonuç fazında akşama geçiş, pencere ışıkları, sokak lambaları
- Önerilen araç: animasyon tween'leri için **GSAP** (ücretsiz, timeline + easing; Three.js nesneleriyle doğrudan çalışır). Karakter animasyonu için Blender'da rig + glTF animasyon klipleri, Three.js `AnimationMixer`

## F0.6 — Portreler + seçim haritası ✅
- Bakanlara addan deterministik kâğıt kukla portreleri; ifade sadakate göre değişir, kart açılınca konuşur
- Seçim gecesi: tohumdan üretilen 13 kurgusal ilin altıgen haritası, iller tek tek renklenir

## Görsel üretim hattı: Flow → kâğıt kesik
- Google Flow (Imagen) ile düz renkli, tek nesneli kâğıt kesik illüstrasyonlar üret (bina, bakan, olay görseli, rakip lider). Komut şablonu: "flat cut paper illustration of …, layered coloured cardstock, plain white background, no text, centred"
- Arka planı kaldır → vektörleştir (Adobe `image_remove_background` + `image_vectorize`, ya da Inkscape Trace Bitmap) → SVG
- Oyunda: SVG katmanları `SVGLoader` + `ExtrudeGeometry` ile gerçek kâğıt kartlara dönüşür (beyaz kesik kenar otomatik); 2D kartlarda doğrudan `<img>`/SVG
- Palet kilidi: vektörleştirmede renkleri oyun paletine (kraft, krem, mercan, hardal, deniz, yaprak, mürdüm) indir
- Komutlara `true paper cutout, NOT painted, NOT realistic` ekle: gerçek kâğıt kesik çıktılar düzleştirme gerektirmez (bkz. `assets/npc`)
- Lisans: Flow çıktılarının ticari kullanım şartlarını mağaza sürümünden önce kontrol et

## F1 — İçerik ve denge
- ✅ **Denge botu** (`tools/balance.mjs`): rastgele / akıllı / şahin politikalarla 1000 tohum oynatır; bitiş nedeni, seçim kazanma ve oy ortalamalarını raporlar. Kullanım: `node tools/balance.mjs --n 1000 --three <three.min.js>`
- ✅ v2.5 dengesi: iktidar yorgunluğu (dönem başına −8 oy), %55 üstünde halk desteğinde azalan getiri, seçimde ekonomi/itibar katkısına tavan. Hedefler: akıllı oyun ≈ %50 üç dönem, Anadolu ≈ %70, rastgele ≈ %0
- ✅ 12 yeni olay kartı (toplam 37 temel + 8 Anadolu)
- ✅ Olay destesi `content/events.js` + `content/events_anadolu.js` dosyalarında; `python3 tools/build_content.py` index.html'e gömer. 73 temel + 8 Anadolu = 81 kart
- ✅ `--cards`: kart başına ikilem farkı (en iyi − ikinci en iyi seçenek değeri). v2.7'de tek taraflı kart 13 → 8
- Sıradaki: ülke tipine göre alt desteler; bot değerlemesine bakan sadakati ve komşu ilişkisini ekle
- **Denge botu:** Sim'i başsız (Node) koşturup binlerce tohumda politika karşılaştırması; CSV → grafik. (Smoke testteki naive/smart tablosunun büyümüş hâli)
- Bakan kişilik derinliği: bakanlar arası ittifak/kavga, kabine değiştirme kartları
- ✅ Onboarding: aşama başına adım adım rehber (hedef öğeyi parlatır, 'Rehberi kapat', Ayarlar → Rehber → Yeniden göster)

## AR-GE bulguları (v2.9)
- Ölçüm: denge botu + 300 oyunluk içerik analizi. Sorunlar: düelloda %84 tek hamle, komşu kartları %1,3, zayıf meta ilerleme
- ✅ Düello 2.0: her hamlenin bir karşılığı var (tablo yeniden dengelendi), aynı hamle 3. kez −1, gergin komşuya gözdağı +1, açık kartta "karşılığı" ipucu. Diplomasi payı %84 → %46
- ✅ Komşu hikâyeleri (`content/rival_stories.js`): her lidere 3 bölüm, 3. bölüm ilişkiye göre davet ya da kriz. Komşu kartı payı %1,3 → %18
- ✅ v3.0 meta: 13 başarım (+3 miras), Başkanlar Galerisi (son 12 kitap, dokun → aynı ülke), Günün Ülkesi'ne tohumdan belirlenen günlük kural (6 kural)
- ✅ v3.0 açılış introsu (defne çelengi, üç satır, harf harf logo, yemin mührü, açılan kapılar) ve absürt ülke isimleri
- ✅ v3.1 yeni ülkeler: 🏝️ Mercan Adaları (Halkın Sesi başarımıyla açılır) ve 🐪 Serapya (Barış Güvercini ile); her birinin 4 özelliği ve 5 özel kartı (`content/events_ada.js`, `content/events_col.js`). Akıllı bot üç dönem: kurgusal %43 · Anadolu %53 · Ada %58 · Serapya %61
- ✅ v3.2 profesyonel altyapı: GitHub Actions CI (içerik doğrulama, denge eşikleri, duman testi), `tools/validate_content.mjs`, `package.json` betikleri, CHANGELOG
- ✅ v3.2 grafik kalite ayarı: Otomatik / Düşük / Orta / Yüksek; otomatik mod kare hızına göre kademe düşürür ve cihazda hatırlar
- ✅ v3.3 ülke görünümleri: Mercan Adaları (lagün, palmiye, plaj, iskele, atoller) ve Serapya (kum, kaktüs, kum tepeleri, vaha, kervan); her birine bayrak ve arayüz teması
- Sıradaki: gerçek oyuncu telemetrisi (onaylanırsa)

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
- ✅ v3.10: Capacitor 8 iskeleti (iOS + Android), internetsiz paket, yerel titreşim/paylaşım/durum çubuğu, simge ve açılış ekranı, CI'da debug APK. Kalan: imzalama, mağaza kayıtları, mağaza görselleri
- **Öneri: önce Capacitor.** Arayüz zaten HTML/CSS ağırlıklı; kod tabanı aynı kalır, iOS/Android paketleri + yerel paylaşım/titreşim eklentileri gelir
- Godot 4'e geçiş yalnızca 3D hedefleri büyürse (çok daha büyük diorama, karmaşık animasyon); riso shader GDShader'a birebir taşınabilir
- Bulut kayıt, başarımlar, yerelleştirme (TR/EN)

## Teknik borç / notlar
- three r128 (cdnjs'deki son UMD derlemesi). F3'te modül tabanlı güncel sürüme geçilecek
- ✅ CI: GitHub Actions'ta swiftshader ile Playwright smoke testi (v3.2)
