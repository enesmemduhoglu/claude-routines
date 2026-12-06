#!/usr/bin/env python3
"""Günlük Ekonomi bülteni için piyasa verisi toplayıcı.

Bültenin PİYASA ÖZETİ tablosundaki her rakamı doğrudan veri kaynağından çeker,
günlük/haftalık/yılbaşından beri değişimi ve zirveye uzaklığı KENDİSİ hesaplar,
çapraz kontrolleri yapar ve bayat veriyi işaretler. Ajan bu çıktıyı tabloya
aktarır; arama motoru özetlerinden rakam toplamaz.

Kullanım:
    python3 scripts/piyasa_verisi.py           # Markdown (ajan bunu okur)
    python3 scripts/piyasa_verisi.py --json    # JSON

Sadece Python standart kütüphanesi kullanır. Ağ erişimi gereken adresler:
    query1.finance.yahoo.com, query2.finance.yahoo.com   endeks, kur, vadeli, faiz
    api.gold-api.com                                      spot altın / gümüş
    www.tcmb.gov.tr                                       TCMB gösterge kuru
    finans.truncgil.com                                   yerel (Kapalıçarşı) kotasyon

Çıkış kodu: 0 = en az tablo verisinin bir kısmı geldi, 2 = hiçbir kaynağa
erişilemedi (ortamın ağ ayarı büyük ihtimalle kısıtlı).
"""

from __future__ import annotations

import concurrent.futures as cf
import datetime as dt
import json
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

TSI = dt.timezone(dt.timedelta(hours=3))  # Türkiye 2016'dan beri yaz saati uygulamıyor
UA = {"User-Agent": "Mozilla/5.0 (piyasa_verisi.py)"}
TIMEOUT = 20
GRAM_PER_OUNCE = 31.1035

GUNLER = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]
AYLAR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz",
         "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]

# (anahtar, etiket, Yahoo sembolü, tür)
# tür: "fiyat" -> yüzde değişim · "faiz" -> baz puan değişim · "kur" -> zirve kontrolü yok
YAHOO = [
    ("bist100", "BIST 100", "XU100.IS", "fiyat"),
    ("usdtry", "Dolar/TL", "USDTRY=X", "kur"),
    ("eurtry", "Euro/TL", "EURTRY=X", "kur"),
    ("eurusd", "EUR/USD", "EURUSD=X", "kur"),
    ("brent", "Brent", "BZ=F", "fiyat"),
    ("us10y", "ABD 10 yıllık", "^TNX", "faiz"),
    ("dxy", "Dolar endeksi", "DX-Y.NYB", "kur"),
    ("altin_vadeli", "Ons altın (vadeli)", "GC=F", "fiyat"),
    ("gumus_vadeli", "Gümüş (vadeli)", "SI=F", "fiyat"),
    ("sp500", "S&P 500", "^GSPC", "fiyat"),
    ("nasdaq", "Nasdaq", "^IXIC", "fiyat"),
    ("dow", "Dow", "^DJI", "fiyat"),
    ("dax", "DAX", "^GDAXI", "fiyat"),
    ("nikkei", "Nikkei 225", "^N225", "fiyat"),
]

# Bülten tablosunun sırası (SKILL.md Adım 3, bölüm 1)
TABLO = ["gram_altin", "ons_altin", "gumus", "bist100", "usdtry", "eurtry",
         "eurusd", "brent", "us10y", "dxy"]
DUNYA = ["sp500", "nasdaq", "dow", "dax", "nikkei"]

# Piyasa açıkken verinin en fazla kaç dakika eski olabileceği (Yahoo BIST ~15 dk gecikmeli)
BAYAT_DK = {"bist100": 40}
BAYAT_DK_VARSAYILAN = 60


# --------------------------------------------------------------------------- yardımcılar

def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return r.read()


def fmt(x: float | None, nd: int = 2) -> str:
    """Türkçe sayı biçimi: 12.345,67"""
    if x is None:
        return "—"
    s = f"{x:,.{nd}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def yuzde(x: float | None, nd: int = 2) -> str:
    if x is None:
        return "—"
    ok = "▲" if x > 0 else ("▼" if x < 0 else "■")
    return f"{ok}%{fmt(abs(x), nd)}"


def bp(x: float | None) -> str:
    if x is None:
        return "—"
    return f"{'+' if x > 0 else ''}{x:.0f} bp"


def tarih(d: dt.date) -> str:
    return f"{d.day} {AYLAR[d.month - 1][:3]}"


def an(ts: dt.datetime) -> str:
    t = ts.astimezone(TSI)
    return f"{t.day} {AYLAR[t.month - 1][:3]} {GUNLER[t.weekday()][:3]} {t:%H:%M}"


