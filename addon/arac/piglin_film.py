# -*- coding: utf-8 -*-
"""Piglin filmde: modeli, elindeki altin capa, capa atmasi, capanin
takilmasi ve kulaklarinin salinimi. Blender gerektirmez (blender_film ve
yaratik_film cagirir).                                         2026-12-05

Kullanici (2026-12-05): "3. bolumde anlasilacak bir tane sahne hazirlamanı
istiyorum: piglinler, bir tane boyle capa atiyor; isste kafasinin ustunde soru
isareti var, neye takildigini ogrenmeye calisiyor; ama tabii lava giremez.
Lavin altini goruyoruz; lavin altinda da Satanachia'nin iskeletinin bazi
bolgelerini goruyoruz." Secenekli soruda: capa kemige takiliyor.

Senaryo: aktorde "yaratik": "piglin" (elinde her zaman altin capa).
Olaylar (hepsi {"t", "aktor"} ile):
  "capa": true       bir capa savurusu (0,3 sn)
  "takil": sn        savurus vurus aninda donar, capa o kadar sure yerde
                     kalir (capa olayiyla ayni anda yazilir)
  "cek": true        takiliyken capayi cekistirir (0,5 sn)
  "birak": true      capayi birakir: capa takili kaldigi yerde durur
                     (blender_film.capa_birak_kur), piglin 0,4 sn'de dogrulur
  "soru": sn         basinin ustunde soru isareti (blender_film.soru_kur)

KURAL UYDURULMADI. Java 26.3 istemci JAR'indan javap ile okundu
(REFERANS_MOJANG_KILAVUZ.md "Piglin"):
  model    AdultPiglinModel.createBodyLayer: PlayerModel.createMesh(genis
           kol, ceket/kol/pantolon katmanlari 0,25) + AbstractPiglinModel
           .addHead (10x8x8 bas, burun, iki dis, kulaklar 30 derece); sapka bos
  kulak    AbstractPiglinModel.setupAnim: a = yas * 0,1 + yurume * 0,5,
           g = 0,08 + yurume hizi * 0,4; sol zRot = -30 der - cos(1,2 a) g,
           sag zRot = 30 der + cos(a) g
  capa     items/golden_hoe.json -> item/handheld.json thirdperson_righthand:
           donus (0, -90, 55), oteleme (0, 4, 0,5), olcek 0,85; model
           ItemModelGenerator (yay_film.kupler)
  savurus  HumanoidModel.setupAttackAnimation, WHACK (SwingAnimation.DEFAULT:
           WHACK, 6 tik): govde yRot = sin(sqrt(s) 2 pi) 0,2;
           kol xRot -= sin(outQuart(s) pi) 1,2 + sin(s pi) (0,7 - bas xRot) 0,75;
           kol yRot += 2 govde; kol zRot += -0,4 sin(s pi); sol kol xRot += govde
  boy      EntityTypes PIGLIN 0,6 x 1,95, goz 1,79; can Piglin.createAttributes 16
FILMIN KURALI: elde esya varken sag kol ITEM (-18 derece, yay_film ile ayni).
Capayi yere indirmek icin oyunda bir hareket yok (oyuncu capayi havada
savurur): savurus sirasinda bel one egilir, BEL_EGIM * sin(s pi). Takilma
vurus aninda (s = VURUS_S) donar. Cekistirme: bel geri, kol onu dengeler,
capanin ucu yerinde kalir (yalniz yatayda biraz kayar; test olcuyor).
Kollar filmde govdenin alt kemigi: oyunda govdenin yRot'u kollara ayrica
ekleniyor, filmde kendiliginden geliyor (ekleme yapilmaz).
Doku MCprep'in (Mojang'in, md5 JAR'dakiyle ayni): cizim aninda okunur,
DEPOYA GIRMEZ.
"""
import json
import math
import os

