# Meclis ve Ayna — tasarım

Tarih: 2026-12-21 · Durum: taslak, onay bekliyor

## Niyet

Oyun bugün "kart aç → 2–3 düğmeden birine bas" döngüsünden ibaret. Oyuncu bu oyundan şunu öğrenmeli:
güç tek bir şey değildir. Sert güç, yumuşak güç, kültür, akademi, bilgi/istihbarat ve ekonomi ayrı
şeylerdir; her birinin bedeli ve gecikmeli yan etkisi vardır. Ekonomik düzen sorgulanır: serbest
piyasanın sorunları gösterilir, klasik merkezi planlama da çözüm diye sunulmaz.

Oyun bir **deney alanı**dır, tez değil. Hiçbir ekonomik model gizlice ödüllendirilmez. Oyuncu
kendi düzenini kurar ve sonuçlarıyla yüzleşir.

İlk adım iki parça: **Meclis anı** (parçalardan yasa kurma) ve **Ayna** (dönem sonunda oyuncunun
kurduğu düzenin portresi). Sahneye sürükleme ve olaya kaynakla tepki ekranları sonraki adım.

Taslak ekranlar: https://claude.ai/artifact/LzquykLSLjCbidoXSWfJca (ekran 3 ve 4).

## Hedefler

- Her 2 turda bir Meclis anı: oyuncu "Kimden – Kime – Nasıl" sütunlarından birer parça seçerek yasa kurar.
- Beş toplumsal grup: İşçiler, Şirketler, Çiftçiler, Öğrenciler, Emekliler. Her birinin memnuniyeti var.
- Kültür ayrı bir güç olarak oyuna girer (bugün yumuşak güç/itibar içinde eriyor).
- Geçen yasalar kalıcıdır ve birikir; oyuncunun "düzeni" bu yasaların toplamıdır.
- Bazı yasa etkileri gecikmeli gelir (mevcut `G.queue` mekanizmasıyla).
- Dönem sonu ekranının başına Ayna gelir: altı gücün altıgen şekli, düzenin absürt adı,
  grupların kazanç/kaybı, seçilen parçalara uyan bir gerçek dünya denemesi.

## Hedef olmayanlar (bu adımda)

- Adaya jeton sürükleme ekranı, olaya kaynakla tepki ekranı.
- Mevcut olay kartlarının yeniden yazılması.
- Puan/skor sisteminin kaldırılması (Ayna puanın yanına gelir; skor ve miras puanı kalır).

## Karşı hedefler (teknik olarak çalışsa bile başarısızlık sayılır)

- Bir ekonomik modelin açıkça en iyi strateji olması (denge botu bunu ölçer).
- Ders anlatır gibi, vaaz veren metinler. Ton hiciv ve absürt mizah olarak kalır.
- Gerçek siyasetçi adı, gerçek parti, gerçek sembol. Türkiye aleyhine hiçbir şey.
- Meclis anının uzun bir form gibi hissettirmesi (hedef: 20–40 saniye).
- 3D dioramanın bozulması, mobilde taşma.
- Aynı tohumla aynı sonuç kuralının (deterministik tekrar) kırılması.

## Kısıtlar

- Tek dosya `index.html`, Three.js r128, mobil öncelikli.
- Simülasyon deterministik (`G.rng`), kayıtlar tekrar oynatılır. Her oyuncu kararı `REC`'e yazılır.
  Yeni karar türü eklendiği için `RUN_KEY` v9 → v10 olur (eski kayıtlar sessizce düşer).
- İçerik `content/*.js` dosyalarında tutulur ve `tools/build_content.py` ile içe gömülür.
- Yayın: artifact; doku dosyaları `models/*.jpg`; JSON içinde data: URI kullanılmaz.

## Yaklaşımlar

| | Yaklaşım | Bedeli |
|---|---|---|
| **A (seçildi)** | Mevcut oyunun üstüne yeni aşama: kart akışı kalır, her 2 turda Meclis açılır, sonuç ekranının başına Ayna gelir. | İlk adımda oyun "kart + Meclis" karışımı kalır. |
| B | Oyunu Meclis merkezli baştan kurmak; kartlar gündem haberine döner. | 150+ kartın, dengenin ve testlerin yeniden yazımı; oyun uzun süre yarım kalır. |
| C | Önce ayrı bir deneme sayfası, sonra birleştirme. | Denemede gerçek ekonomi yok, birleştirme ayrıca iş. |

A seçildi: çalışan oyunu ve 3D sahneyi bozmadan yeni kalbi takıyor; sonraki ekranlar aynı yoldan eklenir.

## Oyuncunun gördüğü

### Meclis anı

- Ne zaman: her çift turda (t = 2, 4, 6…), olay kartlarından sonra, bütçe aşamasından önce.
  Tur akışı: olaylar → **Meclis (çift turlarda)** → bütçe → düello.