# --------------------------------------------------------------------------- Yahoo

def yahoo(sym: str, aralik: str = "5y", aralik_adim: str = "1d") -> dict:
    q = urllib.parse.quote(sym)
    last_err = None
    for host in ("query1", "query2"):
        try:
            raw = get(f"https://{host}.finance.yahoo.com/v8/finance/chart/{q}?range={aralik}&interval={aralik_adim}")
            res = json.loads(raw)["chart"]["result"][0]
            break
        except Exception as e:  # noqa: BLE001
            last_err = e
    else:
        raise RuntimeError(f"Yahoo {sym}: {last_err}")

    m = res["meta"]
    off = m.get("gmtoffset", 0)
    q0 = res["indicators"]["quote"][0]
    bars = []
    for t, c in zip(res.get("timestamp", []), q0.get("close", [])):
        if c is None:
            continue
        d = dt.datetime.fromtimestamp(t + off, dt.timezone.utc).date()  # borsa yerel tarihi
        bars.append((d, float(c)))

    last = float(m["regularMarketPrice"])
    last_ts = dt.datetime.fromtimestamp(m["regularMarketTime"], dt.timezone.utc)
    last_day = dt.datetime.fromtimestamp(m["regularMarketTime"] + off, dt.timezone.utc).date()

    onceki = [b for b in bars if b[0] < last_day]
    prev = onceki[-1] if onceki else None

    hafta_ref = [b for b in bars if b[0] <= last_day - dt.timedelta(days=7)]
    yil_ref = [b for b in bars if b[0].year < last_day.year]

    # Zirve: son 5 yılın en yüksek KAPANIŞI (bugünkü değer hariç)
    zirve = max(onceki, key=lambda b: b[1]) if onceki else None

    per = (m.get("currentTradingPeriod") or {}).get("regular") or {}
    simdi = dt.datetime.now(dt.timezone.utc)
    # Yahoo vadeli kontratlarda hafta sonunu da "seans" gösteriyor; Cumartesi/Pazar (TSİ) her piyasa kapalı say
    hafta_sonu = simdi.astimezone(TSI).weekday() >= 5
    acik = (not hafta_sonu) and bool(per) and per.get("start", 0) <= simdi.timestamp() <= per.get("end", 0)

    return {
        "sembol": sym,
        "deger": last,
        "an": last_ts,
        "gun": last_day,
        "onceki_kapanis": prev[1] if prev else None,
        "onceki_tarih": prev[0] if prev else None,
        "hafta_ref": hafta_ref[-1][1] if hafta_ref else None,
        "hafta_tarih": hafta_ref[-1][0] if hafta_ref else None,
        "yil_ref": yil_ref[-1][1] if yil_ref else None,
        "zirve": zirve[1] if zirve else None,
        "zirve_tarih": zirve[0] if zirve else None,
        "seans_acik": acik,
        "seri": bars,
    }


# --------------------------------------------------------------------------- diğer kaynaklar

def gold_api(metal: str) -> dict:
    d = json.loads(get(f"https://api.gold-api.com/price/{metal}"))
    ts = dt.datetime.fromisoformat(d["updatedAt"].replace("Z", "+00:00"))
    return {"deger": float(d["price"]), "an": ts}


def tcmb() -> dict:
    root = ET.fromstring(get("https://www.tcmb.gov.tr/kurlar/today.xml"))
    out = {"tarih": root.attrib.get("Tarih")}
    for c in root.findall("Currency"):
        kod = c.attrib.get("Kod")
        if kod in ("USD", "EUR"):
            out[kod] = {"alis": float(c.findtext("ForexBuying")), "satis": float(c.findtext("ForexSelling"))}
    return out


def truncgil() -> dict:
    d = json.loads(get("https://finans.truncgil.com/v4/today.json"))
    out = {"guncelleme": d.get("Update_Date")}
    for k in ("USD", "EUR", "GRA", "HAS", "GUMUS"):
        if k in d:
            out[k] = {"alis": d[k].get("Buying"), "satis": d[k].get("Selling"), "degisim": d[k].get("Change")}
    return out


# --------------------------------------------------------------------------- hesap

