# Meshy AI komut paketi: 3D modeller

Ada zaten 3D (Three.js). Meshy'nin GLB modelleri kâğıt dioramaya doğrudan yerleşebilir.

## Meshy ayarları (her model için)
- **Mod:** Text to 3D. Bakanlar ve başkan için istersen **Image to 3D** ile `assets/ministers/*.webp` görsellerini ver; figür birebir aynı karakter olur.
- **Sanat stili:** Cartoon ya da Low Poly (Realistic değil).
- **Topoloji / poligon:** Low poly, hedef **5.000 üçgen** (binalar ve figürler); aksesuarlarda 2.000 yeterli.
- **Doku:** Açık (renkli). PBR kapalı da olabilir; oyunda kâğıt ışığıyla yeniden aydınlatılıyor.
- **Dışa aktarma:** **GLB**. Dosya adı aşağıdaki `id` olsun (ör. `bina-eko.glb`).
- Her modelden 1–2 deneme yeter; en iyisini zip olarak yükle.

Telefonda hızlı kalması için ben her modeli küçülteceğim (Draco/meshopt sıkıştırma, doku 512 px). Hedef: model başına 150 KB altı.

## Nasıl yapıştırılır
Her bloğu olduğu gibi kopyala. Blok zaten stil + nesne + kurallar şeklinde birleşik.

## 1. Saray ve 6 bakanlık binası (en büyük etki)

### bina-saray
```text
Stylized low-poly papercraft model, folded coloured cardstock look with crisp flat faces and slightly rounded paper edges, toy-like diorama miniature, clean simple shapes. Colours: deep navy, warm gold, cream, coral, sea blue, leaf green. A small presidential palace with a central golden dome, two short towers and wide front steps. Single object, centred, standing on a flat base, no text, no letters, no logos, no real flags, no real people or real landmarks.
```

### bina-eko
```text
Stylized low-poly papercraft model, folded coloured cardstock look with crisp flat faces and slightly rounded paper edges, toy-like diorama miniature, clean simple shapes. Colours: deep navy, warm gold, cream, coral, sea blue, leaf green. A chunky treasury bank building with gold columns and a giant coin sign on the roof. Single object, centred, standing on a flat base, no text, no letters, no logos, no real flags, no real people or real landmarks.
```

### bina-sav
```text
Stylized low-poly papercraft model, folded coloured cardstock look with crisp flat faces and slightly rounded paper edges, toy-like diorama miniature, clean simple shapes. Colours: deep navy, warm gold, cream, coral, sea blue, leaf green. A small toy fortress with crenellated walls, a round tower and a tiny cannon. Single object, centred, standing on a flat base, no text, no letters, no logos, no real flags, no real people or real landmarks.
```

### bina-dis
```text
Stylized low-poly papercraft model, folded coloured cardstock look with crisp flat faces and slightly rounded paper edges, toy-like diorama miniature, clean simple shapes. Colours: deep navy, warm gold, cream, coral, sea blue, leaf green. An elegant embassy building with tall windows and three plain coloured pennant flags. Single object, centred, standing on a flat base, no text, no letters, no logos, no real flags, no real people or real landmarks.
```

### bina-egi
```text
Stylized low-poly papercraft model, folded coloured cardstock look with crisp flat faces and slightly rounded paper edges, toy-like diorama miniature, clean simple shapes. Colours: deep navy, warm gold, cream, coral, sea blue, leaf green. A cosy school building with a clock tower and a bell. Single object, centred, standing on a flat base, no text, no letters, no logos, no real flags, no real people or real landmarks.
```

### bina-sag
```text
Stylized low-poly papercraft model, folded coloured cardstock look with crisp flat faces and slightly rounded paper edges, toy-like diorama miniature, clean simple shapes. Colours: deep navy, warm gold, cream, coral, sea blue, leaf green. A friendly hospital building with a big rounded red plus sign on the front. Single object, centred, standing on a flat base, no text, no letters, no logos, no real flags, no real people or real landmarks.
```

