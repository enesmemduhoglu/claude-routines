#!/usr/bin/env python3
"""Uzun vadeli plan ("Alınır mı?") için metrikler: altın, gümüş, dolar/TL.

Ajanın uzun vadeli görüşlerini sayıya dayandırması için: TL ve USD bazlı
getiriler, 200 günlük ortalamaya uzaklık, 52 haftalık aralıktaki konum, zirveye
uzaklık, oynaklık, altın/gümüş oranının tarihsel yüzdelik dilimi ve TL mevduat
kıyası.

Kullanım:
    python3 scripts/uzun_vade.py --mevduat 35 [--tufe 30.08] [--beklenen-tufe 24] [--gecmis-mevduat 42]

    --mevduat         Bugünkü yıllık NET TL mevduat getirisi (%). Başa baş seviyeleri
                      bununla hesaplanır: "1 yıl sonra şu seviyenin üstünde olmalı ki
                      mevduatı geçsin".
    --tufe            Gerçekleşen yıllık TÜFE (%). Verilirse son 1 yılın reel getirisi yazılır.
    --beklenen-tufe   12 ay sonrası enflasyon beklentisi (%, TCMB Piyasa Katılımcıları
                      Anketi). Verilirse mevduatın ileriye dönük reel getirisi yazılır.
    --gecmis-mevduat  Son 12 ayda mevduatın fiilen verdiği net getiri (%). Verilirse
                      son 1 yılın varlık getirileri bununla karşılaştırılır.

Seriler Yahoo Finance vadeli kontratlarıdır (GC=F, SI=F) ve USDTRY=X. Getiriler
spot ile pratikte aynıdır; güncel SPOT seviye için scripts/piyasa_verisi.py'ye bak.
Sadece Python standart kütüphanesi.
"""

from __future__ import annotations

import bisect
import concurrent.futures as cf
import datetime as dt
import math
import statistics
import sys

from piyasa_verisi import GRAM_PER_OUNCE, TSI, an, fmt, yahoo, yuzde

GUNLUK = [("altin", "GC=F"), ("gumus", "SI=F"), ("usdtry", "USDTRY=X")]


def arg(ad: str) -> float | None:
    if ad in sys.argv:
        i = sys.argv.index(ad)
        try:
            return float(sys.argv[i + 1].replace(",", "."))
        except (IndexError, ValueError):
            print(f"{ad} için sayı bekleniyordu", file=sys.stderr)
            sys.exit(1)
    return None


def asof(seri: list[tuple[dt.date, float]], gun: dt.date) -> float | None:
    """Serinin `gun` tarihindeki ya da ondan önceki son değeri."""
    i = bisect.bisect_right([d for d, _ in seri], gun) - 1
    return seri[i][1] if i >= 0 else None


def birlestir(a: list, b: list, f) -> list:
    """a'nın tarihlerinde, b'nin o güne kadarki son değeriyle f(a, b)."""
    out = []
    for d, x in a:
        y = asof(b, d)
        if y:
            out.append((d, f(x, y)))
    return out


def metrikler(seri: list[tuple[dt.date, float]], son: float, gun: dt.date) -> dict:
    r: dict = {"son": son}
    for etiket, gunler in (("1a", 30), ("3a", 91), ("1y", 365), ("3y", 1095)):
        ref = asof(seri, gun - dt.timedelta(days=gunler))
        r[etiket] = (son / ref - 1) * 100 if ref else None
    kapanis = [x for _, x in seri]
    if len(kapanis) >= 200:
        ort = sum(kapanis[-200:]) / 200
        r["ort200"] = ort
        r["ort200_uzaklik"] = (son / ort - 1) * 100
    son52 = [x for d, x in seri if d > gun - dt.timedelta(days=365)]
    if son52:
        lo, hi = min(son52), max(son52)
        r["h52_dusuk"], r["h52_yuksek"] = lo, hi
        r["h52_konum"] = (son - lo) / (hi - lo) * 100 if hi > lo else None
    z = max(seri, key=lambda s: s[1])
    r["zirve"], r["zirve_tarih"] = z[1], z[0]
    r["zirve_uzaklik"] = (son / z[1] - 1) * 100
    getiriler = [math.log(b / a) for a, b in zip(kapanis[-253:-1], kapanis[-252:]) if a > 0 and b > 0]
    r["oynaklik"] = statistics.stdev(getiriler) * math.sqrt(252) * 100 if len(getiriler) > 20 else None
    return r


