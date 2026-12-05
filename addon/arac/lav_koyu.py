# -*- coding: utf-8 -*-
"""LAV KOYU -- Satanachia'nin lavda eridigi yer (3. bolumde anlasilacak sahne).

    bloklar, bilgi = lav_koyu.koy()

Kullanici (2026-12-05): "Piglinler ... bir tane boyle capa atiyor, iste
onun kafasinin ustunde soru isareti var, neye takildigini ogrenmeye
calisiyor ama tabii lava giremez; lavin altini goruyoruz, lavin altinda
da Satanachia'nin iskeletinin bazi bolgelerini goruyoruz."
Kararlar (SERI_SEZON1.md, "Satanachia'nin dustugu yer"): saraydan uzak,
iri insan iskeleti, capa kemige takilir.

Minecraft 26.3 Java JAR'indan okunanlar (yalniz sayilar):
  - dimension_type/the_nether.json: tavan var, gok yok (skybox none),
    sis 10 -> 96 blok;
  - worldgen/biome/nether_wastes.json: sis rengi #330808;
  - LavaFogEnvironment (javap): lavin icindeki sis rengi 0x991A00
    (0,6 / 0,1 / 0); sis bitisi 1 blok, ATES DAYANIKLILIGINDA 5 blok
    (seyirci -8 -> uzaklik yarisi).
FILMIN KURALI: lav alti cekimi ates dayanikliligindaki goruse gore
(5 blok); 1 blokta hicbir sey gorunmez. Oyunun sisi dogrusal, Cycles
hacmi ustel: LAV_SIS_YOGUNLUK 0,3 ile 2 ve 3 blokta gecirgenlik 0,55 ve
0,41 (oyun 0,60 ve 0,40).

CLAUDE'UN ONERISI (kullanici onaylamadi): koyun bicimi, derinligi,
iskeletin durusu (kiyi duvarina sirtini vermis oturuyor, bir kolu kiyiya
uzanmis, parmak uclari topragin ustune 3 piksel cikiyor; kafatasi kopmus,
tabana yari gomulu), iskeletin renkleri (komurlesmis kemik + kor).

Eksenler Minecraft'in: x dogu, y yukari, z guney. Kiyinin ustu y = 0
(netherrack y = -1). Lav y = -1 .. -3 (koyun ortasinda -4); yuzeyi
blogun 14/16'sinda, yani kiyidan 2 piksel asagida.
Iskelet Blender eksenlerinde (X dogu, Y kuzey, Z yukari) uretilir:
film araci onu dogrudan ciziyor.
"""
import math
import random

YARICAP = 14
TOHUM = 666
GOL_MERKEZ = (7.0, 0.0)            # lav golunun merkezi (Minecraft x, z)
GOL_YARICAP = (7.5, 10.0)
DERIN = 3                          # kiyi boyunca lav derinligi (blok)
DERIN_ORTA = 4                     # golun ortasinda
TABAN_ALT = -7                     # netherrack buraya kadar
MAGMA_ORAN = 0.22                  # tabanda magma
CAKIL_ORAN = 0.35                  # kiyiya 2 bloktan yakin yerde cakil lekesi
KUVARS_ORAN = 0.05                 # lavin gordugu duvarlarda kuvars cevheri
DUZ_ALAN = (-9, -1, -5, 5)         # piglinin yolu: x0, x1, z0, z1 (Minecraft), duz ve temiz

LAV_YUZEY = -1 + 14 / 16.0         # lavin ustu (Blender Z)
LAV_SIS_RENK = (0.6, 0.1, 0.0)     # LavaFogEnvironment 0x991A00 (sRGB)
LAV_SIS_YOGUNLUK = 0.3             # filmin kurali (ustteki not)
NETHER_SIS = "#330808"             # nether_wastes fog_color
NETHER_SIS_ARALIK = (10.0, 96.0)   # the_nether.json fog_start / fog_end

