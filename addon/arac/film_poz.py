"""Film icin kendi poz animasyonlarimiz (Bedrock bicimi).        v7.99.10

1. bolumun hikayesi Epic Fight'ta olmayan hareketler istiyor: yere dusup
yatmak, comelip topraga dokunmak, etrafa bakmak, kagida bakmak, sendelemek,
diz cokmek, yuzustu dusmek, govdeyi tutarak yurumek, bayilmak.
Bunlar burada YAZILIYOR (uydurulmus bir dis dosya yok) ve
blender_film.py "poz" olayiyla oynatiyor.

Kurallar (bedrock_onizleme.Model ile olculdu, v7.99.10):
  * kol X -90  -> one kalkar          * kok X -90 -> sirtustu
  * kok X +90  -> yuzustu             * kafa Y +45 -> karakterin sagina
  * kafa X +30 -> asagi bakar
Yere degen pozlar ZEMINE OTURTULUR: her anahtar karede modelin en alt
noktasi olculup kok o kadar kaldirilir/indirilir (dizsiz bacak + tek
kutu govde; elle yazilan yukseklik hep yanlis cikiyordu).
Bir eli bir noktaya goturen pozlar (govdeyi tutmak) kol acisini
ARAYARAK buluyor: hedef nokta + aci izgarasi, en yakin cozum.
"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bedrock_onizleme as B  # noqa: E402
import hareket  # noqa: E402

GEO = "Simsek_Kol_Kaynak/models/entity/aktor.geo.json"
ONEK = "animation.film."
SAG_YUMRUK = [6.0, 13.3, 0.5]      # ic uzay
SOL_YUMRUK = [-6.0, 13.3, 0.5]


def _geo():
    return B.oku(GEO)


def en_alt(geo, anim, t):
    """Modelin (ust katman haric) en alt noktasi, px."""
    m = B.Model(geo, anim, t)
    y = 1e9
    for ad, b in m.kemik.items():
        for c in b.get("cubes", []):
            if c.get("inflate", 0) > 0:
                continue
            o, z = c["origin"], c["size"]
            for a in (0, 1):
                for bb in (0, 1):
                    for d in (0, 1):
                        p = m.nokta(ad, [-(o[0] + z[0] * a), o[1] + z[1] * bb, o[2] + z[2] * d])
                        y = min(y, p[1])
    return y


def zemine_oturt(geo, anim, zamanlar):
    """Verilen anlarda kok Y'sini, en alt nokta tam zemine degecek sekilde yazar."""
    anim["_oturt"] = list(zamanlar)       # akici surum sik aralikla yeniden oturtur
    kok = anim["bones"].setdefault("root", {})
    eski = kok.get("position", {"0.0": [0, 0, 0]})
    yeni = {}
    for t in zamanlar:
        p = B.deger(eski, t)
        dene = {"bones": dict(anim["bones"], root=dict(kok, position={"0.0": [p[0], 0.0, p[2]]}))}
        yeni["%.3f" % t] = [p[0], round(-en_alt(geo, dene, t), 3), p[2]]
    kok["position"] = yeni


def kol_ara(geo, kemik, yumruk, hedef, taban=None):
    """Yumrugu `hedef` noktasina (ic uzay, px) en yakin goturen kol acisi.
    Kaba izgara (15 derece), sonra iki kez inceltme (5, 1.5 derece)."""
    bones0 = dict((taban or {}).get("bones", {}))

    def uzak(r):
        b = dict(bones0)
        b[kemik] = {"rotation": list(r)}
        return math.dist(B.Model(geo, {"bones": b}, 0).nokta(kemik, yumruk[:]), hedef)
    en = min(((uzak((x, y, z)), (x, y, z)) for x in range(-180, 181, 15)
              for y in range(-90, 91, 15) for z in range(-90, 91, 15)))
    for adim in (5.0, 1.5):
        x0, y0, z0 = en[1]
        en = min(((uzak((x0 + i * adim, y0 + j * adim, z0 + k * adim)),
                   (x0 + i * adim, y0 + j * adim, z0 + k * adim))
                  for i in range(-3, 4) for j in range(-3, 4) for k in range(-3, 4)))
    return [round(v, 1) for v in en[1]], en[0]


# ---- Karanlik Tirpan'in film tutusu (v7.99.10) ----
# Kullanici: "mizragi tutusu bir garip." Antitheus'un bekleme durusu
# tirpani BICAGIN DIBINDEN tutuyor: ayakta bicak yerde capa gibi, kavisli
# bicak belin etrafina doluyor; yerde yatarken sap havaya dikiliyor.
# Dovus disinda: sap dik, el sapin alt ucte birinde, bicak basin ustunde
# one bakar (olum melegi tutusu); yerde: tirpan yere yatik. Vuruslara
# dokunulmuyor (Antitheus'un olculmus hareketleri).
# Silah modeli (ic uzay, px): sap z -19.5..36.5 boyunca x=-6, y=13.3;
# bicak -Z ucunda (z -22.5..-2.5), +Y yonunde kavisli; el pivotu z=0.5.
TIRPAN_GEO = "Simsek_Kol_Kaynak/models/entity/karanlik_tirpan.geo.json"
TIRPAN_KEMIK = "tirpan"
SAP_BICAK = [-6.0, 13.3, -2.5]
SAP_DIP = [-6.0, 13.3, 36.5]
BICAK_UC = [-6.0, 32.0, -10.0]
EL_PIVOT = [-6.0, 13.3, 0.5]


def _kup_koseleri(silah):
    """Silahin her kupunun koseleri (ic uzay, kemiginin yerel koordinatinda)
    -- zemin/govde olcumu icin."""
    out = []
    for b in silah["minecraft:geometry"][0]["bones"]:
        for c in b.get("cubes", []):
            o, z = c["origin"], c["size"]
            for a in (0, 1):
                for bb in (0, 1):
                    for d in (0, 1):
                        out.append(B.ic([o[0] + z[0] * a, o[1] + z[1] * bb, o[2] + z[2] * d]))
    return out


def _tirpan_noktalari():
    """Silahin her kupunun koseleri (ic uzay) -- zemin/govde olcumu icin."""
    return _kup_koseleri(B.oku(TIRPAN_GEO))


def _birim(v):
    n = math.sqrt(sum(x * x for x in v)) or 1e-9
    return [x / n for x in v]


def _yon_artigi(tm, kemik, m, bas, dip, yan, d_sap, d_yan):
    """Puruzsuz artik: sap yonu - d_sap, yan yonu - d_yan (yarim agirlik)."""
    a = tm.nokta(kemik, B.ic(bas), m)
    s = _birim([tm.nokta(kemik, B.ic(dip), m)[i] - a[i] for i in range(3)])
    u = [tm.nokta(kemik, B.ic(yan), m)[i] - a[i] for i in range(3)]
    k = sum(u[i] * s[i] for i in range(3))
    u = _birim([u[i] - k * s[i] for i in range(3)])
    return [s[i] - d_sap[i] for i in range(3)] + [0.5 * (u[i] - d_yan[i]) for i in range(3)]


