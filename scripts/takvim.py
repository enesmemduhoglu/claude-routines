#!/usr/bin/env python3
"""Ekonomik takvim: önemli veri ve kararlar, TSİ saatiyle.

Kaynak: Forex Factory haftalık akışı (nfs.faireconomy.media). Akışın haftası
Pazar–Cumartesi'dir; Pazar günü çalıştırılınca gelecek haftayı verir.
Türkiye olaylarını (TCMB PPK, TÜİK TÜFE) İÇERMEZ — onları ayrıca ara.

Kullanım:
    python3 scripts/takvim.py            # şu andan itibaren 7 gün (Pazar: haftaya bakış)
    python3 scripts/takvim.py --bugun    # sadece bugün (TSİ)
    python3 scripts/takvim.py --tumu     # bütün ülkeler (varsayılan: USD, EUR, JPY, CNY)

Sadece Python standart kütüphanesi. Akış dakikada birkaç istekten fazlasını
reddediyor (429); script bir kez bekleyip tekrar dener.
"""

from __future__ import annotations

import datetime as dt
import json
import sys
import time
import urllib.error
import urllib.request

URL = "https://nfs.faireconomy.media/ff_calendar_thisweek.json"
TSI = dt.timezone(dt.timedelta(hours=3))
ULKELER = {"USD": "ABD", "EUR": "Euro Bölgesi", "JPY": "Japonya", "CNY": "Çin",
           "GBP": "İngiltere", "CHF": "İsviçre", "CAD": "Kanada", "AUD": "Avustralya", "NZD": "Yeni Zelanda"}
VARSAYILAN = {"USD", "EUR", "JPY", "CNY"}
GUN = ["Pzt", "Sal", "Çar", "Per", "Cum", "Cmt", "Paz"]
AY = ["Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"]


def indir() -> list[dict]:
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (takvim.py)"})
    for deneme in range(2):
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 429 and deneme == 0:
                time.sleep(30)
                continue
            raise
    return []


def main() -> int:
    bugun_mod = "--bugun" in sys.argv
    ulkeler = set(ULKELER) if "--tumu" in sys.argv else VARSAYILAN
    simdi = dt.datetime.now(TSI)

    try:
        olaylar = indir()
    except Exception as e:  # noqa: BLE001
        print(f"TAKVİM ALINAMADI ({type(e).__name__}: {e}). Takvimi WebSearch ile iki kaynaktan doğrula.")
        return 2

    if bugun_mod:
        bas = simdi.replace(hour=0, minute=0, second=0, microsecond=0)
        son = bas + dt.timedelta(days=1)
    else:
        bas, son = simdi, simdi + dt.timedelta(days=7)

    # Aynı ülke + aynı dakikadaki olayları tek satırda topla (FOMC kararı + metin + basın toplantısı gibi)
    gruplar: dict[tuple, list[dict]] = {}
    for o in olaylar:
        if o.get("impact") != "High" or o.get("country") not in ulkeler:
            continue
        t = dt.datetime.fromisoformat(o["date"]).astimezone(TSI)
        if not (bas <= t < son):
            continue
        gruplar.setdefault((t, o["country"]), []).append(o)

    baslik = "Bugün" if bugun_mod else f"{bas:%d.%m} – {son:%d.%m}"
    print(f"# Ekonomik takvim ({baslik}, TSİ) — yüksek önemli olaylar")
    print()
    if not gruplar:
        print("Bu aralıkta yüksek önemli olay yok." if olaylar else "Akış boş döndü.")
    for (t, ulke), grup in sorted(gruplar.items()):
        parcalar = []
        for o in grup:
            ek = []
            if o.get("forecast"):
                ek.append(f"beklenti {o['forecast']}")
            if o.get("previous"):
                ek.append(f"önceki {o['previous']}")
            parcalar.append(o["title"] + (f" ({', '.join(ek)})" if ek else ""))
        print(f"- {GUN[t.weekday()]} {t.day} {AY[t.month - 1]} {t:%H:%M} · {ULKELER.get(ulke, ulke)} · " + " · ".join(parcalar))
    print()
    print("Not: Türkiye olayları (TCMB PPK, TÜİK TÜFE vb.) bu akışta yok, ayrıca ara. "
          "Saat ve beklentiyi bültene yazmadan önce ikinci bir kaynakla doğrula.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
