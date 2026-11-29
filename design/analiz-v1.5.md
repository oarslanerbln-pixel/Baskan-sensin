# Başkan Sensin: v1.5 çok perspektifli analiz

F0 oynanabilir prototipin (Kâğıt Kesik görsel dili, portreler, seçim haritası dahil) beş açıdan değerlendirmesi. Her bulgu için **v1.5'te yapıldı** ✅ ya da **sonraki sürüme** ⏭ notu var.

## 1. Oyun tasarımı (çekirdek döngü)
| Bulgu | Etki | Durum |
|---|---|---|
| Kararlar "kör": seçeneğin neyi etkileyeceği görünmüyor, oyuncu rastgele seçiyor gibi hissediyor | Anlamlı seçim yok | ✅ Seçenek ipucu simgeleri (yön var, rakam yok; 🎲 şans, ⏳ gecikme, 🍵 bakan) |
| Dönem içinde kısa vadeli hedef yok; 6 tur boyunca tek amaç "seçimi kazan" | Orta tur boşluğu | ✅ Dönem hedefi (5 tip, tohumdan seçilir, tutarsa halk +4) |
| Seçim sürprizi fazla: oyuncu nerede durduğunu bilmiyor | Kayıp "haksız" hissettiriyor | ✅ Anket (istihbarata göre daralan ± hata payı) |
| Rakip ilişkileri kalıcı sonuç doğurmuyor | Diplomasi tek tur hissi | ⏭ İlişki eşiklerinde ittifak / ambargo olayları |
| Bakan kişilikleri yalnızca istek miktarını değiştiriyor | Karakterler sığ | ⏭ Bakan kişiye özel olay zincirleri |

## 2. İşlevsellik ve arayüz
| Bulgu | Durum |
|---|---|
| Sayfa yenilenince / sekme kapanınca oyun kayboluyordu (mobilde çok sık olur) | ✅ Kaldığın yerden devam: tohum + hamle günlüğü saklanır, deterministik yeniden oynatma ile birebir geri gelir (testle doğrulandı) |
| Başparmak bölgesi: tüm aksiyonlar alt yarıda | Korundu ✓ |
| Seçenek butonları 48px+ | ✓ |
| Dokunsal geri bildirim yoktu | ✅ Titreşim (Android): mühür, jeton, darbe, seçim |
| Ayarlar yok (ses seviyesi, metin boyutu, hareket azaltma anahtarı) | ⏭ Ayarlar paneli |

## 3. Davranış psikolojisi
| İlke | Uygulama | Durum |
|---|---|---|
| **Bilişsel yük / kademeli öğretim** | İlk oyunda her aşamada bir kez çıkan yapışkan not | ✅ |
| **Zeigarnik etkisi** (yarım iş akılda kalır) | Dönem hedefi ilerleme yüzdesi HUD'da | ✅ |
| **Hedef gradyanı** (hedefe yaklaştıkça motivasyon artar) | "Sonraki yeteneğe X puan" çubuğu | ✅ |
| **Kıl payı etkisi** (near-miss tekrar oynatır) | "Kıl payı! 1.3 puan daha yetecekti" + tek dokunuşla aynı ülkeyi tekrar dene | ✅ |
| **Zirve-son kuralı** (deneyim en yoğun an ve sonla hatırlanır) | Seçim haritası finali, tarih kitabı, lakap | ✓ (F0.6) |
| **Kayıptan kaçınma** | Anket ± ile seçim riski önceden hissedilir | ✅ |
| **Özerklik** | Tohum, yetenek seçimi, Günün Ülkesi | ✓ |
| **Etik sınır** | Karanlık desen yok: zorunlu bildirim, süre baskısı, para tuzağı yok | Korunacak |

## 4. Görsel ve hareket
| Bulgu | Durum |
|---|---|
| Olay kartları yalnızca emoji ile; anlatı zayıf | ✅ Flow kâğıt diorama şeritleri (3 kart, diğerleri geldikçe) |
| İlk izlenim (açılış ekranı) metin ağırlıklı | ✅ Kahraman görseli |
| Rehber notu karşılama bildirimiyle çakışıyordu | ✅ Düzeltildi |
| Kartların çoğunda illüstrasyon yok | ⏭ `design/flow-olay-kartlari.md` komutlarıyla tamamla |
| Rakip ifadeleri (kibirli / öfkeli) | ⏭ Flow ile üretilecek |

## 5. Erişilebilirlik ve performans
| Bulgu | Durum |
|---|---|
| `prefers-reduced-motion` destekli | ✓ |
| Renk tek başına anlam taşımıyor (ipuçlarında ▲▼ + simge) | ✅ |
| Tek dosya ~465 KB (görseller gömülü) | İzleniyor; 1 MB'ı geçerse görseller ayrı dosyaya |
| Gölge haritası mobilde 1024 | ✓ |

## Sonraki sürüm adayları (v1.6+)
1. Ayarlar paneli (ses, metin boyutu, hareket)
2. Rakip ilişki eşiği olayları (ittifak, ambargo, sınır krizi)
3. Bakan olay zincirleri ve "kabine değişikliği" kartı
4. Kalan 22 olay kartı görseli + rakip ifadeleri
5. Paylaşılabilir tarih kitabı görseli (PNG kart)
6. Günün Ülkesi skor tablosu (sunucu tarafında yeniden oynatma doğrulaması)
