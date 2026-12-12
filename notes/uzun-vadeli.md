# Uzun Vadeli Planlar — altın · gümüş · dolar

Bu dosyayı `gunluk-ekonomi` rutinini çalıştıran ajan tutar. Kurallar: [`skills/gunluk-ekonomi/uzun-vade.md`](../skills/gunluk-ekonomi/uzun-vade.md). Bültenin "🧭 Alınır mı?" bölümü buradaki görüşlerden gelir.

> **Bu dosya yatırım tavsiyesi değildir.** 1–3 yıllık vade ve TL birikimci bakışıyla yapılmış genel bir piyasa değerlendirmesidir. Kimsenin kişisel mali durumunu bilmez.

**Çerçeve:** 1–3 yıl · TL birikimci · kıyas ölçütü: net TL mevduat
**Son tam gözden geçirme:** 12 Aralık 2026

### Varsayımlar (her Cumartesi güncellenir)

| Değişken | Değer | Kaynak / not |
|---|---|---|
| Net TL mevduat, ileriye dönük 12 ay | **~%35** | Yeni TL mevduatın ağırlıklı ortalaması %41,62 (20 Kasım haftası, 1 aya kadar vadede %41,45; Ekotürk/TCMB). BMD'ye göre 27 Kasım haftasında %42,35'e yükseldi. 4 Aralık haftası verisi bulunamadı. Stopaj %17,5, aylık yenileme ve beklenen faiz indirimleri dahil tahmin; TCMB 10 Aralık'ta faizi sabit tuttuğu için değişmedi (12 Ara gözden geçirmesi). |
| Net TL mevduat, son 12 ayın fiilî getirisi | ~%42 | Brüt oranlar yıl başında ~%46, yıl içinde düştü. Yaklaşık değer. |
| TÜFE, yıllık | %30,08 | TÜİK, Kasım 2026 |
| TÜFE, 12 ay sonrası beklenti | %24,04 | TCMB Piyasa Katılımcıları Anketi, Kasım 2026 |
| Dolar/TL, 12 ay sonrası beklenti | 60,77 | Aynı anket (bugünden ~%19 yukarı) |
| TCMB politika faizi | %36 | 10 Aralık'ta sabit tutuldu (koridor %34,5–39). Sonraki PPK 21 Ocak 2027; bazı kurumlar o toplantıda da sabit bekliyor. Reel politika faizi (faiz − 12 ay sonrası beklenti) ≈ +12 puan. |
| Fed politika faizi | %4,00–4,25 | 9 Aralık'ta oy birliğiyle +25 bp. Projeksiyon medyanı 2027 sonu %4,6 (iki artırım daha). ABD 10 yıllık %4,88 (11 Ara kapanışı). |

Script komutu: `python3 scripts/uzun_vade.py --mevduat 35 --tufe 30.08 --beklenen-tufe 24.04 --gecmis-mevduat 42`

### Özet (bülten bu tablodan beslenir)

| Varlık | Görüş | Ne zamandan beri | O günkü fiyat (4 Ara kapanışı) |
|---|---|---|---|
| Altın (gram) | **Kademeli al** | 6 Ara 2026 | gram ₺6.218 · ons $3.795 |
| Gümüş (gram) | **Bekle** | 6 Ara 2026 | gram ₺75,95 · ons $46,35 |
| Dolar | **Bekle** | 12 Ara 2026 | 51,15 (11 Ara kapanışı) |

---

## Altın (gram altın, TL)

**Görüş: Kademeli al** — 6 Aralık 2026'dan beri (gram ₺6.218, ons $3.795)