def _lm(artik, r, adim=0.01, tur=40):
    """Levenberg-Marquardt (3 aci, derece): bir onceki anahtarin cozumunden
    baslar; izgara (8125 deneme) yerine ~20 deneme."""
    import numpy as np
    lam = 1e-3
    f0 = artik(r)
    e0 = sum(x * x for x in f0)
    for _ in range(tur):
        if e0 < 1e-14:
            break
        J = []
        for j in range(3):
            rr = list(r)
            rr[j] += adim
            fj = artik(rr)
            J.append([(fj[i] - f0[i]) / adim for i in range(len(f0))])
        Jm = np.array(J).T
        d = -np.linalg.solve(Jm.T @ Jm + lam * np.eye(3), Jm.T @ np.array(f0))
        r2 = [r[i] + float(d[i]) for i in range(3)]
        f2 = artik(r2)
        e2 = sum(x * x for x in f2)
        if e2 < e0:
            r, f0, e0, lam = r2, f2, e2, max(lam / 3.0, 1e-9)
        else:
            lam *= 10.0
            if lam > 1e6:
                break
    return r


def silah_tutus(geo, kemikler, d_sap, d_yan, el_z, silah, kemik, bas, dip, yan, eksen, noktalar,
                bas_aci=None):
    """rightItem donusu + konumu: silahin sapi (bas -> dip) dunyada d_sap
    yonunde, `yan` noktasi (sapa dik bilesen) d_yan yonunde, el sapin
    eksen(el_z) noktasinda (silah kemiginin yerel koordinati).
    Donus: aci izgarasi (15 derece) + iki inceltme; konum: dogrusal cozum
    (Bedrock'ta konum donusten SONRA ebeveyn uzayinda eklenir).
    bas_aci verilirse izgara atlanir, inceltme oradan baslar (bir onceki
    anahtarin cozumu: izgara 8125 deneme, ~6 sn; inceltme 686)."""
    tm = B.Model(silah)
    d_sap, d_yan = _birim(d_sap), _birim(d_yan)

    def model(r, p=(0, 0, 0)):
        b = dict(kemikler)
        b["rightItem"] = {"rotation": list(r), "position": list(p)}
        return B.Model(geo, {"bones": b}, 0)

    def hata(r):
        m = model(r)
        a = tm.nokta(kemik, B.ic(bas), m)
        s = _birim([tm.nokta(kemik, B.ic(dip), m)[i] - a[i] for i in range(3)])
        u = [tm.nokta(kemik, B.ic(yan), m)[i] - a[i] for i in range(3)]
        k = sum(u[i] * s[i] for i in range(3))
        u = _birim([u[i] - k * s[i] for i in range(3)])
        e1 = math.acos(max(-1, min(1, sum(s[i] * d_sap[i] for i in range(3)))))
        e2 = math.acos(max(-1, min(1, sum(u[i] * d_yan[i] for i in range(3)))))
        return e1 + 0.5 * e2
    if bas_aci is None:
        en = min((hata((x, y, z)), (x, y, z)) for x in range(-180, 181, 15)
                 for y in range(-90, 91, 15) for z in range(-180, 181, 15))
        for adim in (5.0, 1.0):
            x0, y0, z0 = en[1]
            en = min((hata((x0 + i * adim, y0 + j * adim, z0 + k * adim)),
                      (x0 + i * adim, y0 + j * adim, z0 + k * adim))
                     for i in range(-3, 4) for j in range(-3, 4) for k in range(-3, 4))
    else:
        en = (0.0, tuple(_lm(lambda r_: _yon_artigi(tm, kemik, model(r_), bas, dip, yan, d_sap, d_yan),
                             list(bas_aci))))
        en = (hata(en[1]), en[1])
    r = [round(v, 1) for v in en[1]]
    # konum: sapin el_z noktasi el pivotuna gelsin (dogrusal, 3 birim deneme)
    q = eksen(el_z)
    m0 = model(r)
    hedef = m0.nokta("rightArm", B.ic(EL_PIVOT)[:])     # KOLDAKI nokta: kaydirmayla oynamaz
    w0 = tm.nokta(kemik, B.ic(q), m0)
    J = []
    for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        w = tm.nokta(kemik, B.ic(q), model(r, e))
        J.append([w[i] - w0[i] for i in range(3)])
    fark = [hedef[i] - w0[i] for i in range(3)]
    # J satirlari = birim konumun dunya etkisi; fark = sum p_k J_k
    import numpy as np
    p = [round(float(v), 2) for v in np.linalg.solve(np.array(J).T, np.array(fark))]
    m = model(r, p)
    el_hata = math.dist(tm.nokta(kemik, B.ic(q), m), m.nokta("rightArm", B.ic(EL_PIVOT)[:]))
    alt = min(tm.nokta(kemik, n[:], m)[1] for n in noktalar)
    return r, p, {"yon_hatasi_derece": round(math.degrees(en[0]), 2), "el_sap_px": round(el_hata, 3),
                  "en_alt_px": round(alt, 2)}


def tirpan_tutus(geo, kemikler, d_sap, d_bicak, el_z):
    """rightItem donusu + konumu: sap (bicaktan dibe) dunyada d_sap yonunde,
    bicak d_bicak yonunde, el sapin z=el_z noktasinda (silah_tutus)."""
    return silah_tutus(geo, kemikler, d_sap, d_bicak, el_z, B.oku(TIRPAN_GEO), TIRPAN_KEMIK,
                       SAP_BICAK, SAP_DIP, BICAK_UC, lambda z: [-6.0, 13.3, z], _tirpan_noktalari())


# ---- Ay Isigi Asasi'nin film tutusu (2026-11-29; Ice-man, 2. bolum Part 2) ----
# Kullanici: "Herseyi onayliyorum ve devam et" -- 5. madde: Ice-man'in
# asasi ve firtinayi koyulastiran hareketi. Asa oyundaki cizimin aynisi,
# sapi dik (arac/asa_ayisigi.py). Beklerken: kol hafif one-disa, asa dik,
# dibi yerden 1.5 px, cizim one bakar (pence basin ustunde). Kaldirirken:
# kol basin ustune, asa dik kalir (bilek doner), el sapin dibine yakin.
# Asayla dovus (WoM asa seti) 3.-4. partta; orada ayrica olculecek.
ASA_KOL = [-15.0, 0.0, 10.0]
ASA_SOL = [-4.0, 0.0, -6.0]
ASA_UST_KOL = [-165.0, 0.0, 12.0]
ASA_UST_SOL = [-38.0, 0.0, -22.0]
ASA_UST_BAS = [-12.0, 0.0, 0.0]
ASA_UST_EL = 14.0               # px: kaldirista el sapin dibinden bu kadar yukarida
ASA_KALDIR = 0.6                # sn
ASA_ADIM = 0.1                  # sn: tutus her bu kadarda yeniden cozulur (el sapta kalsin)
# beklemenin tam izgarali cozumu (2026-11-29); cozucu buradan inceltir,
# kaldirmanin her anahtari bir oncekinden (test/asa_ayisigi.mjs tam
# izgarayla karsilastiriyor)
ASA_BASLANGIC = (10.0, 75.0, 90.0)
_ASA = None


