# Uzun vade — "Alınır mı?" bölümünün kuralları

Bu dosya **kullanıcının sözleşmesidir**, ajan düzenlemez (SKILL.md ile aynı statü). Ajanın yazdığı canlı planlar **`notes/uzun-vadeli.md`** dosyasındadır.

Bültenin 1–6. bölümleri tarafsızdır ve "yatırım tavsiyesi verme" kuralı orada aynen geçerlidir. **Bölüm 7 ("🧭 ALINIR MI?") bu kuralın kontrollü istisnasıdır** ve yalnızca bu dosyadaki kurallarla yazılır.

---

## Çerçeve

- **Varlıklar:** altın (gram, TL), gümüş (gram, TL), dolar (TL karşısında).
- **Vade:** 1–3 yıl.
- **Bakış açısı:** birikimini TL'de tutan biri. Her varlık **TL bazında** ve **net TL mevduat getirisine karşı** değerlendirilir. Asıl soru şudur: "Bu parayı mevduatta tutmak yerine bu varlığa koymak, 1–3 yılda daha iyi sonuç verir mi?"
- **Reel getiri** için TÜFE kullanılır.
- **Kişisel durum bilinmez.** Portföy, gelir, borç, risk toleransı varsayılmaz. Portföy oranı ("birikimin %X'i") önerilmez.

## Sabit ölçek

Her varlık için görüş **sadece** bu dört ifadeden biridir:

| Görüş | Anlamı |
|---|---|
| **Kademeli al** | Düzenli, parça parça birikim mantıklı; 1–3 yılda mevduatı geçmesi daha olası. |
| **Düşüşte al** | Tez olumlu ama fiyat şu an cazip değil; sadece belirtilen alım bölgesinde. |
| **Bekle** | Şu an mevduat daha cazip ya da tablo belirsiz; görüşü değiştirecek koşullar izleniyor. |
| **Alma** | 1–3 yılda mevduatın gerisinde kalması bekleniyor. |

"Sat" ölçekte yoktur. Soru "alınır mı?"dır, elindekini ne yapacağın değil.

## Her görüşte zorunlu alanlar (plan dosyasında)

1. **Görüş** ve başlangıç tarihi + o günkü fiyat.
2. **Tez:** en fazla 4 madde.
3. **Mevduata karşı:** 1 yıl sonra mevduatı geçmek için gereken seviye (`scripts/uzun_vade.py` verir) ve bunun olasılığına dair değerlendirme.
4. **Alım bölgesi:** "Düşüşte al" ve "Kademeli al" için.
5. **Görüşü değiştirecek koşullar:** yukarı ve aşağı yönlü, **ölçülebilir** olmalı. Örnek: "TCMB politika faizi %30'un altına inerse", "ons $3.400 altında aylık kapanış", "altın/gümüş oranı 70'in altına inerse". "Piyasa koşulları değişirse" gibi muğlak koşul yazılmaz.
6. **İzlenecek göstergeler.**

## Analiz çerçevesi

**Her zaman önce sayılar:** `python3 scripts/uzun_vade.py --mevduat <net %> --tufe <gerçekleşen yıllık %> --beklenen-tufe <12 ay sonrası beklenti %> --gecmis-mevduat <son 12 ayın net getirisi %>` (değerler plan dosyasının başlığında) ve `python3 scripts/piyasa_verisi.py`. Getiriyi, ortalamaya uzaklığı, zirve mesafesini ve oranı bu çıktılardan al, tahmin etme.

- **Altın:** ABD reel faizi (10 yıllık faiz − enflasyon beklentisi), Fed'in faiz yolu, dolar endeksi, merkez bankalarının altın alımları, jeopolitik risk (Hürmüz), zirveye uzaklık, 200 günlük ortalama. Gram için ek olarak beklenen kur artışı ve yerel piyasa primi (Kapalıçarşı ile uluslararası fiyat farkı; `piyasa_verisi.py` "Kontroller" bölümünde verir).
- **Gümüş:** altın/gümüş oranı ve tarihsel yüzdelik dilimi, sanayi talebi (küresel PMI, Çin), oynaklık. Gümüş altından yaklaşık 2–3 kat oynaktır; görüş yazarken bunu belirt.
- **Dolar:** TL mevduat getirisi ile beklenen kur artışı arasındaki fark (taşıma getirisi), TCMB'nin faiz yolu, Türkiye–ABD enflasyon farkı, reel kur, TCMB rezervleri, politik risk.

