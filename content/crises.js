// Başkan Sensin — "SON DAKİKA" crisis deck. Tension builds every turn; when it boils over one eligible crisis appears.
// Entry: { id, when: G => bool, make: G => card }. Helpers in scope: pick, clamp, replaceMin, MINN, G.rng.
    { id: 'skandal', when: G => true, make: G => { const k = pick(G.rng, ['eko', 'dis', 'egi', 'sag']), M = G.min[k], how = pick(G.rng, ['adına kayıtlı 40 metrelik bir yatla', 'yeğenine verilen ihalenin ses kaydıyla', 'bakanlık bütçesiyle aldığı altın kaplı bir masayla']);
      return { kind: 'crisis', who: k, art: '📸', title: `Skandal: ${M.name}`, text: `${MINN[k]} Bakanı ${M.name}, ${how} manşetlerde. Muhalefet istifa istiyor, gazeteciler kapıda.`, opts: [
        { l: 'Görevden al', fx: { appr: 3, rep: 1 }, loyAll: -5, run: G => { replaceMin(G, k); return `${M.name} gitti. Kabine tedirgin ama halk memnun.`; } },
        { l: 'Arkasında dur', fx: { appr: -3 }, loy: { [k]: 15 }, d: { in: 2, p: .45, fx: { appr: -6, stab: -3 }, msg: `${M.name} skandalının ikinci kaydı çıktı. Bu sefer şarkı da söylüyor.`, art: '🎙️' } },
        { l: 'Haberi örtbas et', fx: { cash: -2 }, ch: { p: G => clamp(.3 + G.v.intel / 150, .3, .8), w: { fx: {}, m: 'Haber ertesi gün unutuldu. Gazeteler kedi videosuna döndü.' }, f: { fx: { appr: -7, stab: -3, rep: -2 }, m: 'Örtbas da ortaya çıktı. Şimdi iki skandal var.' } } }] }; } },
    { id: 'darbesoylenti', when: G => ['sav', 'ist'].some(k => G.min[k].loy < 55), make: G => { const k = ['sav', 'ist'].sort((a, b) => G.min[a].loy - G.min[b].loy)[0], M = G.min[k];
      return { kind: 'crisis', who: k, art: '🪖', title: 'Darbe Söylentisi', text: `Kulislerde ${M.name} (${MINN[k]}) etrafında gizli toplantılar yapıldığı konuşuluyor. Tank paletlerinde yeni boya var.`, opts: [
        { l: 'Komuta kademesini değiştir', fx: { mil: -5, rep: -2, stab: 2 }, run: G => { replaceMin(G, k); return `${M.name} emekliye ayrıldı. Yerine gelen bakan çok heyecanlı.`; } },
        { l: 'Maaşlara zam yap', fx: { cash: -3 }, loy: { [k]: 22 } },
        { l: 'Söylentiye kulak asma', fx: { appr: 1 }, loy: { [k]: -12 }, d: { in: 2, p: .5, fx: { stab: -5, unrest: 4 }, msg: `${M.name}'in ordu karargâhında "rutin" bir tatbikat yaptığı ortaya çıktı. Pek rutin değildi.`, art: '🚨' } }] }; } },
    { id: 'sinirolay', when: G => G.rivals.some(r => r.rel < 0), make: G => { const i = G.rivals.reduce((b, r, j) => r.rel < G.rivals[b].rel ? j : b, 0), R = G.rivals[i];
      return { kind: 'crisis', rival: i, art: '🐐', title: `Sınırda Olay: ${R.name}`, text: `${R.name} askerleri bir keçiyi kovalarken sınırı 300 metre geçti. Keçi bizim tarafta otlamaya devam ediyor.`, opts: [
        { l: 'Resmi protesto notası', fx: { rep: 1 }, run: () => { R.rel = clamp(R.rel - 5, -100, 100); return `${R.leader} notayı aldı, keçiyi istedi.`; } },
        { l: 'Sınıra birlik gönder', fx: { hard: -1, mil: 2, appr: 2, rep: -2 }, run: () => { R.rel = clamp(R.rel - 15, -100, 100); return 'İki ordu keçinin iki yanında nöbet tutuyor. Keçi memnun.'; } },
        { l: 'Keçiyi hediyeyle iade et', fx: { cash: -1, appr: -1 }, run: () => { R.rel = clamp(R.rel + 12, -100, 100); return `Keçi kurdeleyle iade edildi. ${R.leader} duygulandı.`; } }] }; } },
    { id: 'protesto', when: G => G.v.unrest > 38 || G.appr < 45, make: G => ({ kind: 'crisis', art: '📣', title: 'Meydanlar Doldu', text: 'Binlerce kişi meydanda. Pankartlarda "Hesap ver!" ve "Simit fiyatı ne olacak?" yazıyor.', opts: [
        { l: 'Meydana çık, konuş', fx: { cash: -1 }, ch: { p: G => clamp(G.appr / 90, .25, .85), w: { fx: { appr: 4, unrest: -8 }, m: 'Konuşman alkışlandı. Biri simit bile uzattı.' }, f: { fx: { appr: -4, unrest: 3 }, m: 'Mikrofon çalışmadı. Yuhalandın, sessizce.' } } },
        { l: 'Polis dağıtsın', fx: { unrest: -10, rep: -3 }, d: { in: 2, fx: { appr: -5 }, msg: 'Meydandaki görüntüler dünya basınında. Halk kırgın.', art: '📺' } },
        { l: 'Ücretsiz konser düzenle', fx: { cash: -2, unrest: -4, appr: 2 } }] }) },
    { id: 'borsa', when: G => G.t > 3, make: G => ({ kind: 'crisis', art: '📉', title: 'Borsa Çöktü', text: 'Borsa bir günde %18 düştü. Sebep belirsiz; bir analist "kahin ahtapot öyle dedi" diyor.', opts: [
        { l: 'Bankaları kurtar', fx: { cash: -3, econ: 4 } },
        { l: 'Bırak düşsün', fx: { econ: -6, cash: 1 }, d: { in: 3, fx: { econ: 4 }, msg: 'Piyasa kendini toparladı. Ahtapot yeni tahminini açıkladı.', art: '🐙' } },
        { l: 'Yabancı spekülatörleri suçla', fx: { appr: 2, rep: -3, econ: -2 } }] }) },
    { id: 'sizinti', when: G => G.t > 4, make: G => ({ kind: 'crisis', art: '🗂️', title: 'Gizli Belgeler Sızdı', text: 'Başkanlığın gizli planları internete düştü. En çok konuşulan madde: "Pazartesi tatil planı".', opts: [
        { l: 'Yalanla', ch: { p: .5, w: { fx: { appr: 1 }, m: 'Halk inandı. Belgelerin "taslak" olduğu kabul edildi.' }, f: { fx: { appr: -5, rep: -2 }, m: 'Belgelerin altında senin imzan çıktı.' } } },
        { l: 'Açıkça kabul et', fx: { appr: -2, rep: 3, stab: 1 } },
        { l: 'Rakip ülke hakkında karşı sızıntı', fx: { intel: -5, appr: 2 }, run: G => { const R = G.rivals.reduce((a, r) => r.rel < a.rel ? r : a, G.rivals[0]); R.rel = clamp(R.rel - 12, -100, 100); return `${R.name} hakkındaki belgeler gündemi değiştirdi. ${R.leader} çok kızgın.`; } }] }) },
