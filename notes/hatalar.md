# Hata Defteri — Günlük Ekonomi

Bu dosyayı `gunluk-ekonomi` skill'ini çalıştıran ajan tutar. Amaç: aynı hatanın iki kez yapılmaması.

**Ajan için:** Her çalışmada bu dosyayı oku (Adım 0a). Hata tespit edersen günlüğe ekle, ders kalıcıysa yukarıdaki kurallara tek satır olarak taşı, commit'leyip push'la (Adım 4). **`SKILL.md`'yi düzenleme** — orası kullanıcının sözleşmesi.

---

## Kalıcı kurallar

Her bültende geçerli. En fazla 15 madde — doluysa eskiyen bir maddeyi çıkar.

1. **"Rekor" kelimesini haberden kopyalama.** Türk haber siteleri "altın rekor kırdı" başlığını, fiyat zirvenin çok altındayken bile atıyor. Rekor demeden önce ATH'yi bul ve bugünkü fiyatla karşılaştır (zirveler SKILL.md'de — 29 Ocak 2026: ons $5.602, gram ₺7.797). Emin değilsen "X ayın zirvesi" de.
2. **HTML mailin her kart div'ine `background-color` değerini açıkça inline yaz** (kartlar `#ffffff`, altın kutuları `#f4f4f2`, vurgu kutusu `#fffbeb`) — unutulursa kartlar şeffaflaşıp sayfa arka planıyla karışıyor, kartlar "kaybolmuş" gibi görünüyor (8 Kasım'da oldu, düzeltme maili gerekti). Göndermeden önce taslağı gözden geçirirken her `<div style="border-radius...">` için background-color'ın da yazıldığını kontrol et.
3. **Neden-sonuç cümlelerini yazdıktan sonra bir kez daha oku.** Özellikle "güven / güvensizlik", "risk iştahı / kaçış", "alım / satım baskısı" gibi ters çevrilmesi kolay ifadeleri. Cümlenin anlamı kastettiğinin tersi olmasın.
4. **Faiz yükselirken altın da yükseliyorsa** bunun okuması "ABD varlıklarına **güven kaybı**, yatırımcı ek getiri talep ediyor" yönündedir — "güven" değil.
5. **Bulut ortamında bazı siteler egress proxy tarafından bloklu.** Güncel liste aşağıdaki "Operasyon notları" bölümünde. Zaman kaybetme — `WebSearch` sonuçlarındaki özetlerle çalış, `WebFetch`'i sadece bloklu olmayan sitelerde dene.
6. **Bir veriyi "bugün açıklandı" diye yazmadan önce kurumun yayım tarihini doğrula.** Haber siteleri TÜİK/TCMB verilerini günler sonra yeniden servis ediyor; aylık anket verilerinde (RKGE, KKO, tüketici güveni) haber tarihi ≠ yayım tarihi.
7. **Bir kapanış rakamını ancak doğrulayabiliyorsan "kapanış" diye yaz.** Rutin 18:00'den önce çalışıyorsa BIST kapanışı henüz yayınlanmamış olur; son doğrulanan gün içi değeri saatiyle ver ve kapanışın doğrulanamadığını belirt.
8. **Arama motoru özetleri bir önceki günün borsa/açılış rakamını "bugün" diye sunuyor.** Bir açılış veya kapanış rakamını kullanmadan önce bilinen önceki kapanışla ya da dünkü bültenle çapraz kontrol et; yüzde değişim tutmuyorsa rakam başka bir güne aittir.
9. **Gün adı geçen her takvim cümlesini olay olay `scripts/takvim.py` çıktısıyla eşle.** Özellikle "Perşembe A, B ve C karar verecek" gibi toplu cümlelerde olaylardan biri başka güne düşebiliyor (7 Ara: TCMB Çarşamba yazıldı; 14 Ara: BoJ Perşembe yazıldı, doğrusu Cuma). Gün adını `date` ile, olayın tarihini takvimle tek tek kontrol et. *(Eski kural 9 — Google Finance birincil kaynak — kaldırıldı; birincil kaynak artık `scripts/piyasa_verisi.py`.)*
10. **Bir haberdeki fiyat doğru olsa bile yüzde değişimi yanlış olabilir.** Türk haber siteleri seviyeyi doğru verip yanına "%6 yükseldi" gibi uydurma bir oran ekliyor (bazen alış-satış makasını "değişim" sanıyor). Yüzdeyi haberden alma; **önceki kapanışla kendin hesapla.**
11. **Bir "açılış/kapanış" rakamının hangi güne ait olduğunu çarpma testiyle doğrula.** Bilinen önceki kapanış × (1 + iddia edilen %) = iddia edilen seviye ise rakam o güne aittir; tutmuyorsa başka bir güne aittir. Arama motorları BIST açılışlarını sürekli bir gün ileri tarihliyor. Aynı test **haftalık** yüzdeyle de yapılır: geçen cuma kapanışı × (1 + haftalık %) = bu cuma kapanışı. Cuma kapanışını doğrulamanın en güvenilir yolu budur. **Script'in "Haftalık" sütunu son işlem gününden 7 takvim günü geriye bakar; Cuma tatilse (Noel vb.) baz önceki Perşembe olur — Cumartesi tablosunda haftalık yüzdeyi geçen Cuma kapanışından kendin hesapla.** **Kurum verilerinde (TİM/Ticaret Bakanlığı ihracat, TÜİK) aynı testi kümülatif toplamla yap:** bilinen yılbaşından-önceki-aya toplam + iddia edilen aylık = iddia edilen kümülatif mi? Tutmuyorsa rakam **başka bir yıla** aittir — bu kurumların aynı başlıklı sayfaları her yıl tekrarlandığı için arama motoru eski yılı bugüne servis ediyor.
12. **Borsa açıkken sana verilen "bugünkü kapanış" bir önceki günün kapanışıdır.** Arama özetleri saat 10–11'de "BIST 100 bugün %X düşüşle Y puandan kapattı" diyebiliyor. Rakamı atma — çarpma testiyle hangi güne ait olduğunu bul ve o günün kapanışı olarak kullan.
13. **Tarih/bayatlık testini sadece BIST'e uygulama — kur, Brent, tahvil faizi, dolar endeksi ve ABD endeks kapanışlarına da uygula.** ABD kapanışlarında en hızlı test dünkü bültenin kendisidir: arama sana bir önceki günün S&P/Nasdaq/Dow kapanışını "dünkü kapanış" diye veriyor, dün yazdığın rakamla birebir aynıysa veri bayattır. Doğrusunu puan farkını çıkararak doğrula (kapanış − puan değişimi = bilinen önceki kapanış). Canlı kaynaklar bloklu olduğunda arama özetleri kur ve emtia için de bir önceki günün seviyesini "bugün" diye veriyor; bu rakamlar sakin göründüğü için fark edilmeden geçiyor. Her rakamı dünkü bültendeki değerle karşılaştır: değişim tam olarak sıfırsa veri büyük ihtimalle bayattır, "yatay" değil. **Bir rakama "yatay" yazmak üzereysen dur ve o rakamı ikinci bir kaynakla doğrula** — sakinlik çoğu zaman gerçek değil, bayatlık işaretidir.
14. **Euro/TL'yi her zaman `EUR/USD × USD/TRY` ile doğrula.** Türk serbest piyasa euro kotasyonları gün içi bayatlıyor ve "kapanış" diye servis ediliyor. Bu çarpım aynı zamanda bültenin kendi tablosuna uygulanan bir tutarlılık testidir: euro/TL, dolar/TL ve parite birbirini tutmuyorsa üçünden biri yanlıştır. Emtia vadeli kontratlarında (Brent) ise yüzdeyi hesaplamadan önce **vade değişip değişmediğini** kontrol et — ay sonlarında ön vade rulo yapıyor ve iki farklı kontratın karşılaştırılması sahte bir sıçrama üretiyor. Çarpım tutmuyor ve hangisinin yanlış olduğunu çözemiyorsan **uydurma bir uzlaşma sayısı yazma**: piyasa kotasyonunu ver, çaprazın verdiği değeri de yaz ve makasın açık olduğunu bültende belirt. **Script'in kur/parite "Günlük" yüzdelerini her gün yerel piyasa `degisim` ve DXY yönüyle karşılaştır:** Yahoo'nun dünkü FX günlük bar'ı sık sık sabah değerinde kalıyor (15 ve 16 Ara); tutmuyorsa saatlik seriden 00:00 TSİ değerini baz al ve bültende dipnot düş. **Brent ve gümüş satırlarında canlı değer ile önceki kapanışın aynı kontrata ait olduğunu `BZG27.NYM`/`BZH27.NYM`, `SIZ26.CMX`/`SIH27.CMX` gibi kontrat sembolleriyle kontrol et** — Yahoo `BZ=F` ve `SI=F` sürekli serileri canlı değeri yeni kontrata taşıyıp günlük bar'ları eski kontratta bırakabiliyor (Brent 18 Ara, gümüş 24 Ara).
15. **E-posta gönderirken `htmlBody`/`body` parametrelerine asla shell-stili yer tutucu yazma** (`$(cat dosya)`, ters tırnak vb.) — araç çağrıları şablon/komut genişletmesi yapmaz, yazdığın string birebir gönderilir. İçeriği parametreye doğrudan ve tam olarak yaz. Gönderdikten hemen sonra `get_thread` ile mesajı çek ve gerçekten doğru içeriği taşıdığını doğrula; bozuksa aynı thread'e düzeltilmiş halini gönder.

---

## Operasyon notları

Rutinin çalıştığı bulut ortamıyla ilgili teknik bulgular.

- **`git push` çalışıyor — 24 Ağustos 2026'da doğrulandı.** Bulut oturumundan `origin` (https://github.com/enesmemduhoglu/claude-routines) adresine yazma yetkisi var; kimlik doğrulama sorunsuz.
- **Oturum "detached HEAD" ile başlıyor ve yerel `main` dalı geride kalabiliyor.** Commit'lemeden önce şunu yap:
  ```
  git checkout main && git fetch origin main && git merge --ff-only origin/main
  ```
  Bu yapılmazsa push `non-fast-forward` hatasıyla reddediliyor — bu bir yetki sorunu değil, bayat yerel ref sorunudur.
