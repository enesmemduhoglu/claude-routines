# claude-routines

Claude Code bulut rutinlerinin (routines) okuduğu skill tanımları.

Bulut ajanları yerel `~/.claude/skills/` dizinine erişemez. Bu repo, rutinlerin skill'i tek bir kaynaktan okuyabilmesi için var: rutin promptu kısa kalır, davranış değişikliği için sadece bu repodaki dosya güncellenir.

## Skills

| Skill | Ne yapar | Ne zaman |
|---|---|---|
| [`gunluk-ekonomi`](skills/gunluk-ekonomi/SKILL.md) | Ekonomi/piyasa bültenini araştırır ve e-posta olarak gönderir. Hafta içi günlük bülten, Cumartesi haftanın özeti, Pazar haftaya bakış. Her bültende altın, gümüş ve dolar için uzun vadeli "Alınır mı?" bölümü ([kuralları](skills/gunluk-ekonomi/uzun-vade.md)). | Her gün 10:30 TSİ |

## Scriptler

| Script | Ne yapar |
|---|---|
| [`scripts/piyasa_verisi.py`](scripts/piyasa_verisi.py) | Bültenin piyasa tablosundaki rakamları doğrudan veri kaynağından çeker; değişim, zirve, çapraz kontrol ve bayatlık işaretlerini hesaplar. |
| [`scripts/takvim.py`](scripts/takvim.py) | Yüksek önemli ekonomik takvim (ABD, Euro Bölgesi, Japonya, Çin), TSİ saatiyle. Türkiye olaylarını içermez. |
| [`scripts/uzun_vade.py`](scripts/uzun_vade.py) | "Alınır mı?" bölümü için uzun vadeli metrikler: TL/USD getiriler, 200 günlük ortalama, zirveye uzaklık, oynaklık, altın/gümüş oranı, TL mevduat kıyası. |

İkisi de sadece Python standart kütüphanesini kullanır. Rutinin çalıştığı bulut ortamının ağ izin listesinde şu adresler olmalı: `query1.finance.yahoo.com`, `query2.finance.yahoo.com`, `api.gold-api.com`, `www.tcmb.gov.tr`, `finans.truncgil.com`, `nfs.faireconomy.media`.

## Nasıl çalışıyor

Rutin bu repoyu klonlar, promptunda ilgili `SKILL.md` dosyasını okumasını söyler ve talimatları uygular.

Skill'i değiştirmek için bu repoya push yapmak yeterli — **rutini güncellemeye gerek yok.**

## Kurallar ve defterler: kim neyi yazar

| Dosya | Kim yazar | Ne içerir |
|---|---|---|
| `skills/*/SKILL.md`, [`skills/gunluk-ekonomi/uzun-vade.md`](skills/gunluk-ekonomi/uzun-vade.md) | **Sadece insan** | Kullanıcının sözleşmesi: format, uzunluk sınırları, ton, kurallar |
| [`notes/hatalar.md`](notes/hatalar.md) | **Ajan** (append-only) | Yapılmış hatalar ve bunlardan çıkan dersler |
| [`notes/uzun-vadeli.md`](notes/uzun-vadeli.md) | **Ajan** | Altın, gümüş ve dolar için canlı uzun vadeli planlar, karne ve değişiklik günlüğü |

Ajan her çalışmada hepsini okur, ama yalnızca `notes/` altındaki dosyalara yazar. Bu ayrım bilinçli: skill'i ajana açarsan zamanla şişer ve kullanıcının koyduğu kurallar aşınır; hata defteri ise en kötü ihtimalle uzar, bülteni bozmaz.

Defterdeki bir ders kalıcılaşmışsa insan onu `SKILL.md`'ye taşıyabilir.

## Notlar

Bu repo **public**. Buraya e-posta adresi, API anahtarı veya kişisel veri koyma — alıcı adresi gibi yapılandırma bilgileri rutin promptunda tutulur.
