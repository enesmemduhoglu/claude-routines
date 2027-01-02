# Uzun Vadeli Planlar — altın · gümüş · dolar

Bu dosyayı `gunluk-ekonomi` rutinini çalıştıran ajan tutar. Kurallar: [`skills/gunluk-ekonomi/uzun-vade.md`](../skills/gunluk-ekonomi/uzun-vade.md). Bültenin "🧭 Alınır mı?" bölümü buradaki görüşlerden gelir.

> **Bu dosya yatırım tavsiyesi değildir.** 1–3 yıllık vade ve TL birikimci bakışıyla yapılmış genel bir piyasa değerlendirmesidir. Kimsenin kişisel mali durumunu bilmez.

**Çerçeve:** 1–3 yıl · TL birikimci · kıyas ölçütü: net TL mevduat
**Son tam gözden geçirme:** 2 Ocak 2027

### Varsayımlar (her Cumartesi güncellenir)

| Değişken | Değer | Kaynak / not |
|---|---|---|
| Net TL mevduat, ileriye dönük 12 ay | **~%37,31** | 25 Aralık haftasında yeni açılan 3 aya kadar vadeli TL mevduatın [TCMB EVDS ağırlıklı ortalaması](https://yatirimvakti.com/mevduat-faizleri/) %45,22 brüt; %17,5 stopajla yaklaşık %37,31 net. 1 yıllık kıyas için güncel yıllıklandırılmış oran sabit varsayılmıştır; yenileme faizleri değişebilir, gerçekleşecek 12 aylık getiri değildir. Önceki ~%35 varsayımından güncellendi (2 Oca). |
| Net TL mevduat, son 12 ayın fiilî getirisi | ~%42 | Brüt oranlar yıl başında ~%46, yıl içinde düştü. Yaklaşık değer. |
| TÜFE, yıllık | %30,08 | TÜİK, Kasım 2026 |
| TÜFE, 12 ay sonrası beklenti | %24,11 | TCMB Piyasa Katılımcıları Anketi, Aralık 2026 (11 Ara yayımlandı; Kasım %24,04) |
| Dolar/TL, 12 ay sonrası beklenti | 61,89 | Aynı anket (Kasım 60,77; 51,8364'e göre ~%19,4 yukarı) |
| TCMB politika faizi | %36 | 10 Aralık'ta sabit tutuldu (koridor %34,5–39). Sonraki PPK 21 Ocak 2027; bazı kurumlar o toplantıda da sabit bekliyor. Reel politika faizi (faiz − 12 ay sonrası beklenti) ≈ +12 puan. |
| Fed politika faizi | %4,00–4,25 | 9 Aralık'ta oy birliğiyle +25 bp. Projeksiyon medyanı 2027 sonu %4,6 (iki artırım daha). Kasım çekirdek PCE yıllık %3,4 (23 Ara). [30 Aralık Fed tutanakları](https://www.federalreserve.gov/monetarypolicy/fomcminutes20261209.htm) ek artırım görüşünün yaygınlığını teyit etti; 31 Aralık'ta piyasa Ocak ve ilkbaharda ek artırımlar bekliyordu (Reuters). ABD 10 yıllık %5,20 (31 Ara kapanışı). |

Script komutu: `python3 scripts/uzun_vade.py --mevduat 37.31 --tufe 30.08 --beklenen-tufe 24.11 --gecmis-mevduat 42`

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
1. Ons spot $3.577,63; vadeli seri Ocak 2026 zirvesinin yaklaşık %32,5 altında, 52 haftalık aralığın alt %4'ünde, 200 günlük ortalamanın %15,6 altında (2 Oca). Düşüşte Fed'in Eylül'de başlayan artırım döngüsü, yükselen ABD tahvil faizleri (%5,20) ve güçlü dolar etkili görünüyor; yapısal talep tezi şimdilik korunuyor.
2. Merkez bankaları 2026'nın ilk 9 ayında 675 ton aldı (geçen yılın %6 üzerinde). 3. çeyrekte altın ETF'lerine rekor ~$31 milyar giriş oldu. Fiyat düşerken fiziki ve kurumsal talep sürüyor.
3. Piyasa 2027'nin ilk yarısında ek faiz artırımları bekliyor; döngünün bitiş tarihi belirsiz. Altın tarihsel olarak döngü sonuna doğru dip yapma eğiliminde, ancak zamanlaması belirsiz. Bu yüzden tek seferde değil, aylara yayılmış parçalarla birikim görüşü korunuyor.
4. Jeopolitik risk (İran savaşı, Hürmüz) sigorta işlevini canlı tutuyor. TL bazında kur artışı da gram fiyatını taşıyor.

**Mevduata karşı:** 1 yıl sonra mevduatı (~%37,31 net) geçmek için vadeli gram serisinde ≥ **₺8.213** olmalı (2 Oca hesabı; spot bazında ~₺8.187). Aralık anketindeki 12 ay sonrası kur (61,89) gerçekleşirse bu, ons ≈ **$4.127** demek. Kurumların daha önceki 2027 tahminleri bunun üzerinde, ancak kesinlik yok. 1 yıl için olasılık dengeli, 2–3 yıl için yapısal tez daha olumlu. Son 12 ayda vadeli gram serisi mevduatın ~%29,7 gerisinde; bu görüş bunun tersine dönmesine dayanıyor.

**Alım bölgesi:** ons $3.450–3.900 (bugünkü kurla gram ≈ ₺5.750–6.500). Ons $4.300'ün üzerine hızla çıkarsa yeni parça için geri çekilme beklenir.

**Görüşü değiştirir**
- ↓ **Bekle**: Fed'in 2027 projeksiyonlarının medyanı 2 veya daha fazla ek artırım gösterirse **ve** ABD 10 yıllık %5,5'i aşarsa; ya da ons $3.400 altında aylık kapanış yaparsa (Ağustos 2025 seviyelerinin altı, trend bozulur).
- ↓ **Düşüşte al**: Fed döngüsü bitmeden ons $4.300'ün üzerine çıkarsa (fiyat tezin önüne geçmiş olur).

**İzlenecekler:** FOMC kararı ve projeksiyonları (27 Ocak), ABD 10 yıllık ve reel faiz, dolar endeksi (107,45, 31 Ara kapanışı), merkez bankası alımları (WGC), altın ETF akımları, Hürmüz.

---

## Gümüş (gram gümüş, TL)

**Görüş: Bekle** — 6 Aralık 2026'dan beri (gram ₺75,95, ons $46,35)

**Tez**
1. Ocak 2026 zirvesinin ardından vadeli ons serisi yaklaşık %63 düştü ve 52 haftalık aralığın alt %3'ünde (2 Oca). Ucuzlamış görünse de yıllık oynaklığı %68, altının (%29) yaklaşık 2,3 katı.
2. Sanayi talebi zayıf: güneş panelinde gümüş kullanımı azalıyor (tasarruf, ikame), sanayi talebi 2026'da ~%3 düşüyor. Metals Focus 2027'de arz fazlası bekliyor. Fiyat tezi artık arz açığına değil, yatırımcı alımına dayanıyor.
3. Altın/gümüş oranı 84,4 (2 Oca; vadeli seri, 2000'den beri aylık serinin %87'lik diliminde): gümüş altına göre ucuz. Altın toparlanırsa gümüş daha çok kazanabilir, ama aynı kaldıraç düşüşte de çalışır.
4. Bu risk/getiri profili, güncel ~%37,31 net yıllık mevduat ölçütüne karşı şu an beklemeyi destekliyor.

**Mevduata karşı:** 1 yıl sonra mevduatı geçmek için vadeli gram serisinde ≥ **₺97,35** olmalı (2 Oca; spot bazında ~₺96,71; 61,89 kurla ons ≈ $48,9). Mümkün ama yolu çok dalgalı. Son 12 ayda vadeli gram serisi mevduatın ~%48,4 gerisinde.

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
1. Taşıma getirisi hâlâ TL'den yana: net yıllık mevduat ölçütü ~%37,31, piyasanın 12 ay sonrası kur beklentisi 61,89 (~%19,4 artış; Kasım anketinde 60,77). Doların mevduatı geçmesi için 1 yılda %37,31 değer kazanması (≥ **71,18**, 2 Oca) gerekiyor, bu bir kur şoku senaryosu.
2. TCMB'nin reel faizi pozitif ve geniş: politika faizi %36 (10 Aralık'ta sabit), 12 ay sonrası enflasyon beklentisi %24, fark ~+12 puan. Kur kontrollü: son 1 ayda %1,9 arttı (2 Oca).
3. **Değişikliğin nedeni — rezerv kaybı:** 16 Eylül'deki fon krizinden bu yana TCMB'nin net döviz satışı basın hesaplarına göre ~41 milyar dolar. Brüt rezervler 6 Kasım haftasındaki 161,1 milyar dolardan 4 Aralık haftasında 140,2 milyar dolara indi (4 haftada −20,8 milyar $), bu planın "Kademeli al" koşulunu (bir ayda 20 milyar $ üstü düşüş) teknik olarak karşıladı. Ancak düşüşün büyük kısmı altın kaleminde (altın fiyatındaki düşüş dahil), döviz rezervleri aynı dönemde ~2,6 milyar $ azaldı; son hafta rezervler 3,6 milyar $ arttı ve swap hariç net rezerv yeniden pozitife döndü (~0,26 milyar $). 11 Aralık haftasında brüt rezerv 144,3 milyar $'a çıktı, swap hariç net rezerv 3,1 milyar $; 18 Aralık haftasında brüt 143,3 milyar $ (altın fiyatı etkisiyle −1,0), swap hariç net 3,9 milyar $ ile üst üste üçüncü hafta pozitif. Bu yüzden 12 Aralık'ta görüş "Kademeli al"a değil, bir kademe yukarı "Bekle"ye çekildi: kur şoku olasılığı arttı ama taşıma getirisi hâlâ baskın. [25 Aralık haftasında](https://www.cnbce.com/veriler/merkez-bankasi-yilin-son-rezerv-gelismesini-acikladi-gecen-hafta-artis-oldu-h45236) brüt rezerv 146,44 milyar $, swap hariç net rezerv 7,63 milyar $ oldu (4/4 pozitif). Planın önceden belirlediği en erken 9 Ocak değerlendirme tarihi korunuyor; son 4 haftada yeni rezerv kaybı yok, 31 Ara gün ortası CDS ~279 bp (<400).
4. Risk: Türkiye'de kur şokları ani gelir (2018, 2021). Dolar, getiri için değil kriz sigortası olarak anlam taşıyabilir. Bu plan getiri kıyasına bakar.

**Mevduata karşı:** gereken seviye 71,18 (1 yıl, 2 Oca). Konsensüs kur 61,89 gerçekleşirse mevduat göreli olarak ~%15 önde kalır. Son 12 ayda dolar mevduatın ~%15 gerisinde, reel olarak %7,2 kayıpta.

**Alım bölgesi:** yok (görüş Bekle).

**Görüşü değiştirir**
- ↓ **Alma**: swap hariç net rezerv 4 hafta üst üste pozitif kalır **ve** brüt rezervler 4 Aralık seviyesinin (140,2 milyar $) üzerinde seyrederken reel politika faizi +8 puanın üzerinde kalırsa (en erken 9 Ocak 2027 gözden geçirmesi).
- ↑ **Kademeli al**: 4 Aralık sonrası herhangi 4 haftalık dönemde brüt rezervlerde 15 milyar $'ı aşan yeni düşüş; ya da swap hariç net rezervin 2 hafta üst üste negatife dönmesi; ya da reel politika faizinin +5 puanın altına inmesi; ya da dolar/TL'nin bir ay içinde %5'ten fazla artması; ya da Türkiye 5 yıllık CDS'inin 400 baz puanı aşması.

**İzlenecekler:** TCMB rezervleri ve swap hariç net rezerv (her perşembe; 4 haftalık pozitiflik sayacı 4/4 (4, 11, 18, 25 Ara haftaları; 9 Ocak gözden geçirmesinde yeniden değerlendir)), TCMB döviz satışları, PPK (21 Ocak), Piyasa Katılımcıları Anketi, TL mevduat faizleri, TÜFE (her ayın 3'ü), CDS, politik gündem.

---

## Karne

Her ayın ilk Cumartesi'si güncellenir. İlk değerlendirme: **2 Ocak 2027** (aşağıda).

| Tarih | Varlık | Görüş | Fiyat | Gerekçe (kısa) | O günden beri: TL getiri / mevduat |
|---|---|---|---|---|---|
| 2026-12-06 | Altın | Kademeli al (ilk) | gram ₺6.218 | Döngüsel düşüş, yapısal talep sağlam | — |
| 2026-12-06 | Gümüş | Bekle (ilk) | gram ₺75,95 | Oynaklık çok yüksek, sanayi talebi zayıf | — |
| 2026-12-06 | Dolar | Alma (ilk) | 50,96 | Taşıma getirisi TL'den yana | — |
| 2026-12-12 | Dolar | Alma → Bekle | 51,15 | Rezervler 4 haftada 20,8 milyar $ düştü (Kademeli al koşulu teknik olarak gerçekleşti); taşıma getirisi hâlâ TL'den yana olduğu için bir kademe | — |

### 2 Ocak 2027 — İlk aylık karne

Son spot gram altın ₺5.962, hesaplanan spot gram gümüş ₺70,43 ve USD/TRY 51,8364. Karne, başlangıç fiyatını bugünkü son değerle kıyaslar; mevduat gerçekleşmiş hesap hareketi değil, önceki planın ~%35 net yıllık varsayımının gün oranlı tahminidir (27 veya 21 gün; işlem makası, komisyon ve yenileme etkileri hariç).

| Başlangıç | Varlık | Kaydedilen görüş | TL getiri | Mevduat tahmini |
|---|---|---|---|---|
| 6 Ara 2026 | Altın | Kademeli al | −%4,11 | +%2,59 |
| 6 Ara 2026 | Gümüş | Bekle | −%7,27 | +%2,59 |
| 6 Ara 2026 | Dolar | Alma (12 Ara'da değişti) | +%1,72 | +%2,59 |
| 12 Ara 2026 | Dolar | Bekle | +%1,34 | +%2,01 |

Üç varlık da bu kısa ölçümde mevduat varsayımının gerisinde; bu, 1–3 yıllık tezlerin henüz sonuçlandığı anlamına gelmez.

## Değişiklik günlüğü

Yeni kayıtlar en üste. Kısa: tarih, ne değişti, neden.

- **2027-01-02** — Cumartesi gözden geçirmesi ve ilk aylık karne. Görüşler değişmedi; altın faiz eşiğinin altında, gümüş oranı 84,4, dolar rezerv sayacı 4/4 fakat planlanan en erken değerlendirme 9 Ocak. Net mevduat ölçütü ~%37,31; eşikler yeniden hesaplandı (vadeli gram ₺8.213, gümüş ₺97,35, dolar 71,18).

- **2026-12-26** — Cumartesi gözden geçirmesi. Üç görüş de değişmedi (koşul tetiklenmedi: ABD 10 yıllık %5,03 < %5,5, ons $3.637 alım bölgesinde, altın/gümüş oranı 85,3, dolar "Alma" sayacı 3/4). Mevduat verisi güncellenemedi (~%35 korundu); eşikler yeniden hesaplandı (gram ₺8.169, gümüş ₺95,8, dolar 69,67), Fed Ocak artırım olasılığı ~%85.

- **2026-12-19** — Cumartesi gözden geçirmesi. Üç görüş de değişmedi (koşul tetiklenmedi). Varsayımlar güncellendi: Aralık anketi (12 ay TÜFE %24,11, kur 61,89), mevduat 4 Ara haftası %43,31 brüt, ABD 10 yıllık %4,98; mevduatı geçme eşikleri yeniden hesaplandı (gram ₺8.200, gümüş ₺96, dolar 69,34).

- **2026-12-12** — Cumartesi gözden geçirmesi. Dolar Alma → Bekle: brüt rezervler 6 Kas–4 Ara arasında 161,1 → 140,2 milyar $ (Kademeli al koşulu teknik olarak gerçekleşti, çoğu altın kalemi; son hafta toparlanma), dolar koşulları yeniden yazıldı. Altın Kademeli al ve gümüş Bekle değişmedi; varsayımlar (Fed %4,00–4,25, TCMB %36 sabit, mevduat kaynağı) güncellendi.

- **2026-12-06** — İlk kurulum (inceleme oturumu). Altın Kademeli al, gümüş Bekle, dolar Alma.