def asa():
    """Asanin film geometrisi ve sap noktalari (bir kez)."""
    global _ASA
    if _ASA is None:
        import asa_ayisigi as AS
        px = AS.pikseller()
        o = AS.olculer(px)
        n = AS.sap_noktalari(px)
        # donus kuplerde: sap ekseni kemigin z'si boyunca x = -6, y = 13.3
        _ASA = {"geo": AS.geometri(px), "kemik": AS.KEMIK, "bas": n["bas"], "dip": n["dip"], "yan": n["yan"],
                "eksen": lambda z: [AS.EL[0], AS.EL[1], z], "z_dip": n["dip"][2], "noktalar": AS.koseler(px)}
    return _ASA


def asa_tutus(geo, kemikler, d_sap, d_yan, el_z, bas_aci=ASA_BASLANGIC):
    a = asa()
    return silah_tutus(geo, kemikler, d_sap, d_yan, el_z, a["geo"], a["kemik"], a["bas"], a["dip"],
                       a["yan"], a["eksen"], a["noktalar"], bas_aci=bas_aci)


def _asa_hareketi(geo, bastan, sona):
    """bastan -> sona (0..1 arasi her ASA_ADIM'da) kol, sol kol, bas ve
    tutus. Her anahtarda tutus yeniden cozulur (bir onceki anahtarin
    cozumunden): el sapta kalir."""
    n = int(round(ASA_KALDIR / ASA_ADIM))
    kanal = {"rightArm": {}, "leftArm": {}, "head": {}, "rightItem": {}}
    pos, rap, onceki = {}, [], ASA_BASLANGIC
    for i in range(n + 1):
        u = i / float(n)
        e = u * u * (3 - 2 * u)                       # yumusak giris-cikis
        k = bastan + (sona - bastan) * e
        kol = [ASA_KOL[j] + (ASA_UST_KOL[j] - ASA_KOL[j]) * k for j in range(3)]
        sol = [ASA_SOL[j] + (ASA_UST_SOL[j] - ASA_SOL[j]) * k for j in range(3)]
        bas = [ASA_UST_BAS[j] * k for j in range(3)]
        m = B.Model(geo, {"bones": {"rightArm": {"rotation": kol}}}, 0)
        el_y = m.nokta("rightArm", B.ic(EL_PIVOT)[:])[1]
        z0 = asa()["z_dip"] - (el_y - 1.5)              # beklerken: dibi yerden 1.5 px
        z1 = asa()["z_dip"] - ASA_UST_EL
        r, p, ra = asa_tutus(geo, {"rightArm": {"rotation": kol}}, [0, -1, 0], [1, 0, 0], z0 + (z1 - z0) * k,
                             bas_aci=onceki)
        onceki = tuple(r)
        t = "%.2f" % (i * ASA_ADIM)
        kanal["rightArm"][t] = [round(v, 2) for v in kol]
        kanal["leftArm"][t] = [round(v, 2) for v in sol]
        kanal["head"][t] = [round(v, 2) for v in bas]
        kanal["rightItem"][t] = r
        pos[t] = p
        rap.append(ra)
    b = {"rightArm": {"rotation": kanal["rightArm"]}, "leftArm": {"rotation": kanal["leftArm"]},
         "head": {"rotation": kanal["head"]}, "rightItem": {"rotation": kanal["rightItem"], "position": pos}}
    return b, {"el_sap_px": max(x["el_sap_px"] for x in rap), "yon_hatasi_derece": max(x["yon_hatasi_derece"] for x in rap),
               "en_alt_px": min(x["en_alt_px"] for x in rap)}


def _a(uzun, kemikler, dongu=False):
    return {"animation_length": uzun, "loop": True if dongu else "hold_on_last_frame",
            "bones": kemikler}