- **Egress proxy tarafından bloklu siteler (güncel liste):** bloomberght.com, investing.com, finance.yahoo.com, cnbc.com, tradingeconomics.com, aa.com.tr, ekonomim.com, bigpara.hurriyet.com.tr, altin.doviz.com, fxstreet.com, apara.com.tr, kitco.com, **tcmb.gov.tr**, **bea.gov**, halktv.com.tr, paraborsa.net, dunya.com, endeks24.com, ekonomidunya.com, yelza.com, giynikgazetesi.com, features.financialjuice.com, letterstoayounginvestor.substack.com, **riotimesonline.com**, **diken.com.tr**, **borsaistanbul.com**, **www.google.com / google.com (27 Ağu)**, **borsa.doviz.com**, **finans.mynet.com**, **stooq.com**, **goldprice.org**, **xe.com**, **tr.tradingview.com**, **uzmanpara.milliyet.com.tr**, **hangikredi.com**, **marketwatch.com**, **advisorperspectives.com (30 Ağu)**, **investrade.com (30 Ağu)**, **business-standard.com (31 Ağu)**, **finans.cnnturk.com (31 Ağu)**, **borsaningundemi.com (2 Eyl)**, **priceofoil.com (2 Eyl)**, **usagold.com (2 Eyl)**, **convextrade.com (2 Eyl)**, **tr.tradingeconomics.com (3 Eyl)**, **fortune.com (4 Eyl)**, **oilprice.com (4 Eyl)**, **vantagemarkets.com (4 Eyl)**, **getmidas.com (4 Eyl)**, **canlidoviz.com (4 Eyl)**, **hibya.com (4 Eyl)**, **alainguillot.com (4 Eyl)**, **www.doviz.com (14 Eyl)**, **www.sozcu.com.tr (14 Eyl)** ve doğrudan `curl` API çağrıları. `WebFetch` denemeden önce bu listeye bak; `WebSearch` özetleri çalışıyor.
- **`google.com/finance` erişimi GÜNDEN GÜNE DEĞİŞİYOR.** 26 Ağustos 2026'da `WebFetch` ile çalıştı; **27 Ağustos – 7 Eylül 2026 arasında on iki gün üst üste `EGRESS_BLOCKED` döndü** (7 Eylül'de dört adres — XU100, USD-TRY, EUR-TRY, EUR-USD — tek tek denendi, hepsi bloklandı). Yani kural 9'daki birincil kaynak garanti değil — her çalışmada bir kez dene, açılmıyorsa vakit kaybetme ve `WebSearch` özetlerine geç.
- **27 Ağustos 2026'da `WebFetch` hiçbir adreste çalışmadı.** Denenen 10 adresin 10'u da bloklandı: www.google.com, google.com, borsa.doviz.com, finans.mynet.com, stooq.com, goldprice.org, www.xe.com, tr.tradingview.com, uzmanpara.milliyet.com.tr, www.hangikredi.com (+ www.marketwatch.com "unable to fetch"). O gün bütün bülten `WebSearch` özetleriyle yazıldı.
- **28 Ağustos 2026'da da `WebFetch` hiçbir adreste çalışmadı — üst üste ikinci gün.** Denenen 13 adres bloklandı: www.google.com, open.er-api.com, api.gold-api.com, finans.sabah.com.tr, www.ekonomist.com.tr, www.turcomoney.com, www.finansopia.com, www.haberturk.com, www.foreks.com, deebi.net, www.borsagundem.com.tr, www.tradingview.com, stockanalysis.com. Ayrıca markets.ft.com ve www.wsj.com "unable to fetch" döndü. Google Finance iki gündür kapalı — **kural 9'daki birincil kaynağı artık istisna say, kural değil.**
- **Trading Economics'in canlı sayfası aynı oturumda birbirini tutmayan anlık değerler döndürüyor (1 Eylül 2026).** Aynı çalışmada altın için hem "31 Ağustos'ta $4.450,95'e düştü" hem "1 Eylül itibarıyla $4.456,86" çıktı; gümüş için üç ayrı okuma geldi ($67,11 / $66,61 / "$66,2 salı"). Sayfa canlı güncellendiği için arama motoru özetleri farklı anları yakalıyor ve hepsi aynı tarihe etiketleniyor. **TE'den gelen tek bir okumayı kapanış diye kullanma** — gram/ons/kur çaprazıyla ya da altın/gümüş oranıyla doğrula.
- **`www.usagold.com` `EGRESS_BLOCKED` döndürdü (4 Ekim 2026).** USAGOLD'un günlük raporları `WebSearch` özetlerinden okunabiliyor, `WebFetch` ile sayfaya girilemiyor.
- **`www.isabullion.com` ve `mitrade.com` `ENOTFOUND` (DNS çözümlemesi) döndürdü (2 Kasım 2026).** İkisi de ilk kez denendi. Hata mesajı `EGRESS_BLOCKED` değil "host dışında/mevcut değil" şeklinde ama sonuç aynı — `WebSearch` özetiyle devam edildi.
- **`www.ekonomist.com.tr`, `www.hisse.net` ve `aposto.com` da `ENOTFOUND` döndürdü (13 Kasım 2026, ilk kez denendi).** `www.google.com` (Google Finance) da aynı gün yine `ENOTFOUND` ile bloklu çıktı — artık bu oturumda `WebFetch`'in hiçbir sitede çalışmadığını varsaymak, her gün tek tek denemekten daha verimli.
- **`www.24saatgazetesi.com`, `www.gcmyatirim.com.tr`, `www.steelradar.com` ve `www.fxstreet.com.tr` de `ENOTFOUND` döndürdü (19 Kasım 2026, dördü de ilk kez denendi).** `www.google.com` yine aynı gün bloklu çıktı. Bu oturumda `WebFetch`'in hâlâ hiçbir sitede çalışmadığı varsayımı doğrulanmaya devam ediyor.
- **`pricegold.net` ve `www.capital.com.tr` da `ENOTFOUND` döndürdü (25 Kasım 2026, ikisi de ilk kez denendi).** `www.google.com` yine aynı gün bloklu çıktı. `WebFetch`'in bu oturumda hiçbir sitede çalışmadığı varsayımı geçerliliğini sürdürüyor.
- **Bunun dışında `WebFetch` çoğu sitede çalışmıyor.** 25 Ağustos 2026'da denenen 10 adresin 10'u da bloklandı — resmî kaynaklar (TCMB, BEA) dahil. Varsayılan yöntem `WebSearch` özetleri olmalı; `WebFetch` sadece listede olmayan ve gerçekten kritik bir kaynak için tek denemelik son çare.
- **`arastirma.isyatirim.com.tr` (İş Yatırım Kapanış Raporu PDF) `ENOTFOUND` döndürdü (6 Aralık 2026, ilk kez denendi).** Kurumun günlük kapanış raporu `WebSearch` özetlerinden bulunamadı; veriler başka kaynaklarla (Foreks, BloombergHT, haber siteleri) doğrulandı.

---

## Günlük

Yeni kayıtlar en üste. Format: tarih, ne yanlıştı, doğrusu, nasıl yakalandı.

### 2026-12-26

**25 Aralık bülteninde gümüş "$42,62 ▲%3,12" yazılmıştı: Yahoo `SI=F`'in son değeri ($42,753) Mart kontratına (SIH27) geçmişti, önceki kapanış ($41,461) ise Aralık kontratının (SIZ26) bar'ıydı.** Aynı kontratla 24 Ara artışı ▲%2,26 (SIH27 41,807 → 42,753). Haftalık tablo hazırlanırken kontrat serileri karşılaştırılınca yakalandı, 26 Ara bültenine *Düzeltme* kondu. Brent'teki 18 Ara hatasının gümüşte tekrarı → kural 14 genişletildi. **Script düzeltme önerisi (kullanıcıya):** `SI=F`/`BZ=F`/`GC=F` için canlı değer ile önceki kapanışın aynı kontrata ait olduğunu kontrol et.

**Script'in haftalık sütunu Noel haftasında yanlış baz kullandı.** Uluslararası piyasaların son günü 24 Ara (Perşembe) olduğu için `hafta_ref` = 17 Ara oldu: S&P ▲%3,26 (doğrusu 18 Ara'ya göre ▲%1,78), ons ▼%2,35 (▼%0,85), 10 yıllık +6 bp (+5), DXY ▲%0,01 (▼%0,21), Brent "$88,22 ▼%1,61" (Mart kontratı + 17 Ara Şubat bazı; doğrusu Şubat $90,80 ▲%0,87). Kur tarafında 18 Ara FX bar'ı yine sabah değerindeydi (EUR/USD ▼%0,25 → doğrusu ▲%0,33). Gönderimden önce seriden düzeltildi → kural 11'e not. **Script düzeltme önerisi:** haftalık baz = önceki haftanın son işlem günü.

**28 Aralık'ta üç sorun birden tekrarladı (gönderimden önce düzeltildi, yeni kural yok):** `BZ=F` canlı değeri Mart'a ($88,17) geçmişken önceki kapanış Şubat'tı ($90,80) → sahte ▼%2,90; doğrusu BZG27 $90,68 ▼%0,13. `SI=F`'in 24 Ara bar'ı ($42,424) başka kontrata aitti → ▼%1,21; SIH27 ile ▼%1,97. 24 Ara FX bar'ı sabah değerindeydi → EUR/USD ▲%0,12 / euro/TL ▲%0,24 (DXY ▲%0,27 ile çelişiyordu); 26 Ara 00:00 TSİ bazıyla ▼%0,16 / ▲%0,02. Script düzeltmesi hâlâ bekliyor.
**30 Aralık'ta üçü yine tekrarladı (gönderimden önce düzeltildi):** Brent ▼%3,73 (Mart canlı / Şubat bazı) → BZG27 $88,12 ▼%1,40; gümüş ▲%1,21 (`SI=F` 29 Ara bar'ı $41,133, SIH27 $41,472) → ▲%0,38; 29 Ara FX bar'ı sabah değerinde → EUR/USD ▼%0,47 değil ▼%0,01 (DXY ▼%0,02 ile çelişki ele verdi), dolar/TL ▲%0,05, gram ▲%0,30. Ayrıca euro/TL kotasyonu (Yahoo 55,05, yerel 55,09) çaprazın (54,93) %0,2 üzerindeydi; script bunu ✓ saydı, bültende makas belirtildi.