def degisim(v: dict, tur: str) -> dict:
    """Yahoo kaydından günlük/haftalık/YBB değişim ve zirve bilgisi."""
    x, p = v["deger"], v["onceki_kapanis"]
    r = {}
    if tur == "faiz":
        r["gunluk_bp"] = (x - p) * 100 if p else None
        r["haftalik_bp"] = (x - v["hafta_ref"]) * 100 if v["hafta_ref"] else None
        r["ybb_bp"] = (x - v["yil_ref"]) * 100 if v["yil_ref"] else None
    else:
        r["gunluk"] = (x / p - 1) * 100 if p else None
        r["haftalik"] = (x / v["hafta_ref"] - 1) * 100 if v["hafta_ref"] else None
        r["ybb"] = (x / v["yil_ref"] - 1) * 100 if v["yil_ref"] else None
    if tur == "fiyat" and v["zirve"]:
        r["zirve"] = v["zirve"]
        r["zirve_tarih"] = v["zirve_tarih"]
        r["zirveye_uzaklik"] = (x / v["zirve"] - 1) * 100
        r["rekor"] = x > v["zirve"]
    return r


def durum(key: str, v: dict, simdi: dt.datetime) -> tuple[str, str | None]:
    """('canlı' | 'kapanış', uyarı)"""
    yas_dk = (simdi - v["an"]).total_seconds() / 60
    if v["seans_acik"]:
        limit = BAYAT_DK.get(key, BAYAT_DK_VARSAYILAN)
        if yas_dk > limit:
            return "canlı?", (f"seans açık görünüyor ama son veri {yas_dk:.0f} dk önce — BAYAT olabilir "
                              "(tatil mi? değilse bu rakamı 'canlı' diye yazma)")
        return "canlı", None
    return f"kapanış ({tarih(v['gun'])})", None


