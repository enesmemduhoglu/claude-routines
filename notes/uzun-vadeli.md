# Uzun Vadeli Planlar — altın · gümüş · dolar

Bu dosyayı `gunluk-ekonomi` rutinini çalıştıran ajan tutar. Kurallar: [`skills/gunluk-ekonomi/uzun-vade.md`](../skills/gunluk-ekonomi/uzun-vade.md). Bültenin "🧭 Alınır mı?" bölümü buradaki görüşlerden gelir.

> **Bu dosya yatırım tavsiyesi değildir.** 1–3 yıllık vade ve TL birikimci bakışıyla yapılmış genel bir piyasa değerlendirmesidir. Kimsenin kişisel mali durumunu bilmez.

**Çerçeve:** 1–3 yıl · TL birikimci · kıyas ölçütü: net TL mevduat
**Son tam gözden geçirme:** 6 Aralık 2026 (ilk kurulum)

### Varsayımlar (her Cumartesi güncellenir)

| Değişken | Değer | Kaynak / not |
|---|---|---|
| Net TL mevduat, ileriye dönük 12 ay | **~%35** | 3 aya kadar vadeli yeni TL mevduatın ağırlıklı ortalaması %41,97 (TCMB, 13 Kasım haftası). Stopaj %17,5, aylık yenileme ve beklenen faiz indirimleri dahil tahmin. |
| Net TL mevduat, son 12 ayın fiilî getirisi | ~%42 | Brüt oranlar yıl başında ~%46, yıl içinde düştü. Yaklaşık değer. |
| TÜFE, yıllık | %30,08 | TÜİK, Kasım 2026 |
| TÜFE, 12 ay sonrası beklenti | %24,04 | TCMB Piyasa Katılımcıları Anketi, Kasım 2026 |
| Dolar/TL, 12 ay sonrası beklenti | 60,77 | Aynı anket (bugünden ~%19 yukarı) |
| TCMB politika faizi | %36 | Aralık beklentisi %35, sonraki toplantılar %34,3 / %33,4. Reel politika faizi (faiz − 12 ay sonrası beklenti) ≈ +12 puan. |
| Fed politika faizi | %3,75–4,00 | 9 Aralık'ta +25 bp bekleniyor, Ocak için de artırım fiyatlanıyor. ABD 10 yıllık ~%5,0. |

Script komutu: `python3 scripts/uzun_vade.py --mevduat 35 --tufe 30.08 --beklenen-tufe 24.04 --gecmis-mevduat 42`

### Özet (bülten bu tablodan beslenir)

| Varlık | Görüş | Ne zamandan beri | O günkü fiyat (4 Ara kapanışı) |
|---|---|---|---|
| Altın (gram) | **Kademeli al** | 6 Ara 2026 | gram ₺6.218 · ons $3.795 |
| Gümüş (gram) | **Bekle** | 6 Ara 2026 | gram ₺75,95 · ons $46,35 |
| Dolar | **Alma** | 6 Ara 2026 | 50,96 |

---

## Altın (gram altın, TL)

**Görüş: Kademeli al** — 6 Aralık 2026'dan beri (gram ₺6.218, ons $3.795)

**Tez**
1. Ons, Ocak 2026 zirvesinin (~$5.600) yaklaşık %32 altında: 52 haftalık aralığın alt %15'inde, 200 günlük ortalamanın %14 altında. Düşüşün ana nedeni Fed'in Eylül'de başlayan artırım döngüsü, yükselen reel faizler (ABD 10 yıllık ~%5) ve güçlü dolar. Neden döngüsel, yapısal talep bozulmadı.
2. Merkez bankaları 2026'nın ilk 9 ayında 675 ton aldı (geçen yılın %6 üzerinde). 3. çeyrekte altın ETF'lerine rekor ~$31 milyar giriş oldu. Fiyat düşerken fiziki ve kurumsal talep sürüyor.
3. Piyasa artırım döngüsünün 2027'nin ilk yarısında bitmesini bekliyor. Altın tarihsel olarak döngü sonuna doğru dip yapma eğiliminde, ama dibin zamanı belirsiz. Bu yüzden tek seferde değil, aylara yayılmış parçalarla birikim.
4. Jeopolitik risk (İran savaşı, Hürmüz) sigorta işlevini canlı tutuyor. TL bazında kur artışı da gram fiyatını taşıyor.

**Mevduata karşı:** 1 yıl sonra mevduatı (~%35 net) geçmek için gram ≥ **₺8.368** olmalı. Anketteki 12 ay sonrası kur (60,77) gerçekleşirse bu, ons ≈ **$4.280** demek (bugünden ~%13 yukarı). Kurumların 2027 tahminleri bunun üzerinde (WisdomTree 2027 3. çeyrek ~$4.800, CIBC 2027 ~$5.200), ama 2026'da tahminler tutmadı. 1 yıl için olasılık dengeli, 2–3 yıl için daha olumlu. Son 12 ayda gram altın mevduatın ~%25 gerisinde kaldı; bu görüş bunun tersine dönmesine dayanıyor.

**Alım bölgesi:** ons $3.450–3.900 (bugünkü kurla gram ≈ ₺5.650–6.400). Ons $4.300'ün üzerine hızla çıkarsa yeni parça için geri çekilme beklenir.

**Görüşü değiştirir**
- ↓ **Bekle**: Fed'in 2027 projeksiyonlarının medyanı 2 veya daha fazla ek artırım gösterirse **ve** ABD 10 yıllık %5,5'i aşarsa; ya da ons $3.400 altında aylık kapanış yaparsa (Ağustos 2025 seviyelerinin altı, trend bozulur).
- ↓ **Düşüşte al**: Fed döngüsü bitmeden ons $4.300'ün üzerine çıkarsa (fiyat tezin önüne geçmiş olur).