TUR = "piglin"
BOY = (0.6, 1.95, 1.79)                  # EntityTypes PIGLIN: en, boy, goz
TIK = 20.0
SAVURUS = 6 / TIK                        # SwingAnimation.DEFAULT: 6 tik
KULAK_ACI = 30.0                         # AdultPiglinModel.getDefaultEarAngleInDegrees
KULAKLAR = ("rightEar", "leftEar")
ITEM_KOL_X = -math.degrees(math.pi / 10.0)
CAPA_GORUNUM = {"donus": (0.0, -90.0, 55.0), "oteleme": (0.0, 4.0, 0.5), "olcek": 0.85}
CAPA_DOKU = "golden_hoe"
# capa dokusunun bicak ucu (16x16, ustten satir): bicagin en sol-alt pikseli
CAPA_UC_PIKSEL = (6, 2)
# filmin kurali
BEL_EGIM = 65.0                          # derece; savurusun ortasinda (uc yere ~2 px)
VURUS_S = 0.45                           # capanin yere indigi an (savurusun payi)
CEK_SURE = 0.5
BIRAK_SURE = 0.4
CEK_BEL = 4.0                            # cekistirirken bel geri (derece; uc <= 1,5 px kayar)

# (bedrock adi, java adi, ebeveyn, java pivot, donus (rad), kutular)
# kutu: (x, y, z, w, h, d), texOffs, sisme
_KAT = 0.25
PARCALAR = [
    ("root", None, None, (0, 24, 0), None, []),
    ("waist", None, "root", (0, 12, 0), None, []),
    ("body", "body", "waist", (0, 0, 0), None,
     [((-4, 0, -2, 8, 12, 4), (16, 16), 0.0), ((-4, 0, -2, 8, 12, 4), (16, 32), _KAT)]),
    ("head", "head", "body", (0, 0, 0), None,
     [((-5, -8, -4, 10, 8, 8), (0, 0), 0.0), ((-2, -4, -5, 4, 4, 1), (31, 1), 0.0),
      ((2, -2, -5, 1, 2, 1), (2, 4), 0.0), ((-3, -2, -5, 1, 2, 1), (2, 0), 0.0)]),
    ("hat", "hat", "head", (0, 0, 0), None, []),
    ("rightEar", "right_ear", "head", (-4.5, -6, 0), (0, 0, math.radians(KULAK_ACI)),
     [((-1, 0, -2, 1, 5, 4), (39, 6), 0.0)]),
    ("leftEar", "left_ear", "head", (4.5, -6, 0), (0, 0, -math.radians(KULAK_ACI)),
     [((0, 0, -2, 1, 5, 4), (51, 6), 0.0)]),
    ("rightArm", "right_arm", "body", (-5, 2, 0), None,
     [((-3, -2, -2, 4, 12, 4), (40, 16), 0.0), ((-3, -2, -2, 4, 12, 4), (40, 32), _KAT)]),
    ("rightItem", None, "rightArm", None, None, []),
    ("leftArm", "left_arm", "body", (5, 2, 0), None,
     [((-1, -2, -2, 4, 12, 4), (32, 48), 0.0), ((-1, -2, -2, 4, 12, 4), (48, 48), _KAT)]),
    ("leftItem", None, "leftArm", None, None, []),
    ("rightLeg", "right_leg", "root", (-1.9, 12, 0), None,
     [((-2, 0, -2, 4, 12, 4), (0, 16), 0.0), ((-2, 0, -2, 4, 12, 4), (0, 32), _KAT)]),
    ("leftLeg", "left_leg", "root", (1.9, 12, 0), None,
     [((-2, 0, -2, 4, 12, 4), (16, 48), 0.0), ((-2, 0, -2, 4, 12, 4), (0, 48), _KAT)]),
]
ESYA_PIVOT = {"rightItem": [-6, 13.3, 0.5], "leftItem": [6, 13.3, 0.5]}   # aktor.geo.json ile ayni


def _mutlak(ad):
    tablo = {p[0]: p for p in PARCALAR}
    x = y = z = 0.0
    while ad is not None:
        _, j, ebeveyn, p, _, _ = tablo[ad]
        if j is not None:
            x, y, z = x + p[0], y + p[1], z + p[2]
        ad = ebeveyn if j is not None else None
    return (x, y, z)