def topla() -> dict:
    simdi = dt.datetime.now(dt.timezone.utc)
    hatalar: dict[str, str] = {}
    y: dict[str, dict] = {}

    with cf.ThreadPoolExecutor(max_workers=8) as ex:
        isler = {ex.submit(yahoo, s): k for k, _, s, _ in YAHOO}
        isler[ex.submit(gold_api, "XAU")] = "_xau"
        isler[ex.submit(gold_api, "XAG")] = "_xag"
        isler[ex.submit(tcmb)] = "_tcmb"
        isler[ex.submit(truncgil)] = "_truncgil"
        for f in cf.as_completed(isler):
            k = isler[f]
            try:
                y[k] = f.result()
            except Exception as e:  # noqa: BLE001
                hatalar[k] = f"{type(e).__name__}: {e}"

    kalemler: dict[str, dict] = {}
    uyarilar: list[str] = []
    kontroller: list[str] = []

    etiket = {k: e for k, e, _, _ in YAHOO}
    tur = {k: t for k, _, _, t in YAHOO}

    # Yahoo kalemleri
    for k in [k for k, _, _, _ in YAHOO]:
        if k not in y:
            continue
        v = y[k]
        d = degisim(v, tur[k])
        st, uy = durum(k, v, simdi)
        if uy:
            uyarilar.append(f"{etiket[k]}: {uy}")
        kalemler[k] = {
            "etiket": etiket[k], "deger": v["deger"], "an": v["an"].astimezone(TSI).isoformat(),
            "an_metin": an(v["an"]), "durum": st, "onceki_kapanis": v["onceki_kapanis"],
            "onceki_tarih": v["onceki_tarih"].isoformat() if v["onceki_tarih"] else None,
            "kaynak": f"Yahoo Finance ({v['sembol']})", **{
                kk: (vv.isoformat() if isinstance(vv, dt.date) else vv) for kk, vv in d.items()},
        }

    # Ons altın / gümüş: seviye spot (gold-api), yüzde değişimler vadeli kontrattan
    for key, et, spot_k, fut_k in (("ons_altin", "Ons altın", "_xau", "altin_vadeli"),
                                   ("gumus", "Gümüş (ons)", "_xag", "gumus_vadeli")):
        fut = kalemler.get(fut_k)
        if spot_k in y:
            sp = y[spot_k]
            item = {"etiket": et, "deger": sp["deger"], "an": sp["an"].astimezone(TSI).isoformat(),
                    "an_metin": an(sp["an"]), "kaynak": "gold-api.com (spot)"}
            if fut:
                # gold-api'nin zaman damgası sorgu anıdır (hafta sonu da "şimdi" der);
                # verinin gerçek anı ve piyasa durumu vadeli kontrattan alınır
                for kk in ("gunluk", "haftalik", "ybb", "zirve_tarih", "zirveye_uzaklik", "rekor",
                           "durum", "an", "an_metin"):
                    item[kk] = fut.get(kk)
                item["kaynak"] += f" · değişimler {fut['kaynak']} vadeli kontrattan"
                fark = (sp["deger"] / fut["deger"] - 1) * 100
                (uyarilar if abs(fark) > 2 else kontroller).append(
                    f"{et}: spot {fmt(sp['deger'])} / vadeli {fmt(fut['deger'])} (fark %{fmt(fark)})"
                    + (" — fark büyük, kaynağı kontrol et" if abs(fark) > 2 else ""))
            kalemler[key] = item
        elif fut:
            item = dict(fut)
            item["etiket"] = et + " (VADELİ — spot alınamadı)"
            kalemler[key] = item
            uyarilar.append(f"{et}: spot kaynak yok, vadeli kontrat kullanıldı (spot'tan farklı olabilir)")

    # Gram altın = ons × USD/TRY ÷ 31,1035 ; değişimi ons ve kur etkisine ayrıştır
    ons, usd = kalemler.get("ons_altin"), kalemler.get("usdtry")
    if ons and usd:
        gram = ons["deger"] * usd["deger"] / GRAM_PER_OUNCE
        g = {"etiket": "Gram altın", "deger": gram, "an": ons["an"], "an_metin": ons["an_metin"],
             "durum": ons.get("durum"), "kaynak": "hesaplama: ons × USD/TRY ÷ 31,1035"}
        go, gu = ons.get("gunluk"), usd.get("gunluk")
        if go is not None and gu is not None:
            g["gunluk"] = ((1 + go / 100) * (1 + gu / 100) - 1) * 100
            g["ons_etkisi"] = go
            g["kur_etkisi"] = gu
        for per_k in ("haftalik", "ybb"):
            po, pu = ons.get(per_k), usd.get(per_k)
            if po is not None and pu is not None:
                g[per_k] = ((1 + po / 100) * (1 + pu / 100) - 1) * 100
        # Gram zirvesi: vadeli ons × USD/TRY serisinden (yaklaşık)
        if "altin_vadeli" in y and "usdtry" in y:
            kur = dict(y["usdtry"]["seri"])
            seri = [(d, c * kur[d] / GRAM_PER_OUNCE) for d, c in y["altin_vadeli"]["seri"] if d in kur]
            onceki = [s for s in seri if s[0] < y["altin_vadeli"]["gun"]]
            if onceki:
                z = max(onceki, key=lambda s: s[1])
                bugun = y["altin_vadeli"]["deger"] * y["usdtry"]["deger"] / GRAM_PER_OUNCE
                g["zirve_tarih"] = z[0].isoformat()
                g["zirveye_uzaklik"] = (bugun / z[1] - 1) * 100
                g["rekor"] = bugun > z[1]
        kalemler["gram_altin"] = g

    # Çapraz kontroller
    eur, eurusd = kalemler.get("eurtry"), kalemler.get("eurusd")
    if eur and usd and eurusd:
        capraz = eurusd["deger"] * usd["deger"]
        fark = (eur["deger"] / capraz - 1) * 100
        msg = (f"Euro/TL {fmt(eur['deger'], 4)} · çapraz EUR/USD×USD/TRY = {fmt(capraz, 4)} "
               f"(fark %{fmt(fark)})")
        (uyarilar if abs(fark) > 0.25 else kontroller).append(msg + (" — TUTMUYOR" if abs(fark) > 0.25 else " ✓"))

    tr = y.get("_truncgil")
    if tr and usd and tr.get("USD", {}).get("satis"):
        fark = (usd["deger"] / tr["USD"]["satis"] - 1) * 100
        msg = f"Dolar/TL Yahoo {fmt(usd['deger'], 4)} · yerel piyasa {fmt(tr['USD']['satis'], 4)} (fark %{fmt(fark)})"
        (uyarilar if abs(fark) > 0.5 else kontroller).append(msg + (" — TUTMUYOR" if abs(fark) > 0.5 else " ✓"))
    if tr and kalemler.get("gram_altin") and tr.get("HAS", {}).get("satis"):
        g = kalemler["gram_altin"]["deger"]
        fark = (tr["HAS"]["satis"] / g - 1) * 100
        kontroller.append(f"Gram: hesaplanan {fmt(g, 0)} · yerel has altın {fmt(tr['HAS']['satis'], 0)} "
                          f"(fark %{fmt(fark)}; yerel piyasa prim/makas içerir, güncelleme {tr.get('guncelleme')})")

    br = kalemler.get("brent")
    if br and br.get("gunluk") is not None and abs(br["gunluk"]) > 4:
        uyarilar.append(f"Brent günlük {yuzde(br['gunluk'])}: ay sonu vade geçişi olabilir — yüzdeyi yazmadan önce kontrol et")

    for k, kalem in kalemler.items():
        if kalem.get("rekor"):
            kontroller.append(f"{kalem['etiket']}: 5 yılın en yüksek kapanışının ÜZERİNDE — 'rekor' denebilir")

    return {
        "olusturma": simdi.astimezone(TSI).isoformat(),
        "olusturma_metin": an(simdi),
        "kalemler": kalemler,
        "tcmb": y.get("_tcmb"),
        "yerel": tr,
        "kontroller": kontroller,
        "uyarilar": uyarilar,
        "hatalar": hatalar,
    }