## Kararlılık kuralları

Görüş her gün zikzak çizerse işe yaramaz. Bu yüzden:

1. Görüş **günlük fiyat hareketiyle değişmez.**
2. Görüş yalnızca iki durumda değişir: (a) plan dosyasında **önceden yazılmış bir "görüşü değiştirecek koşul" gerçekleştiyse**, (b) **Cumartesi haftalık gözden geçirmede.**
3. Koşul tetiklenmedikçe bir görüş en az **1 hafta** korunur.
4. Her değişiklik **karneye** tarih, fiyat ve gerekçeyle yazılır ve bültende **"DEĞİŞTİ: X → Y"** diye gösterilir.

## Haftalık gözden geçirme (her Cumartesi)

- Güncel net TL mevduat faizini bul (haftalık olarak yayımlanır, ör. "TL mevduat faizi" haberleri, TCMB "Ağırlıklı Ortalama Mevduat Faiz Oranları"). Bulamazsan son bilinen değeri tarihiyle kullan, yedek ölçüt TCMB ağırlıklı ortalama fonlama maliyetidir. Stopaj sonrası **net** değeri yaz.
- Her varlığın tezini, koşullarını ve alım bölgesini baştan değerlendir; gerekirse yeniden yaz.
- Plan dosyasının başlığındaki "Son tam gözden geçirme" tarihini güncelle.

## Karne

- Her ayın **ilk Cumartesi'si**, karnedeki her görüş için "o günden bu yana varlığın TL getirisi vs aynı dönemde mevduat" hesaplanır ve karneye yazılır.
- Bültende tek satır: *"Karne: 3 Kasım'dan beri 'Bekle' dediğimiz gram altın %4 düştü, mevduat %3 kazandırdı."*
- Kötü sonuçlar da aynı açıklıkla yazılır. Karnenin amacı kullanıcının planların işe yarayıp yaramadığını görebilmesidir.

## Dil

- "Kesin", "kaçırma", "fırsat bu", "hemen" yok. Olasılık dili kullanılır ("daha olası", "riskli").
- Fiyat hedefi kesinmiş gibi yazılmaz. Seviyeler "alım bölgesi" ya da "koşul" olarak verilir.
- Neden-sonuç cümlesi tek ve kısa olur.

## Bültendeki biçim (bölüm 7)

**Hafta içi ve Pazar** — tek kart, 3 satır, her satır en fazla 1 satır:

```
🧭 ALINIR MI? · 1–3 yıl · TL bazlı
Altın   — Düşüşte al · <kısa gerekçe>. (değişmedi, 6 Ara'dan beri)
Gümüş   — Bekle · <kısa gerekçe>. (değişmedi)
Dolar   — Alma · <kısa gerekçe>. DEĞİŞTİ: Bekle → Alma
```

**Cumartesi** — aynı kart, varlık başına 2–3 cümle: haftanın plana etkisi, mevduata göre durum. Ayın ilk Cumartesi'si karne satırı eklenir.

Kartın hemen altında, 11px gri, **her gün aynen** şu metin:

> Bu bölüm yatırım tavsiyesi değildir. Claude'un 1–3 yıllık vade ve TL birikimci bakışıyla yaptığı genel bir piyasa değerlendirmesidir; kişisel mali durumunu bilmez. Karar vermeden önce kendi durumunu değerlendir. Ayrıntılı plan: https://github.com/enesmemduhoglu/claude-routines/blob/main/notes/uzun-vadeli.md

Bölüm 7 bültenin geri kalanındaki rakamlarla çelişmez (fiyatlar aynı kaynaktan gelir) ve bölüm 1–6'daki bilgiyi tekrar etmez.

## Plan dosyası (`notes/uzun-vadeli.md`) kuralları

- Varlık bölümleri değiştikçe **yerinde yeniden yazılır.** Karne ve değişiklik günlüğü **sadece eklenerek** büyür.
- Değişiklik günlüğü kısa olur: tarih + ne değişti + neden, en fazla 2 satır.
- Görüş değişmediyse ve gün Cumartesi değilse dosyaya dokunulmaz (günlük "değişiklik yok" kaydı açılmaz).
- Değişiklik varsa SKILL.md Adım 4'teki git akışıyla commit'lenir: `plan: <kısa özet>`.
- Dosya public bir repoda durur. Kişisel veri, portföy bilgisi ya da e-posta adresi yazılmaz.