def geo():
    """Bedrock geometrisi, aktorun kemik adlariyla (zombi ve iskelet gibi:
    buz_ordu) + iki kulak. Java x ayni, y = 24 - y, z ayni; kutu UV
    (ayna yok: genis kollu oyuncu dokusunda sol kol ve bacak kendi alaninda).
    Donus Java isaretiyle (buz_ordu.cevir_donus: y ve z ayni)."""
    kemikler = []
    for ad, java, ebeveyn, p, donus, kutular in PARCALAR:
        b = {"name": ad}
        if ebeveyn:
            b["parent"] = ebeveyn
        if ad in ESYA_PIVOT:
            b["pivot"] = list(ESYA_PIVOT[ad])
        elif java is None:
            b["pivot"] = [float(p[0]), float(p[1]), float(p[2])] if ad != "root" else [0.0, 0.0, 0.0]
        else:
            m = _mutlak(ad)
            b["pivot"] = [m[0] + 0.0, 24 - m[1] + 0.0, m[2] + 0.0]
        if donus:
            b["rotation"] = [round(math.degrees(v), 4) + 0.0 for v in donus]
        if kutular:
            m = _mutlak(ad)
            b["cubes"] = []
            for (x, y, z, w, h, d), uv, sis in kutular:
                c = {"origin": [round(m[0] + x, 4) + 0.0, round(24 - (m[1] + y + h), 4) + 0.0,
                                round(m[2] + z, 4) + 0.0],
                     "size": [w, h, d], "uv": list(uv)}
                if sis:
                    c["inflate"] = sis
                b["cubes"].append(c)
        kemikler.append(b)
    return {"format_version": "1.12.0", "minecraft:geometry": [{
        "description": {"identifier": "geometry.piglin", "texture_width": 64, "texture_height": 64,
                        "visible_bounds_width": 2, "visible_bounds_height": 3,
                        "visible_bounds_offset": [0, 1.5, 0]},
        "bones": kemikler}]}


def doku_yolu():
    mc = os.environ.get("MCPREP_DOKU", "")
    return os.path.join(os.path.dirname(mc), "entity", "piglin", "piglin.png")


def capa_doku_yolu():
    mc = os.environ.get("MCPREP_DOKU", "")
    return os.path.join(os.path.dirname(mc), "item", CAPA_DOKU + ".png")


def varliklar(klasor):
    """yaratik_film.yaratik_varliklari bicimi. Doku MCprep'ten (kopyalanmaz)."""
    os.makedirs(klasor, exist_ok=True)
    g = os.path.join(klasor, "piglin.geo.json")
    if not os.path.isfile(g):
        with open(g, "w", encoding="utf-8") as f:
            json.dump(geo(), f, indent=1)
    d = doku_yolu()
    if not os.path.isfile(d):
        raise ValueError("piglin dokusu yok: %s (MCprep, arac/arac_kur.sh)" % d)
    return {"geo": g, "doku": d, "isik": None, "tislama": None}


# ---------------------------------------------------------------- kulaklar
def kulaklar(t, yurume=0.0, hiz=0.0):
    """AbstractPiglinModel.setupAnim -> {kemik: [x, y, z]} derece (Java isareti).
    t: sn (yas = t * 20 tik); yurume, hiz: yurume sayaci (yaratik_film)."""
    a = t * TIK * 0.1 + yurume * 0.5
    g = 0.08 + hiz * 0.4
    k = math.radians(KULAK_ACI)
    return {"leftEar": [0.0, 0.0, math.degrees(-k - math.cos(a * 1.2) * g)],
            "rightEar": [0.0, 0.0, math.degrees(k + math.cos(a) * g)]}


# ---------------------------------------------------------------- savurus
def savurus(s, bas_x=0.0):
    """HumanoidModel.setupAttackAnimation (WHACK), sag el; ITEM tabanindan.
    s 0..1, bas_x: basin xRot'u (rad, asagi +). -> {kemik: [x, y, z]} derece
    + bel. Kollar govdenin alt kemigi: govde yRot'u ayrica eklenmez."""
    gy = math.sin(math.sqrt(max(0.0, s)) * 2 * math.pi) * 0.2
    oq = 1.0 - (1.0 - s) ** 4
    f6 = math.sin(oq * math.pi)
    f7 = math.sin(s * math.pi) * -(bas_x - 0.7) * 0.75
    x = -math.pi / 10.0 - (f6 * 1.2 + f7)
    return {"body": [0.0, math.degrees(gy), 0.0],
            "rightArm": [math.degrees(x), math.degrees(2 * gy), math.degrees(math.sin(s * math.pi) * -0.4)],
            "leftArm": [math.degrees(gy), 0.0, 0.0],
            "waist": [BEL_EGIM * math.sin(s * math.pi), 0.0, 0.0]}