**2 Ocak 2027 (devir çalışması):** Yılbaşı haftasında BIST scriptin 7 günlük bazıyla %6,02 çıktı; 25 Ara son kapanışına (11.073,50) göre doğrusu %6,22. Brent Mart kontratı uzlaşma fiyatları 88,22 → 90,33 (%+2,39), gümüş aynı Mart kontratı ve kurun saatlik önceki haftanın son verileri kullanıldı. Bilinen kural 11/14 vakasının tekrarı; bültende düzeltilen değerler kullanıldı.

### 2026-12-19

**12 Aralık Haftanın Özeti'nde Brent "$83,04 ▼%9,37" yazılmıştı: $83,04 Mart kontratının (BZH27) kapanışıydı, yüzde ise Şubat kontratının 4 Ara kapanışına ($91,63) göre hesaplanmıştı.** Ön vade Şubat (BZG27) haftayı $84,77'den ▼%7,49 kapatmıştı. Bugün `BZG27.NYM`/`BZH27.NYM` serileri karşılaştırılırken yakalandı, 19 Ara bültenine *Düzeltme* kondu. Script bugün de Brent'i $87,80 (Mart) verdi; tabloya Şubat uzlaşması $90,02 (haftalık ▲%6,19) kondu. Kural 14'ün Brent kontrat kontrolü **haftalık tabloda da** uygulanmalı.

### 2026-12-18

**`piyasa_verisi.py` Brent için sahte ▼%2,41 verdi: Yahoo'nun `BZ=F` serisi canlı değerde Mart kontratına (BZH27, $87,40) geçmişti, önceki kapanış ise Şubat kontratının uzlaşmasıydı (BZG27, $89,66).** ICE'de ön vade hâlâ Şubat (31 Ara'ya kadar). Saatlik seride gece boyunca $87,4'te hiç hareket olmaması ve Reuters/FPJ'nin "Brent %0,2–0,3 düşüşle ~$89,4" demesi ele verdi; `BZG27.NYM` / `BZH27.NYM` sembolleriyle doğrulandı. Doğrusu $89,40 ▼%0,29 (haftalık ~+%5,5). Gönderimden önce düzeltildi, dipnot düşüldü. → Kural 14'e eklendi. **Script düzeltme önerisi (kullanıcıya):** Brent'te `BZ=F` yerine ICE ön vadesine karşılık gelen kontrat sembolünü kullan ya da canlı değer ile önceki kapanışın aynı kontrata ait olduğunu kontrol et.

**Bir arama özeti haftalık işsizlik başvurularını "17 Aralık: 181 bin, önceki 195 bin" diye verdi;** ikinci aramada 181 binin 28 Kasım haftasına ait olduğu, 5 Aralık haftasının 193 bin olduğu görüldü. 12 Aralık haftası verisi doğrulanamadı, bültene girmedi (kural 8/11 ailesi).

### 2026-12-16

**`piyasa_verisi.py`'nin günlük yüzdeleri, Yahoo'nun 15 Aralık günlük kaydı yüzünden yanlıştı.** XU100.IS, DX-Y.NYB ve ^GSPC serilerinde 15 Ara bar'ı hiç yoktu (BIST "▲%0,23" 14 Ara kapanışına göreydi; doğrusu 10.896,56'ya göre ▲%0,13, AA ile teyit). USDTRY/EURUSD'nin 15 Ara "kapanışı" sabah seviyesinde kalmıştı (51,157 / 1,0743); saatlik seriye göre NY kapanışı ~51,26 / ~1,0767 → dolar/TL ▲%0,23 değil ▲%0,04, EUR/USD %0,00 değil ▼%0,22, euro/TL ▲%0,19 değil ▼%0,18 (yerel piyasa −%0,17 ile tutarlı). Yerel piyasa değişimiyle çelişki fark edilince saatlik seriyle düzeltildi, bültende dipnotla belirtildi. **Script düzeltme önerisi (kullanıcıya):** önceki kapanış için günlük bar'ın tarihini kontrol et; dünün bar'ı yoksa ya da FX kapanışı saatlik seriyle tutmuyorsa uyarı ver. Ders: script "Günlük" sütununu yerel piyasa "degisim" ve dünkü bültenle karşılaştır.
**17 Aralık'ta tekrarladı (→ kalıcı kural 14):** USDTRY/EURUSD'nin 16 Ara günlük bar'ı yine sabah değerinde (51,2349 / 1,0760) kaldı; script dolar/TL ▲%0,13, EUR/USD ▼%0,74, euro/TL ▼%0,50 verdi (DXY ▼%0,14 ile çelişiyordu). Saatlik seriye göre 00:00 TSİ kapanışı 51,2789 / 1,0670 / 54,6925 → doğrusu ▲%0,05 / ▲%0,09 / ▲%0,37 (yerel piyasa USD +%0,06, EUR +%0,31 ile tutarlı). Gönderimden önce düzeltildi, bültende dipnotla belirtildi. BIST, DXY, metaller ve Brent bar'ları bu kez doğruydu (Brent uzlaşması $86,18 iki kaynakla teyit).
**18 Aralık'ta üçüncü kez:** 17 Ara FX bar'ı sabah değerinde (51,256 / 1,0672 / 54,753); DXY ▼%0,53 iken EUR/USD'nin yatay görünmesi ele verdi. Script ▲%0,31 / ▲%0,53 / ▲%0,79 dedi; 00:00 TSİ bazıyla (51,3448 / 1,0728 / 55,1150) doğrusu ▲%0,13 / %0,00 / ▲%0,13, gram ▼%0,97 değil ▼%1,14. Gönderimden önce düzeltildi, dipnot düşüldü. Artık her gün beklenen bir durum — script düzeltmesi gerekli.
**19 Aralık (Cumartesi, haftalık):** 11 Ara FX bar'ı yine sabah değerindeydi (EUR/USD 1,0762; 00:00 TSİ 1,0786). Script haftalık EUR/USD ▼%0,86, euro/TL ▼%0,61 dedi (birbirini tutmuyordu); 00:00 TSİ bazıyla doğrusu ▼%1,09 / ▼%0,74, dolar/TL ▲%0,37. Haftalık yüzdeler de aynı hatadan etkileniyor.

### 2026-12-15

**14 Aralık bülteninde "Perşembe ECB, İngiltere ve Japonya merkez bankaları karar verecek" yazıldı; BoJ kararı Cuma 18 Aralık** (takvim.py: Cum 06:30 TSİ; BoJ toplantı takvimi 17–18 Aralık). 13 Aralık Haftaya Bakış doğruydu. Adım 0b'de yakalandı, 15 Aralık bültenine *Düzeltme* kondu. 7 Aralık'taki gün adı hatasının tekrarı → kalıcı kural 9.

**12 Aralık Cumartesi gözden geçirmesi, 11 Aralık'ta yayımlanan TCMB Aralık Piyasa Katılımcıları Anketi'ni kaçırdı;** plan varsayımlarında hâlâ Kasım anketi var (12 ay sonrası TÜFE %24,04 → doğrusu %24,11; 12 ay sonrası kur 60,77 → 61,89). Görüşleri değiştirmiyor (beklenen kur artışı ~%19 → ~%21, eşik %35). Plan dosyasına hafta içi dokunulmadı; **19 Aralık Cumartesi varsayımlar güncellenmeli.** Ders: Cumartesi gözden geçirmesinde anketin o ay yayımlanıp yayımlanmadığını kontrol et (genelde ayın 2. haftası Cuma).

### 2026-12-12