def main() -> int:
    mevduat, tufe, gecmis = arg("--mevduat"), arg("--tufe"), arg("--gecmis-mevduat")
    beklenen_tufe = arg("--beklenen-tufe")

    veri: dict[str, dict] = {}
    with cf.ThreadPoolExecutor(max_workers=6) as ex:
        isler = {ex.submit(yahoo, s, "10y", "1d"): (k, "g") for k, s in GUNLUK}
        isler.update({ex.submit(yahoo, s, "max", "1mo"): (k, "a") for k, s in GUNLUK if k != "usdtry"})
        for f in cf.as_completed(isler):
            k, tur = isler[f]
            try:
                veri[f"{k}_{tur}"] = f.result()
            except Exception as e:  # noqa: BLE001
                print(f"VERİ ALINAMADI: {k} ({type(e).__name__}: {e})")
    if not all(f"{k}_g" in veri for k, _ in GUNLUK):
        print("Uzun vade metrikleri hesaplanamadı — günlük seriler eksik. Planı güncelleme, bunu bültende belirt.")
        return 2

    alt, gum, usd = veri["altin_g"], veri["gumus_g"], veri["usdtry_g"]
    gun = max(alt["gun"], usd["gun"])
    oz = lambda v: v["seri"] if v["seri"] and v["seri"][-1][0] == v["gun"] else v["seri"] + [(v["gun"], v["deger"])]  # noqa: E731
    s_alt, s_gum, s_usd = oz(alt), oz(gum), oz(usd)

    gram = lambda o, k: o * k / GRAM_PER_OUNCE  # noqa: E731
    s_gram_alt = birlestir(s_alt, s_usd, gram)
    s_gram_gum = birlestir(s_gum, s_usd, gram)

    varliklar = [
        ("Gram altın (₺)", s_gram_alt, gram(alt["deger"], usd["deger"]), 0, "₺"),
        ("Ons altın ($)", s_alt, alt["deger"], 0, "$"),
        ("Gram gümüş (₺)", s_gram_gum, gram(gum["deger"], usd["deger"]), 2, "₺"),
        ("Ons gümüş ($)", s_gum, gum["deger"], 2, "$"),
        ("Dolar/TL", s_usd, usd["deger"], 4, ""),
    ]
    m = {ad: metrikler(seri, son, gun) for ad, seri, son, _, _ in varliklar}

    out = [f"# Uzun vade verisi — {an(dt.datetime.now(dt.timezone.utc))} TSİ (seri sonu {gun:%d.%m.%Y})", ""]
    out += ["| Varlık | Son | 1 ay | 3 ay | 1 yıl | 3 yıl | 200 gün ort. uzaklık | 52 hafta konum (0=dip,100=tepe) | Zirveye uzaklık | Oynaklık (1y, yıllık) |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for ad, _, _, nd, pre in varliklar:
        r = m[ad]
        z = f"%{fmt(r['zirve_uzaklik'], 1)} ({r['zirve_tarih']:%m.%Y})" if r["zirve_uzaklik"] < -0.05 else "ZİRVEDE"
        out.append(f"| {ad} | {pre}{fmt(r['son'], nd)} | {yuzde(r['1a'], 1)} | {yuzde(r['3a'], 1)} | {yuzde(r['1y'], 1)} | "
                   f"{yuzde(r['3y'], 1)} | {yuzde(r.get('ort200_uzaklik'), 1)} | "
                   f"{fmt(r.get('h52_konum'), 0) if r.get('h52_konum') is not None else '—'} | {z} | "
                   f"%{fmt(r.get('oynaklik'), 0) if r.get('oynaklik') else '—'} |")

    # Altın/gümüş oranı: aylık seriden (2000'den beri) yüzdelik dilim
    oran_bugun = alt["deger"] / gum["deger"]
    out += ["", "## Altın/gümüş oranı", ""]
    if "altin_a" in veri and "gumus_a" in veri:
        aylik = birlestir(veri["altin_a"]["seri"], veri["gumus_a"]["seri"], lambda a, g: a / g)
        oranlar = sorted(x for _, x in aylik)
        yuzdelik = bisect.bisect_left(oranlar, oran_bugun) / len(oranlar) * 100
        bes_yil = [x for d, x in aylik if d > gun - dt.timedelta(days=5 * 365)]
        out.append(f"Bugün **{fmt(oran_bugun, 1)}** · 5 yıllık ortalama {fmt(sum(bes_yil) / len(bes_yil), 1)} · "
                   f"{aylik[0][0]:%Y}'den beri aylık serinin %{fmt(yuzdelik, 0)} yüzdelik diliminde "
                   f"(aralık {fmt(oranlar[0], 0)}–{fmt(oranlar[-1], 0)}). Yüksek yüzdelik = gümüş altına göre tarihsel olarak ucuz.")
    else:
        out.append(f"Bugün **{fmt(oran_bugun, 1)}** (tarihsel seri alınamadı).")

    # Mevduat kıyası
    out += ["", "## TL mevduat kıyası", ""]
    if mevduat is None:
        out.append("`--mevduat` verilmedi. Bugünkü net TL mevduat faizini bul ve scripti onunla tekrar çalıştır.")
    else:
        bas = f"Bugünkü net mevduat: **%{fmt(mevduat, 1)}**"
        if beklenen_tufe is not None:
            bas += (f" · 12 ay sonrası enflasyon beklentisi %{fmt(beklenen_tufe, 2)} → mevduatın beklenen reel getirisi "
                    f"~%{fmt(((1 + mevduat / 100) / (1 + beklenen_tufe / 100) - 1) * 100, 1)}")
        out += [bas, "",
                "| Varlık | Son 1 yıl TL getiri | 1 yıl sonra mevduatı geçmek için gereken seviye | Gereken TL artışı |",
                "|---|---|---|---|"]
        for ad, nd, pre in (("Gram altın (₺)", 0, "₺"), ("Gram gümüş (₺)", 2, "₺"), ("Dolar/TL", 4, "")):
            r = m[ad]
            out.append(f"| {ad} | {yuzde(r['1y'], 1)} | {pre}{fmt(r['son'] * (1 + mevduat / 100), nd)} | %{fmt(mevduat, 1)} |")
        if gecmis is not None:
            out += ["", f"Son 12 ayda mevduatın fiilen verdiği net getiri %{fmt(gecmis, 1)} varsayımıyla:"]
            for ad in ("Gram altın (₺)", "Gram gümüş (₺)", "Dolar/TL"):
                r1 = m[ad]["1y"]
                if r1 is not None:
                    fark = ((1 + r1 / 100) / (1 + gecmis / 100) - 1) * 100
                    out.append(f"- {ad}: mevduata göre %{fmt(fark, 1)} ({'önde' if fark > 0 else 'geride'})")
        if tufe is not None:
            out += ["", "Son 1 yılın reel (TÜFE'den arındırılmış) TL getirisi:"]
            for ad in ("Gram altın (₺)", "Gram gümüş (₺)", "Dolar/TL"):
                r1 = m[ad]["1y"]
                if r1 is not None:
                    out.append(f"- {ad}: %{fmt(((1 + r1 / 100) / (1 + tufe / 100) - 1) * 100, 1)}")

    out += ["", "Notlar: Seriler vadeli kontrat (GC=F, SI=F) ve USDTRY=X günlük kapanışlarıdır; gram = ons × dolar/TL ÷ 31,1035. "
            "Zirve ve 200 günlük ortalama son 10 yılın günlük kapanışından hesaplanır. Yerel piyasa (Kapalıçarşı) fiyatı "
            "makas ve prim içerir. Bu çıktı bir karar değil, kararın sayısal zeminidir."]
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