# --------------------------------------------------------------------------- çıktı

def satir(k: str, v: dict) -> str:
    if k == "us10y":
        deg = f"%{fmt(v['deger'], 3)}"
        gun = bp(v.get("gunluk_bp"))
        haf = bp(v.get("haftalik_bp"))
        ybb = bp(v.get("ybb_bp"))
    else:
        nd = 4 if k in ("usdtry", "eurtry", "eurusd") else (0 if k == "gram_altin" else 2)
        pre = {"gram_altin": "₺", "ons_altin": "$", "gumus": "$", "brent": "$"}.get(k, "")
        deg = pre + fmt(v["deger"], nd)
        gun, haf, ybb = yuzde(v.get("gunluk")), yuzde(v.get("haftalik")), yuzde(v.get("ybb"), 1)
    z = "—"
    if v.get("zirveye_uzaklik") is not None:
        zt = v.get("zirve_tarih")
        zt = tarih(dt.date.fromisoformat(zt)) + f" {zt[:4]}" if zt else "?"
        z = "REKOR" if v.get("rekor") else f"%{fmt(v['zirveye_uzaklik'], 1)} ({zt})"
        if k == "gram_altin":
            z += " ~yaklaşık"
    return f"| {v['etiket']} | {deg} | {gun} | {haf} | {ybb} | {v.get('an_metin', '—')} | {v.get('durum', '—')} | {z} |"


def markdown(r: dict) -> str:
    out = [f"# Piyasa verisi — {r['olusturma_metin']} TSİ", ""]
    k = r["kalemler"]
    if not k:
        out += ["**HİÇBİR KAYNAĞA ERİŞİLEMEDİ.** Ortamın ağ ayarı büyük ihtimalle kısıtlı. "
                "Bülteni WebSearch ile yaz ve bunu hata defterine işle.", ""]
    hdr = ["| Kalem | Değer | Günlük | Haftalık | YBB | Veri anı (TSİ) | Durum | Zirveye uzaklık (5y kapanış) |",
           "|---|---|---|---|---|---|---|---|"]
    out += ["## Piyasa özeti tablosu", ""] + hdr
    for key in TABLO:
        out.append(satir(key, k[key]) if key in k else f"| {key} | veri yok | | | | | | |")
    g = k.get("gram_altin", {})
    if g.get("ons_etkisi") is not None:
        out += ["", f"Gram altın ayrıştırma: ons etkisi {yuzde(g['ons_etkisi'])}, kur etkisi {yuzde(g['kur_etkisi'])} "
                f"→ gram {yuzde(g.get('gunluk'))}"]
    out += ["", "## Dünya", ""] + hdr
    for key in DUNYA:
        if key in k:
            out.append(satir(key, k[key]))

    out += ["", "## Kontroller", ""] + [f"- {x}" for x in r["kontroller"]]
    if r["uyarilar"]:
        out += ["", "## ⚠️ Uyarılar", ""] + [f"- {x}" for x in r["uyarilar"]]
    t = r.get("tcmb")
    if t:
        out += ["", f"TCMB gösterge kuru ({t.get('tarih')}): "
                + " · ".join(f"{c} {fmt(t[c]['alis'], 4)}/{fmt(t[c]['satis'], 4)}" for c in ("USD", "EUR") if c in t)]
    if r["hatalar"]:
        out += ["", "## Erişilemeyen kaynaklar", ""] + [f"- {a}: {b}" for a, b in r["hatalar"].items()]
    out += ["", "Notlar: 'Günlük' = son değer ÷ bir önceki işlem gününün kapanışı. Durum 'kapanış' ise piyasa şu an "
            "kapalı ve değer o günün kapanışıdır. Ons/gümüş seviyesi spot, yüzdeleri vadeli kontrattan. "
            "Gram altın hesaplamadır (yerel piyasa fiyatı makas/prim içerir)."]
    return "\n".join(out)


def main() -> int:
    r = topla()
    if "--json" in sys.argv:
        print(json.dumps(r, ensure_ascii=False, indent=2, default=str))
    else:
        print(markdown(r))
    return 0 if r["kalemler"] else 2


if __name__ == "__main__":
    sys.exit(main())