def _olaylar(olaylar, ad, anahtar):
    return sorted((o for o in olaylar if o.get("aktor") == ad and o.get(anahtar) not in (None, False)),
                  key=lambda o: o["t"])


def takili_mi(t, olaylar, ad):
    """(takilma basi, bitis) ya da None: capa yerde takili"""
    for o in _olaylar(olaylar, ad, "takil"):
        bas = o["t"] + VURUS_S * SAVURUS
        if bas <= t <= bas + float(o["takil"]):
            return bas, bas + float(o["takil"])
    return None


def birakma_ani(olaylar, ad):
    """capanin birakildigi an ya da None"""
    b = _olaylar(olaylar, ad, "birak")
    return b[0]["t"] if b else None


def kol_durusu(t, olaylar, ad, bas_x=0.0):
    """o anki durus: {kemik: [x, y, z]} (kollar, govde, bel). Savurusta
    oyunun formulu; takiliyken vurus anindaki durus donar; cekistirmede bel
    geri, kol capanin ucunu yerinde tutar. Yoksa ITEM (sag kol -18).
    Birakinca durus BIRAK_SURE'de sifira iner, sonra {} (elde esya yok,
    aktorun hareketleri surer)."""
    tb = birakma_ani(olaylar, ad)
    if tb is not None and t >= tb:
        u = (t - tb) / BIRAK_SURE
        if u >= 1.0:
            return {}
        once = kol_durusu(tb - 1e-6, [o for o in olaylar if not (o.get("aktor") == ad and o.get("birak"))],
                          ad, bas_x)
        w = 1.0 - u * u * (3.0 - 2.0 * u)
        return {k: [v[i] * w for i in range(3)] for k, v in once.items()}
    tk = takili_mi(t, olaylar, ad)
    if tk is not None:
        poz = savurus(VURUS_S, bas_x)
        for o in _olaylar(olaylar, ad, "cek"):
            u = (t - o["t"]) / CEK_SURE
            if 0.0 <= u <= 1.0:
                geri = CEK_BEL * math.sin(u * math.pi)
                poz = cekis_pozu(poz, geri)
        return poz
    for o in _olaylar(olaylar, ad, "takil"):
        # takilma bitince savurus kaldigi yerden biter: capa yerden cikar
        son = o["t"] + VURUS_S * SAVURUS + float(o["takil"])
        s = VURUS_S + (t - son) / SAVURUS
        if VURUS_S < s <= 1.0:
            return savurus(s, bas_x)
    for o in _olaylar(olaylar, ad, "capa"):
        s = (t - o["t"]) / SAVURUS
        if 0.0 <= s <= 1.0:
            return savurus(s, bas_x)
    return {"rightArm": [ITEM_KOL_X, 0.0, 0.0]}


def cekis_pozu(poz, geri):
    """bel 'geri' derece dogrulur; sag kolun xRot'u capanin ucu bir onceki
    yerine en yakin kalacak sekilde secilir (+-25 derece, 0,1 derece adim)."""
    hedef = capa_ucu(poz)
    yeni = {k: list(v) for k, v in poz.items()}
    yeni["waist"][0] = poz["waist"][0] - geri
    x0, en_iyi = poz["rightArm"][0], None
    for i in range(-250, 251):
        yeni["rightArm"][0] = x0 + i * 0.1
        p = capa_ucu(yeni)
        d = sum((p[j] - hedef[j]) ** 2 for j in range(3))
        if en_iyi is None or d < en_iyi[0]:
            en_iyi = (d, yeni["rightArm"][0])
    yeni["rightArm"][0] = en_iyi[1]
    return yeni


# ---------------------------------------------------------------- capanin ucu
def _don_java(x, y, z):
    import yay_film as Y
    return Y._carp(Y._carp(Y._don("z", z), Y._don("y", y)), Y._don("x", x))