**Tez**
1. Ons, Ocak 2026 zirvesinin (~$5.600) yaklaşık %32 altında: 52 haftalık aralığın alt %15'inde, 200 günlük ortalamanın %14 altında. Düşüşün ana nedeni Fed'in Eylül'de başlayan artırım döngüsü, yükselen reel faizler (ABD 10 yıllık ~%5) ve güçlü dolar. Neden döngüsel, yapısal talep bozulmadı.
2. Merkez bankaları 2026'nın ilk 9 ayında 675 ton aldı (geçen yılın %6 üzerinde). 3. çeyrekte altın ETF'lerine rekor ~$31 milyar giriş oldu. Fiyat düşerken fiziki ve kurumsal talep sürüyor.
3. Piyasa artırım döngüsünün 2027'nin ilk yarısında bitmesini bekliyor. Altın tarihsel olarak döngü sonuna doğru dip yapma eğiliminde, ama dibin zamanı belirsiz. Bu yüzden tek seferde değil, aylara yayılmış parçalarla birikim.
4. Jeopolitik risk (İran savaşı, Hürmüz) sigorta işlevini canlı tutuyor. TL bazında kur artışı da gram fiyatını taşıyor.

**Mevduata karşı:** 1 yıl sonra mevduatı (~%35 net) geçmek için gram ≥ **₺8.312** olmalı (12 Ara hesabı; 6 Ara'da ₺8.368). Anketteki 12 ay sonrası kur (60,77) gerçekleşirse bu, ons ≈ **$4.280** demek (bugünden ~%13 yukarı). Kurumların 2027 tahminleri bunun üzerinde (WisdomTree 2027 3. çeyrek ~$4.800, CIBC 2027 ~$5.200), ama 2026'da tahminler tutmadı. 1 yıl için olasılık dengeli, 2–3 yıl için daha olumlu. Son 12 ayda gram altın mevduatın ~%25 gerisinde kaldı; bu görüş bunun tersine dönmesine dayanıyor.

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

**Mevduata karşı:** 1 yıl sonra mevduatı geçmek için gram ≥ **₺97** olmalı (12 Ara hesabı; 6 Ara'da ₺102) (60,77 kurla ons ≈ $52, bugünden ~%13 yukarı). Mümkün ama yolu çok dalgalı. Son 12 ayda mevduatın ~%31 gerisinde.

**Alım bölgesi:** yok (görüş Bekle).

**Görüşü değiştirir**
- ↑ **Düşüşte al**: altın görüşü "Kademeli al"dayken altın/gümüş oranı 90'ın üzerine çıkarsa (gümüş altına göre çok ucuzlar).
- ↑ **Kademeli al**: altın/gümüş oranı 75'in altına inerse (gümüş toparlanmaya liderlik ediyor) **ve** küresel imalat PMI 50'nin üzerine çıkarsa.
- ↓ **Alma**: ons $38 altında aylık kapanış (52 haftalık dip kırılır) **ve** küresel imalat PMI 48'in altında.

**İzlenecekler:** altın/gümüş oranı, küresel ve Çin imalat PMI'ları, güneş paneli kurulumları, gümüş ETF akımları, altın görüşü.

---

## Dolar (dolar/TL)

**Görüş: Bekle** — 12 Aralık 2026'dan beri (51,15). Önceki: Alma (6–12 Aralık).

**Tez**
1. Taşıma getirisi hâlâ TL'den yana: net mevduat ~%35, piyasanın 12 ay sonrası kur beklentisi 60,77 (~%19 artış). Doların mevduatı geçmesi için 1 yılda %35 değer kazanması (≥ **69,06**) gerekiyor, bu bir kur şoku senaryosu.
2. TCMB'nin reel faizi pozitif ve geniş: politika faizi %36 (10 Aralık'ta sabit), 12 ay sonrası enflasyon beklentisi %24, fark ~+12 puan. Kur kontrollü: son 1 ayda %1,9 arttı.
3. **Değişikliğin nedeni — rezerv kaybı:** 16 Eylül'deki fon krizinden bu yana TCMB'nin net döviz satışı basın hesaplarına göre ~41 milyar dolar. Brüt rezervler 6 Kasım haftasındaki 161,1 milyar dolardan 4 Aralık haftasında 140,2 milyar dolara indi (4 haftada −20,8 milyar $), bu planın "Kademeli al" koşulunu (bir ayda 20 milyar $ üstü düşüş) teknik olarak karşıladı. Ancak düşüşün büyük kısmı altın kaleminde (altın fiyatındaki düşüş dahil), döviz rezervleri aynı dönemde ~2,6 milyar $ azaldı; son hafta rezervler 3,6 milyar $ arttı ve swap hariç net rezerv yeniden pozitife döndü (~0,26 milyar $). Bu yüzden görüş "Kademeli al"a değil, bir kademe yukarı "Bekle"ye çekildi: kur şoku olasılığı arttı ama taşıma getirisi hâlâ baskın.
4. Risk: Türkiye'de kur şokları ani gelir (2018, 2021). Dolar, getiri için değil kriz sigortası olarak anlam taşıyabilir. Bu plan getiri kıyasına bakar.

**Mevduata karşı:** gereken seviye 69,06 (1 yıl). Konsensüs kur 60,77 gerçekleşirse mevduat ~%12 önde kalır. Son 12 ayda dolar mevduatın ~%15 gerisinde, reel olarak %8 kayıpta.

**Alım bölgesi:** yok (görüş Bekle).

**Görüşü değiştirir**
- ↓ **Alma**: swap hariç net rezerv 4 hafta üst üste pozitif kalır **ve** brüt rezervler 4 Aralık seviyesinin (140,2 milyar $) üzerinde seyrederken reel politika faizi +8 puanın üzerinde kalırsa (en erken 9 Ocak 2027 gözden geçirmesi).
- ↑ **Kademeli al**: 4 Aralık sonrası herhangi 4 haftalık dönemde brüt rezervlerde 15 milyar $'ı aşan yeni düşüş; ya da swap hariç net rezervin 2 hafta üst üste negatife dönmesi; ya da reel politika faizinin +5 puanın altına inmesi; ya da dolar/TL'nin bir ay içinde %5'ten fazla artması; ya da Türkiye 5 yıllık CDS'inin 400 baz puanı aşması.

**İzlenecekler:** TCMB rezervleri ve swap hariç net rezerv (her perşembe), TCMB döviz satışları, PPK özeti (17 Aralık) ve PPK (21 Ocak), Piyasa Katılımcıları Anketi, TL mevduat faizleri, TÜFE (her ayın 3'ü), CDS, politik gündem.

---

## Karne

Her ayın ilk Cumartesi'si güncellenir. İlk değerlendirme: **2 Ocak 2027**.

| Tarih | Varlık | Görüş | Fiyat | Gerekçe (kısa) | O günden beri: TL getiri / mevduat |
|---|---|---|---|---|---|
| 2026-12-06 | Altın | Kademeli al (ilk) | gram ₺6.218 | Döngüsel düşüş, yapısal talep sağlam | — |
| 2026-12-06 | Gümüş | Bekle (ilk) | gram ₺75,95 | Oynaklık çok yüksek, sanayi talebi zayıf | — |
| 2026-12-06 | Dolar | Alma (ilk) | 50,96 | Taşıma getirisi TL'den yana | — |
| 2026-12-12 | Dolar | Alma → Bekle | 51,15 | Rezervler 4 haftada 20,8 milyar $ düştü (Kademeli al koşulu teknik olarak gerçekleşti); taşıma getirisi hâlâ TL'den yana olduğu için bir kademe | — |

## Değişiklik günlüğü

Yeni kayıtlar en üste. Kısa: tarih, ne değişti, neden.

- **2026-12-12** — Cumartesi gözden geçirmesi. Dolar Alma → Bekle: brüt rezervler 6 Kas–4 Ara arasında 161,1 → 140,2 milyar $ (Kademeli al koşulu teknik olarak gerçekleşti, çoğu altın kalemi; son hafta toparlanma), dolar koşulları yeniden yazıldı. Altın Kademeli al ve gümüş Bekle değişmedi; varsayımlar (Fed %4,00–4,25, TCMB %36 sabit, mevduat kaynağı) güncellendi.

- **2026-12-06** — İlk kurulum (inceleme oturumu). Altın Kademeli al, gümüş Bekle, dolar Alma.