# ---- iskelet (Satanachia) ----
PX = 1.5 / 16.0                    # iri insan: oyuncu pikselinin 1,5 kati
TAKILMA = (-0.3, -0.5)             # parmak uclarinin kiyidaki yeri (Blender X, Y)
PARMAK_CIKIS = 3                   # orta parmak topragin ustune kac piksel cikiyor
EL_BOY = 2 + PARMAK_CIKIS + 3      # avuc 2 + orta parmak (piksel)
PAZU, ONKOL = 9, 9                 # iri: oyuncunun kolu 12 piksel; hepsi 1,5 kat cizilir
# Kemik baskin, isli lekeler, az kor: kor %12 iken sisin icinde iskelet magma
# blogu gibi okunuyordu (ilk onizleme).
ISKELET_RENK = {"kemik": (0.72, 0.68, 0.60), "is": (0.24, 0.21, 0.19), "kor": (1.0, 0.42, 0.06)}
ISKELET_ORAN = (("kemik", 0.62), ("is", 0.33), ("kor", 0.05))
KAFA_YUZ = (0.38, -0.78, 0.51)     # kafatasinin yuzu: lav alti kamerasina (guneydogu, yukari)
KOR_ISIK = 4.0


def _ozet(ix, iz, tohum):
    h = (ix * 374761393 + iz * 668265263 + tohum * 2147483647) & 0xFFFFFFFF
    h = ((h ^ (h >> 13)) * 1274126177) & 0xFFFFFFFF
    h ^= h >> 16
    return (h / 4294967295.0) * 2.0 - 1.0


def gurultu(x, z, olcek, tohum):
    fx, fz = x / olcek, z / olcek
    ix, iz = math.floor(fx), math.floor(fz)
    ux, uz = fx - ix, fz - iz
    ux, uz = ux * ux * (3 - 2 * ux), uz * uz * (3 - 2 * uz)
    a, b = _ozet(ix, iz, tohum), _ozet(ix + 1, iz, tohum)
    c, d = _ozet(ix, iz + 1, tohum), _ozet(ix + 1, iz + 1, tohum)
    return (a * (1 - ux) + b * ux) * (1 - uz) + (c * (1 - ux) + d * ux) * uz


def lav_mi(x, z):
    """(x, z) sutununda lav var mi. Takilma noktasinin onunde kiyi duz:
    x = 0'dan baslar (|z| <= 3)."""
    if abs(z) <= 3:
        return x >= 0 and ((x + 0.5 - GOL_MERKEZ[0]) / GOL_YARICAP[0]) ** 2 + (z / GOL_YARICAP[1]) ** 2 < 1.0
    u = ((x + 0.5 - GOL_MERKEZ[0]) / GOL_YARICAP[0]) ** 2 + ((z + 0.5 - GOL_MERKEZ[1]) / GOL_YARICAP[1]) ** 2
    return u + 0.25 * gurultu(x, z, 3.0, TOHUM) < 1.0


def derinlik(x, z):
    u = ((x + 0.5 - GOL_MERKEZ[0]) / GOL_YARICAP[0]) ** 2 + ((z + 0.5 - GOL_MERKEZ[1]) / GOL_YARICAP[1]) ** 2
    return DERIN_ORTA if u < 0.35 else DERIN


def _lav_uzakligi(x, z, lavlar, en=3):
    for r in range(1, en + 1):
        for dx in range(-r, r + 1):
            for dz in range(-r, r + 1):
                if (x + dx, z + dz) in lavlar:
                    return r
    return en + 1


