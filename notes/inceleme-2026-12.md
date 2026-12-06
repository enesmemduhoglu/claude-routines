# Günlük Ekonomi rutini: inceleme (6 Aralık 2026)

Rutinin son haftalarda gönderdiği bültenler gerçek piyasa verisiyle karşılaştırıldı, hataların kök nedeni arandı, düzeltme ve geliştirme önerileri çıkarıldı.

## Özet

- **Rutin güvenilir çalışıyor.** Son 30 günde 30 bülten zamanında gitti (10:38–10:50 TSİ). Format kurallara büyük ölçüde uyuyor.
- **Rakamların bir kısmı yanlış gidiyor.** Dolar/TL ve ABD kapanışları neredeyse her gün doğru. Ama **altında günlük yön** (8 hafta içi bültenin 5'inde), **Brent** (iki haftaya yakın bayat ya da "veri yok"), **10 yıllık faiz ve dolar endeksi** (8 güne kadar bayat) zayıf. 1 Aralık'ta BIST'in yönü ters verildi. Üç gün üst üste yanlış bir "Dow rekor" iddiası yazıldı.
- **Kök neden tek:** Rutin, ağ erişimi kısıtlı bir bulut ortamında çalışıyor. Hiçbir veri sitesine erişemiyor ve bütün rakamları arama motoru özetlerinden topluyor. Hata defterindeki "bloklu siteler" listesi (60'tan fazla site) ve 15 kalıcı kuralın yaklaşık 9'u bu sorunun yamaları.
- **Çözüm hazır:** `scripts/piyasa_verisi.py` tablodaki her rakamı doğrudan kaynaktan 2 saniyede çekiyor ve değişim, çapraz kontrol, bayatlık ve zirve hesaplarını kendisi yapıyor. Devreye girmesi için rutinin ağ erişimi olan bir ortama taşınması gerekiyor.

---

## 1. Veri doğruluk denetimi

**Kapsam:** 25 Kasım – 6 Aralık 2026 arasında gönderilen 12 bülten (8 hafta içi, 4 hafta sonu).

**Yöntem:** Bültenin gönderildiği dakikadaki (10:31–10:50 TSİ) 15 dakikalık Yahoo Finance verisi ve günlük kapanışlar referans alındı. Altında spot geçmişi olmadığı için **seviye** yerine **günlük değişim ve yön** vadeli kontrattan (GC=F) karşılaştırıldı; spot ve vadeli günlük yüzdeleri pratikte aynıdır. Fiyat dışı iddialar (enflasyon, istihdam, toplantı tarihleri) web aramasıyla iki kaynaktan doğrulandı.

### Kalem kalem sonuç

| Kalem | Sonuç | Not |
|---|---|---|
| Dolar/TL | ✅ 12/12 doğru | Sapma her gün %0,05'in altında |
| ABD endeks kapanışları | ✅ verildiği her gün doğru | 1 Aralık'ta hiç verilemedi |
| BIST 100 | ⚠️ seviye çoğunlukla doğru | 10:30 canlı değeri yerine 10:00 açılışı veriliyor. **1 Aralık'ta yön ters.** |
| Ons / gram altın | ❌ yön ve yüzde sık yanlış | 8 hafta içi bültenin 5'inde günlük yön ya da yüzde hatalı (seviye yaklaşık doğru) |
| Gümüş | ⚠️ zayıf | 12 bültenin 7'sinde "tahmini", "oran çaprazı" ya da "$44,5–46,2 arası" |
| Brent | ❌ zayıf | Günlerce bayat ya da "veri yok". 3–4 Aralık'ta düşerken "Hürmüz etkisiyle ~$94–95" yazıldı. |
| ABD 10 yıllık, dolar endeksi | ⚠️ bayat | 26–27 Kasım'da 8 günlük değerler, etiketlenerek verildi |
| Euro/TL, EUR/USD | ⚠️ seviye yakın, yüzde zayıf | 4 günde yüzde yanlış ya da işareti ters |

### Tespit edilen hatalar

| Bülten | Bültende yazan | Gerçek | Tür |
|---|---|---|---|
| 1 Ara | BIST 10.944,88 ▼%0,29 "(gün içi)", "rali soluklanıyor" | Bu 30 Kasım **kapanışı**. 10:30'da endeks 11.102 ▲%1,43'teydi, günü ▲%1,79 kapattı. | Bayat veri, ters yön |
| 25–27 Kas | "Dow … rekor tazeledi" (üç bültende) | Dow ~50.000. Zirve 54.349 (5 Ağustos 2026 kapanışı), yaklaşık %8 altında. | Yanlış rekor |
| 26 Kas | Ons $3.578, gram "yatay" | Vadeli sabah 07:45'te ▲%2,4 (3.536 → 3.620). Gümüş ▲%5. | Bayat veri |
| 30 Kas | Ons ▼%0,2 "Fed beklentisiyle geri çekildi" | Cuma kapanışına göre ▲%1,1 | Ters yön |
| 1 Ara | Ons ▼%0,6 | ▲%0,2 | Ters yön |
| 2 Ara | Ons ▼%0,2, "altın üçüncü gündür geri çekiliyor" | Sadece 1 Aralık düşüştü (30 Kas ▲%0,7). 2 Aralık sabahı ▲%0,3. | Ters yön, yanlış anlatı |
| 3 Ara | Ons ▲%1,4 | Bu **bir önceki günün** değişimi (2 Ara ▲%1,43). O sabah ▲%0,3. | Bayat yüzde |
| 3–4 Ara | Brent ~$95,7 / ~$94 "Hürmüz etkisi" | 2 Ara kapanış 95,33 → 3 Ara 92,94 → 4 Ara 91,63. İki gün üst üste düşüş. | Bayat veri, ters anlatı |
| 2 Ara | Brent "veri yok, son doğrulanan 17 Kasım ~$92" | Brent o hafta $89–96 bandında işlem görüyordu (vade geçişi haftası) | Eksik veri (15 gün) |
| 1–2 Ara | FOMC "9–10 Aralık" | 8–9 Aralık (karar 9 Aralık) | Takvim |
| 5–6 Ara | TCMB "10 Aralık Çarşamba" | 10 Aralık **Perşembe**. 6 Aralık bülteni başka bir yerde doğru gün adını yazıyor, yani aynı bültende iki farklı gün adı var. | Takvim |
| 1 Ara | "28 Kasım Cuma kapanışı" | Cuma 27 Kasım'dı | Tarih |
| 25 Kas | Euro/TL ▼%0,4 | ▲%0,3 | Ters yön |
| 5–6 Ara | Euro/TL Cuma kapanışı Cumartesi ▼%0,12, Pazar ▲%0,2; EUR/USD ~1,084 | Gerçek kapanış 55,15 ▼%0,3; EUR/USD 1,081 | Bayat veri, iki gün iki farklı yön |
| 6 Ara | "Fed yetkilileri hafta sonu artırım sinyali verdi (Waller, Jefferson)" | 28 Kasım – 10 Aralık Fed konuşma yasağı dönemi. Büyük ihtimalle eski bir konuşma. | Şüpheli tarih |

### Doğru çıkanlar

Kasım TÜFE (aylık %1,11, yıllık %30,08) · ABD kasım istihdamı (−6 bin, işsizlik %4,0) · Fed kararı 9 Aralık 22:00 TSİ · TCMB %36 ve 10 Aralık PPK · altın "15 ayın dibi" (25 Kasım, Ağustos 2025'ten beri en düşük) · dolar endeksi "21 ayın zirvesi" · ABD endeks kapanışları · BIST Cuma kapanışı ve haftalık %−0,5 · gram/ons/kur çaprazının iç tutarlılığı.

### Biçim ve okunabilirlik

- **Tekrar.** 6 Aralık bülteninde TCMB toplantısı üç bölümde, Wall Street yüzdeleri ve BIST kapanışı ikişer bölümde geçiyor. SKILL.md'deki son kontrol listesinde "aynı bilgiyi iki bölümde tekrar ettim mi?" sorusu var ama uygulanmıyor.
- **Kaynaklar satırı** 12–18 site adıyla uzuyor (Aposto, Haber46, Politikam …).
- **Tablo notları kalabalık:** "(bu sabah doğrulanabilir rakam bulunamadı; en son doğrulanan 17 Kasım ~$92)" gibi. Veri kaynağı düzelince bunlar kendiliğinden kalkar.
- **Hafta sonu:** Cumartesi ve Pazar bültenleri aynı Cuma verisini iki kez gönderiyor. 6 Aralık bülteni bunu kendisi de yazıyor: "rakamlar dünkü bültenle aynı".

---

## 2. Kök neden

Rutin, başka bir iş için kurulmuş bir bulut ortamında çalışıyor. Bu ortamın ağ ayarı **kısıtlı**: yalnızca o işin tek bir adresine izin veriyor. Bu yüzden:

- Google Finance, TCMB, Borsa İstanbul ve diğer bütün veri sitelerine yapılan `WebFetch`/`curl` çağrıları başarısız oluyor (`EGRESS_BLOCKED` / `ENOTFOUND`). Hata defterinde bunlar tek tek "bloklu domain" diye kaydedilmiş, ama sorun sitelerde değil, ortamda.
- Ajan rakamları arama motoru özetlerinden derliyor. Özetler bir gün bayat, tarihleri karışık, yüzdeleri haber sitesinden kopya. Hata defterindeki kalıcı kuralların 5, 8, 9, 10, 11, 12, 13 ve 14. maddeleri bu tuzaklara karşı yazılmış yamalar.

Aynı veri kaynakları ağ erişimi olan bir ortamdan (bu incelemenin yapıldığı oturum) sorunsuz açılıyor: Yahoo Finance, TCMB kur XML'i, gold-api ve yerel piyasa kotasyonu birlikte 2 saniyede geliyor.

---

## 3. Bu dalda yapılanlar

1. **`scripts/piyasa_verisi.py`.** Tablodaki 10 kalemi ve 5 dünya endeksini çeker. Her kalem için değer, veri anı (TSİ), canlı mı kapanış mı, günlük/haftalık/yılbaşından beri değişim ve 5 yıllık zirveye uzaklık verir. Ayrıca şunları yapar:
   - euro/TL ↔ EUR/USD × dolar/TL ve dolar/TL ↔ yerel piyasa çapraz kontrolleri;
   - gram altını ons ve kur etkisine ayrıştırma (SKILL'in istediği "ons kaynaklı mı, kur kaynaklı mı?" sorusunun cevabı);
   - seans açıkken eski kalan veriyi `BAYAT` diye işaretleme;
   - Brent'te vade geçişi uyarısı;
   - kaynaklara hiç erişilemezse açık bir hata mesajı ve çıkış kodu 2.

   Sadece Python standart kütüphanesi kullanıyor, kurulum gerektirmiyor.
2. **`SKILL.md` güncellemeleri** (dalda, henüz `main`'de değil):
   - Adım 1: tablo rakamları scriptten gelir, `WebSearch` haber ve bağlam içindir. Script çalışmazsa eski yönteme düşülür ve bu bültende belirtilir.
   - Adım 2: rekor kontrolü script sütununa bağlandı, gün adları `date` ile doğrulanır, Fed konuşma yasağı kuralı eklendi.
   - Yazım: "bir bilgiyi tek yerde ver" kuralı, kaynaklar satırı en fazla 4–5 kaynak.
   - "Bilinmesi gerekenler" 6 Aralık 2026'ya güncellendi: Fed %3,75–4,00 (Eylül'de artırım), FOMC 8–9 Aralık, TCMB %36, kasım TÜFE %30,08. Eski hâli Ağustos tarihliydi: Fed %3,50–3,75, TCMB %37.
3. **`README.md`:** script ve gereken ağ adresleri eklendi.

---

## 4. Önerilen adımlar (öncelik sırasıyla)

1. **Rutini ağ erişimi olan ayrı bir ortama taşı.** İzin listesi: `query1.finance.yahoo.com`, `query2.finance.yahoo.com`, `api.gold-api.com`, `www.tcmb.gov.tr`, `finans.truncgil.com` (paket yöneticileri ve MCP açık kalabilir). Bu adım olmadan script çalışmaz.
2. **Bu dalı `main`'e birleştir.** Rutin skill'i `main`'den okuyor.
3. **İlk çalışmayı elle tetikle ve bülteni kontrol et.** Bu inceleme Pazar günü yapıldığı için scriptin hafta içi "canlı" davranışı gerçek seansta henüz denenmedi. Pazartesi 10:30 çalışması ilk gerçek test olacak.
4. **Hata defterini sadeleştir** (script bir hafta sorunsuz çalıştıktan sonra). Kalıcı kuralların 5, 8–14. maddeleri büyük ölçüde gereksizleşiyor; "bloklu domain" listesi silinebilir; Ağustos–Eylül günlük kayıtları (90 günden eski, dersleri kurallara taşınmış) arşive alınabilir. Dosya şu an 51 KB ve her çalışmada baştan okunuyor.

---

## 5. Eklenebilecekler (fikir listesi, karar kullanıcının)

| Fikir | Ne kazandırır | Maliyet |
|---|---|---|
| **Hafta sonu formatı:** Cumartesi = "haftanın özeti" (haftalık % ve haftanın 3 olayı), Pazar = gönderme ya da kısa "haftaya bakış" (FOMC/TCMB/TÜFE saatleri) | İki gün aynı veriyi göndermek yerine hafta sonuna özel bir değer | Düşük. Script haftalık %'yi zaten hesaplıyor. |
| **Tabloya "1 hafta" sütunu** | Trend tek bakışta görülür, metinde "üçüncü gündür" gibi cümlelere gerek kalmaz | Düşük. Veri hazır. |
| **Zirveye uzaklık notu** ("ons zirvesinin %29 altında") | "Rekor" hatalarını bitirir, bağlam verir | Düşük. Veri hazır. |
| **Karar flaşı:** Fed (9 Ara 22:00) ve TCMB (10 Ara 14:00) kararlarından ~15 dk sonra 3 satırlık ek mail | Kullanıcı ertesi sabahı beklemeden kararı öğrenir | Orta. Tek seferlik zamanlanmış çalışmalar. |
| **TÜFE günü vurgusu** (her ayın 3'ü, 10:00) | Rutin 10:30'da çalıştığı için veri tazeyken yakalanır. Beklentiyle birlikte ana madde olur. | Düşük. SKILL'e tek satır. |
| **İlgiye göre ek kalem:** Bitcoin, Türkiye 5 yıllık CDS, mevduat faizi | Kişisel portföye daha yakın bir tablo | Kalem başına düşük/orta |