**İzlenecekler:** FOMC kararları ve projeksiyonları (9 Aralık, 27 Ocak), ABD 10 yıllık ve reel faiz, dolar endeksi (~105, 21 ayın zirvesi), merkez bankası alımları (WGC), altın ETF akımları, Hürmüz.

---

## Gümüş (gram gümüş, TL)

**Görüş: Bekle** — 6 Aralık 2026'dan beri (gram ₺75,95, ons $46,35)

**Tez**
1. Ocak 2026'daki ~$121'lik aşırı zirvenin ardından %60 düştü ve 52 haftalık dibine yakın (dip $40,05). Ucuzlamış görünüyor ama yıllık oynaklığı %70, altının (%29) yaklaşık 2,5 katı.
2. Sanayi talebi zayıf: güneş panelinde gümüş kullanımı azalıyor (tasarruf, ikame), sanayi talebi 2026'da ~%3 düşüyor. Metals Focus 2027'de arz fazlası bekliyor. Fiyat tezi artık arz açığına değil, yatırımcı alımına dayanıyor.
3. Altın/gümüş oranı 82 (2000'den beri aylık serinin %82'lik diliminde): gümüş altına göre ucuz. Altın toparlanırsa gümüş daha çok kazanabilir, ama aynı kaldıraç düşüşte de çalışır.
4. Bu risk/getiri profili, ~%35 net getiri veren mevduata karşı şu an beklemeyi destekliyor.

**Mevduata karşı:** 1 yıl sonra mevduatı geçmek için gram ≥ **₺102** olmalı (60,77 kurla ons ≈ $52, bugünden ~%13 yukarı). Mümkün ama yolu çok dalgalı. Son 12 ayda mevduatın ~%31 gerisinde.

**Alım bölgesi:** yok (görüş Bekle).

**Görüşü değiştirir**
- ↑ **Düşüşte al**: altın görüşü "Kademeli al"dayken altın/gümüş oranı 90'ın üzerine çıkarsa (gümüş altına göre çok ucuzlar).
- ↑ **Kademeli al**: altın/gümüş oranı 75'in altına inerse (gümüş toparlanmaya liderlik ediyor) **ve** küresel imalat PMI 50'nin üzerine çıkarsa.
- ↓ **Alma**: ons $38 altında aylık kapanış (52 haftalık dip kırılır) **ve** küresel imalat PMI 48'in altında.

**İzlenecekler:** altın/gümüş oranı, küresel ve Çin imalat PMI'ları, güneş paneli kurulumları, gümüş ETF akımları, altın görüşü.

---

## Dolar (dolar/TL)

**Görüş: Alma** — 6 Aralık 2026'dan beri (50,96)

**Tez**
1. Taşıma getirisi TL'den yana: net mevduat ~%35, piyasanın 12 ay sonrası kur beklentisi 60,77 (~%19 artış). Doların mevduatı geçmesi için 1 yılda %35 değer kazanması (≥ **68,80**) gerekiyor, bu bir kur şoku senaryosu.
2. TCMB'nin reel faizi pozitif ve geniş: politika faizi %36, 12 ay sonrası enflasyon beklentisi %24, fark ~+12 puan. İndirimlerin kademeli olması bekleniyor (%35 → %33,4).
3. Son 12 ayda dolar/TL %20 arttı, mevduat ~%42 verdi. Dolar mevduatın ~%15 gerisinde kaldı ve TÜFE'ye göre reel olarak %8 kaybettirdi. Kontrollü reel TL değerlenmesi politikası sürüyor.
4. Risk: Türkiye'de kur şokları ani gelir (2018, 2021). Dolar, getiri için değil kriz sigortası olarak anlam taşıyabilir. Bu plan getiri kıyasına bakar.

**Mevduata karşı:** gereken seviye 68,80 (1 yıl). Konsensüs kur 60,77 gerçekleşirse mevduat ~%13 önde kalır.

**Görüşü değiştirir**
- ↑ **Bekle**: reel politika faizi (politika faizi − 12 ay sonrası enflasyon beklentisi) +5 puanın altına inerse; ya da dolar/TL bir ay içinde %5'ten fazla artarsa (kontrollü değer kaybı bozulur).
- ↑ **Kademeli al**: para politikasında ani gevşeme ya da TCMB bağımsızlığına dair ciddi kaygı, TCMB rezervlerinde bir ayda 20 milyar doları aşan düşüş ya da Türkiye 5 yıllık CDS'inin 400 baz puanı aşması.

**İzlenecekler:** TCMB PPK (10 Aralık), Piyasa Katılımcıları Anketi (aylık), TCMB rezervleri (haftalık), TL mevduat faizleri (haftalık), TÜFE (her ayın 3'ü), CDS, politik gündem.

---

## Karne

Her ayın ilk Cumartesi'si güncellenir. İlk değerlendirme: **2 Ocak 2027**.

| Tarih | Varlık | Görüş | Fiyat | Gerekçe (kısa) | O günden beri: TL getiri / mevduat |
|---|---|---|---|---|---|
| 2026-12-06 | Altın | Kademeli al (ilk) | gram ₺6.218 | Döngüsel düşüş, yapısal talep sağlam | — |
| 2026-12-06 | Gümüş | Bekle (ilk) | gram ₺75,95 | Oynaklık çok yüksek, sanayi talebi zayıf | — |
| 2026-12-06 | Dolar | Alma (ilk) | 50,96 | Taşıma getirisi TL'den yana | — |

## Değişiklik günlüğü

Yeni kayıtlar en üste. Kısa: tarih, ne değişti, neden.

- **2026-12-06** — İlk kurulum (inceleme oturumu). Altın Kademeli al, gümüş Bekle, dolar Alma.