def koy():
    """-> (bloklar, bilgi). Her kosu ayni (TOHUM)."""
    rnd = random.Random(TOHUM)
    b = {}

    def koy_(p, t):
        b[tuple(p)] = {"p": list(p), "t": t}

    lavlar = {(x, z) for x in range(-YARICAP, YARICAP + 1) for z in range(-YARICAP, YARICAP + 1) if lav_mi(x, z)}
    for x in range(-YARICAP, YARICAP + 1):
        for z in range(-YARICAP, YARICAP + 1):
            if (x, z) in lavlar:
                d = derinlik(x, z)
                for y in range(-d, 0):
                    koy_((x, y, z), "lava")
                koy_((x, -d - 1, z), "magma" if rnd.random() < MAGMA_ORAN else "netherrack")
                for y in range(TABAN_ALT, -d - 1):
                    koy_((x, y, z), "netherrack")
                continue
            duz = DUZ_ALAN[0] <= x <= DUZ_ALAN[1] and DUZ_ALAN[2] <= z <= DUZ_ALAN[3]
            uz = _lav_uzakligi(x, z, lavlar)
            for y in range(TABAN_ALT, 0):
                t = "netherrack"
                # lavin gordugu duvarlar (lav seviyesindeki yan yuzler)
                if y >= -DERIN_ORTA - 1 and uz == 1 and rnd.random() < KUVARS_ORAN:
                    t = "nether_quartz_ore"
                koy_((x, y, z), t)
            ust = "netherrack"
            if not duz and uz <= 2 and gurultu(x, z, 2.5, TOHUM + 3) > 1.0 - 2 * CAKIL_ORAN:
                ust = "gravel"
            elif not duz and uz >= 3 and gurultu(x, z, 4.0, TOHUM + 4) > 0.55:
                ust = "soul_sand"
            koy_((x, -1, z), ust)
            # uzakta alcak tepecikler (zemin dumduz olmasin; piglinin yolunda yok)
            if not duz and uz >= 4:
                h = gurultu(x, z, 5.0, TOHUM + 5)
                for y in range(0, 2 if h > 0.62 else (1 if h > 0.35 else 0)):
                    koy_((x, y, z), "netherrack")
    bilgi = {"boyut": "nether", "lav_sutunlari": sorted(lavlar), "takilma": list(takilma_noktasi()),
             "iskelet": iskelet(), "lav_kutusu": lav_kutusu(lavlar), "yaricap": YARICAP}
    return list(b.values()), bilgi


def lav_kutusu(lavlar):
    """Lav alti sis hacmi: lav sutunlarini kaplayan kutu (Blender). Kiyi ve
    taban bloklarinin icine tasan kismi gorunmez (opak bloklar isini keser).
    Ustu lavin yuzeyinin hemen altinda (ayni duzlemde iki yuzey olmasin)."""
    xs = [x for x, _ in lavlar]
    zs = [z for _, z in lavlar]
    return {"min": [min(xs), -max(zs) - 1, -DERIN_ORTA - 0.01], "max": [max(xs) + 1, -min(zs), LAV_YUZEY - 0.005]}


# ============================================================
# iskelet: voksel kemikler (Blender eksenleri)
# ============================================================
def _norm(v):
    n = math.sqrt(sum(c * c for c in v))
    return tuple(c / n for c in v)


