# -*- coding: utf-8 -*-
"""Ice-man'in ordusu filmde: cok sayida yaratigi tek satirla kurmak (dizilim,
bekleme, ilerleme). Blender gerektirmez; blender_film, dovus_efekt ve
film_ses buradan okur.                                         2026-11-29

Kullanici (2026-11-29): "Herseyi onayliyorum ve devam et" -- 5. madde
(Claude'un listesi): "ovadaki buyuk orduyu tek satirla kurmak (dizilim,
bekleme, ilerleme); yuzlerce yaratigi tek tek yazmak mumkun degil".
SERI_SEZON1.md Part 2, 2. sahne: "ovada Ice-man ve buyuk ordu (zombi,
iskelet, creeper, orumcek)"; kullanici (2026-10-17): "bayagi buyuk bir
ordu yap". Dizilim, bekleme ve ilerleme FILMIN KURALI (oyunda ordu yok).

Senaryo (senaryo duzeyinde; tek grup ya da liste):
  "ordu": [{"ad": "oz", "tur": "zombi", "asama": [1, 2, 3], "sayi": 60,
            "merkez": [98.0, 0.0], "en": 40.0, "derinlik": 14.0, "yon": 90.0,
            "aralik": 2.0, "sapma": 0.45, "bakis": 12.0, "bekle": 25.0,
            "tohum": 1, "kat": 1.0,
            "ilerle": [{"t": [2.0, 9.0], "yol": 8.0}],
            "saldirgan": 4.0}]
  ad        uye adlarinin oneki: oz000, oz001, ...
  yon       ordunun baktigi yon, film aracinin acisi (0 = +y, saat yonu
            tersine; 90 = bati). en yona dik, derinlik yon boyunca.
  aralik    izgara adimi (blok); her uye kendi gozunde `sapma` kadar oynar.
  bakis     her uyenin ilk bakisi yon +- bakis (derece).
  bekle     beklerken ortalama BEKLE_SIKLIK sn'de bir yon +- bekle'ye doner
            (0: donmez). Ilerleme araliginda donmez.
  ilerle    yon boyunca `yol` blok; on sira once kalkar (SIRA_GECIKME), en
            arka sira t'nin sonunda varir. Hiz herkese ayni: aradaki bosluk
            yolda daralmaz.
  saldirgan yalniz zombi: o andan sonra kollar daha yuksek (yaratik_film).
  kat       uyelerin bastigi yukseklik; yazilmazsa blok mekanda merkezin
            cevresinin en sik yuzeyi, mekansiz 0.

Blok mekanda her uyenin yeri ve yolu denetlenir: ayak izinin zemini kat'ta
olmali (agac kutugu, ev, sur degil) ve boyu boyunca blok olmamali. Uygun
olmayan goz atlanir; yetmezse HATA. Bloklarin bittigi yer (hanedanda surun
28 blok disi) zemin degil: ufuk duzlemi yalniz cizim, uye orada dusardi.
"""
import json
import math
import random

TURLER = {"zombi": 3, "iskelet": 2, "creeper": 2, "orumcek": 2}   # yaratik_film.TURLER
# uyeler arasi en az (blok, merkezden merkeze): film araci aktorleri
# CARPISMA_ARA (1,05) yakinliginda iter; orumcek oyunda 1,4 x 0,9
EN_AZ_ARA = {"zombi": 1.1, "iskelet": 1.1, "creeper": 1.1, "orumcek": 1.6}
INSAN_ARA = 1.1
# ayak izinin yarisi ve boy (blok): EntityTypes (oyuncu 0,6 x 1,8)
YARI = {"zombi": 0.3, "iskelet": 0.3, "creeper": 0.3, "orumcek": 0.7}
BOY = {"zombi": 1.95, "iskelet": 1.99, "creeper": 1.7, "orumcek": 0.9}
VARSAYILAN = {"asama": 1, "aralik": 2.0, "sapma": 0.45, "bakis": 12.0, "bekle": 25.0, "tohum": 1}
BEKLE_SIKLIK = 4.0      # sn
SIRA_GECIKME = 0.2      # sn: arka sira on siradan bu kadar sonra kalkar
KALKIS_DAGILMA = 0.15   # sn: ayni siradakilerin kalkisi bu kadar dagilir (< SIRA_GECIKME)
EN_HIZLI = 5.6          # blok/sn: film aracinin kosusu (blender_film.KOS)
EN_KISA_YURUME = 0.5    # sn
YOL_ADIM = 0.5          # blok: ilerleme yolunun denetim araligi
EN_COK_UYE = 999
_onbellek = {}