def capa_ucu(poz):
    """bicak ucunun aktorun Blender uzayindaki yeri (blok: sag +X, ileri +Y,
    yukari +Z, ayaklar 0). poz: kol_durusu ciktisi (derece, Java isareti).
    Zincir: bel (0, 12, 0) > govde yRot > sag kol (-5, 2, 0) ZYX > el
    (yay_film.el_matrisi, handheld)."""
    import yay_film as Y
    m = Y.el_matrisi(False, CAPA_GORUNUM)
    kol = poz.get("rightArm", [0.0, 0.0, 0.0])
    P = (-5 / 16.0, 2 / 16.0, 0.0)
    M = Y._carp(Y._carp(Y._otele(*P), _don_java(*kol)), Y._otele(-P[0], -P[1], -P[2]))
    gv = poz.get("body", [0.0, 0.0, 0.0])
    M = Y._carp(_don_java(*gv), M)
    bel = poz.get("waist", [0.0, 0.0, 0.0])
    W = (0.0, 12 / 16.0, 0.0)
    M = Y._carp(Y._carp(Y._carp(Y._otele(*W), _don_java(*bel)), Y._otele(-W[0], -W[1], -W[2])), M)
    M = Y._carp(M, m)
    u, v = CAPA_UC_PIKSEL
    q = ((u + 0.5) / 16.0, (15 - v + 0.5) / 16.0, 0.5)
    return Y.java_blender(Y._uygula(M, q))


def dunyada(nokta, kok, aci):
    """aktorun yerel noktasi (capa_ucu) -> dunya: kok (x, y, z), aci derece
    (film araci: kok Z donusu)"""
    a = math.radians(aci)
    x, y, z = nokta
    return (kok[0] + x * math.cos(a) - y * math.sin(a), kok[1] + x * math.sin(a) + y * math.cos(a), kok[2] + z)


# ---------------------------------------------------------------- soru isareti
# Oyunun yazi tipi (textures/font/ascii.png, '?' hucresi; JAR'dan okundu),
# ustten satir. Golge Font'un kurali: 1 px saga ve asagi, renk / 4.
SORU_GLIF = (".###.", "#...#", "....#", "...#.", "..#..", ".....", "..#..")
SORU_RENK = (1.0, 1.0, 1.0)
SORU_GOLGE = (0.25, 0.25, 0.25)
SORU_ISIK = 1.5                          # filmin kurali: Nether'in karanliginda okunsun
SORU_PIKSEL = 0.07                       # blok; glif 0,35 x 0,49
SORU_BOSLUK = 0.35                       # basin ustu ile glifin alti arasi (blok)
SORU_BELIR, SORU_KAYBOL = 0.16, 0.12


def soru_kupleri():
    """[(x0, z0, y0, kenar, katman)]: katman 0 on yuz, 1 golge (1 px saga,
    1 px asagi, 1 px geride). Glifin ortasi x = 0, alti z = 0."""
    p = SORU_PIKSEL
    en, boy = len(SORU_GLIF[0]), len(SORU_GLIF)
    out = []
    for kat, (dx, dz, dy) in enumerate(((0, 0, 0), (1, -1, 1))):
        for v, sat in enumerate(SORU_GLIF):
            for u, c in enumerate(sat):
                if c == "#":
                    out.append(((u + dx - en / 2.0) * p, (boy - 1 - v + dz) * p, dy * p, p, kat))
    return out


def soru_yuksekligi(aktor):
    """glifin alti kokten bu kadar yukarida: yaratigin boyu + bosluk"""
    boy = BOY[1] if (aktor.yaratik and aktor.yaratik["tur"] == TUR) else 1.8
    return boy * getattr(aktor, "olcek", 1.0) + SORU_BOSLUK


def soru_zarfi(t, t0, sure):
    """(olcek, dikey kayma): belirirken 0 -> 1,25 -> 1, sonra hafif suzulme,
    sonda 1 -> 0"""
    u = t - t0
    if u < 0.0 or u > sure:
        return 0.0, 0.0
    if u < SORU_BELIR:
        a = u / SORU_BELIR
        olc = 1.25 * math.sin(a * math.pi / 2.0) if a < 0.6 else 1.25 - 0.25 * (a - 0.6) / 0.4
    elif u > sure - SORU_KAYBOL:
        olc = max(0.0, (sure - u) / SORU_KAYBOL)
    else:
        olc = 1.0
    return olc, 0.03 * math.sin(u * 2 * math.pi * 0.8)