**Dolar planının "Kademeli al" koşulu (TCMB rezervlerinde bir ayda 20 milyar $ üstü düşüş) plan kurulduğunda zaten gerçekleşmişti, 7–11 Aralık bültenleri bunu görmedi.** Brüt rezervler 6 Kasım haftasında 161,06, 27 Kasım haftasında 136,66 milyar $ (3 haftada −24,4; veri 3 Aralık'ta açıklandı), 4 Aralık haftasında 140,25 (4 haftada −20,8). Günlük kontroller koşulu sadece son haftalık değişime bakarak değerlendirmişti. Cumartesi gözden geçirmesinde yakalandı; dolar Alma → Bekle yapıldı, koşullar yeniden yazıldı. Ders: "bir ayda X düşüş" tipi koşullarda son 4 haftalık veriyi geriye doğru karşılaştır.

### 2026-12-07

**5 ve 6 Aralık sabah bültenlerinde TCMB PPK kararı "10 Aralık Çarşamba" yazılmıştı; doğrusu 10 Aralık Perşembe, 14:00 TSİ** (`date -d 2026-12-10 +%A` → Thursday). 6 Aralık bülteni aynı metinde hem "perşembe TCMB" hem "10 Aralık Çarşamba" diyordu, yani aynı tarihe iki farklı gün adı verilmişti (SKILL Adım 2 madde 3). Haftaya Bakış takvimi doğruydu. Adım 0b'de önceki bültenler okunurken yakalandı ve 7 Aralık bültenine *Düzeltme* notu kondu. Kalıcı kural açılmadı: kural SKILL.md'de zaten var, bu kez uygulanmamıştı. Gün adı yazan her cümleyi `date` ile kontrol et.

### 2026-12-06

**Pazar günü (hafta sonunun ikinci günü) bülten yine 4 Aralık Cuma kapanışıyla yazıldı; dünkü (5 Aralık, Cumartesi) bültenle rakamlar birebir aynı kaldı çünkü aradan geçen sürede hiçbir piyasa açılmadı.** BIST (10.922,46 ▲%0,31, haftalık ▼%0,5), dolar/TL (50,99), euro/TL (çapraz: 1,084×50,99=55,27, dünkü 55,26 ile neredeyse örtüşüyor), ABD endeksleri (Nasdaq %2,37/Dow %0,77/S&P %1,47) ve Brent ($91,63 ▼%1,4) için bağımsız kaynaklarla (Foreks, BloombergHT, La Nación/Swissinfo, Nation Thailand) yeniden çapraz doğrulama yapıldı, hepsi dünkü bültenin rakamlarını teyit etti — tekrar değil, doğrulama. Bültende bu, "ikinci gündür kapalı, rakamlar dünkü bültenle aynı" notuyla açıkça belirtildi, sessizce kopyalanmadı. Hiç doğrulanmış sayısal hata çıkmadı, düzeltme notu konmadı. `arastirma.isyatirim.com.tr` ilk kez denendi ve `ENOTFOUND` döndü → Operasyon notlarına eklendi.

**Aynı gün (6 Aralık) öğleden sonra rutin elle, test amaçlı çalıştırıldı; ajan sabahki bülteni yanlışlıkla "hatalı format" saydı.** Hafta sonu formatları (Cumartesi "Haftanın Özeti", Pazar "Haftaya Bakış") SKILL.md'ye sabahki çalışmadan *sonra*, öğleden sonra eklendi; sabah 10:50 bülteni gönderildiği andaki SKILL.md'ye uygundu, hata değildi. Test çalışması bunu bilmediği için "Haftaya Bakış"ı yeni bir mail yerine sabahki thread'e "düzeltme" olarak gönderdi. → SKILL.md'ye "Aynı gün ikinci çalışma" kuralı eklendi (kullanıcı/inceleme, 6 Aralık). **Gerçek hata: ilk gönderimde `htmlBody`'ye HTML escape edilmiş yazıldı (`&lt;div&gt;...`)**, mail ham etiketleri metin olarak gösterdi. `get_thread` kontrolüyle hemen fark edildi ve aynı thread'e düzgün render edilen üçüncü mail gönderildi (kural 15 işe yaradı). → SKILL.md Tasarım bölümüne "HTML'i escape etmeden yaz, HTML içinde Markdown kullanma" notu eklendi.

### 2026-11-25

**`WebFetch` bu oturumda denenen tüm adreslerde (google.com, pricegold.net, capital.com.tr) başarısız oldu; genel/tarihsiz `WebSearch` sorguları da bugünün (25 Kasım) rakamlarını doğrudan vermedi — sorgulara site adı + tam tarih yazınca (örn. "25 Kasım 2026" + sözcü/diken/bursatv) bugünün gerçek açılış rakamlarına ulaşıldı.** Genel sorgular ("BIST 100 bugün kaç puan", "dolar ne kadar oldu") sürekli 1-3 hafta eski veya bir önceki yıla (2025) ait sonuçlar getirdi; arama motoru özetleri de bunu açıkça belirtip "bu veri 2025'e ait" diye uyardı. Site adı + tam tarihli başlık kalıbı (örn. "foreks ... gune basladi 25 11 26", "sözcü ... 25 kasim 2026") kullanılınca bugünün BIST açılışı (10.951,16, ▼%0,13), dünkü kapanışı (10.965,93, ▼%1,25) ve dolar/euro (50,68 / 55,45) rakamlarına ulaşıldı; iki ayrı site (Bursa TV, Borsatek) birbirine yakın rakam verince teyit sayıldı. Ons altın için de benzer şekilde "spot gold ounce today November 25 trading near" tarzı İngilizce sorgu, Türkçe sorguların bulamadığı güncel (~$3.550) rakamı getirdi. Yeni kural açılmadı (kurallar dolu, 15/15); bu zaten kural 5/9'un "WebSearch'le çöz" ilkesinin bir uzantısı ama teknik olarak not edilmeye değer: **tam tarih + site adı kombinasyonu, genel sorgulardan daha güvenilir sonuç veriyor.**

**PCE takvimi iki bağımsız kaynakla (bir ekonomik takvim sitesi + BEA'nın Eylül verisi sayfasındaki "previous/next release" alanı) çapraz doğrulandı; ikisi de 25 Kasım 2026 8:30 ET (16:30 TSİ) diyordu.** Ayrıca bir üçüncü kaynak Aralık PCE'nin FOMC'den (9 Aralık) iki hafta önce (23 Aralık) yayımlanacağını belirterek tutarlılığı destekledi. Dünkü bültenle de (aynı tarih/saat) örtüştüğü için yüksek güvenle kullanıldı.

### 2026-11-19

**`WebFetch` bu oturumda denenen 5 adresin 5'inde de başarısız oldu — dördü ilk kez denendi.** `www.google.com` (Google Finance), `www.24saatgazetesi.com`, `www.gcmyatirim.com.tr`, `www.steelradar.com` ve `www.fxstreet.com.tr` hepsi `ENOTFOUND` döndürdü. Son dördü daha önce listede yoktu. → Operasyon notlarına eklendi; bülten tamamen `WebSearch` özetleriyle yazıldı.

**BIST 100 için gün içi canlı seviye yine bulunamadı; açılış rakamı (11.513,90 ▲%0,32) kullanıldı ve nedeni bültende belirtildi.** Borsa 10:00'da açılmıştı, bülten 10:3x TSİ'de yazıldı (SKILL Adım 2 madde 7 kapsamında); ancak WebSearch özetlerinde sadece açılış verisi vardı, gün ortası rakamı hiçbir aramada çıkmadı. Açılış rakamı önceki günün kapanışıyla (11.477,41) çarpma testiyle doğrulandı (11.477,41 × 1,0032 = 11.514,1 ✓). Yeni kural açılmadı — kurallar dolu (15/15) ve mevcut 9. kural zaten "erişilemiyorsa nedenini bültende yaz" diyor.

**Gümüş ve Brent için güncel/güvenilir bir rakam bulunamadı; ikisi de açıkça işaretlenerek eski/türetilmiş veriyle verildi.** Gümüşte dolar bazlı doğrudan bir kotasyon çıkmadığı için altın/gümüş oranıyla (~76-77, son günlerin bültenlerindeki örtük oranı) türetildi ve "oran çaprazı" notuyla belirtildi. Brent için en son doğrulanabilen rakam 17 Kasım sabahına aitti (~$92,05); 18-19 Kasım için hiçbir arama sonuç vermedi, bültende tarihiyle birlikte "en son doğrulanan" diye verildi. Yeni kural açılmadı; mevcut "bulamıyorsan uydurma, belirt" ilkesi (Adım 2 madde 8) yeterli.

### 2026-11-13

**`WebFetch` bu oturumda denenen 5 adresin 5'inde de başarısız oldu — üçü ilk kez denendi.** `www.google.com` (Google Finance, iki kez), `www.ekonomist.com.tr`, `www.hisse.net` ve `aposto.com` hepsi `ENOTFOUND` döndürdü (önceki günlerdeki `EGRESS_BLOCKED` ile aynı pratik sonuç — erişim yok). Üçü (ekonomist.com.tr, hisse.net, aposto.com) daha önce listede yoktu. → Operasyon notlarına eklendi.

**12 Kasım bülteni gibi, bu sabah da `WebSearch` saat 10:30-11:00 TSİ civarında "bugünün" (13 Kasım) rakamlarını doğrudan vermiyordu — ama dünkü bültenden farklı olarak bu kez tarihli/numaralı arama varyasyonlarıyla (örn. "nid12112026" tarzı URL kalıpları, "güne nasıl başladı" formülü, kurum adı + spesifik rakam aramaları) güncel veriye ulaşıldı.** Özellikle önemli: Nvidia CEO'su Jensen Huang'ın 12 Kasım'da istifa ettiği haberi ilk aramalarda çıkmadı (en güncel sonuçlar 9 Kasım'daki "soruşturma açıldı" haberiyle sınırlıydı); SEC 8-K dosyasını doğrudan arayınca ("Jensen Huang Nvidia CEO resigns November 2026") birincil kaynaktan teyit edildi. **Ders: büyük/sürpriz bir gelişme arandığında ("X istifa etti", "Y battı" gibi) şirketin resmi başvurusunu (8-K, KAP, TCMB duyurusu) doğrudan aramak, haber sitelerinin henüz indekslemediği olayları da yakalayabiliyor.** Yeni kalıcı kural açılmadı (kurallar dolu, 15/15); bu zaten kural 5/9'un "WebSearch'le çöz" ilkesinin bir uzantısı.

**ABD 10 yıllık tahvil faizi, dolar endeksi ve Brent için tek bir AI-özet araması çok yüksek/tutarsız rakamlar verdi (10 yıllık %5,10+, DXY 103,24 "19 ayın zirvesi", Brent $95,8 "+%3,3 Hürmüz Boğazı") ve bu rakamlar başka aramalarla doğrulanamadı.** Önceki günlerin bilinen seviyeleriyle (10 yıllık ~%4,87, DXY ~101,6) karşılaştırıldığında sıçrama çok büyük görünüyordu; ikinci/üçüncü aramalar bu üç rakam için hiçbir bağımsız teyit getirmedi. Bültende üçü de "veri yok" olarak bırakıldı, uydurma/tahmini rakam yazılmadı (SKILL Adım 2 madde 8). Yeni kural açılmadı — mevcut "tek kaynak doğrulanamıyorsa yazma" ilkesi yeterli.

### 2026-11-09

**Süreklilik kontrolünde (Adım 0b) 8 Kasım bültenindeki bir biçimlendirme hatası fark edildi — henüz günlüğe işlenmemişti.** 8 Kasım'ın ilk gönderiminde kart div'lerine (`border-radius:10px;padding:16px...`) `background-color` yazılmamıştı; kartlar sayfanın `#f4f4f2` arka planıyla aynı renkte kaldığı için görünmez oldu. Aynı thread'e düzeltilmiş (background-color'lar eklenmiş) bir takip maili gönderilerek sorun giderilmişti ama bu hiç kayda geçmemiş. Bugünkü bültende şablon, düzeltilmiş (background-color'lı) hâliyle kopyalanıp gönderildi ve `get_thread` ile doğru render edildiği teyit edildi. **Not: 6 Kasım bülteninin de kart div'lerinde aynı eksik var (background-color yok) ama o gün için düzeltme maili atılmamış** — geriye dönük düzeltme yapılmadı (SKILL.md'de "sessizce değiştirme, düzeltme notu koy" kuralı geriye dönük zaten gönderilmiş eski bültenler için yeni bir aksiyon gerektirmiyor, sadece bugünkü/yarınki bültenle ilgili bir hata varsa not düşülür; 6 Kasım'daki görsel kusur sayısal bir hata olmadığı için bugünkü bültene Düzeltme notu konmadı). → Yeni kalıcı kural 2; eskiyen kural 2 (altın zirveleri, zaten SKILL.md'de yazılı) çıkarıldı.

### 2026-11-02

**İki yeni bloklu domain bulundu; `WebFetch` bugün denenen 4 adresin 4'ünde de başarısız oldu.** `www.isabullion.com` ve `mitrade.com` ilk kez denendi, ikisi de DNS çözümlemesinde (`ENOTFOUND`) başarısız oldu — `www.google.com` ve `www.kitco.com` zaten bilinen bloklu adreslerdi. Sonuç: ons altın, gümüş, Brent, ABD 10 yıllık faiz ve dolar endeksi için cuma (30 Ekim) kapanışından daha güncel, doğrulanabilir bir Pazartesi rakamı bulunamadı; bültende bu durum açıkça belirtildi ve bu kalemler cuma seviyeleriyle verildi. BIST 100 (açılış) ve dolar/TL (serbest piyasa, tarihli Türkçe haber siteleri üzerinden) için güncel rakam bulunabildi. → Operasyon notlarındaki bloklu domain listesi güncellendi.

### 2026-10-04

**Arama motoru, "Cumartesi" gün adıyla eşleşen bir ayı önceki haberi bugünkü gelişme gibi sundu — bültene girmeden yakalandı.** "Hürmüz Boğazı İran tanker gerilimi Saturday October 3 2026" sorgusu, İran'ın ABD donanma gemilerine balistik füze attığı ve ABD'nin karşılığında 3 İran tankerini vurduğu haberi getirdi; başlıkta "Saturday" geçiyordu ve olay bugünün (4 Ekim Pazar, bülten hafta sonunun ikinci günü olduğu için Cumartesi'ye atıfla aranmıştı) gelişmesi gibi göründü. Kaynak URL'leri incelenince haberin **5 Eylül 2026** tarihli olduğu ortaya çıktı — 5 Eylül 2026 da bir Cumartesi (`date -d` ile doğrulandı), yani arama motoru gün adını eşleştirip bir ay eski bir askeri çatışmayı güncelmiş gibi sunmuş. Bültene hiç girmedi. **Ders: bir haberde yalnızca gün adı geçiyorsa (ay/yıl yok) ve o gün adı sorguda da varsa, haberin asıl tarihini URL'den veya metninden doğrulamadan "bugün" sayma** — kural 8/12/13'ün tarih-karıştırma ailesine yeni bir varyant. Kalıcı kurallar dolu (15/15), yeni madde açılmadı; mevcut "çarpma testi" felsefesi genelleştirilerek haber tarihlerine de uygulanabilir.

**Ons altının 2 Ekim Cuma kapanışı için yön bile çelişkiliydi (±%0,2 değil, yukarı/aşağı) — USAGOLD başlığıyla çözüldü.** Bazı kaynaklar $4.140-4.141 (▼%0,9) verirken, USAGOLD'un günlük raporu "Physical Gold Climbs To $4,192 As Payrolls Miss Cools October Rate-Hike Bets" başlığıyla ▲yönü ve zayıf istihdam verisi mekanizmasını doğrudan teyit etti; bu, önceki bültenin kendi anlatısıyla ($4.186 ▲%0,2) örtüşüyordu. Düşüş rakamları kullanılmadı. Yeni kural açılmadı; USAGOLD zaten güvenilir kaynaklar arasında.

### 2026-09-20

**Dünkü (19 Eylül) bültende ABD borsa kapanışları bir gün bayattı — perşembe (17 Eylül) Fed sonrası rallisi cuma (18 Eylül) kapanışı diye yazılmıştı.** Dünkü bültende "S&P %1,1, Nasdaq %1,7, Dow %0,6, haftayı kazançla tamamladı" denilmişti; bu yüzdeler birebir 17 Eylül kapanışına (S&P 7.637,76 ▲%1,14, Nasdaq 26.418,30 ▲%1,69, Dow 51.778,04 ▲%0,61) aitti. Gerçek 18 Eylül kapanışı S&P 7.650,50 (▲%0,17), Nasdaq 26.522,55 (▲%0,39), Dow 51.682,64 (▼%0,18) — hafta genelinde sadece Nasdaq kazançlıydı (+%0,7), Dow üçüncü kez üst üste kayıplı hafta yaşadı (-%1,7), S&P hafif eksideydi (~-%0,1). Zincirleme puan testiyle doğrulandı (7.637,76×1,0017≈7.651 ✓, 26.418,30×1,0039≈26.521 ✓, 51.778,04×0,9982≈51.685 ✓) ve bugünkü bültene Düzeltme notu kondu. Yeni kural açılmadı — kural 13/14'ün "dünkü bültenin kendisiyle karşılaştır" testi bu hatayı zaten kapsıyordu, bu kez uygulanınca yakalandı.

### 2026-09-14

**Google Finance yine bloklu; iki yeni bloklu domain bulundu.** `www.google.com` (XU100/USD-TRY/EUR-USD) yine `EGRESS_BLOCKED` döndü. Ayrıca `www.doviz.com` ve `www.sozcu.com.tr` ilk kez denendi, ikisi de bloklandı — BIST için 09:30 açılış sonrası daha güncel bir gün içi rakam aranırken. Tabloya 09:30 açılış verisi (14.339,28, ▼%0,88) kondu ve çarpma testiyle doğrulandı (14.467,25 × 0,9912 = 14.339,4 ✓); nedeni bültende açıkça yazıldı. → Operasyon notları güncellendi.

**Gümüş için çelişen okumalar yine gram/ons/kur çaprazıyla ayıklandı.** Bir arama sonucu "16:38 itibarıyla $64,53" verdi ama saat damgası mevcut TSİ'den ileriydi (muhtemelen cuma gününe ait bayat veri) — kullanılmadı. Doviz.com'un gram gümüş (₺99,48) ve doğrudan verdiği ons/dolar paritesi (~$63,6) birbirini tuttuğu için o kullanıldı. Yeni kural açılmadı; kural 13 zaten kapsıyor.

**Dünkü (13 Eylül) bültende düzeltilecek bir hata çıkmadı.** Cuma kapanış rakamları (BIST 14.467,25, altın $4.385,6/₺6.850, gümüş $64,90, ABD 10 yıllık %4,95, dolar endeksi 99,1) bugünkü araştırmayla tutarlı çıktı; bugünkü değerlerin implied cuma bazları (ör. dolar endeksi 99,1×1,003=99,4, EUR/USD çaprazı) bu rakamlarla örtüştü.

### 2026-09-12

**11 Eylül bülteninde 10 Eylül ABD borsa kapanışları yanlıştı.** Dün Dow 52.380,66 (▼%0,8), S&P 7.636,36 (▼%0,5), Nasdaq 26.253,34 (▼%0,6) yazılmıştı. 11 Eylül kapanışları (Dow 52.573,29 +509,19 puan, S&P 7.656,98 +65,28 puan, Nasdaq 26.333,04 +251,31 puan) üç bağımsız kaynakla (Yahoo, ABC News wire, stockmarketwatch) doğrulandıktan sonra nokta değişimini geriye çıkarınca gerçek 10 Eylül kapanışı ortaya çıktı: Dow 52.064,10 (▼316,56 puan, %0,6), S&P 7.591,70 (▼44,66 puan, %0,6), Nasdaq 26.081,72 (▼171,62 puan, %0,7) — üçü de ayrıca "S&P dördüncü gün üst üste kayıp" anlatısıyla tutarlı. Bugünkü bültene *Düzeltme* notu kondu. Hata muhtemelen 10 Eylül çalışmasında bir haber sitesinin gün içi/yanlış okumasının kapanış diye kullanılmasından kaynaklandı ama kaynağı geriye dönük tespit edilemedi. **Yeni kural açılmadı** — kural 13'ün "puan değişimi ÷ seviye" testi zaten bu tür hataları yakalamak için var, bir sonraki çalışmada aynı teste tabi tutulmalı.

**Altın/gümüş için çelişen okumalar yine altın/gümüş oranıyla ayıklandı.** 11 Eylül için ons $4.324,79 (bazı TR kaynakları, muhtemelen CPI öncesi/bayat) ile $4.385,61 (USAGOLD, CPI sonrası, gram/USDTRY çaprazıyla ₺6.852 hesaplanarak ₺6.842 TR kapanışına yakın çıktı) arasında ayrıştı; USAGOLD'un yayımladığı 67,6 oranı ve gümüş $64,90 rakamıyla iç tutarlılığı ($4.385,61/67,6=$64,87≈$64,90) daha güçlü olduğu için o kullanıldı. riotimesonline yine tutarsız rakamlar verdi ($4.348 "cuma kapanışı", $4.461 "cumartesi") — kullanılmadı, kural 5/13 zaten kapsıyor.

### 2026-09-07

**E-postanın HTML gövdesi yerine literal `$(cat file)` metni gönderildi.** İlk gönderimde `send_message` aracının `htmlBody` parametresine, içeriği doğrudan yazmak yerine bir shell komut ikamesi gibi `$(cat file)` yazıldı — araç bunu genişletmedi, string olarak olduğu gibi gönderdi, alıcılar bozuk bir HTML gördü (düz metin gövdesi doğruydu). Hata, gönderim sonrası `get_thread` ile mesaj kontrol edilince fark edildi (`htmlBody` alanında birebir `$(cat file)` görüldü). Aynı thread'e tam HTML içeriğiyle düzeltilmiş bir e-posta gönderildi ve düzeltme notu eklendi. **Ders: araç parametrelerine placeholder değil, gerçek içerik yazılmalı; gönderim sonrası kontrol zorunlu tutulmalı.** → Yeni kural 15 (eski 9-10 birleştirilip SKILL.md'ye taşınan kısımlar kısaltıldı, kurallar dolu kalmaya devam ediyor).

### 2026-09-05

**Reuters/CNBC'nin altın-gümüş rakamları gün ortası okumasıydı, kapanış değil.** 4 Eylül için "spot altın %2,2 düşüşle $4.376,04", "gümüş %3 düşüşle $64,92" verildi. Bu rakamlar tarım dışı istihdam verisinin (162 bin, beklenti 53 bin) hemen ardındaki satış dalgasına aitti; altın kapanışa doğru kaybının bir kısmını geri aldı. Gerçek kapanış iki bağımsız testle bulundu: gram/ons/kur çaprazı (₺6.890 × 31,1035 ÷ 48,44 = **$4.424**) ve altın/gümüş oranı (kaynağın yayımladığı cuma oranı 66,97 × gümüş $66,15 = **$4.430**). Tabloya $4.428 kondu. **Ders: bir metal fiyatının yanındaki "%X düştü" ifadesi haberin yazıldığı andaki okumadır; sert veri günlerinde gün içi hareket kapanışın 1 puan üstünde/altında olabiliyor.**

**riotimesonline perşembe kapanışını "cuma" diye servis etti.** "Gold at US$4,480, Silver US$66.37 as Dollar Eases (Friday, September 4)" başlığındaki rakamlar 3 Eylül kapanışıydı (dünkü bültende $4.478 olarak kayıtlı) ve yön de tersti — cuma günü dolar zayıflamadı, güçlendi. Dünkü bültenle karşılaştırma anında eledi. → Kural 14 yine işe yaradı.

**AA'nın haftalık gram altın yüzdesi (%−3,77) hiçbir bilinen bazla tutmadı.** 6.890 ÷ 0,9623 = ₺7.160 baz veriyor; oysa 28 Ağustos gram kapanışı çapraza göre ~₺6.920 (4.464 × 48,24 ÷ 31,1035), Türk kaynaklarının verdiği gün sonu ise ₺7.087'ydi. AA kendi kotasyon serisini karşılaştırdığı için haftalık yüzdesi bültenin diğer rakamlarıyla uyumsuz. Rakam kullanılmadı, gram için sadece günlük değişim verildi. **Ders: AA'nın haftalık performans tablosundaki seviyeler (BIST, dolar) doğrulanıyor ama altın yüzdeleri doğrulanamıyor — seviyeyi al, yüzdeyi kendin hesapla.**

**Bir arama sonucu başka bir yıla ait "rekor kapanış" haberini 4 Eylül 2026 sonucu diye getirdi.** NBC'nin "S&P 500, Nasdaq post record closes Friday as jobs report raises Fed rate cut hopes" başlığı, faiz *artırımı* tartışılan 2026 rejiminde mekanizma olarak da imkânsızdı. **Ders: bir başlık günün mekanizmasının tersini söylüyorsa (artırım rejiminde "indirim umudu") önce tarihini sorgula.** Doğru veri üç kaynakta birleşti ve çıkarma testiyle doğrulandı: S&P 7.747,71 − 29,11 = 7.718,60 ✓, Nasdaq 26.584,06 − 77,07 = 26.506,99 ✓, Dow 53.686,11 − 271,86 = 53.414,25 ✓.

**Euro/TL'de kural 15 temiz sonuç verdi.** Bir Türk kaynağı "kapanış 56,3817" dedi; çarpım 1,1611 × 48,44 = **56,24** ve AA'nın 56,26'sı ile birleşti — yani 56,38 gün içi zirveydi (kaynağın kendi verdiği gün içi bant 55,97–56,45). Tabloya 56,25 kondu, makas açılmadı.

**Google Finance üst üste onuncu gün bloklu.** Cumartesi olduğu için gün içi veriye ihtiyaç yoktu; bülten 4 Eylül kapanışlarıyla yazıldı ve bu açıkça belirtildi. BIST kapanışı iki testle doğrulandı: 13.932,46 + 79,95 = 14.012,41 ✓ ve haftalık 14.641,56 × 0,957 = 14.012,0 ✓ (%−4,30).

### 2026-09-04

**Arama motoru 2 Eylül ABD kapanışlarını üç ayrı aramada "3 Eylül kapanışı" diye verdi.** S&P 7.666,60 / Nasdaq 26.217,83 / Dow 53.061,95 üçü de dünkü bültende 2 Eylül kapanışı olarak yazılıydı — bire bir aynı olmaları bayatlığı anında ele verdi. Tuzağın kaynağı kısmen başlık formatı: "Stock Market News for Sep 3, 2026" tipi yazılar bir **önceki** günün kapanışını raporluyor. Gerçek 3 Eylül kapanışları (S&P 7.747,71 ▲%1,06 · Nasdaq 26.584,06 ▲%1,40 · Dow 53.686,11 ▲%1,18) çıkarma testiyle doğrulandı: 53.686,11 − 624,16 = 53.061,95 ✓. → Kural 14 ABD endeks kapanışlarını kapsayacak şekilde genişletildi.

**Brent'te dört farklı okuma çıktı, uzlaşma sayısı uydurulmadı.** 3 Eylül için $95,25 (TE), $95,60 (kasım vadeli uzlaşma), $95,82 (Convex) ve "$99,38 gün içi zirve" (cryptobriefing) geldi; bugün için $95,04, $95,24 (açılış) ve $95,70. Tabloya ~$95,3 kondu ve okumaların $95,0–95,7 arasında ayrıştığı bültende açıkça yazıldı. → Kural 15'in "çözemiyorsan makası belirt" hükmü uygulandı, yeni kural açılmadı.

**Dünkü bültende düzeltilecek doğrulanmış bir hata çıkmadı.** Euro/TL'de dün açık bırakılan makas bugün kapandı (piyasa 56,326 · çapraz 56,301, %0,04 fark); dünkü 56,16 kotasyonu, gün içinde EUR/USD'nin %0,35 yükselmesiyle 56,33 kapanışına oturdu — yani kotasyon öndeydi, yanlış değildi. Brent'in dünkü $94,52'si de gün içi bir okuma olabilir; doğrulanamadığı için düzeltme yazılmadı.

**Google Finance üst üste dokuzuncu gün bloklu.** BIST için 10:15 gün içi seviyesi (13.911,44 ▼%0,15) arama özetlerinden alındı ve çarpma testiyle doğrulandı (13.932,46 × 0,9985 = 13.911,6 ✓). Haftalık %4,84 kaybı da 28 Ağustos kapanışıyla test edildi (14.641,56 × 0,9516 = 13.932,9 ✓). Yedi yeni bloklu domain. → Operasyon notları güncellendi.

### 2026-09-03

**Euro/TL'de piyasa kotasyonu ile parite çaprazı bugün tutmadı; hangisinin yanlış olduğu çözülemedi.** Beş ayrı Türk kaynağı euro/TL için 56,16–56,24 verdi, ama USD/TRY 48,317 × EUR/USD 1,1586 = 55,98 — yani %0,35 makas. Dolar/TL iki bağımsız yolla doğrulandı (Türk kotasyonu 48,3130/48,3150 ve gram altın çaprazı 48,32), parite de dolar endeksiyle (99,51 ▼%0,05) tutarlıydı; dolayısıyla sapma euro kotasyonunda. Dün aynı test tam tutuyordu (55,95 / 48,29 = 1,1586). Kotasyon tabloya kondu, çaprazın verdiği 55,98 de dipnotta yazıldı. → Kural 15'e "çözemiyorsan makası bültende belirt" eklendi.

**markets.com gümüş fiyatı ile altın/gümüş oranını karıştırdı.** "Silver firms to $67.10 and the gold-silver ratio compresses to 66" dedi; gerçekte tersi — ons gümüş ~$65,8 ve oran ~67,3. Gram gümüş çaprazıyla yakalandı: ₺102,2186 × 31,1035 ÷ 48,317 = $65,80, halktv de "ons gümüş 66 dolara" diyordu. $67,10 kullanılsaydı gümüş sahte bir %2,6 sıçrama gösterirdi. → Yeni kural açılmadı; kural 11 + gram/ons çaprazı yetti.

**Gram/kur çaprazının geriye doğru da çalıştığı doğrulandı.** Bugünkü gram (₺6.875, ▲%0,9) önceki kapanışı ₺6.813 ima ediyordu; 6.813 × 31,1035 ÷ 48,33 = $4.384,6 çıktı ve bu CNBC/Fortune'un 2 Eylül için verdiği $4.386 ile bire bir tuttu. Yani **ons kapanışı doğrudan bulunamadığında, ertesi sabahki gram fiyatı ve günlük yüzdesinden türetilebiliyor.**

**Arama sonucu EUR/TRY için 53,25 verdi — haftalarca eski.** Investing/Xe sayfalarından gelen bu rakam bilinen 55,9–56,2 bandının çok altındaydı, kullanılmadı. Dünkü bültenle karşılaştırma anında eledi.

**Google Finance üst üste sekizinci gün bloklu.** `www.google.com` ve `tr.tradingeconomics.com` `EGRESS_BLOCKED` döndü; BIST gün içi yine doğrulanamadı, tabloya bugünkü açılış (14.081,17, ▲%0,22) kondu ve nedeni bültende yazıldı. 2 Eylül kapanışı (14.050,56, ▼%1,25) çıkarma ve çarpma testiyle iki kez doğrulandı: 14.229,01 − 178,45 = 14.050,56 ve 14.050,56 + 30,61 = 14.081,17. → Operasyon notları güncellendi.

**Dünkü bültende düzeltilecek bir hata çıkmadı.** Brent için yazılan "$96,6 ▲%2+" şüpheliydi (2 Eylül uzlaşması $95,38), ama AA kaynaklı haber 2 Eylül gün içi zirvesinin $96,99 olduğunu doğruladı — rakam gerçek bir gün içi okumaydı, bayat değildi.

### 2026-09-02

**Arama motoru TİM'in ağustos 2025 ihracat verisini "bugün açıklanan ağustos 2026 verisi" diye verdi.** İki ayrı arama "ağustos ihracatı 21,8 milyar dolar, ocak-ağustos 178,1 milyar dolar, son 12 ay 269,2 milyar dolar" dedi. Kümülatif testle yakalandı: 2026 ocak-temmuz ihracatı 161,5 milyar dolar, yani ocak-ağustos ~183,6 olmalı — 178,1 tutmuyor (178,1 = 156,2 + 21,8, yani 2025). Doğrusu: **ağustos 2026 ihracatı 22,1 milyar dolar, %2,4 artış, tüm zamanların en yüksek ağustos rakamı.** Yanlış rakam bültene girmedi. → Kural 12 kurum kümülatif verilerini kapsayacak şekilde genişletildi.

**Ons altının 1 Eylül kapanışı için üç farklı rakam çıktı; altın/gümüş oranı ayıkladı.** $4.374,54 (USAGOLD), $4.362 (Türk kaynağı 18:20 TSİ) ve $4.328 (LiteFinance). USAGOLD oranı da yayımlamıştı: 1 Eylül 67,55, 31 Ağustos 66,84. Bugün 10:00'daki Türk kotasyonları 4.321,47/63,95 = 67,58 verdi — yani oran sabit kalmış, dolayısıyla kapanış $4.374 civarı. $4.328 kullanılsaydı oran 66,8'e düşerdi ki bugünkü okumayla çelişirdi. → **Ders: bir metal kapanışı belirsizse, kaynağın yayımladığı altın/gümüş oranı en hızlı ayıklayıcı.** Ayrı kural açılmadı; 2026-08-31 kaydındaki oran testinin aynısı.

**Google Finance üst üste yedinci gün bloklu; BIST gün içi yine doğrulanamadı.** Denenen 5 adres (www.google.com, borsaningundemi.com, priceofoil.com, usagold.com, convextrade.com) `EGRESS_BLOCKED` döndü. Tabloya bugünkü açılış (14.116,29, ▼%0,79) kondu ve nedeni bültende yazıldı. Ayrıca arama özetleri 1 Eylül kapanışını (14.229,01) ve o günün sektör rakamlarını (bankacılık ▼%0,85, bilişim ▼%2,76) "2 Eylül" diye sundu; çarpma testiyle 1 Eylül'e ait oldukları görüldü (14.334,06 × 0,9927 = 14.229,0) ve o şekilde kullanıldı. → Operasyon notları güncellendi.

### 2026-09-01

**Trading Economics aynı çalışmada altın ve gümüş için birbirini tutmayan rakamlar verdi.** Altın: "$4.450,95 (31 Ağu)" ve "$4.456,86 (1 Eylül)"; gümüş: "$67,11 (31 Ağu, %+1,09)", "$66,61 (1 Eylül, %+0,14)" ve "$66,2 salı, iki haftanın dibi". Doğru seviye gram/ons/kur çaprazıyla bulundu: ₺6.877,84 × 31,1035 ÷ 48,274 = $4.431,5, yani Türk kaynaklarının verdiği ons $4.433 doğru, TE'nin $4.456'sı değil. Gümüş altın/gümüş oranıyla ayıklandı (4.433/66,6 = 66,6; dün 66,8). → Operasyon notlarına eklendi; yeni kalıcı kural açılmadı, mevcut çapraz kontroller yetti (kurallar dolu, 15/15).

**Google Finance üst üste altıncı gün bloklu; BIST gün içi yine doğrulanamadı.** Tabloya bugünkü açılış (14.324,75, ▼%0,06) kondu ve nedeni bültende yazıldı. İlgili bir gözlem: dünkü bülten de sadece açılışı (14.604,26, ▼%0,25) verebilmişti, oysa 31 Ağustos seansı **%2,10 düşüşle 14.334,06'dan** kapandı — yani gün içi veri alınamadığında bültenin BIST tablosu günün asıl hikâyesini kaçırabiliyor. Bugün bu, gelişmeler bölümüne ayrı madde olarak kondu. → Operasyon notları güncellendi.

### 2026-08-31

**Dünkü (30 Ağustos) bültende euro/TL cuma "kapanışı" 56,24 yazılmıştı — bu cuma sabahı 11:02 kotasyonuydu.** Hata bültenin kendi tablosundan görülebiliyordu: 56,24 / 48,24 = 1,1658, oysa aynı tabloda parite 1,1597 yazıyordu. Cuma günü EUR/USD %0,57 gerilediği için gerçek kapanış ~55,9'du (48,24 × 1,1583). Bugün 55,96 görülünce "%0,5 düşüş" gibi sahte bir hareket çıktı; çarpım testiyle yakalandı ve bültene *Düzeltme* kondu. → Yeni kural 15.

**Aynı bültende gümüşün cuma kapanışı $66,15 yazılmıştı; gerçek kapanış ~$67,0.** Üç bağımsız kaynak birleşti: Forbes 28 Ağustos için $67,10, JM Bullion pazar gecesi $67,04, BusinessToday 31 Ağustos "%0,83 düşüşle $66,44" (ima edilen baz $66,99). Altın/gümüş oranı da doğruladı: 4.464/67,0 = 66,6 ve 4.439/66,44 = 66,8. $66,15 gün içi bir dip okumasıydı. → Düzeltme notu kondu; ayrı kural açılmadı, oran testi işe yaradı.

**Brent'te ay sonu vade rulosu sahte bir yüzde üretiyordu.** Cuma tablosundaki $89,31 ekim kontratıydı; bugün ön vade kasım oldu. CNBC (%+1,54 → $89,46) ve Trading Economics (%+2,93 → $90,69) farklı rakamlar verse de ikisinin ima ettiği baz aynıydı ($88,10–88,11) — yani kasım kontratının cuma uzlaşması. Tabloya "kasım vadeli" notu düşüldü. → Kural 15'e vade kontrolü eklendi.

**Google Finance üst üste beşinci gün bloklu; `WebFetch` yine hiçbir adreste çalışmadı.** BIST için doğrulanabilen en güncel rakam bugünkü açılış (14.604,26, ▼%0,25) oldu, nedeni bültende yazıldı. İki yeni bloklu domain: business-standard.com, finans.cnnturk.com. → Operasyon notları güncellendi.

### 2026-08-30

**Dünkü (29 Ağustos) bültende ABD tahvil faizleri ve dolar endeksi bir gün bayattı — kural 14 vardı, uygulanmadı.** 10 yıllık "%4,68 yatay", 2 yıllık "%4,30 (~6 bp artış)" ve dolar endeksi "99,46 ▲%0,35" yazılmıştı. 28 Ağustos Cuma kapanışları %4,73, %4,34 ve ~99,6'ydı; yazılan rakamlar perşembe kapanışı ya da gün içi okumalardı. Kaynaklar: Advisor Perspectives/Trading Economics (10y %4,73), Investrade market review (2y +12 bp, DXY +%0,5 → 99,65), Reuters (DXY 99,57, EUR/USD 1,1597). Bugünkü bültene *Düzeltme* notu kondu. → Kural 14'e dolar endeksi ve "yatay yazmadan önce ikinci kaynak" eklendi.

**Metal kapanışları yine gram/ons çaprazıyla ayıklandı.** Cuma için beş farklı ons rakamı çıktı: $4.608 (USAGOLD, gün ortası), $4.631,5 (Convex), $4.582 (Türk kaynakları), $4.576 (Reuters 07:00 TSİ), $4.531 (gün içi dip iddiası). Türk kaynakları gram için "gün sonu kapanış ₺7.087" diyordu ama bu Türkiye piyasasının 18:00 kapanışı, yani Warsh konuşmasının etkisi tam oturmadan önceki değer. Hafta sonu kotasyonu ₺6.908 ile çapraz: 6.908 × 31,1035 ÷ 48,24 = $4.454 → ons kapanışı ~$4.464 doğrulandı. → Yeni kural açılmadı; SKILL Adım 2 çaprazı yeterli. Not: **canlı fiyat sayfaları (apara, sabah finans) hafta sonu bayat değer gösteriyor** — apara 30 Ağustos'ta gram için ₺7.112 veriyordu.

**Google Finance üst üste dördüncü gün bloklu.** → Operasyon notları güncellendi.

### 2026-08-29

**Dünkü (28 Ağustos) bültende Brent ve kurlar bir gün bayattı.** Brent "$88,2 ▼%0,3" yazılmıştı; Reuters uzlaşma verisine göre 28 Ağustos kapanışı $89,31 (▼39 sent, %0,43) ve dolayısıyla 27 Ağustos uzlaşması $89,70'ti. Aynı şekilde dolar/TL 48,14 ve euro/TL 56,10 yazılmıştı; bunlar 27 Ağustos seviyeleriydi, cuma sabahı kurlar zaten 48,24 ve 56,24'tü. Bugünkü bültene *Düzeltme* notu kondu. → Yeni kural 14: bayatlık testi kur ve emtiaya da uygulanmalı.

**Cuma kapanışı haftalık yüzdeyle doğrulandı.** Arama motorları yine 27 Ağustos kapanışını (14.575,51) "28 Ağustos kapanışı" diye sundu. Doğru rakam borsaningundemi'nin "haftalık %0,87 değer kazandı" haberindeki 14.641,56'ydı: 14.514,82 (21 Ağustos kapanışı) × 1,0087 = 14.641,1 ✓. Ayrıca 14.641,56 / 14.575,51 = %+0,45 günlük. → Kural 12 haftalık test ile genişletildi.

**Altın için altı farklı cuma rakamı çıktı; gram/ons çaprazı ayıkladı.** USAGOLD $4.608 (▲%0,41), Yahoo $4.650,90, Convex $4.631,5, Reuters 0157 GMT $4.576, Reuters 1452 GMT $4.563, bloomingbit $4.464 (▼~%3). Cumartesi günü Türk kaynaklarındaki gram altın ₺6.908 ile çapraz kontrol yapıldı: 6.908 × 31,1035 ÷ 48,24 = $4.453 — yani kapanış $4.464 civarıydı, ilk dört rakam gün içi/bayat değerlerdi. Gümüşte de aynı durum: $67,09 (▼%3) ara okuma, $66,15 (▼%4,48) günlük kapanış. → Yeni kural açılmadı; SKILL Adım 2'deki çapraz kontrol yeterliydi.

**Google Finance üst üste üçüncü gün bloklu.** `www.google.com` yine `EGRESS_BLOCKED` döndü. Hafta sonu olduğu için gün içi veriye ihtiyaç yoktu, bülten cuma kapanışlarıyla yazıldı. → Operasyon notları güncellendi.

### 2026-08-28

**Arama motoru 24 Ağustos açılışını üç ayrı aramada "28 Ağustos açılışı" diye verdi.** "BIST 100 açılışta %0,85 artışla 14.637,72 puana çıktı, önceki gün %0,82 ile 14.514,82'den kapatmıştı" — 14.514,82 **21 Ağustos (Cuma)** kapanışıydı, yani rakam 24 Ağustos Pazartesi açılışına aitti (deebi.net başlığı da "Borsa yeni haftaya 14.637,72 puandan başladı" diyordu). Çarpma testiyle yakalandı, kullanılmadı. → Kural 12 ikinci kez işe yaradı.

**Saat 10:34'te bir arama "BIST 100, 28 Ağustos'ta %0,24 düşüşle 14.575,51 puandan kapattı" dedi — borsa açıktı.** Rakam doğruydu ama gün yanlıştı: 14.610,92 (26 Ağustos kapanışı) × 0,9976 = 14.575,8 ✓, yani bu **27 Ağustos** kapanışıydı. Aynı gün başka bir arama BIST için 13.821,97 (%+0,49) verdi — haftalarca eski, elendi. → Yeni kural 13.

**vittarthi.com 27 Ağustos ABD kapanışlarını yanlış verdi** (S&P 7.673,04 %+0,42; Dow 53.195,36). Doğrusu AP kaynaklı veride S&P 7.730,99 (+55,29 puan), Nasdaq 26.541,35 (+411,16), Dow 53.569,44 (+105,56); puan farkı/seviye oranı iddia edilen yüzdelerle birebir tuttu. → Yeni kural açılmadı; ABD kapanışlarında "puan değişimi ÷ seviye" testi yeterli.

**Google Finance ikinci gün de bloklu; gün içi BIST yine doğrulanamadı.** 13 adres denendi, hepsi kapalı. Tabloya 27 Ağustos kapanışı kondu, nedeni bültende açıkça yazıldı. → Operasyon notları güncellendi.

### 2026-08-27

**Arama motoru, 26 Ağustos açılışını ısrarla "27 Ağustos açılışı" diye verdi.** Üç ayrı arama "27 Ağustos 2026'da BIST 100 %0,34 artışla 14.522,55 puandan açtı" dedi. Oysa bu rakam 26 Ağustos açılışıydı: 14.473,42 (= **25 Ağustos** kapanışı, dünkü bültende kayıtlı) × 1,0034 = 14.522,5. Kaynağın kendisi de (24saatgazetesi, trthaber) "26 Ağustos Çarşamba" diyordu. Çapraz kontrolle yakalandı, kullanılmadı. → Kural 8 yine işe yaradı; ayrıca **bir "açılış" rakamının hangi güne ait olduğu, bilinen önceki kapanışla çarpılarak test edilebilir.**

**Aynı arama 14.473,42'yi "26 Ağustos kapanışı" diye de sundu — o da yanlıştı.** Gerçek 26 Ağustos kapanışı 14.610 (▲ %0,95, bankacılık öncülüğünde); 14.473,42 25 Ağustos kapanışıydı. Doğrulama: 14.473,42 × 1,0095 = 14.610,9 ✓.

**Bir haber sitesi gram altın için "%6'yı aşan sert yükseliş", ons için "günlük %2,45 değer kazancı" dedi — ikisi de uydurma.** Gerçek hareketler ~%0,4 ve ~%0,3'tü. İlginç olan: aynı haberdeki **fiyat seviyeleri** (gram ₺7.132, ons $4.606) doğruydu ve çapraz kontrolü tutuyordu; yanlış olan sadece yüzdelerdi. "%6,35 fark" ifadesi de has altının alış-satış makasıydı. → Yeni kural 11.

**Google Finance bugün bloklandı, `WebFetch` hiçbir adreste çalışmadı.** Dün (26 Ağustos) çalışan `google.com/finance` bugün `EGRESS_BLOCKED` döndü; denenen 10 adresin tamamı bloklu çıktı. Bu yüzden BIST için gün içi seviye doğrulanamadı ve tabloya 26 Ağustos kapanışı, nedeni bültende açıkça yazılarak kondu (SKILL Adım 2, madde 7). → Operasyon notları güncellendi.

### 2026-08-26

**BIST 100 için gün içi yerine önceki kapanış verildi.** 10:30 TSİ çalışmasında tabloya "14.473 ▼ %0,19 · önceki kapanış" yazıldı ve Türkiye bölümünde "doğrulanabilir bir gün içi seviye henüz yok" denildi. Oysa borsa 30 dakikadır açıktı ve gün içi değer erişilebilirdi: aynı gün 10:34'te Google Finance 14.651,98 (▲ %1,23) gösteriyordu — yani gerçek hareket bültendekinin tam tersi yöndeydi. Kullanıcı yakaladı; rutini bu saate özellikle "piyasa otursun, güncel veriyi alayım" diye ayarlamış. → Kural 9 ve 10; SKILL.md'ye Google Finance kaynak tablosu ve Adım 2 madde 7 eklendi (düzenlemeyi kullanıcı yaptı). Aynı gün ajanın kendi eklediği "sabah 10:30'da BIST gün içi verisi indekslenmemiş olur, önceki kapanışı ver" kuralı **kaldırıldı** — yanlıştı, veri Google Finance'te mevcuttu.

**Arama özeti dünkü BIST açılışını bugüne ait gösterdi.** Bir arama "BIST 100, 26 Ağustos'ta 14.457,80'den açtı" dedi; bu rakam aslında 25 Ağustos açılışıydı (dünkü bültende aynen yazılıydı). Başka bir sonuç da 14.103 → 14.458,98 gibi çok daha eski bir güne ait seans verisi döndürdü. Önceki kapanışla (14.501) çapraz kontrol edilince yakalandı, kullanılmadı. → Kural 8.

**Gümüş için üç farklı fiyat.** Aynı gün için $70,17 (JM Bullion, bayat sayfa değeri), $69,09 ▲%0,7 (Reuters, 00:11 GMT) ve $68,40 ▼%0,3 (gün içi) çıktı. Reuters'ın ima ettiği önceki kapanış (~$68,6) ile gün içi verinin ima ettiği önceki kapanış aynı çıkınca $68,4 doğrulandı; $70,17 elendi. → Yeni kural açılmadı; SKILL Adım 2'deki çapraz kontrol mantığı yeterliydi.

**Üç yeni bloklu domain:** riotimesonline.com, diken.com.tr, borsaistanbul.com — üçü de `EGRESS_BLOCKED` döndürdü. → Operasyon notlarına eklendi.

### 2026-08-25

**`WebFetch` bloklarında büyük genişleme.** Denenen 10 adresin tamamı `EGRESS_BLOCKED` döndü: kitco.com, tcmb.gov.tr, bea.gov, halktv.com.tr, paraborsa.net, dunya.com, endeks24.com, ekonomidunya.com, yelza.com, giynikgazetesi.com (+ features.financialjuice.com, letterstoayounginvestor.substack.com). SKILL.md'nin birinci sıradaki güvenilirlik kaynakları (TCMB, BEA) doğrudan erişilemiyor. → Operasyon notlarına işlendi; varsayılan yöntem `WebSearch` özeti oldu.

**Kaynak yine yanlış "rekor" dedi — kural 1 yakaladı.** Bugün gzt.com/halktv "ons altın 4.600 doları aşarak tarihi zirvesini yeniledi" başlığını attı; gerçek zirve 29 Ocak 2026'da $5.602, bugünkü seviye $4.635. Kullanılmadı, bültende ATH farkı açıkça yazıldı. Kural 1 ve 2 zaten kayıtlı — yeni kural açılmadı.

**Yanlış tarihlendirilecekti: TCMB reel kesim güveni.** Arama sonuçları ağustos RKGE (102,4) ve KKO (%73,5) verilerini bugüne aitmiş gibi gösterdi; ikinci aramada yayım tarihinin 21.08.2026 olduğu görüldü. Türkiye bölümüne "bugün açıklandı" diye girmedi. → Ders: TCMB/TÜİK anket verilerinde haber tarihi değil, kurumun yayım tarihi esas alınmalı.

### 2026-08-24

**Dört yeni bloklu domain.** `bigpara.hurriyet.com.tr`, `altin.doviz.com`, `fxstreet.com` ve `apara.com.tr` `WebFetch` ile denenince `EGRESS_BLOCKED` döndü. Dördü de kural 5'teki listede yoktu; boşa dört çağrı harcandı. → Liste "Operasyon notları"na taşındı ve genişletildi.

**Doğrulanamayan BIST kapanışı.** Çalışma 17:50 TSİ'de yapıldı, borsa 18:00'de kapanıyor. Arama sonuçlarından biri "14.396,54 · %0,43 düşüş" verdi ama Cuma kapanışı 14.514,82 ile bu rakam tutarsız (%0,82 düşüşe denk geliyor) — başka bir güne ait olduğu anlaşıldı ve kullanılmadı. Bültende 16:50 gün içi değeri saatiyle verildi. → Kural 6.

**Gram altın için "rekor" denmesi.** Bültende gram ₺7.207 "rekor" olarak yazıldı. Gerçek zirve 29 Ocak 2026'da ₺7.797 — bugünkü seviye onun ~%7,5 altında. Kaynak: Türk haber sitelerinin "gram altın rekorla başladı" başlıkları doğrulanmadan alınmıştı. Ertesi çalışmada ATH araştırılınca yakalandı. → Kural 1 ve 2.

**Ters kurulmuş neden-sonuç cümlesi.** "Faizler yükselirken altının da yükselmesi, ABD varlıklarına duyulan güvene işaret ediyor" yazıldı; kastedilen güven **kaybı**ydı. Cümle olduğu gibi okununca anlamı tersine dönüyor. → Kural 3 ve 4.

**Tek kaynaktan alınan takvim bilgisi.** İlk bültende Jackson Hole 24–26 Ağustos (doğrusu 27–29) ve çekirdek PCE beklentisi %3,6 (doğrusu %3,2–3,3) yazılmıştı. Her ikisi de tek kaynağa dayanıyordu. → SKILL.md Adım 2, madde 3'te zaten kurallı.