def on_yon(aci):
    a = math.radians(aci)
    return (-math.sin(a), math.cos(a))      # blender_film.on_yon


def sag_yon(aci):
    a = math.radians(aci)
    return (math.cos(a), math.sin(a))       # blender_film.sag_yon


def _gruplar(senaryo):
    o = senaryo.get("ordu")
    if not o:
        return []
    return [o] if isinstance(o, dict) else list(o)


def _sayi(g, k, ad):
    v = g.get(k)
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        raise ValueError("ordu %s: %r sayi olmali (%r)" % (ad, k, v))
    return float(v)


def ayar(g):
    """Grup ayarinin denetlenmis, varsayilanlari doldurulmus kopyasi."""
    ad = g.get("ad")
    if not isinstance(ad, str) or not ad:
        raise ValueError("ordu: her grubun bir 'ad'i (uye oneki) olmali")
    tur = g.get("tur")
    if tur not in TURLER:
        raise ValueError("ordu %s: bilinmeyen tur %r (%s)" % (ad, tur, ", ".join(TURLER)))
    s = dict(VARSAYILAN)
    s.update(g)
    sayi = s.get("sayi")
    if isinstance(sayi, bool) or not isinstance(sayi, int) or not 1 <= sayi <= EN_COK_UYE:
        raise ValueError("ordu %s: sayi 1..%d tam sayi olmali (%r)" % (ad, EN_COK_UYE, sayi))
    asama = s["asama"] if isinstance(s["asama"], list) else [s["asama"]]
    if not asama or any(isinstance(a, bool) or not isinstance(a, int) or not 1 <= a <= TURLER[tur]
                        for a in asama):
        raise ValueError("ordu %s: asama 1..%d (ya da onlarin listesi) olmali (%r)" % (ad, TURLER[tur], s["asama"]))
    s["asama"] = asama
    m = s.get("merkez")
    if not (isinstance(m, (list, tuple)) and len(m) == 2):
        raise ValueError("ordu %s: merkez [x, y] olmali (%r)" % (ad, m))
    s["merkez"] = [float(m[0]), float(m[1])]
    for k in ("en", "derinlik", "yon", "aralik", "sapma", "bakis", "bekle"):
        s[k] = _sayi(s, k, ad)
    if s["en"] < 0 or s["derinlik"] < 0:
        raise ValueError("ordu %s: en ve derinlik 0 ya da buyuk olmali" % ad)
    if s["aralik"] - 2 * s["sapma"] < EN_AZ_ARA[tur] - 1e-9:
        raise ValueError("ordu %s: aralik - 2 x sapma = %.2f blok, %s icin en az %.2f"
                         % (ad, s["aralik"] - 2 * s["sapma"], tur, EN_AZ_ARA[tur]))
    if s.get("saldirgan") is not None:
        if tur != "zombi":
            raise ValueError("ordu %s: 'saldirgan' yalniz zombide (%s)" % (ad, tur))
        s["saldirgan"] = _sayi(s, "saldirgan", ad)
    il = []
    for i in s.get("ilerle") or []:
        t = i.get("t")
        if not (isinstance(t, (list, tuple)) and len(t) == 2 and t[1] > t[0]):
            raise ValueError("ordu %s: ilerle t [bas, son] olmali (%r)" % (ad, t))
        il.append({"t": [float(t[0]), float(t[1])], "yol": _sayi(i, "yol", ad)})
    il.sort(key=lambda i: i["t"][0])
    for a_, b_ in zip(il, il[1:]):
        if b_["t"][0] < a_["t"][1]:
            raise ValueError("ordu %s: ilerleme araliklari ust uste biniyor" % ad)
    s["ilerle"] = il
    if s.get("kat") is not None:
        s["kat"] = _sayi(s, "kat", ad)
    return s


def gozler(s):
    """[(sira, u, v)]: izgaranin gozleri; sira 0 en on (yon tarafi)."""
    sutun = int(math.floor(s["en"] / s["aralik"] + 1e-9)) + 1
    satir = int(math.floor(s["derinlik"] / s["aralik"] + 1e-9)) + 1
    out = []
    for j in range(satir):
        for i in range(sutun):
            out.append((j, (i - (sutun - 1) / 2.0) * s["aralik"], ((satir - 1) / 2.0 - j) * s["aralik"]))
    return out