### bina-ist
```text
Stylized low-poly papercraft model, folded coloured cardstock look with crisp flat faces and slightly rounded paper edges, toy-like diorama miniature, clean simple shapes. Colours: deep navy, warm gold, cream, coral, sea blue, leaf green. A tall thin intelligence tower with a satellite dish and a periscope on top. Single object, centred, standing on a flat base, no text, no letters, no logos, no real flags, no real people or real landmarks.
```

## 2. Anıtlar (bakanlık 5. seviyeye çıkınca dikilir)

### anit-eko
```text
Stylized low-poly papercraft model, folded coloured cardstock look with crisp flat faces and slightly rounded paper edges, toy-like diorama miniature, clean simple shapes. Colours: deep navy, warm gold, cream, coral, sea blue, leaf green. Altın Para Çeşmesi: a fountain made of stacked gold coins with water arcs. Single object, centred, standing on a flat base, no text, no letters, no logos, no real flags, no real people or real landmarks.
```

### anit-sav
```text
Stylized low-poly papercraft model, folded coloured cardstock look with crisp flat faces and slightly rounded paper edges, toy-like diorama miniature, clean simple shapes. Colours: deep navy, warm gold, cream, coral, sea blue, leaf green. Kahraman Tank Anıtı: a cute toy tank on a tall pedestal with laurel ribbons. Single object, centred, standing on a flat base, no text, no letters, no logos, no real flags, no real people or real landmarks.
```

### anit-dis
```text
Stylized low-poly papercraft model, folded coloured cardstock look with crisp flat faces and slightly rounded paper edges, toy-like diorama miniature, clean simple shapes. Colours: deep navy, warm gold, cream, coral, sea blue, leaf green. Barış Kemeri: a triumphal arch with a white dove on top. Single object, centred, standing on a flat base, no text, no letters, no logos, no real flags, no real people or real landmarks.
```

### anit-egi
```text
Stylized low-poly papercraft model, folded coloured cardstock look with crisp flat faces and slightly rounded paper edges, toy-like diorama miniature, clean simple shapes. Colours: deep navy, warm gold, cream, coral, sea blue, leaf green. Bilgi Kulesi: a tower made of stacked giant books with a lamp on top. Single object, centred, standing on a flat base, no text, no letters, no logos, no real flags, no real people or real landmarks.
```

### anit-sag
```text
Stylized low-poly papercraft model, folded coloured cardstock look with crisp flat faces and slightly rounded paper edges, toy-like diorama miniature, clean simple shapes. Colours: deep navy, warm gold, cream, coral, sea blue, leaf green. Dev Kalp Anıtı: a giant coral heart on a plinth with a stethoscope wrapped around. Single object, centred, standing on a flat base, no text, no letters, no logos, no real flags, no real people or real landmarks.
```

### anit-ist
```text
Stylized low-poly papercraft model, folded coloured cardstock look with crisp flat faces and slightly rounded paper edges, toy-like diorama miniature, clean simple shapes. Colours: deep navy, warm gold, cream, coral, sea blue, leaf green. Her Şeyi Duyan Çanak: a huge listening dish antenna on a hill-shaped base. Single object, centred, standing on a flat base, no text, no letters, no logos, no real flags, no real people or real landmarks.
```

## 3. Masa üstü figürleri (düello ve tarih kitabı)

### figur-baskan
```text
Stylized low-poly papercraft model, folded coloured cardstock look with crisp flat faces and slightly rounded paper edges, toy-like diorama miniature, clean simple shapes. Colours: deep navy, warm gold, cream, coral, sea blue, leaf green. A small cheerful president figurine in an oversized navy suit with a gold sash, waving. Single object, centred, standing on a flat base, no text, no letters, no logos, no real flags, no real people or real landmarks.
```

### figur-pel
```text
Stylized low-poly papercraft model, folded coloured cardstock look with crisp flat faces and slightly rounded paper edges, toy-like diorama miniature, clean simple shapes. Colours: deep navy, warm gold, cream, coral, sea blue, leaf green. Mareşal Fıstık Paşa: a stout marshal figurine with a huge moustache, peaked cap and too many medals. Single object, centred, standing on a flat base, no text, no letters, no logos, no real flags, no real people or real landmarks.
```

