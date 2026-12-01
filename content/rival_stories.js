// Başkan Sensin — neighbour story arcs (3 steps per leader). Inlined into Sim as RSTORY.
// Each step: (G, R, i) => card. rel(R, n, msg) changes the relationship and returns a message.
// Step 3 branches on the relationship: friends get an invitation, rivals get a crisis.
    pel: [
      (G, R, i) => ({ kind: 'rival', rival: i, art: '🎖️', title: 'Madalya Geçidi', text: `${R.leader} seni "Madalya Günü" geçidine davet etti. Ricası: göğsüne yeni bir madalyayı senin takman.`, opts: [
        { l: 'Gidip madalyayı tak', fx: { rep: -1, soft: 1 }, run: () => rel(R, 12, 'Paşa duygulandı; göğsünde yer kalmadığı için madalyayı şapkasına taktı.') },
        { l: 'Kibarca reddet', fx: { appr: 1 }, run: () => rel(R, -8, 'Paşa geçitte senin boş sandalyeni selamladı. Soğuk bir selam.') },
        { l: 'Madalya yerine kitap gönder', fx: { tech: 1 }, ch: { p: .5, w: { fx: {}, m: 'Paşa kitabı okudu; en çok harita sayfalarını beğendi.', run: () => rel(R, 6, '') }, f: { fx: {}, m: 'Paşa kitabı ters tuttu ve hakaret saydı.', run: () => rel(R, -10, '') } } }] }),
      (G, R, i) => ({ kind: 'rival', rival: i, art: '🥜', title: 'Fıstık Ambargosu', text: `${R.name} fıstık ihracatını durdurdu. Baklavacılarımız panikte, tepsiler yarım.`, opts: [
        { l: 'Kendi fıstığımızı yetiştirelim', fx: { cash: -2 }, d: { in: 3, fx: { econ: 3, appr: 2 }, msg: 'İlk yerli fıstık hasadı! Baklavacılar bayram ediyor.', art: '🥜' }, run: () => rel(R, -5, '') },
        { l: 'Paşa\'yla pazarlık', fx: { cash: -1 }, run: () => rel(R, 8, 'Paşa fıstıkları geri açtı; karşılığında bir madalya daha istedi.') },
        { l: 'Misilleme: incir ambargosu', fx: { appr: 2, econ: -2 }, run: () => rel(R, -15, 'Pelikanya\'da incirli kurabiye kalmadı. Paşa çok sinirli.') }] }),
      (G, R, i) => R.rel >= 20
        ? ({ kind: 'rival', rival: i, art: '🎉', title: 'Paşa\'nın Emeklilik Partisi', text: `${R.leader} emekli oluyor ve seni onur konuğu olarak çağırıyor. Konuşma yapman bekleniyor.`, opts: [
          { l: 'Duygusal bir konuşma yap', fx: { soft: 2, rep: 2 }, run: () => rel(R, 10, 'Paşa ağladı, madalyaları şıngırdadı. Pelikanya seni çok sevdi.') },
          { l: 'Bir bakan gönder', fx: { rep: 1 }, run: () => rel(R, 2, 'Bakan konuşmasında Paşa\'nın adını iki kez yanlış söyledi.') }] })
        : ({ kind: 'rival', rival: i, art: '🪖', title: 'Sınırda Tatbikat', text: `${R.leader} sınırımızın dibinde dev bir tatbikat başlattı. Tanklar bizim tarafa doğru park etti.`, opts: [
          { l: 'Biz de tatbikat yapalım', fx: { mil: 2, hard: 1, rep: -2, cash: -1 }, run: () => rel(R, -5, 'İki ordu sınırda birbirine dürbünle bakıyor.') },
          { l: 'Uluslararası şikâyet', fx: { rep: 2, soft: -1 }, run: () => rel(R, -2, 'Şikâyetimiz kayda geçti. Paşa umursamadı ama dünya not aldı.') },
          { l: 'Askeri bando gönder', ch: { p: .5, w: { fx: { appr: 3 }, m: 'Bandomuz Paşa\'nın marşını çaldı; tatbikat dans gösterisine döndü.', run: () => rel(R, 10, '') }, f: { fx: { appr: -2 }, m: 'Bando yanlış marşı çaldı. Tanklar bir metre daha yaklaştı.', run: () => rel(R, -5, '') } } }] })
    ],
    zum: [
      (G, R, i) => ({ kind: 'rival', rival: i, art: '⛰️', title: 'Emir Dağımızı İstiyor', text: `${R.leader} en yüksek dağımızı satın alıp adını "Altınkaşık Tepesi" yapmak istiyor. Peşin ödeyecek.`, opts: [
        { l: 'Sat', fx: { cash: 5, appr: -4 }, run: () => rel(R, 10, 'Dağın tepesine altın bir tabela dikildi. Halk küskün.') },
        { l: 'Kirala, adı bizde kalsın', fx: { cash: 2 }, run: () => rel(R, 4, 'Emir yazları dağda piknik yapacak; adı bizde kaldı.') },
        { l: 'Dağ satılık değil', fx: { appr: 2 }, run: () => rel(R, -8, 'Emir ilk kez "hayır" kelimesini duydu ve bir süre sessiz kaldı.') }] }),
      (G, R, i) => ({ kind: 'rival', rival: i, art: '💰', title: 'Altın Kredi', text: `${R.leader} dev bir kredi öneriyor. Faiz oranı için "küçük bir şey, aramızda" diyor.`, opts: [
        { l: 'Hepsini al', fx: { cash: 6 }, d: { in: 3, fx: { cash: -8 }, msg: 'Faiz geldi: Emir\'in "küçük" faizi bütçenin yarısıymış.', art: '🧾' }, run: () => rel(R, 6, '') },
        { l: 'Yarısını al', fx: { cash: 3 }, d: { in: 3, fx: { cash: -4 }, msg: 'Kredinin ilk taksidi ödendi. Emir teşekkür kartı gönderdi; altın varaklı.', art: '🧾' }, run: () => rel(R, 3, '') },
        { l: 'Teşekkürler, gerek yok', fx: { rep: 1 }, run: () => rel(R, -4, 'Emir kredisini başka bir ülkeye verdi; o ülke şimdi çok düşünceli.') }] }),
      (G, R, i) => R.rel >= 20
        ? ({ kind: 'rival', rival: i, art: '💍', title: 'Emir\'in Düğünü', text: `${R.leader} evleniyor ve seni davet etti. Herkes hediyesini yarıştırıyor.`, opts: [
          { l: 'Altın kaplı traktör', fx: { cash: -2, soft: 2 }, run: () => rel(R, 12, 'Emir traktörle düğün salonuna girdi. Gecenin yıldızı bizdik.') },
          { l: 'El dokuması bir halı', fx: { cash: -1, appr: 1 }, run: () => rel(R, 6, 'Halıyı tahtın önüne serdi. "Paha biçilemez" dedi; fiyatını sordu.') }] })
        : ({ kind: 'rival', rival: i, art: '🏙️', title: 'Gölge Kule', text: `${R.leader} sınırda bir kilometrelik kule dikti. Gölgesi sabahları başkentimizi kaplıyor.`, opts: [
          { l: 'Karşısına ayna kule', fx: { cash: -3, appr: 3 }, run: () => rel(R, -5, 'Güneşi geri yansıttık. Emir\'in kulesi artık gün boyu parlıyor; uyuyamıyor.') },
          { l: 'Güneş vergisi iste', ch: { p: .4, w: { fx: { cash: 4 }, m: 'Emir ödedi, hem de altınla.', run: () => rel(R, -5, '') }, f: { fx: { rep: -1 }, m: 'Emir güldü ve kuleye bir kat daha ekledi.', run: () => rel(R, -10, '') } } },
          { l: 'Gölgede serinleriz', fx: { appr: -2 }, run: () => rel(R, 4, 'Yazın gölge iyi geldi; dondurma satışları düştü.') }] })
    ],
    kar: [
      (G, R, i) => ({ kind: 'rival', rival: i, art: '🎺', title: 'Marşımızı Kopyaladılar', text: `${R.name} yeni milli marşını açıkladı. Bizimkinin aynısı; sadece bir kelime farklı: "karpuz".`, opts: [
        { l: 'Telif davası aç', fx: { cash: -1 }, ch: { p: .5, w: { fx: { rep: 2, appr: 2 }, m: 'Davayı kazandık! Marşlarını yeniden yazacaklar.', run: () => rel(R, -6, '') }, f: { fx: { rep: -1 }, m: 'Mahkeme "karpuz kelimesi yeterince özgün" dedi.', run: () => rel(R, -3, '') } } },
        { l: 'Gurur duyalım', fx: { soft: 2, appr: -1 }, run: () => rel(R, 8, 'Bıyıkoğlu teşekkür etti; şimdi bayrağımızı da beğeniyormuş.') },
        { l: 'Biz de onlarınkini kopyalayalım', fx: { appr: 2, rep: -1 }, run: () => rel(R, -4, 'İki ülke artık birbirinin marşını söylüyor. Maçlarda kafa karışıklığı.') }] }),
      (G, R, i) => ({ kind: 'rival', rival: i, art: '🍉', title: 'Karpuz Festivali', text: `${R.leader} dev karpuz festivaline davet etti. Ana yarışma: kimin bıyığı daha gür.`, opts: [
        { l: 'Katıl, yarış', ch: { p: .5, w: { fx: { appr: 3, soft: 2 }, m: 'Bıyık yarışmasını kazandın! Takma bıyık olduğunu kimse anlamadı.', run: () => rel(R, 10, '') }, f: { fx: { appr: -1 }, m: 'İkinci oldun. Bıyıkoğlu o kadar mutlu ki sana karpuz kamyonu yolladı.', run: () => rel(R, 6, '') } } },
        { l: 'Bir bakan gönder', fx: {}, run: () => rel(R, 3, 'Bakanımız karpuz yeme yarışmasında üçüncü oldu.') },
        { l: 'Gitme', fx: {}, run: () => rel(R, -6, 'Festival bizsiz geçti. Karpuz TV bunu üç gün konuştu.') }] }),
      (G, R, i) => R.rel >= 20
        ? ({ kind: 'rival', rival: i, art: '📡', title: 'Ortak Televizyon Kanalı', text: `${R.leader} ortak bir televizyon kanalı öneriyor: yarım gün bizim, yarım gün onların dizileri.`, opts: [
          { l: 'Kanalı kuralım', fx: { cash: -2, soft: 3, rep: 2 }, run: () => rel(R, 8, 'İlk ortak dizi iki ülkede de reyting rekoru kırdı.') },
          { l: 'Kendi kanalımız yeter', fx: {}, run: () => rel(R, -4, 'Bıyıkoğlu teklifini başka bir komşuya götürdü.') }] })
        : ({ kind: 'rival', rival: i, art: '📢', title: 'Karpuz TV Kampanyası', text: `Karpuz TV, ülkemizin "tamamen kartondan yapıldığını" iddia ediyor. Kanıt olarak bir maket gösterdiler.`, opts: [
          { l: 'Gerçekleri anlat', fx: { cash: -1, soft: 1, rep: 1 }, run: () => rel(R, -2, 'Belgeselimiz izlendi. Karpuz TV konuyu değiştirdi.') },
          { l: 'Kâğıt olduğumuzu gururla kabul et', fx: { appr: 3, soft: 2 }, run: () => rel(R, 6, 'Halk "Kâğıttan ama sağlam!" diye yürüdü. Bıyıkoğlu şaşkın.') },
          { l: 'Karşı propaganda', fx: { appr: 2, rep: -2 }, run: () => rel(R, -10, 'Artık iki kanal da birbirini anlatıyor. Kimse haberi izlemiyor.') }] })
    ],
    buz: [
      (G, R, i) => ({ kind: 'rival', rival: i, art: '🏒', title: 'Buz Hokeyi Diplomasisi', text: `${R.leader} milli takımlar arasında bir buz hokeyi maçı öneriyor. Bizim takımımız yok; ama paten var.`, opts: [
        { l: 'Kabul, kazanmaya oynarız', ch: { p: .4, w: { fx: { appr: 4, soft: 2 }, m: 'Kazandık! Kraliçe tek kaşını kaldırdı; büyük bir tepki sayılır.', run: () => rel(R, -2, '') }, f: { fx: { appr: -1 }, m: 'Kaybettik ama Kraliçe gülümsedi. Bilim insanları teyit etti.', run: () => rel(R, 6, '') } } },
        { l: 'Dostluk maçı, beraberlik', fx: { rep: 1 }, run: () => rel(R, 8, 'Maç 0-0 bitti. Kraliçe "makul" dedi; bu bir iltifat.') },
        { l: 'Hokey bilmeyiz', fx: {}, run: () => rel(R, -4, 'Kraliçe teklifini sessizce geri çekti. Hava biraz soğudu.') }] }),
      (G, R, i) => ({ kind: 'rival', rival: i, art: '🧊', title: 'Sürüklenen Buzdağı', text: `${R.name}'ndan kopan dev bir buzdağı kıyımıza dayandı. Üstünde bir penguen var, gitmeye niyetli değil.`, opts: [
        { l: 'Nazikçe geri gönder', fx: { cash: -2 }, run: () => rel(R, 6, 'Buzdağı römorkörle iade edildi. Penguen bizde kaldı.') },
        { l: 'Turizm merkezi yap', fx: { econ: 3 }, run: () => rel(R, -3, 'Buzdağı Kafe açıldı. Kraliçe "bizim buzumuz" diye nota verdi.') },
        { l: 'İçme suyu olarak kullan', fx: { health: 2, econ: 1 }, run: () => rel(R, -6, 'Su en temizinden. Kraliçe faturayı gönderdi.') }] }),
      (G, R, i) => R.rel >= 20
        ? ({ kind: 'rival', rival: i, art: '👑', title: 'Kraliyet Ziyareti', text: `${R.leader} ilk kez ülkemizi ziyaret ediyor. Protokol, sıcaklığın 18 dereceyi geçmemesini istiyor.`, opts: [
          { l: 'Görkemli karşılama', fx: { cash: -2, rep: 3, soft: 2 }, run: () => rel(R, 10, 'Kraliçe bir an güldü. Tarihçiler bunu kayda geçti.') },
          { l: 'Sade ama sıcak bir karşılama', fx: { appr: 2 }, run: () => rel(R, 6, 'Çay ikram ettik; Kraliçe soğumasını bekledi.') }] })
        : ({ kind: 'rival', rival: i, wx: 'snow', art: '❄️', title: 'Kar Makineleri', text: `${R.leader} sınırda dev kar makineleri çalıştırıyor. Okullar tatil, kayak satışları patladı.`, opts: [
          { l: 'Isıtıcı yardımı gönder', fx: { cash: -2 }, run: () => rel(R, 8, 'Kraliçe ısıtıcıları "gereksiz ama kibar" buldu. Makineler durdu.') },
          { l: 'Kar festivali düzenle', fx: { appr: 3, econ: 1 }, run: () => rel(R, -2, 'Halk kardan adam yarışmasında eğlendi. Kraliçe sinirli.') },
          { l: 'Protesto notası', fx: { rep: 1 }, run: () => rel(R, -6, 'Nota buz gibi bir cevapla geri döndü.') }] })
    ],