def pozlar(akici=False):
    """Film pozlari. akici=False: 1. bolumun cizildigi hali (anahtarlar
    arasi dogrusal) -- cizilmis bloklarla tutarlilik icin DEGISMEZ.
    akici=True: ayni anahtarlar egriyle (hareket.akici_kanal), kol ve bas
    govdeden biraz sonra (ortusme), buyuk kol hareketinin sonunda hafif
    tasma; yere degen pozlar sik aralikla yeniden zemine oturtulur."""
    geo = _geo()
    P = {}

    # ---- dus: arkaya devrilip sirtustu yere yatar (1. sahne son darbe) ----
    # YERE DEGEN SON HAL (v7.99.14): eskisinde kafanin arkasi omuzlari
    # kaldiriyordu -- govde 2,74 px, bacaklar 1,9-2,8 px havada (Part 1'in
    # basinda cukurda yatan Baris; Part 1 teslim edildi, yeniden cizilmiyor).
    # Izgara aramasi: ust govde belden 8 derece kalkik, cene 15 derece gogse,
    # kollar YANLARDA (dovus v2 zemin testi: basin ustunde acik kollar
    # omuzdan 0,53-0,65 px havada kaliyordu; ikinci arama: kol x 0, yana
    # 15 derece) -- butun ana parcalar <= 0,05 px.
    P["dus"] = _a(0.7, {
        "root": {"rotation": {"0.0": [0, 0, 0], "0.25": [-35, 0, 0], "0.55": [-90, 0, 0], "0.7": [-90, 0, 0]}},
        "waist": {"rotation": {"0.0": [0, 0, 0], "0.55": [4, 0, 0], "0.7": [8, 0, 0]}},
        "rightArm": {"rotation": {"0.0": [0, 0, 0], "0.3": [-70, 0, 30], "0.55": [-20, 0, 25], "0.7": [0, 0, 15]}},
        "leftArm": {"rotation": {"0.0": [0, 0, 0], "0.3": [-60, 0, -30], "0.55": [-15, 0, -25], "0.7": [0, 0, -15]}},
        "head": {"rotation": {"0.0": [0, 0, 0], "0.3": [-25, 0, 0], "0.55": [10, 0, 0], "0.7": [15, 0, 0]}},
        "rightLeg": {"rotation": {"0.0": [0, 0, 0], "0.55": [-8, 0, 6], "0.7": [0, 0, 8]}},
        "leftLeg": {"rotation": {"0.0": [0, 0, 0], "0.55": [6, 0, -6], "0.7": [0, 0, -8]}},
    })
    zemine_oturt(geo, P["dus"], [0.0, 0.1, 0.25, 0.4, 0.55, 0.7])

    # ---- comel_dokun: diz coker, one egilir, sag eliyle topraga dokunur ----
    # (Dizsiz bacakla ayakta comelmek yere yetismiyordu: el 5 px havada.)
    comel = {"rightLeg": {"rotation": {"0.0": [0, 0, 0], "0.5": [90, 0, 3], "1.6": [90, 0, 3]}},
             "leftLeg": {"rotation": {"0.0": [0, 0, 0], "0.5": [90, 0, -3], "1.6": [90, 0, -3]}},
             "waist": {"rotation": {"0.0": [0, 0, 0], "0.5": [38, 0, 0], "1.6": [38, 0, 0]}},
             "head": {"rotation": {"0.0": [0, 0, 0], "0.5": [20, 0, 0], "1.6": [20, 0, 0]}},
             "leftArm": {"rotation": {"0.0": [0, 0, 0], "0.5": [-25, 0, -12], "1.6": [-25, 0, -12]}}}
    P["comel_dokun"] = _a(1.6, comel)
    zemine_oturt(geo, P["comel_dokun"], [0.0, 0.15, 0.3, 0.5, 1.6])
    durus = {"bones": {k: {kk: B.deger(vv, 0.5) if isinstance(vv, dict) else vv for kk, vv in v.items()}
                       for k, v in P["comel_dokun"]["bones"].items()}}
    m = B.Model(geo, durus, 0)
    omz = m.nokta("rightArm", [5.0, 22.0, 0.0])
    hedef = [omz[0] + 0.5, 2.0, omz[2] - 5.0]          # omzun onunde, yerden 2 px (yumruk yarisi)
    kol, hata = kol_ara(geo, "rightArm", SAG_YUMRUK, hedef, durus)
    P["comel_dokun"]["bones"]["rightArm"] = {"rotation": {"0.0": [0, 0, 0], "0.5": [-40, 0, 0],
                                                          "0.9": kol, "1.6": kol}}
    P["comel_dokun"]["_cozum"] = {"sag_el_yer_hatasi_px": round(hata, 2)}

    # ---- etrafa_bak: kafa ve gövde saga-sola ----
    P["etrafa_bak"] = _a(2.4, {
        "head": {"rotation": {"0.0": [0, 0, 0], "0.5": [0, -55, 0], "1.0": [-5, -55, 0],
                              "1.5": [0, 50, 0], "2.0": [-5, 55, 0], "2.4": [0, 10, 0]}},
        "waist": {"rotation": {"0.0": [0, 0, 0], "0.5": [0, -20, 0], "1.5": [0, 18, 0], "2.4": [0, 0, 0]}},
    })

    # ---- kagit: sol elde kagit yuzune kaldirir, kafa egik bakar ----
    P["kagit"] = _a(2.0, {
        "leftArm": {"rotation": {"0.0": [0, 0, 0], "0.4": [-80, 28, 0], "1.6": [-80, 28, 0], "2.0": [-60, 20, 0]}},
        "head": {"rotation": {"0.0": [0, 0, 0], "0.4": [18, -8, 0], "1.6": [18, -8, 0], "2.0": [10, 0, 0]}},
    })

    # ---- sendele: geri sendeler, kollar dengeye acilir ----
    P["sendele"] = _a(0.6, {
        "waist": {"rotation": {"0.0": [0, 0, 0], "0.2": [-18, 0, 4], "0.6": [0, 0, 0]}},
        "rightArm": {"rotation": {"0.0": [0, 0, 0], "0.2": [-20, 0, 45], "0.6": [0, 0, 0]}},
        "leftArm": {"rotation": {"0.0": [0, 0, 0], "0.2": [-20, 0, -45], "0.6": [0, 0, 0]}},
        "head": {"rotation": {"0.0": [0, 0, 0], "0.2": [-15, 0, 0], "0.6": [0, 0, 0]}},
    })

    # ---- diz_cok: iki dizinin ustune coker (El-Harkos'un sonu) ----
    P["diz_cok"] = _a(0.6, {
        "rightLeg": {"rotation": {"0.0": [0, 0, 0], "0.6": [90, 0, 0]}},
        "leftLeg": {"rotation": {"0.0": [0, 0, 0], "0.6": [90, 0, 0]}},
        "waist": {"rotation": {"0.0": [0, 0, 0], "0.6": [12, 0, 0]}},
        "head": {"rotation": {"0.0": [0, 0, 0], "0.6": [10, 0, 0]}},
        "rightArm": {"rotation": {"0.0": [0, 0, 0], "0.6": [-10, 0, 8]}},
        "leftArm": {"rotation": {"0.0": [0, 0, 0], "0.6": [-10, 0, -8]}},
    })
    zemine_oturt(geo, P["diz_cok"], [0.0, 0.2, 0.4, 0.6])

    # ---- yuzustu: diz cokmusken one devrilir ----
    # YERE DEGEN SON HAL (v7.99.14, kullanici Part 2'de: "yerde yatarken
    # havada yatiyormus gibi"). Olculdu: kafa 30 derece yana donukken 8 px
    # kafa kupunun KOSESI asagi bakiyordu (4 x (cos30 + sin30) = 5,46 px),
    # zemine_oturt modeli o koseye gore kaldiriyordu -> govde, kollar ve
    # bacaklar 3,46 px (0,22 blok) havada, yere yalniz kafa degiyordu.
    # Kafa 8 px, govde 4 px derin: ikisi birden yere degsin diye kafa tam
    # yana doner (yanak yerde, kesit eksene hizali: 4 px) ve ust govde
    # belden 10 derece kalkar (omuzlar kafanin boyu kadar yukarda, kalca
    # yerde). Izgara aramasiyla bulundu; bas, govde, iki bacak, iki kol
    # en alt noktalari <= 0,1 px (test/yatma.mjs olcuyor).
    P["yuzustu"] = _a(0.8, {
        "root": {"rotation": {"0.0": [0, 0, 0], "0.5": [60, 0, 0], "0.8": [90, 0, 0]}},
        "rightLeg": {"rotation": {"0.0": [90, 0, 0], "0.8": [0, 0, 4]}},
        "leftLeg": {"rotation": {"0.0": [90, 0, 0], "0.8": [0, 0, -4]}},
        "waist": {"rotation": {"0.0": [12, 0, 0], "0.8": [-10, 0, 0]}},
        "head": {"rotation": {"0.0": [10, 0, 0], "0.8": [10, 90, 0]}},
        "rightArm": {"rotation": {"0.0": [-10, 0, 8], "0.8": [0, 0, 15]}},
        "leftArm": {"rotation": {"0.0": [-10, 0, -8], "0.8": [0, 0, -15]}},
    })
    zemine_oturt(geo, P["yuzustu"], [0.0, 0.2, 0.35, 0.5, 0.65, 0.8])

    # ---- govde_tut: sol el karnin sagini tutar, hafif kambur (yaralı yuruyus katmani) ----
    tut = {"bones": {"waist": {"rotation": [14, 0, 0]}, "head": {"rotation": [8, 0, 0]}}}
    m = B.Model(geo, tut, 0)
    hedef = m.nokta("body", [1.5, 15.0, -2.6])            # karnin sag-on yuzu
    kol, hata = kol_ara(geo, "leftArm", SOL_YUMRUK, hedef, tut)
    P["govde_tut"] = _a(1.0, {"waist": {"rotation": [14, 0, 0]}, "head": {"rotation": [8, 0, 0]},
                              "leftArm": {"rotation": kol}}, dongu=True)
    P["govde_tut"]["_cozum"] = {"sol_el_karin_hatasi_px": round(hata, 2)}

    # ---- bayil: yurumeden dizleri bosalip one-yana yigilir ----
    # YERE DEGEN SON HAL (v7.99.14, yuzustu ile ayni bulgu): eskisi 22
    # derece yana yatik ve sol kolun USTUNDE duruyordu -- duz zeminde bile
    # govde 4,23 px, bacaklar 4,3-5,0 px havada (kol X -10 yere giriyor,
    # bacaklar X -6/+5 biri yere biri havaya). Yan yatma devrilirken kalir,
    # sonda sifirlanir; kafa sola tam doner (yanak yerde), ust govde belden
    # 10 derece kalkar, sag kol basin ustunde yere uzanir. Izgara aramasi:
    # bas, govde, bacaklar, kollar <= 0,1 px (test/yatma.mjs).
    P["bayil"] = _a(1.0, {
        "root": {"rotation": {"0.0": [0, 0, 0], "0.35": [15, 0, 0], "0.75": [80, 0, 8], "1.0": [90, 0, 0]}},
        "waist": {"rotation": {"0.0": [14, 0, 0], "0.35": [25, 0, 0], "1.0": [-10, 0, 0]}},
        "rightLeg": {"rotation": {"0.0": [0, 0, 0], "0.35": [-25, 0, 0], "1.0": [0, 0, 6]}},
        "leftLeg": {"rotation": {"0.0": [0, 0, 0], "0.35": [20, 0, 0], "1.0": [0, 0, -4]}},
        "rightArm": {"rotation": {"0.0": [0, 0, 0], "0.5": [-40, 0, 20], "1.0": [-163, -10, 25]}},
        "leftArm": {"rotation": {"0.0": kol, "0.5": [-30, 0, -10], "1.0": [0, 0, -20]}},
        "head": {"rotation": {"0.0": [8, 0, 0], "1.0": [-10, -90, 0]}},
    })
    zemine_oturt(geo, P["bayil"], [0.0, 0.15, 0.35, 0.55, 0.75, 0.9, 1.0])

    # ---- kalk: sirtustu yatistan dogrulup ayaga kalkar (dovus v2, v7.99.14) ----
    # Yatarken kalca ayaklarin 12 px ARKASINDA (olculdu). Dogrulurken kok o
    # kadar geri kayar: kalca yerinde kalir; kalkarken beden ayaklarin ustune
    # one gelir, ayaklar kaymaz. Bacaklar dogrulurken dunyada yatay kalir
    # (kok + bacak acisi sabit -90).
    P["kalk"] = _a(1.2, {
        "root": {"rotation": {"0.0": [-90, 0, 0], "0.35": [0, 0, 0], "1.2": [0, 0, 0]},
                 "position": {"0.0": [0, 0, 0], "0.35": [0, 0, 12], "0.7": [0, 0, 6], "1.0": [0, 0, 0], "1.2": [0, 0, 0]}},
        "waist": {"rotation": {"0.0": [8, 0, 0], "0.35": [25, 0, 0], "0.7": [45, 0, 0], "1.0": [0, 0, 0]}},
        "head": {"rotation": {"0.0": [15, 0, 0], "0.35": [5, 0, 0], "0.7": [-5, 0, 0], "1.0": [0, 0, 0]}},
        "rightLeg": {"rotation": {"0.0": [0, 0, 8], "0.35": [-90, 0, 6], "0.7": [-45, 0, 4], "1.0": [0, 0, 0]}},
        "leftLeg": {"rotation": {"0.0": [0, 0, -8], "0.35": [-90, 0, -6], "0.7": [-45, 0, -4], "1.0": [0, 0, 0]}},
        "rightArm": {"rotation": {"0.0": [0, 0, 15], "0.35": [25, 0, 20], "0.7": [-35, 0, 12], "1.0": [0, 0, 0]}},
        "leftArm": {"rotation": {"0.0": [0, 0, -15], "0.35": [25, 0, -20], "0.7": [-35, 0, -12], "1.0": [0, 0, 0]}},
    })
    zemine_oturt(geo, P["kalk"], [0.0, 0.1, 0.2, 0.35, 0.5, 0.6, 0.7, 0.85, 1.0, 1.2])

    # ---- 2. bolum Part 1, kulube (v7.99.16) ----
    # dogrul: yatakta sirtustu yatistan SERSEM dogrulur, oturur, nerede
    # oldugunu anlamaya calisir (SERI_SEZON1.md 3. sahne: "Baris bir yerde
    # uyaniyor, nerede oldugunu anlamaya calisiyor"). kalk'in ilk yarisi gibi:
    # kalca yerinde kalir (kok 12 px geri), bacaklar dunyada yatay; ama yavas,
    # kollar yataga dayanir, sonda bas sola-saga bakar. Baslangic hali dus'un
    # son hali (sahne "poz": "dus", "atla": 0.7, "tut": true ile yatirir).
    P["dogrul"] = _a(3.4, {
        "root": {"rotation": {"0.0": [-90, 0, 0], "0.5": [-80, 0, 0], "1.1": [-25, 0, 0], "1.5": [0, 0, 0], "3.4": [0, 0, 0]},
                 "position": {"0.0": [0, 0, 0], "0.5": [0, 0, 1.5], "1.1": [0, 0, 9], "1.5": [0, 0, 12], "3.4": [0, 0, 12]}},
        "waist": {"rotation": {"0.0": [8, 0, 0], "0.5": [12, 0, 0], "1.1": [30, 0, 0], "1.5": [18, 0, 0], "2.0": [12, 0, 0], "3.4": [12, 0, 0]}},
        "head": {"rotation": {"0.0": [15, 0, 0], "0.5": [20, 0, 0], "1.1": [12, 0, 0], "1.5": [8, 0, 0],
                              "2.1": [0, -45, 0], "2.6": [-5, 40, 0], "3.1": [5, 5, 0], "3.4": [5, 0, 0]}},
        "rightLeg": {"rotation": {"0.0": [0, 0, 8], "1.1": [-65, 0, 6], "1.5": [-90, 0, 5], "3.4": [-90, 0, 5]}},
        "leftLeg": {"rotation": {"0.0": [0, 0, -8], "1.1": [-65, 0, -6], "1.5": [-90, 0, -5], "3.4": [-90, 0, -5]}},
        "rightArm": {"rotation": {"0.0": [0, 0, 15], "0.5": [20, 0, 22], "1.1": [30, 0, 18], "1.5": [-25, 0, 8], "3.4": [-25, 0, 8]}},
        "leftArm": {"rotation": {"0.0": [0, 0, -15], "0.5": [20, 0, -22], "1.1": [30, 0, -18], "1.5": [-25, 0, -8], "3.4": [-25, 0, -8]}},
    })
    zemine_oturt(geo, P["dogrul"], [0.0, 0.25, 0.5, 0.8, 1.1, 1.3, 1.5, 2.0, 3.4])

    # kitap_al / kitap_koy: sol el kitapligin rafina uzanir (one-yukari),
    # kitabi alip okuma tutusuna indirir; koy tersi. Kitap SOL elde (kagit
    # gibi); sahne "esya": "kitap" olayini kavrama aninda yazar (al 0,55 sn,
    # koy 0,55 sn'de "esya": null). Okurken "esya": "kitap_acik", koymadan
    # once yine "kitap" (blender_film.KITAP_ESYA).
    # okurken kitap GOGUS hizasinda: -80'de (kagit gibi) yuzu kapatiyordu
    oku_sol = [-56, 24, 0]
    raf = [-118, 12, 0]
    P["kitap_al"] = _a(1.2, {
        "leftArm": {"rotation": {"0.0": [0, 0, 0], "0.45": raf, "0.65": raf, "1.2": oku_sol}},
        "head": {"rotation": {"0.0": [0, 0, 0], "0.45": [-18, -6, 0], "0.65": [-15, -6, 0], "1.2": [28, -8, 0]}},
        "waist": {"rotation": {"0.0": [0, 0, 0], "0.45": [-4, -8, 0], "1.2": [4, 0, 0]}},
    })
    P["kitap_al"]["_cozum"] = {"kavra_t": 0.55}
    # kitap_oku: iki elle tutar, bas egik; ortada bir sayfa cevirir (sag el
    # sayfayi suruklur). Dongu: sahne istedigi kadar tutar.
    P["kitap_oku"] = _a(3.0, {
        "leftArm": {"rotation": {"0.0": oku_sol, "3.0": oku_sol}},
        "rightArm": {"rotation": {"0.0": [-50, -28, 0], "1.3": [-50, -28, 0], "1.55": [-56, -6, 0],
                                  "1.8": [-50, -28, 0], "3.0": [-50, -28, 0]}},
        "head": {"rotation": {"0.0": [28, -8, 0], "1.3": [28, -10, 0], "1.6": [26, -2, 0], "1.9": [28, -8, 0], "3.0": [28, -8, 0]}},
        "waist": {"rotation": {"0.0": [4, 0, 0], "3.0": [4, 0, 0]}},
    }, dongu=True)
    P["kitap_koy"] = _a(1.2, {
        "leftArm": {"rotation": {"0.0": oku_sol, "0.45": raf, "0.65": raf, "1.2": [0, 0, 0]}},
        "head": {"rotation": {"0.0": [28, -8, 0], "0.45": [-15, -6, 0], "1.2": [0, 0, 0]}},
        "waist": {"rotation": {"0.0": [4, 0, 0], "0.45": [-4, -8, 0], "1.2": [0, 0, 0]}},
    })
    P["kitap_koy"]["_cozum"] = {"birak_t": 0.55}

    # titre: kulubeden cikinca usur (6. sahne): kollar gogse sarili, omuzlar
    # kalkik, sik titreme (8 Hz). Dongu 0,25 sn.
    sar = {"rightArm": [-58, -40, 8], "leftArm": [-54, 42, -8], "waist": [6, 0, 0], "head": [10, 0, 0]}
    titre = {}
    for kem, (x, y, z) in sar.items():
        d = 3.0 if "Arm" in kem else 1.5
        titre[kem] = {"rotation": {"0.0": [x, y, z], "0.0625": [x, y, z + d], "0.125": [x, y, z],
                                   "0.1875": [x, y, z - d], "0.25": [x, y, z]}}
    P["titre"] = _a(0.25, titre, dongu=True)

    # kapi_tikla: sag yumruk kapiya iki kez vurur (8. sahne, gri sur askeri)
    P["kapi_tikla"] = _a(0.9, {
        "rightArm": {"rotation": {"0.0": [-20, 0, 0], "0.2": [-88, -12, 0], "0.3": [-100, -12, 0], "0.4": [-88, -12, 0],
                                  "0.5": [-100, -12, 0], "0.62": [-88, -12, 0], "0.9": [-20, 0, 0]}},
        "head": {"rotation": {"0.0": [0, 0, 0], "0.3": [4, 0, 0], "0.9": [0, 0, 0]}},
    })
    P["kapi_tikla"]["_cozum"] = {"vurus_t": [0.3, 0.5]}

    # ---- endise: Pipos hanedanin girisinde bekler (2. bolum Part 1,
    # kullanici: "akil hocam Pipos endiseli gorunecek"). Eller karnin onunde
    # kenetli ve birbirini ovusturuyor (dongu: iki yumruk iki nokta arasinda
    # gidip gelir), bas egik. Eli cenede ilk deneme geri alindi: duz Minecraft
    # kolu cene icin fazla uzun (omuzdan ceneye ~7 px, yumruk ~10,5 px),
    # kol yuzun onunden yatay geciyordu. Karnin onu tam erisimde. ----
    ovus = [([1.2, 13.5, -5.2], [-1.2, 13.5, -5.2]), ([0.4, 14.4, -5.5], [-1.8, 12.9, -5.0])]
    kol_e, hata_e = [], []
    for sag_h, sol_h in ovus:
        r_, h1 = kol_ara(geo, "rightArm", SAG_YUMRUK, sag_h)
        l_, h2 = kol_ara(geo, "leftArm", SOL_YUMRUK, sol_h)
        kol_e.append((r_, l_))
        hata_e += [h1, h2]
    (r0, l0), (r1, l1) = kol_e
    P["endise"] = _a(0.9, {
        "rightArm": {"rotation": {"0.0": r0, "0.45": r1, "0.9": r0}},
        "leftArm": {"rotation": {"0.0": l0, "0.45": l1, "0.9": l0}},
        "head": {"rotation": {"0.0": [14, -4, 0], "0.45": [12, 4, 0], "0.9": [14, -4, 0]}},
    }, dongu=True)
    P["endise"]["_cozum"] = {"el_hatasi_px": round(max(hata_e), 2)}

    # ---- eller_arkada: eller sirtin arkasinda birlesik, sakin bekleyis
    # (Pipos'un yaninda bekleyen cocukluk arkadasi; telasli Pipos'la zitlik).
    # Bas pozda YOK ve "_bas_serbest": bas takibi surer -- arkadas Pipos'u
    # gozuyle izler. Ilk deneme kollari gogsun onunde kavusturuyordu; iki
    # kolun ucu (el ve ceket kolunun agzi) dumduz kameraya bakiyor, uzaktan
    # elde tutulan bir silah gibi okunuyordu (kullanici: "cocukluk
    # arkadasinin elinde neden silah var"). Arkada eller gorunmez. ----
    sag_k, h_sk = kol_ara(geo, "rightArm", SAG_YUMRUK, [1.2, 13.0, 4.8])
    sol_k, h_lk = kol_ara(geo, "leftArm", SOL_YUMRUK, [-1.2, 13.0, 4.8])
    P["eller_arkada"] = _a(0.5, {
        "rightArm": {"rotation": {"0.0": [0, 0, 0], "0.4": sag_k, "0.5": sag_k}},
        "leftArm": {"rotation": {"0.0": [0, 0, 0], "0.45": sol_k, "0.5": sol_k}},
    })
    P["eller_arkada"]["_cozum"] = {"sag_hata_px": round(h_sk, 2), "sol_hata_px": round(h_lk, 2)}
    P["eller_arkada"]["_bas_serbest"] = True

    # ---- yere_yumruk: El-Harkos'un iskalayan yumrugu yere iner (dovus v2) ----
    # Yumruk TAM zemine (yumruk yarisi 2 px yukarida), ayaklar yerde. Dizsiz
    # bacakla ayakta egilince yumruk yere yetismiyordu (bel 85 dereceyle bile
    # 1,76 px havada -- olculdu); comel_dokun gibi DIZ COKEREK vurur. Once
    # beden zemine oturtulur, sonra kol hedefe ARANIR.
    yy = {"waist": [45, 0, 0], "head": [-15, 0, 0], "rightLeg": [90, 0, 3], "leftLeg": [90, 0, -3],
          "leftArm": [10, 0, -25], "rightArm": [-60, 0, 5]}
    oturt = _a(0.1, {k: {"rotation": {"0.0": v, "0.1": v}} for k, v in yy.items()})
    zemine_oturt(geo, oturt, [0.0])
    kok_y = oturt["bones"]["root"]["position"]["0.000"]
    durus_y = {"bones": dict({k: {"rotation": v} for k, v in yy.items()}, root={"position": kok_y})}
    m = B.Model(geo, durus_y, 0)
    omz = m.nokta("rightArm", [5.0, 22.0, 0.0])
    hedef = [omz[0] + 0.5, 2.0, omz[2] - 2.0]            # omzun hemen onunde, yerden 2 px
    kol, hata = kol_ara(geo, "rightArm", SAG_YUMRUK, hedef, durus_y)
    yy["rightArm"] = kol
    vur = {k: v for k, v in yy.items()}
    P["yere_yumruk"] = _a(1.3, {
        "root": {"position": {"0.0": [0, 0, 0], "0.2": [0, 0, 0], "0.42": kok_y, "1.0": kok_y, "1.3": [0, 0, 0]}},
        "waist": {"rotation": {"0.0": [0, 0, 0], "0.2": [-10, 0, 0], "0.42": vur["waist"], "0.7": vur["waist"], "1.0": [25, 0, 0], "1.3": [0, 0, 0]}},
        "head": {"rotation": {"0.0": [0, 0, 0], "0.2": [-10, 0, 0], "0.42": vur["head"], "1.0": [-5, 0, 0], "1.3": [0, 0, 0]}},
        "rightLeg": {"rotation": {"0.0": [0, 0, 0], "0.2": [0, 0, 0], "0.42": vur["rightLeg"], "1.0": vur["rightLeg"], "1.3": [0, 0, 0]}},
        "leftLeg": {"rotation": {"0.0": [0, 0, 0], "0.2": [0, 0, 0], "0.42": vur["leftLeg"], "1.0": vur["leftLeg"], "1.3": [0, 0, 0]}},
        "leftArm": {"rotation": {"0.0": [0, 0, 0], "0.2": [-20, 0, -15], "0.42": vur["leftArm"], "1.0": [0, 0, -15], "1.3": [0, 0, 0]}},
        "rightArm": {"rotation": {"0.0": [0, 0, 0], "0.2": [-175, 0, 10], "0.42": kol, "0.7": kol, "1.0": [-30, 0, 10], "1.3": [0, 0, 0]}},
    })
    temas = B.Model(geo, {"bones": dict({k: {"rotation": v} for k, v in vur.items()}, root={"position": kok_y})}, 0).nokta("rightArm", SAG_YUMRUK[:])
    P["yere_yumruk"]["_cozum"] = {"temas_t": 0.42, "yumruk_hatasi_px": round(hata, 2), "temas": [round(v, 3) for v in temas]}

    # ---- blok_al / blok_at: yerdeki toprak parcasini kaldirip firlatir (dovus v2) ----
    # Parca 0,5 blok (8 px); iki yumruk yanlarindan kavrar (merkez +-6 px),
    # yerden 4 px yukarida, 12 px onde. Comel (diz + bel) comel_dokun'unki.
    cdur = {"bones": {"rightLeg": {"rotation": [90, 0, 3]}, "leftLeg": {"rotation": [90, 0, -3]},
                      "waist": {"rotation": [38, 0, 0]}, "head": {"rotation": [20, 0, 0]}}}
    oturt = _a(0.1, {k: {"rotation": {"0.0": v["rotation"], "0.1": v["rotation"]}} for k, v in cdur["bones"].items()})
    zemine_oturt(geo, oturt, [0.0])
    kok_c = oturt["bones"]["root"]["position"]["0.000"]
    cdur["bones"]["root"] = {"position": kok_c}
    sag_k, h1 = kol_ara(geo, "rightArm", SAG_YUMRUK, [6.0, 4.0, -12.0], cdur)
    sol_k, h2 = kol_ara(geo, "leftArm", SOL_YUMRUK, [-6.0, 4.0, -12.0], cdur)
    ust = {"rightArm": [-172, 0, 0], "leftArm": [-172, 0, 0], "waist": [-6, 0, 0], "head": [-12, 0, 0]}
    P["blok_al"] = _a(1.6, {
        "root": {"position": {"0.0": [0, 0, 0], "0.45": kok_c, "0.7": kok_c, "1.25": [0, 0, 0], "1.6": [0, 0, 0]}},
        "rightLeg": {"rotation": {"0.0": [0, 0, 0], "0.45": [90, 0, 3], "0.7": [90, 0, 3], "1.25": [0, 0, 0]}},
        "leftLeg": {"rotation": {"0.0": [0, 0, 0], "0.45": [90, 0, -3], "0.7": [90, 0, -3], "1.25": [0, 0, 0]}},
        "waist": {"rotation": {"0.0": [0, 0, 0], "0.45": [38, 0, 0], "0.7": [38, 0, 0], "1.25": ust["waist"], "1.6": ust["waist"]}},
        "head": {"rotation": {"0.0": [0, 0, 0], "0.45": [20, 0, 0], "0.7": [20, 0, 0], "1.25": ust["head"], "1.6": ust["head"]}},
        "rightArm": {"rotation": {"0.0": [0, 0, 0], "0.45": sag_k, "0.7": sag_k, "1.25": ust["rightArm"], "1.6": ust["rightArm"]}},
        "leftArm": {"rotation": {"0.0": [0, 0, 0], "0.45": sol_k, "0.7": sol_k, "1.25": ust["leftArm"], "1.6": ust["leftArm"]}},
    })
    P["blok_al"]["_cozum"] = {"kavra_t": 0.45, "yumruk_hatasi_px": [round(h1, 2), round(h2, 2)]}
    P["blok_at"] = _a(0.7, {
        "waist": {"rotation": {"0.0": ust["waist"], "0.12": [-15, 0, 0], "0.3": [20, 0, 0], "0.5": [25, 0, 0], "0.7": [8, 0, 0]}},
        "head": {"rotation": {"0.0": ust["head"], "0.12": [-15, 0, 0], "0.3": [0, 0, 0], "0.7": [0, 0, 0]}},
        "rightArm": {"rotation": {"0.0": ust["rightArm"], "0.12": [-195, 0, 0], "0.3": [-95, 0, 0], "0.5": [-45, 0, 0], "0.7": [-20, 0, 0]}},
        "leftArm": {"rotation": {"0.0": ust["leftArm"], "0.12": [-195, 0, 0], "0.3": [-95, 0, 0], "0.5": [-45, 0, 0], "0.7": [-20, 0, 0]}},
        "rightLeg": {"rotation": {"0.0": [0, 0, 0], "0.3": [-15, 0, 0], "0.7": [0, 0, 0]}},
        "leftLeg": {"rotation": {"0.0": [0, 0, 0], "0.3": [10, 0, 0], "0.7": [0, 0, 0]}},
    })
    P["blok_at"]["_cozum"] = {"birak_t": 0.24}

    # ---- tirpan_bekle: olum melegi tutusu (dovus disinda Baris ve kopyalar) ----
    # Sap dik, el sapin alt ucte birinde, bicak basin ustunde one bakar.
    # Kol hafif one-disa; sap dibi yerden 1.5 px (dip susu z 40.5'te biter).
    kol = [-15.0, 0.0, 10.0]
    m = B.Model(geo, {"bones": {"rightArm": {"rotation": kol}}}, 0)
    el_y = m.nokta("rightArm", B.ic(EL_PIVOT)[:])[1]
    r, p, rap = tirpan_tutus(geo, {"rightArm": {"rotation": kol}}, [0, -1, 0], [0, 0, -1], 40.5 - (el_y - 1.5))
    P["tirpan_bekle"] = _a(3.6, {
        "rightArm": {"rotation": kol},
        "leftArm": {"rotation": [-4.0, 0.0, -6.0]},
        "rightItem": {"rotation": r, "position": p},
    }, dongu=True)
    P["tirpan_bekle"]["_cozum"] = rap

    # ---- Ay Isigi Asasi (Ice-man): bekle, kaldir, indir ----
    r, p, rap = asa_tutus(geo, {"rightArm": {"rotation": ASA_KOL}}, [0, -1, 0], [1, 0, 0],
                          asa()["z_dip"] - (B.Model(geo, {"bones": {"rightArm": {"rotation": ASA_KOL}}}, 0)
                                            .nokta("rightArm", B.ic(EL_PIVOT)[:])[1] - 1.5))
    P["asa_bekle"] = _a(3.6, {"rightArm": {"rotation": ASA_KOL}, "leftArm": {"rotation": ASA_SOL},
                              "rightItem": {"rotation": r, "position": p}}, dongu=True)
    P["asa_bekle"]["_cozum"] = rap
    b, rap = _asa_hareketi(geo, 0.0, 1.0)
    P["asa_kaldir"] = _a(ASA_KALDIR, b)
    P["asa_kaldir"]["_cozum"] = rap
    b, rap = _asa_hareketi(geo, 1.0, 0.0)
    P["asa_indir"] = _a(ASA_KALDIR, b)
    P["asa_indir"]["_cozum"] = rap

    # ---- yerde yatarken tirpan da yere yatik (dus / bayil son hali) ----
    # Sap yatay, kolun uzandigi yonde (bicak govdeden uzakta), bicak yere
    # paralel karakterin sagina bakar; el sapin dibine yakin (z 30).
    for ad, t_son in (("dus", 0.7), ("bayil", 1.0)):
        son = {k: {kk: (B.deger(vv, t_son) if isinstance(vv, dict) else vv) for kk, vv in v.items()}
               for k, v in P[ad]["bones"].items()}
        m = B.Model(geo, {"bones": son}, 0)
        omz = m.nokta("rightArm", B.ic([-5.0, 22.0, 0.0])[:])
        el = m.nokta("rightArm", B.ic(EL_PIVOT)[:])
        kolu = _birim([el[0] - omz[0], 0.0, el[2] - omz[2]])
        sag = [m.nokta("rightArm", B.ic([-5.0, 22.0, 0.0])[:])[i] - m.nokta("leftArm", B.ic([5.0, 22.0, 0.0])[:])[i]
               for i in range(3)]
        sag = _birim([sag[0], 0.0, sag[2]])
        d_sap = [-x for x in kolu]
        r, p, rap = tirpan_tutus(geo, son, d_sap, sag, 30.0)
        # el yerden birkac px yukarida: yatay sap havada asili kaliyordu
        # (en alt ~5 px). Bicak ucu yere degecek kadar egilir.
        egim = (rap["en_alt_px"] - 0.4) / 55.0
        r, p, rap = tirpan_tutus(geo, son, [d_sap[0], egim, d_sap[2]], sag, 30.0)
        P[ad]["bones"]["rightItem"] = {"rotation": r, "position": p}
        P[ad]["_cozum_tirpan"] = rap

    if akici:
        for ad, a in P.items():
            akici_yap(geo, a)
    return {ONEK + k: v for k, v in P.items()}