### figur-zum
```text
Stylized low-poly papercraft model, folded coloured cardstock look with crisp flat faces and slightly rounded paper edges, toy-like diorama miniature, clean simple shapes. Colours: deep navy, warm gold, cream, coral, sea blue, leaf green. Emir Altınkaşık III: a smug rich ruler figurine in a green robe holding a golden spoon. Single object, centred, standing on a flat base, no text, no letters, no logos, no real flags, no real people or real landmarks.
```

### figur-kar
```text
Stylized low-poly papercraft model, folded coloured cardstock look with crisp flat faces and slightly rounded paper edges, toy-like diorama miniature, clean simple shapes. Colours: deep navy, warm gold, cream, coral, sea blue, leaf green. Başbakan Bıyıkoğlu: a prime minister figurine with a curly moustache holding a megaphone, watermelon-green tie. Single object, centred, standing on a flat base, no text, no letters, no logos, no real flags, no real people or real landmarks.
```

### figur-buz
```text
Stylized low-poly papercraft model, folded coloured cardstock look with crisp flat faces and slightly rounded paper edges, toy-like diorama miniature, clean simple shapes. Colours: deep navy, warm gold, cream, coral, sea blue, leaf green. Kraliçe Nevale Soğuk: a tall calm queen figurine in an icy blue gown with a small snowflake crown. Single object, centred, standing on a flat base, no text, no letters, no logos, no real flags, no real people or real landmarks.
```

## 4. Sahne aksesuarları (sonuç sahneleri için)

### aks-tank
```text
Stylized low-poly papercraft model, folded coloured cardstock look with crisp flat faces and slightly rounded paper edges, toy-like diorama miniature, clean simple shapes. Colours: deep navy, warm gold, cream, coral, sea blue, leaf green. A tiny cute toy tank, rounded and friendly. Single object, centred, standing on a flat base, no text, no letters, no logos, no real flags, no real people or real landmarks.
```

### aks-tekne
```text
Stylized low-poly papercraft model, folded coloured cardstock look with crisp flat faces and slightly rounded paper edges, toy-like diorama miniature, clean simple shapes. Colours: deep navy, warm gold, cream, coral, sea blue, leaf green. A small fishing boat with a triangular sail. Single object, centred, standing on a flat base, no text, no letters, no logos, no real flags, no real people or real landmarks.
```

### aks-vinç
```text
Stylized low-poly papercraft model, folded coloured cardstock look with crisp flat faces and slightly rounded paper edges, toy-like diorama miniature, clean simple shapes. Colours: deep navy, warm gold, cream, coral, sea blue, leaf green. A small yellow construction crane with a hanging hook. Single object, centred, standing on a flat base, no text, no letters, no logos, no real flags, no real people or real landmarks.
```

### aks-deve
```text
Stylized low-poly papercraft model, folded coloured cardstock look with crisp flat faces and slightly rounded paper edges, toy-like diorama miniature, clean simple shapes. Colours: deep navy, warm gold, cream, coral, sea blue, leaf green. A cute standing camel with one hump and a coloured saddle blanket. Single object, centred, standing on a flat base, no text, no letters, no logos, no real flags, no real people or real landmarks.
```

### aks-fener
```text
Stylized low-poly papercraft model, folded coloured cardstock look with crisp flat faces and slightly rounded paper edges, toy-like diorama miniature, clean simple shapes. Colours: deep navy, warm gold, cream, coral, sea blue, leaf green. A striped red and white lighthouse on rocks. Single object, centred, standing on a flat base, no text, no letters, no logos, no real flags, no real people or real landmarks.
```

## Öncelik
1. **Saray + 6 bina:** her turda ekranda, en büyük fark bunlarda.
2. **Anıtlar:** ödül anı daha görkemli olur.
3. **Figürler:** düello ve tarih kitabı.
4. **Aksesuarlar:** sonuç sahnelerini zenginleştirir.

Not: Meshy çıktılarının ticari kullanım şartları ücretsiz ve ücretli planlarda farklı; mağaza sürümünden önce kontrol edilmeli.