- Açılış: kamera adadaki Meclis binasına yaklaşır, aşama bandında "Meclis Toplandı".
- Ekran (taslak ekran 3):
  - Üstte yarım daire meclis sıraları (100 sandalye), beş grubun temsilcilerine göre bölünmüş.
  - Altta üç sütun: **Kimden** (kaynak), **Kime** (yararlanan), **Nasıl** (araç). Her sütunda bu
    Meclis için rastgele seçilmiş 3 parça (toplam havuz sütun başına 6–8).
  - Seçim değiştikçe yasa cümlesi canlı oluşur ("Büyük şirketlerin kâr payının bir kısmı ortak mülk
    olarak kooperatiflere geçer") ve sandalyeler evet/hayır rengine döner; tahmini oy yazılır.
  - Etiketler: hangi grup destekler/kızar, hangi güç ne yönde etkilenir (+/− işaretleri, sayı yok).
  - "Meclise sun" ve "Bu oturumu pas geç" seçenekleri.
- Sonuç: geçerse yasa düzene eklenir, kısa bir kutlama sahnesi (mevcut `playOutcome` dili).
  Reddedilirse siyasi bedel (onay −, istikrar −) ve yasa düşer.
- Oy hesabı deterministiktir: her grubun bu yasaya bakışı + grubun memnuniyeti + gürültü (`G.rng`).

### Gruplar

- Beş grup: İşçiler, Şirketler, Çiftçiler, Öğrenciler, Emekliler.
- Her grubun memnuniyeti 0–100 ve meclisteki ağırlığı (sandalye payı) var.
- Gruplar bütçe aşamasında küçük bir şeritte görünür (beş portre + memnuniyet halkası).
- Grupların ortalaması halk onayını etkiler; tek bir grubun çok düşmesi grev/protesto
  krizlerini tetikleyebilir (mevcut kriz destesine bağlanır).

### Ayna (dönem sonu)

- Mevcut dönem sonu "ders kitabı" ekranının en üstüne gelir (taslak ekran 4).
- Altı gücün altıgeni: Sert, Yumuşak, Kültür, Akademi, Bilgi, Ekonomi.
- Düzenin adı: geçen yasaların baskın parçalarından üretilen absürt ad ("Kooperatif Krallığı").
- Kısa portre cümlesi: güçlü ve zayıf yanlar.
- Gruplar: oyun başından bu yana kazanç/kayıp çubukları.
- "Gerçek dünyada benzer bir deneme": baskın parçalara göre küçük bir kütüphaneden bir kayıt
  (kurum ya da deney adı, iki cümle: ne işe yaradı, nerede tökezledi). Siyasetçi adı yok.
- "Başka bir düzen dene" düğmesi yeni oyun başlatır.

## Yasa parçaları

Her parça şunları taşır: etiket, cümle parçası, gruplara bakış (−2…+2), anlık etkiler, gecikmeli
etkiler, düzen etiketi (ad üretimi ve gerçek dünya eşleşmesi için).

İlk havuz önerisi (sütun başına 6):

- **Kimden:** Herkesten · Büyük şirketlerden · Mirastan · Toprak sahiplerinden · Turistlerden · Devlet bütçesinden
- **Kime:** Kooperatiflere · Üniversitelere · Mahalle meclislerine · Sanatçılara · Çiftçilere · Orduya
- **Nasıl:** Vergi · Gönüllü fon · Ortak mülk · Kamulaştırma · Vergi indirimi · Piyango

Her uç bir bedel taşır: kamulaştırma hızlı hazine ama şirket öfkesi ve yatırım kaybı; vergi
indirimi hızlı büyüme ama gecikmeli eşitsizlik ve emekli/işçi kaybı; ortak mülk yavaş ama kalıcı.

## Kültür gücü

- Yeni gösterge `G.v.cult` (0–100). HUD'da ayrı sayaç olmaz; Ayna altıgeninde ve bütçe ipucunda görünür.
- Mevcut kartlarda festival/film/şarkı/müze gibi kültür kararlarının etkilerine `cult` eklenir
  (içerik dosyalarında toplu düzenleme; yaklaşık 15–20 kart).

## Gerçek dünya kütüphanesi

- `content/precedents.js`: 12–16 kayıt. Her biri parça etiketleriyle eşleşir.
- Kurum ve deney düzeyinde, tarafsız dil: ne denendi, ne işe yaradı, nerede zorlandı.
- Örnek alanlar: işçi kooperatifleri, katılımcı bütçe, temel gelir denemeleri, ulusal varlık fonu,
  serbest bölge, kamu hizmeti olarak internet, ortak mülk otlaklar.
- Gerçek siyasetçi adı, parti adı, sembol yok. Türkiye aleyhine içerik yok.

## Görseller

- Meshy: adaya Meclis binası (aynı kağıt-diorama dili, dini/siyasi sembol yok). Sıkıştırma
  zinciri mevcut: 1024 px doku, JPEG 90.
- Flow/Nano Banana: beş grup portresi, mevcut bakan portreleriyle aynı stil bloğu.
- Meclis sıraları ve altıgen kod ile çizilir (SVG).

## Kararlaştırılanlar (kullanıcı)

- Oynanış yönü C (sürükleme + Meclis); ilk adım Meclis ve Ayna.
- Deney alanı: doğru cevap yok.
- Beş grup: İşçiler, Şirketler, Çiftçiler, Öğrenciler, Emekliler.
- Uygulama yolu A.

## Benim kararlarım (önerildi, itiraz gelmedi)

- Yasalar kalıcı ve birikir; bazı etkiler gecikmeli. (Kullanıcı onayladı: her tur etki ederler.)
- Meclis her çift turda.
- Ton hiciv; Ayna'da puanın yanında kalır, puan kaldırılmaz.
- Gerçek dünya bağlantısı küçük kütüphaneden parça eşleşmesiyle seçilir.

## Değerlendirme sonrası kararlarım (builder check)

- **Altı gücün eşlemesi:** Sert = `hard` + `v.mil`; Yumuşak = `soft` + `v.rep`; Kültür = yeni `v.cult`;
  Akademi = `v.tech`; Bilgi = `v.intel`; Ekonomi = `v.econ`. Altıgendeki her eksen 0–100'e normalize edilir.
  `cult` mevcut `soft` etkilerinin yerine geçmez, onlara eklenir; düello maliyetleri değişmez.
- **Kültürün oyun içi işlevi:** her tur `soft` yenilenmesine küçük katkı (cult/40), Öğrenciler ve
  Emekliler memnuniyetine yavaş katkı, kültür ağırlıklı yasaların oy desteğine artı. Ayrı denge hedefi:
  akıllı oyunda dönem sonu ortalama `cult` 35–60.
- **Gruplar ve mevcut sistem:** grup memnuniyeti ortalaması `G.appr`'ı her tur %25 oranında kendine çeker
  (yerine geçmez). Mevcut olay kartları grupları ilk adımda etkilemez; bütçe aşamasındaki bakanlık
  jetonları gruplara küçük etki verir (eko → Şirketler/İşçiler, egi → Öğrenciler, sag → Emekliler,
  çiftçi ilişkisi eko+ada/çöl). Sandalye payları her Meclis'te memnuniyete göre ±%5 kayar.
- **Denge hedefleri:** Meclis politikaları mevcut "smart" kart/bütçe/düello politikasının üstünde
  çalışır. Mevcut efsane bandı (akıllı oyun %32–52) korunmalı. Yasa geçme oranı %50–75 her politika
  için ayrı ayrı geçerli.
- **Görseller:** Meshy anahtarı kayıtlı, Flow portreleri kullanıcı üretiyor. Plan önce yer tutucuyla
  ilerler (mevcut kağıt bina ve emoji yüzler), görseller paralel iş olarak eklenir; kritik yolda değil.
- **Seçim turunda sıra:** Meclis seçimden önce gelir; reddedilen yasanın bedeli seçimi etkiler
  (bilinçli gerilim). Denge botu bunu da ölçer.

## Yasaların sürekli etkisi (kullanıcı kararı: her tur etki eder)

- Her parça anlık ve gecikmeli etkilerine ek olarak bir **tur başı etkisi** taşır (küçük gelir/bedel,
  güç ve grup kayması). Yasanın tur başı etkisi üç parçasının toplamıdır.
- `beginTurn` gelir hesabından sonra yürürlükteki tüm yasaların tur başı etkilerini uygular
  (deterministik, rng'siz). Etkiler sessizdir; yalnızca belirgin eşik aşımları (bir grup < 25,
  hazine eksi) haber kartı olarak görünür.
- Benim kararım: aynı anda en fazla **4 yürürlükte yasa**. Dolu iken yeni yasa sunmak için Meclis
  ekranında birini yürürlükten kaldırmak gerekir (kaldırma da bir seçimdir, ilgili gruplar tepki verir).
- Ayna, yürürlükte kalmış ve kaldırılmış yasaların tamamını okur; düzen adı yürürlükteki yasalardan,
  geçmiş bölümü hepsinden üretilir.
- Denge: tur başı etkiler küçük tutulur (bir yasa tek başına turda en fazla ±1 hazine, ±2 güç,
  ±3 grup memnuniyeti); birikim 4 yasada anlamlı hale gelir.

## Ölçüm ve test

- `tools/balance.mjs`: Meclis için politika ekle (rastgele, "piyasacı", "devletçi", "karışık").
  Kabul: hiçbir politikanın efsane oranı diğerlerini 10 puandan fazla geçmez; Meclis yasa geçme
  oranı %50–75 arası.
- `tests/smoke.mjs`: Meclis aşaması ve Ayna hatasız; tekrar oynatma eşitliği korunur.
- `tools/visual_audit.mjs`: 400 px genişlikte taşma yok.

## Uygulayıcıya kalanlar

- Parçaların kesin sayısal etkileri ve oy formülünün ağırlıkları (denge botuyla ayarlanır).
- Düzen adı üretim tablosu.
- Grup şeridinin tam yerleşimi ve animasyonlar.