def _capraz(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _topla(*vs):
    return tuple(sum(c) for c in zip(*vs))


def _kat(v, k):
    return tuple(c * k for c in v)


def _cerceve(yukari, sag_ipucu):
    """Kemik cercevesi: v kemik boyunca, u saga, w one (u x v)."""
    v = _norm(yukari)
    w = _norm(_capraz(sag_ipucu, v))
    u = _capraz(v, w)
    return u, v, w


def _parca(ad, koken, eksen, vokseller):
    """vokseller: {(i, j, k)} yerel piksel (u, v, w); koken: (0,0,0)
    vokselinin alt-sol-arka kosesi (Blender)."""
    return {"ad": ad, "koken": tuple(koken), "eksen": eksen, "vokseller": sorted(vokseller)}


def _cubuk(uzunluk, en=2, derin=2, bosluk=0):
    """Uzun kemik: en x derin kesit, `bosluk` > 0 ise o aralikla omur bogumu."""
    v = set()
    for j in range(uzunluk):
        dar = bosluk and j % bosluk == bosluk - 1
        for i in range(en):
            for k in range(derin):
                if dar and (i == en - 1 or k == derin - 1) and en > 1:
                    continue
                v.add((i, j, k))
    return v


def _kafatasi():
    v = set()
    for i in range(8):
        for j in range(1, 8):
            for k in range(8):
                v.add((i, j, k))
    on = 7
    for i, j in ((1, 4), (2, 4), (1, 5), (2, 5), (5, 4), (6, 4), (5, 5), (6, 5)):    # goz cukurlari
        v.discard((i, j, on))
        v.discard((i, j, on - 1))
    for i, j in ((3, 3), (4, 3)):                                                    # burun
        v.discard((i, j, on))
    for i in range(1, 7, 2):                                                         # dis araligi
        v.discard((i, 1, on))
    for i in (0, 7):                                                                 # sakak
        for k in (0, 7):
            v.discard((i, 7, k))
    return v


def _cene():
    v = set()
    for i in range(6):
        for k in range(4):
            if k < 3 or i in (0, 5):
                v.add((i, 0, k))
            if k == 3 and i % 2 == 0:
                v.add((i, 1, k))
    return v


def _kaburga(rnd):
    """Omurga cercevesinde gogus kafesi: 4 kaburga halkasi + koprucuk kemigi.
    Omurganin kesiti u 3..4, w 0..1 (kafes u 0..7, w 0..5)."""
    v = set()
    for j in (3, 5, 7, 9):
        for i in range(8):
            for k in range(6):
                kenar = i in (0, 7) or k in (0, 5)
                if not kenar:
                    continue
                if k == 5 and i in (3, 4):                     # gogus kemigi araligi
                    continue
                if rnd.random() < 0.16:                         # erimis
                    continue
                v.add((i, j, k))
    for i in range(-1, 9):                                      # koprucuk kemikleri
        if i in (3, 4):
            continue
        v.add((i, 11, 1))
    return v


def _legen():
    v = set()
    for i in range(8):
        for j in range(3):
            for k in range(4):
                if 2 <= i <= 5 and 1 <= k <= 2:                 # ortasi bos
                    continue
                if j == 2 and i in (0, 7) and k == 3:
                    continue
                v.add((i, j, k))
    return v


def _el(rnd):
    """Avuc 5x2x1 + uc parmak (1x1, aralikli): ortadaki PARMAK_CIKIS + 3
    uzun, yandakiler 1 kisa; uc vokseller one kivrik (kanca)."""
    v = set()
    for i in range(5):
        for j in range(2):
            v.add((i, j, 0))
    for i in (0, 2, 4):
        boy = PARMAK_CIKIS + (3 if i == 2 else 2)
        for j in range(2, 2 + boy):
            v.add((i, j, 1 if j == 1 + boy else 0))
    return v


def _kol_ik(omuz, hedef, l1, l2, bukum):
    """Iki kemikli kol: omuzdan hedefe; dirsek `bukum` yonune kivrilir."""
    d = [hedef[i] - omuz[i] for i in range(3)]
    n = math.sqrt(sum(c * c for c in d))
    n = min(n, l1 + l2 - 1e-6)
    a = (l1 * l1 - l2 * l2 + n * n) / (2 * n)
    h = math.sqrt(max(0.0, l1 * l1 - a * a))
    e = _norm(d)
    b = _norm(_topla(bukum, _kat(e, -sum(bukum[i] * e[i] for i in range(3)))))
    return _topla(omuz, _kat(e, a), _kat(b, h))


def iskelet():
    """Satanachia'nin kalan kemikleri: parcalar listesi (bkz. _parca)."""
    rnd = random.Random(TOHUM + 7)
    sag = (0.0, -1.0, 0.0)                     # iskeletin sagi: guney (sirti batidaki duvarda, yuzu doguda)
    taban = -float(DERIN)
    parcalar = []
    # legen: tabana oturmus, duvardan 0,35 blok
    # cerceveler sag elli (u x v = w): yuzler disari baksin
    legen_k = (0.33, -0.15 - 4 * PX, taban - 0.05)
    lu, lv, lw = (0.0, 1.0, 0.0), (0.0, 0.0, 1.0), (1.0, 0.0, 0.0)
    parcalar.append(_parca("legen", legen_k, (lu, lv, lw), _legen()))
    # omurga: legenin ustunden duvara yaslanarak yukari (10 derece geriye)
    om_alt = (legen_k[0] + 2 * PX, -0.15, taban - 0.05 + 3 * PX)
    ou, ov, ow = _cerceve((-math.sin(math.radians(10)), 0.0, math.cos(math.radians(10))), sag)
    om_k = _topla(om_alt, _kat(ou, -1 * PX), _kat(ow, -1 * PX))
    parcalar.append(_parca("omurga", om_k, (ou, ov, ow), _cubuk(12, 2, 2, bosluk=3)))
    # gogus kafesi: omurga cercevesinde, kafes u 0..7 -> omurga u -3..4
    kf_k = _topla(om_alt, _kat(ou, -4 * PX), _kat(ow, -1 * PX), _kat(ov, 1 * PX))
    parcalar.append(_parca("kaburga", kf_k, (ou, ov, ow), _kaburga(rnd)))
    ust = _topla(om_alt, _kat(ov, 12 * PX))
    # sag kol: kiyiya uzanmis, parmak uclari takilma noktasindan cikiyor.
    # Avucun alti topragin PARMAK_CIKIS + 3 piksel altinda: orta parmak
    # (2 + PARMAK_CIKIS + 3 piksel) ustune tam PARMAK_CIKIS piksel cikar.
    omuz = _topla(ust, _kat(ou, 4.5 * PX))
    avuc = (TAKILMA[0], TAKILMA[1], -(EL_BOY - PARMAK_CIKIS) * PX)
    dirsek = _kol_ik(omuz, avuc, PAZU * PX, ONKOL * PX, (1.0, 0.0, 0.0))
    for ad, a, b_, boy in (("sag_pazu", omuz, dirsek, PAZU), ("sag_onkol", dirsek, avuc, ONKOL)):
        cu, cv, cw = _cerceve(tuple(b_[i] - a[i] for i in range(3)), sag)
        parcalar.append(_parca(ad, _topla(a, _kat(cu, -1 * PX), _kat(cw, -1 * PX)), (cu, cv, cw),
                               _cubuk(boy, 2, 2)))
    # el: avucun alti hedefte, parmaklar dik yukari (topragin icinden cikar)
    eu, ev, ew = (0.0, 1.0, 0.0), (0.0, 0.0, 1.0), (1.0, 0.0, 0.0)
    el_k = (avuc[0] - 0.5 * PX, avuc[1] - 2.5 * PX, avuc[2])
    parcalar.append(_parca("sag_el", el_k, (eu, ev, ew), _el(rnd)))
    # sol kol: sarkmis, on kolu tabanda one dogru yatik
    somuz = _topla(ust, _kat(ou, -4.5 * PX))
    sdirsek = (somuz[0] + 0.25, somuz[1] - 0.05, taban + 1.5 * PX)
    cu, cv, cw = _cerceve(tuple(sdirsek[i] - somuz[i] for i in range(3)), sag)
    parcalar.append(_parca("sol_pazu", _topla(somuz, _kat(cu, -1 * PX), _kat(cw, -1 * PX)), (cu, cv, cw),
                           _cubuk(8, 2, 2)))
    cu, cv, cw = _cerceve((1.0, 0.15, 0.0), (0.0, 0.0, -1.0))
    parcalar.append(_parca("sol_onkol", _topla(sdirsek, (0.0, 0.0, -1.0 * PX)), (cu, cv, cw), _cubuk(7, 2, 1)))
    # sag uyluk ve incik: one uzanmis, yari gomulu; sol bacak yok (erimis)
    kalca = _topla(legen_k, _kat(lu, 7 * PX), (0.0, 0.0, 1 * PX))
    cu, cv, cw = _cerceve((1.0, -0.12, -0.08), (0.0, 0.0, 1.0))
    parcalar.append(_parca("sag_uyluk", kalca, (cu, cv, cw), _cubuk(11, 2, 2)))
    diz = _topla(kalca, _kat(cv, 11 * PX))
    cu, cv, cw = _cerceve((1.0, 0.05, -0.12), (0.0, 0.0, 1.0))
    parcalar.append(_parca("sag_incik", _topla(diz, (0.0, 0.0, -1 * PX)), (cu, cv, cw), _cubuk(7, 2, 1)))
    # kafatasi: kopmus, iskeletin onunde tabana yari gomulu, yuzu KAFA_YUZ'e
    cw = _norm(KAFA_YUZ)
    yuk = (0.0, 0.0, 1.0)
    cv = _norm(_topla(yuk, _kat(cw, -sum(yuk[i] * cw[i] for i in range(3)))))
    cu = _capraz(cv, cw)
    kafa_m = (1.35, 0.45, taban + 0.12)
    kafa_k = _topla(kafa_m, _kat(cu, -4 * PX), _kat(cv, -4 * PX), _kat(cw, -4 * PX))
    parcalar.append(_parca("kafatasi", kafa_k, (cu, cv, cw), _kafatasi()))
    cu, cv, cw = _cerceve((0.0, 0.3, 1.0), (1.0, -0.6, 0.0))
    parcalar.append(_parca("cene", (1.85, -0.05, taban - 1.5 * PX), (cu, cv, cw), _cene()))
    # renk: voksel basina sabit (tohumlu); topragin ustundeki parmak ucunda kor yok
    for p in parcalar:
        renkler = []
        for vx in p["vokseller"]:
            r = rnd.random()
            tur = "kemik"
            top = 0.0
            for ad, oran in ISKELET_ORAN:
                top += oran
                if r < top:
                    tur = ad
                    break
            if p["ad"] == "sag_el" and tur == "kor":
                tur = "is"
            renkler.append(tur)
        p["renk"] = renkler
    return parcalar


def voksel_koseleri(p, vx):
    """(i, j, k) vokselinin 8 kosesi (Blender): sira x,y,z bitleri (i, j, k)."""
    u, v, w = p["eksen"]
    out = []
    for c in range(8):
        a, b_, d = vx[0] + (c & 1), vx[1] + ((c >> 1) & 1), vx[2] + ((c >> 2) & 1)
        out.append(_topla(p["koken"], _kat(u, a * PX), _kat(v, b_ * PX), _kat(w, d * PX)))
    return out


_YUZLER = {(-1, 0, 0): (0, 4, 6, 2), (1, 0, 0): (1, 3, 7, 5), (0, -1, 0): (0, 1, 5, 4),
           (0, 1, 0): (2, 6, 7, 3), (0, 0, -1): (0, 2, 3, 1), (0, 0, 1): (4, 5, 7, 6)}


def iskelet_orgusu(parcalar=None):
    """-> (koseler, yuzler, yuz_turleri): ortusen yuzler (ayni parcadaki
    komsu voksel) atlanir. Yuz yonu parca cercevesi sag elli oldugunda
    disari bakar."""
    parcalar = iskelet() if parcalar is None else parcalar
    k, y, tur = [], [], []
    for p in parcalar:
        dolu = set(p["vokseller"])
        for vx, renk in zip(p["vokseller"], p["renk"]):
            kos = voksel_koseleri(p, vx)
            for d, s in _YUZLER.items():
                if (vx[0] + d[0], vx[1] + d[1], vx[2] + d[2]) in dolu:
                    continue
                i0 = len(k)
                k.extend(kos[c] for c in s)
                y.append((i0, i0 + 1, i0 + 2, i0 + 3))
                tur.append(renk)
    return k, y, tur


def takilma_noktasi():
    """Capanin takildigi yer: ortadaki parmagin ucu (Blender X, Y, Z)."""
    p = next(q for q in iskelet() if q["ad"] == "sag_el")
    ust = max(max(c[2] for c in voksel_koseleri(p, vx)) for vx in p["vokseller"])
    return (TAKILMA[0], TAKILMA[1], round(ust, 9))


if __name__ == "__main__":
    bl, bilgi = koy()
    from collections import Counter
    print("blok:", len(bl), Counter(q["t"] for q in bl).most_common())
    print("lav sutunu:", len(bilgi["lav_sutunlari"]), "kutu:", bilgi["lav_kutusu"])
    print("takilma:", bilgi["takilma"])
    k, y, t = iskelet_orgusu()
    print("iskelet yuz:", len(y), Counter(t))