# temasin (el yerde, el blokta, el karinda) ani hesapla bulunmus pozlar:
# orada kol ve bas KAYDIRILMAZ, tasma eklenmez -- yalniz egri.
_KOL_BAS = ("rightArm", "leftArm", "head")
ORTUSME = 0.05            # sn: kol ve bas govdeden bu kadar geride


def akici_yap(geo, a):
    temasli = any(k.startswith("_cozum") for k in a)
    uz = a.get("animation_length")
    for kem, b in a["bones"].items():
        if not isinstance(b.get("rotation"), dict):
            continue
        kanal = b["rotation"]
        if kem in _KOL_BAS and not temasli:
            kanal = hareket.takip_tasmasi(kanal)
            kanal = hareket.akici_kanal(kanal, gecikme=ORTUSME, uzunluk=uz)
        else:
            kanal = hareket.akici_kanal(kanal, uzunluk=uz)
        b["rotation"] = kanal
    if a.get("_oturt"):
        # egriyle ara anlarda govde baska yerde: zemine sik aralikla oturt
        son = max(a["_oturt"][-1], uz or 0.0)
        n = int(round(son * 30))
        kok = a["bones"].get("root", {})
        kok.pop("position", None)
        zemine_oturt(geo, a, [round(i / 30.0, 4) for i in range(n + 1)])


if __name__ == "__main__":
    print(json.dumps(pozlar(), indent=1)[:3000])
