# Değişiklik Günlüğü

Biçim [Keep a Changelog](https://keepachangelog.com/tr/1.1.0/) temellidir; sürümler oyundaki `sürüm` etiketiyle aynıdır.

## 3.21 — Klas görünüm
- Arayüzdeki emoji ikonlar (üst bant, göstergeler, ana menü) ince altın çizgi ikonlarla değişti.
- Üst bant, kartlar ve pencereler çift ince altın çerçeve aldı; göstergeler kutu yerine ince ayraçlı açık bir şerit oldu.
- Butonlar daha sakin, saten altın; ikincil butonlar çerçeveli plaka. Etiketlerde geniş harf aralığı.
- Ana menü: logo altında süs çizgisi, istatistikler ayraçlı şerit.
- Açılış koyu kırmızı kadife perdeyle yeniden yapıldı: dönen ışık huzmesi, gezen spot ışıklar, yükselen altın tozlar, nabız atan amblem, yukarıdan çarpan harfler, parlayan altın logo ve yemin anında ışık patlaması.
- Tüm etiketler en az 12 px.
- Anlatıcı altyapısı: Gemini TTS ile önceden üretilen sesleri çalar (`npm run voice`), ses dosyası yoksa cihaz sesine düşer. Ses dosyaları henüz eklenmedi.

## [3.18.0] — 2026-12-03
### Değişti
- **Yatay ekran düzeni:** telefon yan tutulunca ekran ikiye bölünüyor: ada ve üst bilgi çubuğu solda, kartlar sağda tam boy bir sütunda. Kamera adayı sol yarıya ortalıyor; kartlar artık üst çubuğun üstüne binmiyor. Kart görseli, açılış sunumu ve üst çubuk butonları alçak ekrana göre küçülüyor; rehber kutusu kart sütununun üstünde açılıyor. Dikey ekran değişmedi.

## [3.17.0] — 2026-12-02
### Eklendi
- **Eser Albümü:** oyunlar arasında kalıcı koleksiyon. Bir eser ilk kez dikildiğinde albüme girer ("Albüme yeni eser" bildirimi). Başarımlar penceresinin altında 12 eserin hepsi görünür; bulunmayanlarda hangi kartta (ve hangi ülkede) çıktığı ipucu olarak yazar. Başlık ekranındaki Başarımlar butonu albüm sayısını da gösterir.
### Düzeltildi
- **Mobilde sağa taşan bölüm:** skor tablosunda boşluksuz uzun bir isim (ör. e-posta biçimli ad) tabloyu ekrandan geniş açıyordu; skor sütunu sağda kalıyor, pencere yalnızca dikey kaydığı için ulaşılamıyordu. Uzun isimler ve lakaplar artık satır kırıyor, skor sütunu sabit genişlikte. Tüm pencere ve kartlarda uzun kelimeler kırılıyor.
- Rehber (ipucu) kutusu açılırken animasyonu yüzünden bir an ekranın sağına kayıyordu; artık yerinde, ortalı açılıyor.

## [3.16.0] — 2026-12-01
### Eklendi
- **Anadolu eserleri:** Anadolu'da da kararlar kalıcı eser bırakıyor: Kırkpınar Güreş Arenası (uluslararası güreş turnuvası), Ebru Sanat Evi (dev ebru rekor denemesi) ve Dostluk Çeşmesi (kırk yıllık dostluk antlaşması). Toplam eser sayısı 12.

## [3.15.0] — 2026-12-01
### Değişti
- **Simetri turu (tüm ekranlar):** bütçe masasındaki bakanlık kartlarının yamuk köşe sekmesi yerine üstte ortalı ince renkli çizgi; "Hizmete Özel / Telgraf / Gizli" etiketleri eğik kâğıt yerine düz, büyük harfli hap rozet; sonuç damgaları, seçim sonucu ve tarih kitabındaki lakap düz ve kalın. Ayrıcalık, ülke ve "nasıl oynanır" kutuları eğilmiyor; tüm kutular aynı yuvarlak köşede.
- Diplomasi hamle kartları eşit yükseklikte ve dikey ortalı; kullanılamayan hamle daha sade soluk görünüyor. Başarım ve galeri kartları premium çerçeveli.

## [3.14.0] — 2026-12-01
### Değişti
- **Premium butonlar:** ana butonlar metalik altın geçişli, ince kenarlı, yumuşak gölgeli; "Göreve Başla" üzerinde ara ara parlayan bir ışık süzülüyor. İkincil butonlar ince altın çerçeveli koyu cam görünümünde; basınca hafifçe içeri gömülüyor.
- **Buton yazıları:** tüm buton, seçenek ve hamle yazıları kalın, düz ve temiz sans-serif (Nunito 800–900); butonlarda tırnaklı (serif) yazı kalmadı.
- **Simetrik arayüz:** tüm kart, seçenek ve butonlarda tek tip yuvarlak köşe; yırtık kâğıt kenarları, eğik bantlar ve kaydırılmış alt katman kaldırıldı. Aşama sekmeleri (Olay · Bütçe · Diplomasi · Sonuç) ortalı, hap biçimli tek bir seçim çubuğu oldu; seçilen seçenek eğilmek yerine altınla parlıyor. Başlık ekranındaki dört buton eşit boy ve ortalı.
- **Anadolu teması** premium düzene katıldı: koyu çini mavisi zemin, bakır-altın vurgu, fişlerin ve kitap kapağının altında İznik çini şeridi. Eğik (italik) yazılar kaldırıldı.

## [3.13.0] — 2026-12-01
### Eklendi
- **Kalıcı eserler:** bazı kararlar adaya kalıcı bir kâğıt eser kazandırıyor ve görev boyunca orada kalıyor: Dev Patates Heykeli, Altın Başkan Heykeli, Antik Heykel Müzesi, Dinozor Müzesi, Panda Bahçesi, Yerli Otomobil Fabrikası, Geri Dönüşüm Tesisi; Çöl Gözlemevi (Serapya) ve Tarihi Deniz Feneri (Mercan Adaları). Eser bakanlıkların arasına yayla açılır gibi dikiliyor (konfeti, ses, "Yeni eser" bildirimi); kayıtlı görevi sürdürünce yerinde duruyor.
- Görev sonu raporunda ve tarih kitabında **Eserler** bölümü; yeni başarım **Eser Koleksiyoncusu** (bir görevde 3 eser).
- İçerik doğrulayıcı kartlardaki `build` alanını eser listesine göre denetliyor.

## [3.12.0] — 2026-12-01
### Eklendi
- **Kaydırarak karar:** iki seçenekli kartlar parmakla sola (1. seçenek) ya da sağa (2. seçenek) kaydırılarak seçilebiliyor. Kart eğiliyor, o taraftaki seçenek altınla parlıyor ve adı kartın köşesinde beliriyor; eşiği geçmezsen kart yerine döner. Butonlar da çalışmaya devam ediyor. İlk üç kartta kısa bir ipucu çıkıyor.
- **Halkın sesi:** her kararın ardından adadaki evlerin üstünde 2–3 vatandaş konuşma balonuyla tepki veriyor ("Yaşasın Başkan!", "Fiyatlar yine mi?", "Dünya bizi konuşuyor!"…); tepki, kararın neyi değiştirdiğine göre seçiliyor.
- **Seri:** halk desteği 3, 5 ve 8 tur üst üste yükselince kutlama (konfeti, ses, titreşim); 3 tur üst üste düşerse uyarı. Yalnızca görsel; simülasyona etkisi yok.

## [3.11.0] — 2026-12-01
### Eklendi
- **31 yeni kart (91 → 122).** 25 temel: Festivalde Finalist, Kahvehane Ayaklanması, Başkent Maratonu, Döviz Fırtınası, Kar Tatili (❄️ kar efekti), İnşaatta Antik Heykel, Fenomen Sarayda, Sınırda Dinozor, Gece Yarısı Oturumu, Şehir Ne Renk Olsun?, Seni Anlatan Oyun, Hamsi Kavgası, Yerli Elektrikli Otomobil, Kulis Söylentisi, Üniversite Sıralaması, Traktör Konvoyu, Sızdırılan Menü, Su Kesintisi, Karne Günü, Göktaşı Yağmuru, Bakanlık Asansörü, Sokak Müzisyenleri, Çöp Dağı, Yaz Saati Tartışması, Hediye Panda. Anadolu: Hasat İmecesi, Dev Ebru Tablosu. Mercan Adaları: Sörf Şampiyonası, Eski Deniz Feneri. Serapya: Kervan Yolu Festivali, Çöl Gözlemevi.
- Yeni kartların bir kısmı komşu ilişkilerini (dinozor, hamsi, panda, çöp), NPC portrelerini ve gecikmeli sonuçları kullanıyor.

### Değişti
- Daha geniş deste krizleri seyrekleştirdiği için seçim formülündeki sabit oy bonusu 4,5'ten 3'e indi. Üç dönem (akıllı bot): kurgusal %43, Anadolu %56, Ada %54, Serapya %56; tek taraflı kart sayısı 1'de kaldı.
- Kayıt anahtarı `run-v9` (deste değişti).

## [3.10.0] — 2026-12-01
### Düzeltildi
- **Tur ortası yenileme açığı kapandı:** her karar (kart seçimi, bütçe onayı, düello hamlesi) verildiği anda kaydediliyor. Sayfa yenilenirse oyun aynı turdan devam eder; o turda verilmiş kararlar yeniden sorulmaz, kilitli olarak uygulanır. Kaybedilen bir darbe ya da kötü bir zar sonucu yenileyerek geri alınamaz.
- Doğrulayıcının "yorum kodu yuttu" kontrolü tırnak içeren satırları da yakalıyor.

### Eklendi
- **Mağaza sürümü iskeleti (Capacitor 8):** `android/` ve `ios/` projeleri; `tools/build_app.mjs` oyunu `www/` içine paketler, three.js ve yazı tiplerini (Fontsource, Türkçe karakterler dahil) gömer; uygulama internetsiz açılır.
- Uygulamada yerel titreşim (Haptics), tarih kitabı için sistem paylaşım menüsü, durum çubuğu ve açılış ekranı; tarayıcıda eski davranış.
- Lacivert-altın "BS" mühürlü uygulama simgesi ve açılış ekranı (`resources/`), Android için 136, iOS için 13 boyut.
- CI: her PR'da Android debug APK derlenip artefakt olarak yükleniyor. `npm run app:*` betikleri.
- Tarayıcı tema rengi yeni lacivert temaya uyduruldu.
- Kapak görseli (`assets/kapak.jpg`, 1200×630): oyunun gerçek 3D adası ve lacivert-altın logo; Artifact galerisi ve link önizlemesi için `artifact-thumbnail` olarak bağlı, README'nin başında.

## [3.9.0] — 2026-12-01
### Eklendi
- **Hileye kapalı Günün Ülkesi skor tablosu.** Sunucu gerekmeden: simülasyon deterministik olduğu için tabloyu açan her tarayıcı, her skorun kayıtlı hamlelerini yeniden oynatır ve skoru kendisi hesaplar. Tutmayan skorlar gösterilmez ("doğrulanamayan N skor gizlendi"); doğrulananlarda ✓ işareti var.
- **Günde bir resmi deneme:** günün ilk başlatılan oyunu resmi denemedir ve tabloya yalnızca o yazılır; sonraki oyunlar antrenman olarak oynanır. Tablodaki bir skor sonradan daha iyisiyle değiştirilemez.
- Tabloda madalyalar, bitiş türü, tur ve düello zaferi; ilk 20'nin dışındaysan kendi sıran da görünür.
- Duman testi, biten oyunun kayıtlı hamlelerinin aynı skora yeniden oynandığını denetliyor.
- Doğrulayıcı, bir `//` yorumunun aynı satırdaki kodu yutmasını yakalıyor.

### Not
- Skor yazmak için oyunun oyuncularla **"Katkıda bulunan"** yetkisiyle paylaşılması gerekir; yalnızca görüntüleme yetkisi olanlar tabloyu okuyabilir ama yazamaz.

## [3.8.0] — 2026-12-01
Denge sürümü (1000 oyunluk bot ölçümleriyle).

### Değişti
- **Açılan ülkeler artık ödül ama kolay mod değil.** Üç dönem kazanma (akıllı bot): Mercan Adaları %58 → %55, Serapya %61 → %55, Anadolu %54; kurgusal ülke %39.
  - Mercan Adaları: turizm sezonu 3 yerine **4 turda bir** (+1 jeton); ordu biraz daha zayıf, ekonomi ve sağlık bonusu küçüldü.
  - Serapya: daha düşük sağlıkla başlıyor (−14), ekonomi bonusu küçüldü; sağlık %45'in altındayken öfke daha hızlı artıyor.
  - Anadolu: imece öfke yavaşlatması %8'den %5'e indi.
- **İktidar hırsı:** hırslı bir Savunma ya da İstihbarat bakanı, sadakati %45'in altındayken ordu ya da istihbarat çok güçlüyse (64+) darbe denemesine kalkışabilir. Nadir bir olay olarak kalıyor.
- **Tek taraflı kartlar 8'den 1'e indi:** Sınır Kedisi, Öğretmen Grevi, BaşkanCoin, Futbol Finali, Gece Kütüphanesi, Emekliler, Viral Dans ve Altın Heykel'in seçenekleri gerçek bir ikileme dönüştü (Altın Heykel bilinçli bir tuzak olarak hâlâ biraz tek taraflı).
- Denge eşikleri sıkılaştırıldı: kurgusal ülke %32–52, açılan ülkeler %42–64.

### Not
- Simülasyon değiştiği için kayıt anahtarı `run-v8` oldu: yarım kalmış eski oyunlar devam listesinde görünmez.

## [3.7.0] — 2026-12-01
### Değişti
- **Yeni ses motoru.** Kare dalga chiptune yerine küçük bir stüdyo zinciri: enstrümanlar → yankı (üretilmiş oda yankısı) + kuru ses → sıkıştırıcı → ana çıkış.
- **Müzik:** sıcak pad akorları, marimba benzeri tokmak melodisi, yumuşak bas, hafif shaker. Her 8 ölçüde tekrar eden, ölçü başına değişen seyrek melodi.
  - Kurgusal ülke: majör, D – Bm – G – A.
  - Düello (gergin): minör, nabız gibi bas ve yumuşak davul.
  - Anadolu ve Serapya: Endülüs kadansı (Dm – C – B♭ – A), hicaz renkli melodi ve def/darbuka benzeri vuruş.
  - Mercan Adaları: bir oktav yukarıda, kalimba benzeri parlak tını.
- **Efektler** yumuşatıldı: kâğıt hışırtısı, zil gibi para, tahta tık, yankılı başarı arpeji, gerçekçi gök gürültüsü, akor ve zillerle zafer fanfarı.
- Müzik zamanlayıcısı 0,7 sn önden planlıyor; yoğun telefonlarda kesinti olmasın diye.

### Eklendi
- **Komşu adalarının kendi görünümü:** 🦩 Kuzey Pelikanya pembe kumlu garnizon adası (gözetleme kuleleri, bayrak dizisi, flamingolar); 💎 Zümrüt Emirliği zümrüt zemin, altın gökdelen, palmiyeler; 🍉 Batı Karpuzya karpuz dilimi (kabuk, kırmızı iç, çekirdekler, Karpuz TV anteni); 🧊 Buzdağı Krallığı buz zemin, kristaller, karlı çamlar, penguen ve yüzen buz parçaları.
- **Karakter sesleri:** bakan ve komşu kartları gelince konuşan kişi kendi "mırıltısıyla" konuşur (adından türetilen ses perdesi ve ritim).
- **Anlatıcı** (Ayarlar → 🗣️): cihazda Türkçe ses varsa açılışı (varsayılan) ya da her kartı sesli okur. Seçim yapılınca susar.

## [3.6.0] — 2026-12-01
### Değişti
- **Yeni açılış sunumu:** altın mühürlü "Tebrikler, Başkan oldun!" tören ekranı ve plakada ülke adı; ardından kabine ara ekranı ve **her bakan için tek tek büyük kart** (portre, ad, bakanlık, görevi, karakteri, sadakat çubuğu, "Kabine · 1 / 6" sayacı). Sonra ülke özellikleri, komşular ve kurallar.
- **Okunaklı yazı:** eğik yazılar kaldırıldı. Gövde metni, bildirimler, rehber balonları ve küçük başlıklar Nunito'ya geçti; küçük başlıklar düz, büyük harf ve aralıklı. Bildirim ve rehber kutuları artık eğri değil, düz ve yuvarlak köşeli.

### Eklendi
- **Kartlara bağlı hava efektleri.** Kart ekrana gelince adanın havası değişiyor ve o tur boyunca sürüyor; yeni tur açık havayla başlıyor.
  - 🌀 Fırtına (Tropik Fırtına): sağanak, kararan ışık, eğilen ağaçlar, şimşek ve gök gürültüsü.
  - 🌊 Yağmur (Nehir Taştı): gri ışık ve yağmur.
  - 🌪️ Kum fırtınası (Serapya): turuncu pus, yakın sis, savrulan kum.
  - 🌵 Kavurucu sıcak (Kuraklık): parlak güneş, sarı ışık, yükselen toz.
  - ❄️ Kar (Fatura Şoku, Kar Makineleri): süzülen kar taneleri, soğuk ışık.
  - 🌋 Deprem: sarsıntı, evlerden toz ve iki saniye sonra artçı sarsıntı.
- Parçacık sayısı grafik kalitesine ve "Azaltılmış hareket" ayarına göre azalıyor; azaltılmış harekette şimşek çakmıyor.
- Kartlarda isteğe bağlı `wx` alanı; doğrulayıcı geçerli değerleri denetliyor. Duman testi her havayı bir ülkeyle birlikte kuruyor.

## [3.5.0] — 2026-12-01
### Değişti
- **Premium arayüz: "Gece Mavisi & Altın".** Krem kâğıt yerine lacivert paneller, fildişi yazı, altın vurgular; başlıklar ve rakamlar Playfair Display serif. Kâğıt kesik kimliği (yırtık kenarlar, katmanlar) korunuyor; renkli bantlar altın varak şeritlere, renkli alt katmanlar ince altın katmana dönüştü.
- **Logo** sadeleşti: iki satır (fildişi + altın), tek yumuşak gölge, altında ince altın çizgi; üst üste binen renkli gölgeler kaldırıldı.
- Küçük başlıklardaki el yazısı fırça fontu yerine italik serif.
- Ülke temaları da koyu: Mercan Adaları gece turkuazı + mercan, Serapya koyu kahve + altın. Anadolu kendi mermer temasını koruyor.
- Rakibin kapalı kartları, sinematik çerçeve, ana menü sayaçları ve seçili hamleler yeni paletle uyumlu.
- **Bina etiketleri artık adayı kapatmıyor:** bütçe aşamasında bakanlık etiketleri tam (ad, yıldız, jeton), diplomaside komşu etiketleri tam, diğer aşamalarda yalnızca simge ve yıldızdan oluşan küçük rozetler. Vurgulanan bina her zaman tam etiket gösterir.
- Üst üste binen etiketler ekranda otomatik olarak aralanıyor.

## [3.4.0] — 2026-12-01
Hata ayıklama sürümü: 3000 oyunluk fuzz testi ve hedefli yeniden üretme betikleriyle bulunan hatalar.

### Düzeltildi
- **Kaldığın yerden devam'a çift tıklama** iki tur döngüsü başlatıyordu: bir tur atlanıyor, kayıt oyunla uyuşmuyordu. Artık her `start()` kendi zamanlayıcılarına sahip; yenisi eskisini iptal ediyor.
- **Darbe koruması (Mahalle Dayanışması / Darbe Sigortası) habersiz harcanıyordu:** koruma kullanılıp bakan değişiyor, ama bunu anlatan kart aynı bakanın zincir kartı yüzünden gösterilmiyordu. Zincir kartı da eski bakanın adıyla çıkıyordu. Artık gündem kartı öncelikli.
- **Önceki oyunun anıt zamanlayıcıları** yeni oyunda anıt dikiyor, "Anıt" başarımını haksız yere açıyordu.
- **Skor tablosu**, sonuç gelmeden "Yeni Görev"e basılınca hata veriyordu.
- **GPU bellek sızıntısı:** her yeni oyunda komşu adaları, anıtlar ve sahne süsleri bellekten silinmiyor, komşu portreleri yeniden yükleniyordu. 12 oyunda geometri sayısı 163 → 505'e çıkıyordu; artık ≈ 197'de sabit.
- **Komşu ilişkisi** bazı kartlarla ±100'ü aşabiliyordu; artık her seçimden sonra sınırlanıyor.
- **Günün Ülkesi** artık gerçekten herkes için aynı ülke: seçili ülke ve miras yeteneği kullanılmıyor. Özel ülke ya da yetenekle oynanan oyunlar tabloya yazılmıyor, kayıtta yetenek de tutuluyor.
- Seçim kazanınca yazan "Halk +5" gerçek etkiyle (+3) eşitlendi.
- Kilitli bir ülke (test anahtarı kapatıldıktan sonra ya da Galeri'den) artık başlatılamıyor; "Günün Başkanı" başarımı rastgele `GUN-` tohumlarıyla açılmıyor.
- Kaybedilen seçimin domatesleri sonraki ekrana sıçramıyor; Anadolu'nun sofra metni itibar metniyle ezilmiyor.

### Not
- Simülasyon düzeltmeleri kart sırasını etkilediği için kayıt anahtarı `run-v7` oldu: yarım kalmış eski bir oyun "devam" listesinde görünmez.

## [3.3.0] — 2026-12-01
### Eklendi
- **Mercan Adaları'nın kendi görünümü:** turkuaz-güneş-dalga bayrağı; geniş kumsallı, koylu ada şekli; açık turkuaz lagün denizi; palmiyeler; çizgili plaj şemsiyeleri ve havlular; tekneli iskele; mercan resifleri ve tek palmiyeli üç küçük atol. Arayüz nane-turkuaz kâğıda ve mercan vurgulara geçiyor.
- **Serapya'nın kendi görünümü:** kına şeritli, güneşli, kum tepeli altın bayrak; kum rengi toprak ve geniş kıyı; kaktüsler; adanın arkasında kâğıt kum tepeleri; palmiyeli vaha; kıyıda dolaşan üç develik kervan; sıcak gökyüzü ve gün batımı. Arayüz kum kâğıdına ve kına-terrakota vurgulara geçiyor.
- Ülke görünümü tek tabloda (`LOOK`): bayrak, ada şekli, zemin, deniz, gökyüzü, bitki örtüsü, ev renkleri ve sahne süsleri. Yeni ülke eklemek için bir satır ve bir `buildDeco` dalı yeterli.
- Duman testi her ülke görünümünü sırayla kuruyor ve aralarında geçiş yapıyor.
- İçerik doğrulayıcı satır içi tüm `<script>` bloklarının derlenebildiğini de denetliyor.

## [3.2.0] — 2026-12-01
### Eklendi
- **Grafik kalite ayarı** (Ayarlar → 🖼️ Grafik): Otomatik / Düşük / Orta / Yüksek.
  - Düşük: 1× piksel yoğunluğu, gölge yok, yarı parçacık, 30 kare/sn sınırı (pil ve ısınma için).
  - Orta: 1,5× piksel, 1024 gölge haritası. Yüksek: 2× piksel, 2048 gölge haritası.
  - Otomatik: telefonda Orta, diğer cihazlarda Yüksek başlar; kare hızı art arda iki ölçümde düşük kalırsa bir kademe iner ve bunu cihazda hatırlar.
- **İçerik doğrulayıcı** (`tools/validate_content.mjs`): her kartı şemaya göre denetler (benzersiz kimlik, bilinen etki anahtarları, olasılık aralıkları, gecikmeli etki biçimi, bakan anahtarları, NPC portresi, metin uzunluğu, `undefined` sızıntısı), komşu hikâyelerinin dostluk ve kriz dallarını çalıştırır, `index.html`'in `content/` ile güncel olduğunu doğrular.
- **Denge eşikleri** (`balance.mjs --assert`): rastgele oyun üç dönem ≤ %5, akıllı oyun %30–65, açılabilir ülkeler %35–80, düelloda tek hamle payı ≤ %60.
- **Sürekli entegrasyon** (`.github/workflows/ci.yml`): içerik doğrulama, denge eşikleri ve swiftshader ile tam oyun duman testi; ekran görüntüleri artefakt olarak saklanır.
- `package.json` betikleri (`npm test`, `npm run build`, `npm run balance:check` …) ve sabitlenmiş geliştirme bağımlılıkları (three 0.128.0, Playwright). Testler artık CDN'e bağlı değil.

### Değişti
- Bıyıkoğlu komşu hikâyesinde 36 karakterlik bir seçenek etiketi kısaltıldı (dar ekranda taşıyordu; doğrulayıcı yakaladı).

## [3.1.0] — 2026-12-01
- İki açılabilir ülke: 🏝️ Mercan Adaları ve 🐪 Serapya; her birine 4 özellik ve 5 özel kart.

## [3.0.0] — 2026-12-01
- Açılış introsu, absürt ülke isimleri, 13 başarım, Başkanlar Galerisi, Günün Ülkesi'ne günlük kural.

## [2.9.0] — 2026-12-01
- Düello 2.0 (her hamlenin karşılığı var) ve komşu hikâye zincirleri.

## [2.8.0] — 2026-12-01
- Ana menü yenilendi, canlı deniz, aşama afişleri.

## [2.7.0] — 2026-12-01
- Adım adım rehber, kart başına ikilem analizi, Flow komut şablonları.

## [2.6.0] — 2026-11-30
- Olay destesi `content/` klasörüne taşındı; 36 yeni kart (toplam 81).

## [2.5.0] — 2026-11-29
- Denge botu, seçim ve halk desteği ayarı, 12 yeni olay.

## [2.4.0] — 2026-11-29
- Türkçe karakterleri tam fontlar, küçük telefon yerleşimi.

## [2.3.0] — 2026-11-29
- Jeton inişinde HUD sayaçları, seçim gecesi konfeti ve domatesler, başa baş yarışta kalp atışı.

## [2.2.0] — 2026-11-29
- Animasyon cilası: kart geçişleri, uçan kazanımlar, para yayları, canlı ada.

## [2.1.0] — 2026-11-29
- Anadolu arayüz teması (Hamam Mermeri + Altın Mozaik).