def _zemin_seviyesi(M, x, y, r=3):
    """Cevrenin en sik yuzeyi (mekan.ZamanliMekan.zemin_seviyesi'nin aynisi,
    patlamasiz Mekan icin)."""
    say = {}
    for dx in range(-r, r + 1):
        for dy in range(-r, r + 1):
            h = M.yuzey(x + dx, y + dy, None, None)
            if h > -63.0:
                say[h] = say.get(h, 0) + 1
    if not say:
        return None
    return max(say, key=lambda h: (say[h], -h))


def yer_uygun(M, x, y, kat, tur):
    """Uye (x, y)'de durabilir mi: ayak izinin zemini kat'ta, boyu bos."""
    yari = YARI[tur]
    if M is None:
        return True
    if abs(M.zemin(x, y, kat, yari) - kat) > 1e-6:
        return False
    for h in (0.3, 1.0, BOY[tur] - 0.1):
        for dx in (-yari, 0.0, yari):
            for dy in (-yari, 0.0, yari):
                if M.kati_mi((x + dx, y + dy, kat + h), saydam_gecer=False):
                    return False
    return True


def _yol_uygun(M, p, s, kat):
    on = on_yon(s["yon"])
    x, y = p
    for i in s["ilerle"]:
        n = max(1, int(math.ceil(abs(i["yol"]) / YOL_ADIM)))
        for k in range(1, n + 1):
            d = i["yol"] * k / n
            if not yer_uygun(M, x + on[0] * d, y + on[1] * d, kat, s["tur"]):
                return False
        x, y = x + on[0] * i["yol"], y + on[1] * i["yol"]
    return True


def _mekan(senaryo):
    import mekan as MK
    return MK.yukle(senaryo) if MK.blok_mekan_mi(senaryo) else None


def _uret(senaryo):
    yazili = senaryo.get("aktorler", {})
    sure = float(senaryo.get("sure", 0.0))
    M = _mekan(senaryo)
    aktorler, olaylar, ozet = {}, [], []
    dolu = [(v["konum"][0], v["konum"][1], INSAN_ARA) for v in yazili.values() if v.get("konum")]
    for g in _gruplar(senaryo):
        s = ayar(g)
        ad, tur = s["ad"], s["tur"]
        rnd = random.Random(int(s["tohum"]) * 7919 + sum(map(ord, ad)) * 31)
        kat = s.get("kat")
        if kat is None:
            kat = (_zemin_seviyesi(M, *s["merkez"]) if M is not None else 0.0)
            if kat is None:
                raise ValueError("ordu %s: merkezin cevresinde zemin yok (%.1f, %.1f)" % ((ad,) + tuple(s["merkez"])))
        kat = float(kat)
        on, sg = on_yon(s["yon"]), sag_yon(s["yon"])
        hucre = gozler(s)
        rnd.shuffle(hucre)
        alinan = []
        for j, u, v in hucre:
            if len(alinan) == s["sayi"]:
                break
            x = s["merkez"][0] + sg[0] * u + on[0] * v + rnd.uniform(-s["sapma"], s["sapma"])
            y = s["merkez"][1] + sg[1] * u + on[1] * v + rnd.uniform(-s["sapma"], s["sapma"])
            ara = EN_AZ_ARA[tur]
            if any(math.hypot(x - a, y - b) < max(ara, r) - 1e-9 for a, b, r in dolu):
                continue
            if not (yer_uygun(M, x, y, kat, tur) and _yol_uygun(M, (x, y), s, kat)):
                continue
            alinan.append((j, round(x, 4), round(y, 4)))
            dolu.append((x, y, ara))
        if len(alinan) < s["sayi"]:
            raise ValueError("ordu %s: alanda %d uygun yer var, %d istendi (agac, bina, zeminsiz yer ya "
                             "da baska aktor; alani buyut ya da sayiyi azalt)" % (ad, len(alinan), s["sayi"]))
        alinan.sort(key=lambda a: (a[0], a[1], a[2]))     # adlar onden arkaya
        en_arka = max(j for j, _, _ in alinan)
        for n, (j, x, y) in enumerate(alinan):
            uad = "%s%03d" % (ad, n)
            if uad in yazili or uad in aktorler:
                raise ValueError("ordu %s: %s adinda aktor zaten var" % (ad, uad))
            aktorler[uad] = {"yaratik": tur, "asama": rnd.choice(s["asama"]), "konum": [x, y],
                             "bak": round(s["yon"] + rnd.uniform(-s["bakis"], s["bakis"]), 3),
                             "kat": kat, "_ordu": {"grup": ad, "sayi": s["sayi"]}}
            # ilerleme: on sira once kalkar, hiz herkese ayni
            yuruyus, p = [], [x, y]
            for i in s["ilerle"]:
                t0, t1 = i["t"]
                gec = en_arka * SIRA_GECIKME + KALKIS_DAGILMA
                yol_sure = t1 - t0 - gec
                if yol_sure < EN_KISA_YURUME:
                    raise ValueError("ordu %s: ilerleme %.1f-%.1f sn, %d sira icin kisa (en az %.2f sn)"
                                     % (ad, t0, t1, en_arka + 1, gec + EN_KISA_YURUME))
                hiz = abs(i["yol"]) / yol_sure
                if hiz > EN_HIZLI + 1e-9:
                    raise ValueError("ordu %s: ilerleme %.1f blok/sn, en cok %.1f" % (ad, hiz, EN_HIZLI))
                tk = t0 + j * SIRA_GECIKME + rnd.uniform(0.0, KALKIS_DAGILMA)
                p = [p[0] + on[0] * i["yol"], p[1] + on[1] * i["yol"]]
                olaylar.append({"t": round(tk, 4), "aktor": uad, "git": [round(p[0], 4), round(p[1], 4)],
                                "adim": round(hiz, 4), "_ordu": ad})
                yuruyus.append((tk, t1 + 0.6))
            # bekleme: ara sira yon degistirir (yuruyuste degil)
            if s["bekle"] > 0 and sure > 0:
                tb = rnd.uniform(0.3, BEKLE_SIKLIK)
                while tb < sure:
                    if not any(a - 0.4 <= tb <= b for a, b in yuruyus):
                        olaylar.append({"t": round(tb, 4), "aktor": uad, "_ordu": ad,
                                        "bak": round(s["yon"] + rnd.uniform(-s["bekle"], s["bekle"]), 3)})
                    tb += rnd.uniform(0.6, 1.4) * BEKLE_SIKLIK
            if s.get("saldirgan") is not None:
                olaylar.append({"t": round(s["saldirgan"] + rnd.uniform(0.0, 0.5), 4), "aktor": uad,
                                "saldirgan": True, "_ordu": ad})
        ozet.append({"ad": ad, "tur": tur, "sayi": s["sayi"], "kat": kat})
    olaylar.sort(key=lambda o: (o["t"], o["aktor"]))
    return {"aktorler": aktorler, "olaylar": olaylar, "gruplar": ozet}


def uret(senaryo):
    """{"aktorler", "olaylar", "gruplar"} (onbellekte; her cagri kopya verir)."""
    if not senaryo.get("ordu"):
        return {"aktorler": {}, "olaylar": [], "gruplar": []}
    anahtar = json.dumps({"ordu": senaryo["ordu"], "mekan": senaryo.get("mekan"), "sure": senaryo.get("sure"),
                          "yazili": {k: v.get("konum") for k, v in senaryo.get("aktorler", {}).items()},
                          "patla": [o for o in senaryo.get("olaylar", []) if "patla" in o]},
                         sort_keys=True, default=str)
    if anahtar not in _onbellek:
        _onbellek[anahtar] = json.dumps(_uret(senaryo))
    return json.loads(_onbellek[anahtar])


def aktorler(senaryo):
    """Yazili aktorler (ayni nesneler) + ordunun uyeleri."""
    out = dict(senaryo.get("aktorler", {}))
    if senaryo.get("ordu"):
        out.update(uret(senaryo)["aktorler"])
    return out


def olaylar(senaryo):
    return uret(senaryo)["olaylar"] if senaryo.get("ordu") else []


def adim_sesi(v, taban=0.5):
    """Ordunun uyesinin adim sesi: grubun N adimi ust uste biner, toplam
    yaklasik kok N ile buyur; uye basina taban / kok N."""
    o = v.get("_ordu") if isinstance(v, dict) else None
    return taban / math.sqrt(o["sayi"]) if o else taban
