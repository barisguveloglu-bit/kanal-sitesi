# -*- coding: utf-8 -*-
"""Komutan Omer'in zirhi (TASLAK): zirhli skin + skinin ustune binen kup
parcalar. Blender gerektirmez; blender_film "zirh" ayariyla okur.  2026-11-29

Kullanici (2026-11-29): "komutan Omer'in zirhini tasarlayalim ... Ice-man
icin bu zirhi giymis olsun"; referanslardan sonra: "guzel duranlarin
parcalarini birlestirip oyle bir zirh yaratalim; zirhsiz Ice-man'e bir
komutan olarak saldirmak mantiksiz".

BIRLESTIRILEN PARCALAR -- kullanici: "onerdigin o tum zirhlar var ya,
onlarin parcalarini birlestirip". Alti referansin HEPSINDEN parca; tek bir
zirhin kopyasi degil, bizim tasarimimiz (taslak 3):
  Arslan Senki (Daryun)   kara celik govde; disi siyah ici bordo pelerin
  Elden Ring (Veteran)    katli agir omuzluklar, kalin eldiven yakalari
  Skyrim (Nordic Carved)  kurk
  Monster Hunter (Teostra) kurk ASLAN YELESI bicimi: omuzlara tasan, sivri
                          tutamli (ates motifi YOK: ates Baris'in gucu)
  Saint Seiya (Leo)       omuzluklarda altin aslan basi madalyonu, kaskin
                          onunde altin aslan alin tepeligi
  Witcher 3 (Ofieri)      pullu uyluk ve belin iki yaninda pullu etek
  ortak                   altin kenar ve percinler (topuzun altin bilezigi);
                          kask yuzu acik (agiz sistemi), burun korumali,
                          arkada bordo sorguc
Renkler Omer'in kendi skininden: komur grisi, bordo, kahverengi deri.
Yuz ve sac DEGISMEZ: kask yalniz alni (4. satirin ustu) ve yanlari ortuyor;
gozler 5. satirda (sutun 1-2, 5-6), yanak korumalari yalniz 0. ve 7. sutun.

Cikti: zirhli_skin(skin) 64x64; geometri() ek parcalar (kemikleri aktorun
kemik adlari: head, body, rightArm, leftArm; pelerin body'nin alt kemigi);
doku() parcalarin atlasi.
"""
import json
import os
import random
import struct
import sys
import zlib

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIN = os.path.join(KOK, "kaynak_doku", "aktor", "omer.png")
AD = "omer"

# ---- palet ----
CELIK = {"taban": (38, 41, 50), "koyu": (22, 24, 30), "acik": (56, 60, 72), "kenar": (76, 82, 96)}
ALTIN = {"taban": (176, 132, 48), "acik": (214, 172, 80), "koyu": (116, 82, 26)}
BORDO = {"taban": (96, 14, 22), "koyu": (64, 8, 12), "acik": (124, 26, 34)}
KURK = {"taban": (86, 66, 48), "koyu": (60, 45, 34), "acik": (112, 90, 66), "uc": (140, 116, 86)}
DERI = {"taban": (66, 38, 20), "koyu": (44, 24, 12)}
ORGU = ((54, 56, 62), (34, 35, 40))
SIYAH = {"taban": (22, 22, 26), "koyu": (12, 12, 15), "acik": (38, 38, 44)}


def _g(r, tohum, x, y, genlik=4):
    """Pikselin kucuk, tekrarlanabilir renk oynamasi."""
    k = random.Random(tohum * 1000003 + x * 7919 + y * 104729).randint(-genlik, genlik)
    return tuple(max(0, min(255, v + k)) for v in r)


# ---------------------------------------------------------------- skin
def png_oku(yol):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import asa_ayisigi
    return asa_ayisigi.png_oku(yol)


def png_yaz(yol, satirlar):
    import asa_ayisigi
    asa_ayisigi.png_yaz(yol, satirlar)


class Tuval:
    def __init__(self, satirlar):
        self.s = [list(r) for r in satirlar]

    def koy(self, x, y, renk, a=255):
        self.s[y][x] = tuple(renk[:3]) + (a,)

    def sil(self, x, y):
        self.s[y][x] = (0, 0, 0, 0)

    def dikdortgen(self, x0, y0, w, h, f):
        """f(i, j) -> renk ya da None (saydam)."""
        for j in range(h):
            for i in range(w):
                r = f(i, j)
                if r is None:
                    self.sil(x0 + i, y0 + j)
                else:
                    self.koy(x0 + i, y0 + j, r)


def _celik_yuz(tohum, w, h, kenar_alt=True):
    def f(i, j):
        if j == 0:
            return _g(CELIK["acik"], tohum, i, j)
        if kenar_alt and j == h - 1:
            return _g(CELIK["koyu"], tohum, i, j)
        return _g(CELIK["taban"], tohum, i, j)
    return f


def _govde_on(i, j):
    """Govdenin onu (8 x 12): gogus zirhi (ek kup onunde), karin lameleri,
    kemer + altin toka, bordo tabard."""
    if j <= 5:                                   # gogus (ek gogus plakasinin arkasi)
        return _g(CELIK["taban"] if i not in (3, 4) else CELIK["acik"], 11, i, j)
    if j in (6, 7):                              # karin lameleri
        return _g(CELIK["acik"] if j == 6 else CELIK["taban"], 12, i, j)
    if j == 8:
        return _g(CELIK["koyu"], 13, i, j)
    if j == 9:                                   # kemer, altin toka
        return ALTIN["acik"] if i in (3, 4) else _g(DERI["taban"], 14, i, j)
    if 2 <= i <= 5:                              # tabard
        return _g(BORDO["koyu"] if i in (2, 5) else BORDO["taban"], 15, i, j)
    return _g(_pul(i, j), 16, i, j, 2)               # pullu etek (Ofieri)


def _govde_arka(i, j):
    if j == 9:
        return _g(DERI["taban"], 21, i, j)
    return _g(CELIK["taban"] if j % 3 else CELIK["acik"], 22, i, j)


def _govde_yan(i, j):
    if j == 9:
        return _g(DERI["taban"], 31, i, j)
    if j >= 10:
        return _g(_pul(i, j), 32, i, j, 2)          # pullu etek (Ofieri)
    return _g(CELIK["taban"], 33, i, j)


def _kol_yuz(tohum):
    """Kolun bir yuzu (4 x 12): ust kol orgu (omuzluk ortuyor), dirsek
    altin percin, kolluk altin bantli, eldiven."""
    def f(i, j):
        if j <= 3:
            return ORGU[(i + j) % 2]
        if j in (4, 5):
            return _g(CELIK["taban"], tohum, i, j)
        if j == 6:
            return ALTIN["taban"] if i in (1, 2) else _g(CELIK["acik"], tohum, i, j)
        if j in (7, 10):
            return _g(ALTIN["taban"], tohum, i, j, 3)
        if j == 11:
            return _g(CELIK["koyu"], tohum, i, j)
        return _g(CELIK["taban"] if j != 8 else CELIK["acik"], tohum, i, j)
    return f


def _bacak_on(ic_sutun):
    """Bacagin onu (4 x 12): pullu uyluk (Ofieri), ic sutunlarda bordo
    tabard, diz kapagi, incik zirhi, ayakkabi."""
    def f(i, j):
        if j <= 5 and i in ic_sutun:
            return _g(BORDO["koyu"] if j == 5 else BORDO["taban"], 41, i, j)
        if j <= 4:                               # pullar: ust kose acik, alt kose golge, satir kayik
            return _g(_pul(i, j), 42, i, j, 2)
        if j in (5, 6):
            return ALTIN["taban"] if (j == 6 and i in (1, 2)) else _g(CELIK["acik"], 43, i, j)
        if j == 11:
            return _g(SIYAH["taban"], 44, i, j)
        return _g(CELIK["taban"] if j != 7 else CELIK["kenar"], 45, i, j)
    return f


def _pul(i, j):
    """Ofieri esintili pul: 2 px'lik pullar, her satir bir px kayik; pulun
    ust kosesi acik, alt kosesi golge (satranc tahtasi degil)."""
    k = (i + j) % 2
    if j % 2 == 0:
        return CELIK["acik"] if k == 0 else CELIK["taban"]
    return CELIK["koyu"] if k == 0 else CELIK["taban"]


def _bacak_yan(i, j):
    if j <= 4:
        return _g(_pul(i, j), 51, i, j, 2)
    if j == 11:
        return _g(SIYAH["taban"], 52, i, j)
    return _g(CELIK["taban"], 53, i, j)


def zirhli_skin(satirlar=None):
    """Omer'in skini + zirh. Bas (yuz, sac, sapka katmani) degismez; govde,
    kollar ve bacaklarin taban katmani zirh, dis katmanlari (ceket, kollar,
    pantolon) saydam (zirhi ortmesin)."""
    if satirlar is None:
        satirlar = png_oku(SKIN)[2]
    t = Tuval(satirlar)
    bos = lambda i, j: None
    # --- govde (16,16) taban, (16,32) ceket ---
    t.dikdortgen(20, 16, 8, 4, lambda i, j: _g(CELIK["acik"], 1, i, j))        # ust
    t.dikdortgen(28, 16, 8, 4, lambda i, j: _g(CELIK["koyu"], 2, i, j))        # alt
    t.dikdortgen(16, 20, 4, 12, _govde_yan)                                     # sag yan
    t.dikdortgen(20, 20, 8, 12, _govde_on)                                      # on
    t.dikdortgen(28, 20, 4, 12, _govde_yan)                                     # sol yan
    t.dikdortgen(32, 20, 8, 12, _govde_arka)                                    # arka
    t.dikdortgen(16, 32, 24, 16, bos)                                           # ceket
    # --- sag kol (40,16) taban, (40,32) kolluk katmani ---
    t.dikdortgen(44, 16, 4, 4, lambda i, j: _g(CELIK["acik"], 3, i, j))
    t.dikdortgen(48, 16, 4, 4, lambda i, j: _g(CELIK["koyu"], 4, i, j))
    for k, x in enumerate((40, 44, 48, 52)):
        t.dikdortgen(x, 20, 4, 12, _kol_yuz(60 + k))
    t.dikdortgen(40, 32, 16, 16, bos)
    # --- sol kol (32,48) taban, (48,48) kolluk katmani ---
    t.dikdortgen(36, 48, 4, 4, lambda i, j: _g(CELIK["acik"], 5, i, j))
    t.dikdortgen(40, 48, 4, 4, lambda i, j: _g(CELIK["koyu"], 6, i, j))
    for k, x in enumerate((32, 36, 40, 44)):
        t.dikdortgen(x, 52, 4, 12, _kol_yuz(70 + k))
    t.dikdortgen(48, 48, 16, 16, bos)
    # --- sag bacak (0,16) taban, (0,32) pantolon katmani ---
    t.dikdortgen(4, 16, 4, 4, lambda i, j: _g(CELIK["taban"], 7, i, j))
    t.dikdortgen(8, 16, 4, 4, lambda i, j: _g(SIYAH["taban"], 8, i, j))
    t.dikdortgen(0, 20, 4, 12, _bacak_yan)
    t.dikdortgen(4, 20, 4, 12, _bacak_on((2, 3)))      # sag bacagin ici sagda
    t.dikdortgen(8, 20, 4, 12, _bacak_yan)
    t.dikdortgen(12, 20, 4, 12, _bacak_yan)
    t.dikdortgen(0, 32, 16, 16, bos)
    # --- sol bacak (16,48) taban, (0,48) pantolon katmani ---
    t.dikdortgen(20, 48, 4, 4, lambda i, j: _g(CELIK["taban"], 9, i, j))
    t.dikdortgen(24, 48, 4, 4, lambda i, j: _g(SIYAH["taban"], 10, i, j))
    t.dikdortgen(16, 52, 4, 12, _bacak_yan)
    t.dikdortgen(20, 52, 4, 12, _bacak_on((0, 1)))     # sol bacagin ici solda
    t.dikdortgen(24, 52, 4, 12, _bacak_yan)
    t.dikdortgen(28, 52, 4, 12, _bacak_yan)
    t.dikdortgen(0, 48, 16, 16, bos)
    return t.s


# ---------------------------------------------------------------- ek parcalar
# (kemik, ad, origin, size, malzeme, [ayarlar]). Malzeme yuzlere doku
# atlasinda kendi bolgesini verir; "alt_altin": yan yuzlerin alt satiri altin.
def _ayna(o, s):
    return [-(o[0] + s[0]), o[1], o[2]]


def kupler():
    k = []
    # ---- kask (head; bas 8x8x8, y 24..32, on z = -4) ----
    k.append(("head", "kask_tepe", [-4.75, 28.25, -4.75], [9.5, 4.5, 9.5], "celik", {"alt_altin": True}))
    k.append(("head", "kask_ense", [-4.75, 24.0, -1.5], [9.5, 4.25, 6.25], "celik", {}))
    k.append(("head", "yanak_sag", [-4.75, 24.0, -4.75], [1.75, 4.25, 3.25], "celik", {"alt_altin": True}))
    k.append(("head", "yanak_sol", [3.0, 24.0, -4.75], [1.75, 4.25, 3.25], "celik", {"alt_altin": True}))
    k.append(("head", "burun", [-0.5, 25.75, -5.0], [1.0, 2.5, 0.25], "celik", {}))
    k.append(("head", "kask_sirt", [-0.5, 32.75, -4.25], [1.0, 0.75, 8.5], "altin", {}))
    # aslan alin tepeligi (Leo): alin bandinin ustunde, onde
    k.append(("head", "aslan_alin", [-1.5, 30.0, -5.0], [3.0, 3.25, 0.25], "aslan_alin", {}))
    k.append(("head", "sorguc_kovan", [-0.75, 32.5, 3.0], [1.5, 1.0, 1.5], "altin", {}))
    k.append(("head", "sorguc", [-0.75, 33.25, 3.25], [1.5, 4.0, 1.25], "bordo",
              {"rotation": [-28.0, 0.0, 0.0], "pivot": [0.0, 33.25, 3.9]}))
    # ---- omuzluklar (rightArm: kol x -8..-4, y 12..24) ----
    sag = [("omuz1", [-9.25, 21.75, -3.25], [5.5, 2.5, 6.5]),
           ("omuz2", [-9.5, 19.75, -3.0], [4.5, 2.25, 6.0]),
           ("omuz3", [-9.75, 17.75, -2.75], [3.5, 2.25, 5.5])]
    for ad, o, s in sag:
        a_ = {"alt_altin": ad == "omuz3", "sade_kenar": True}
        k.append(("rightArm", ad + "_sag", o, s, "celik", a_))
        k.append(("leftArm", ad + "_sol", _ayna(o, s), s, "celik", a_))
    # aslan basi madalyonu (Leo): orta katin dis yuzunde
    o, s = [-10.0, 19.5, -2.0], [0.5, 3.5, 3.5]
    k.append(("rightArm", "aslan_sag", o, s, "aslan", {"dis": "west"}))
    k.append(("leftArm", "aslan_sol", _ayna(o, s), s, "aslan", {"dis": "east"}))
    # kalin eldiven yakalari (Veteran): yalniz disa tasar, ic yuz kolla hizali (govdeye girmesin)
    o, s = [-8.75, 13.0, -2.75], [4.75, 2.25, 5.5]
    k.append(("rightArm", "yaka_sag", o, s, "celik", {"alt_altin": True, "sade_kenar": True}))
    k.append(("leftArm", "yaka_sol", _ayna(o, s), s, "celik", {"alt_altin": True, "sade_kenar": True}))
    # ---- gogus plakasi, kurk yaka, pelerin (body: govde y 12..24, z -2..2) ----
    k.append(("body", "gogus", [-4.25, 17.25, -2.6], [8.5, 6.5, 0.6], "gogus", {}))
    # aslan yelesi (Nordic kurku + Teostra yelesi): omuzlara tasan halka ve sivri tutamlar
    # (taslak 3'te yele kask ve omuzluklarin arkasinda kayboluyordu: buyudu,
    # omuzlarin icini ortuyor, renk acik kahve -- kollar kalkinca omuzluk
    # kurkun icinden gecer, kurk yumusak oldugu icin kabul). Ondeki orta iki
    # tutam cenenin altinda sakal gibi duruyordu, kaldirildi.
    k.append(("body", "yele", [-6.5, 21.5, -3.5], [13.0, 4.0, 7.0], "kurk", {}))
    k.append(("body", "yele_arka", [-7.0, 20.5, 1.75], [14.0, 4.5, 2.25], "kurk", {}))
    for ad, o, don, pv in (
            ("tutam_on_sag", [-5.5, 22.5, -4.5], [-35, 0, 20], [-4.5, 22.5, -3.5]),
            ("tutam_on_sol", [3.0, 22.5, -4.5], [-35, 0, -20], [4.5, 22.5, -3.5]),
            ("tutam_omuz_sag", [-8.0, 24.25, -1.25], [0, 0, 38], [-6.5, 24.25, 0.0]),
            ("tutam_omuz_sol", [5.5, 24.25, -1.25], [0, 0, -38], [6.5, 24.25, 0.0]),
            ("tutam_arka_sag", [-6.0, 24.0, 2.75], [32, 0, 18], [-4.5, 24.0, 3.5]),
            ("tutam_arka_sol", [3.0, 24.0, 2.75], [32, 0, -18], [4.5, 24.0, 3.5])):
        k.append(("body", ad, o, [2.5, 3.0, 2.5], "kurk", {"rotation": don, "pivot": pv}))
    k.append(("pelerin", "pelerin", [-5.0, 3.5, 2.75], [10.0, 20.5, 0.75], "pelerin", {}))
    return k


YUZLER = ("north", "south", "east", "west", "up", "down")


def _yuz_boyutu(yuz, s, malzeme=None):
    import math
    if malzeme == "aslan" and yuz in ("east", "west"):
        return len(ASLAN), len(ASLAN)
    w = {"north": s[0], "south": s[0], "east": s[2], "west": s[2], "up": s[0], "down": s[0]}[yuz]
    h = {"north": s[1], "south": s[1], "east": s[1], "west": s[1], "up": s[2], "down": s[2]}[yuz]
    return max(1, int(math.ceil(w - 1e-6))), max(1, int(math.ceil(h - 1e-6)))


def _yuz_boya(malzeme, yuz, w, h, ayar, tohum):
    """w x h piksel (satirlar)."""
    out = []
    for j in range(h):
        sat = []
        for i in range(w):
            if malzeme == "celik":
                if yuz in ("up", "down"):
                    r = _g(CELIK["acik"] if yuz == "up" else CELIK["koyu"], tohum, i, j)
                elif ayar.get("alt_altin") and j == h - 1:
                    r = _g(ALTIN["taban"], tohum, i, j, 3)
                elif j == 0:
                    r = _g(CELIK["acik"] if ayar.get("sade_kenar") else CELIK["kenar"], tohum, i, j)
                else:
                    r = _g(CELIK["taban"], tohum, i, j)
            elif malzeme == "altin":
                r = _g(ALTIN["acik"] if yuz == "up" else ALTIN["taban"], tohum, i, j, 5)
            elif malzeme == "bordo":
                r = _g(BORDO["acik"] if j < h // 3 else BORDO["taban"], tohum, i, j, 5)
            elif malzeme == "kurk":
                # dikey tuy cizgileri, uclar acik
                cizgi = random.Random(tohum * 31 + i).random()
                r = _g(KURK["uc"] if (yuz == "up" or j == 0) else
                       (KURK["acik"] if cizgi > 0.66 else KURK["taban"] if cizgi > 0.25 else KURK["koyu"]),
                       tohum, i, j, 6)
            elif malzeme == "gogus":
                if yuz == "north":
                    # gogus plakasi: kara celik, orta sirt acik; ustte kucuk kalkan
                    # (Omer'in skinindeki bordo arma): altin cerceve, bordo ic; altta altin kenar
                    orta = w // 2
                    kalkan = orta - 2 <= i <= orta + 1 and 1 <= j <= 4
                    kalkan_ic = orta - 1 <= i <= orta and 2 <= j <= 3
                    if j == h - 1:
                        r = _g(ALTIN["taban"], tohum, i, j, 3)
                    elif kalkan_ic:
                        r = _g(BORDO["acik"], tohum, i, j, 3)
                    elif kalkan and not (j == 4 and i in (orta - 2, orta + 1)):
                        r = _g(ALTIN["taban"], tohum, i, j, 3)
                    elif i in (orta - 1, orta):
                        r = _g(CELIK["acik"], tohum, i, j)
                    elif j == 0:
                        r = _g(CELIK["kenar"], tohum, i, j)
                    else:
                        r = _g(CELIK["taban"], tohum, i, j)
                else:
                    r = _g(ALTIN["koyu"], tohum, i, j, 3)
            elif malzeme == "aslan":
                # 5 x 5 altin aslan basi (Leo) dis yuzde; obur yuzler koyu altin
                if yuz == ayar.get("dis"):
                    r = _aslan(i, j, w, h, tohum)
                else:
                    r = _g(ALTIN["koyu"], tohum, i, j, 3)
            elif malzeme == "aslan_alin":
                # alin tepeligi: altin, ortada koyu cizgiyle iki yana acilan yele
                if yuz == "north":
                    orta = w // 2
                    r = _g(ALTIN["acik"] if (j < h // 2 and abs(i - orta) <= 1) else
                           ALTIN["koyu"] if (i == orta and j >= h // 2) else ALTIN["taban"], tohum, i, j, 3)
                else:
                    r = _g(ALTIN["koyu"], tohum, i, j, 3)
            elif malzeme == "pelerin":
                if yuz == "south":                          # dis: siyah, altin kenar
                    r = _g(ALTIN["taban"], tohum, i, j, 3) if (i in (0, w - 1) or j == h - 1) else \
                        _g(SIYAH["acik"] if i % 3 == 1 else SIYAH["taban"], tohum, i, j, 3)
                elif yuz == "north":                        # ic: bordo
                    r = _g(BORDO["koyu"] if i % 3 == 1 else BORDO["taban"], tohum, i, j, 4)
                else:
                    r = _g(SIYAH["koyu"], tohum, i, j, 2)
            else:
                raise ValueError("bilinmeyen malzeme: %s" % malzeme)
            sat.append(tuple(r) + (255,))
        out.append(sat)
    return out


ASLAN = (".YYYY.",                # Y yele (koyu altin), A yuz (acik altin)
         "YAAAAY",                # G goz (siyah), M agiz cevresi (acik)
         "YGAAGY",                # B burun ve agiz (koyu); kose celik
         "YAMMAY",
         "YYBBYY",
         ".YYYY.")


def _aslan(i, j, w, h, tohum):
    """5 x 5 aslan basi deseni, yuzun boyutuna olceklenir. Kose saydam
    degil (malzeme alfasiz), koyu celik."""
    n = len(ASLAN)
    ii = min(n - 1, int(i * n / max(1, w)))
    jj = min(n - 1, int(j * n / max(1, h)))
    c = ASLAN[jj][ii]
    return {"Y": _g(ALTIN["koyu"], tohum, i, j, 3), "A": _g(ALTIN["taban"], tohum, i, j, 3),
            "M": ALTIN["acik"], "G": (20, 16, 10), "B": (70, 46, 14), ".": _g(CELIK["taban"], tohum, i, j)}[c]


ATLAS = 128


def atlas_ve_geometri():
    """(atlas satirlari, geometri). Yuzler raf yerlestirmesiyle atlasa."""
    atlas = [[(0, 0, 0, 0)] * ATLAS for _ in range(ATLAS)]
    x, y, raf = 0, 0, 0
    kemikler = {}
    for n, (kem, ad, o, s, malz, ayar) in enumerate(kupler()):
        uv = {}
        for f_i, yuz in enumerate(YUZLER):
            w, h = _yuz_boyutu(yuz, s, malz)
            if x + w > ATLAS:
                x, y, raf = 0, y + raf, 0
            if y + h > ATLAS:
                raise ValueError("omer_zirh: atlas doldu")
            piks = _yuz_boya(malz, yuz, w, h, ayar, n * 10 + f_i)
            for j in range(h):
                for i in range(w):
                    atlas[y + j][x + i] = piks[j][i]
            # dosya kurali: uv_size yuzun piksel boyu (doku yuzu tam kaplar)
            uv[yuz] = {"uv": [x, y], "uv_size": [w, h]}
            x += w
            raf = max(raf, h)
        c = {"origin": o, "size": s, "uv": uv}
        if "rotation" in ayar:
            c["rotation"] = ayar["rotation"]
            c["pivot"] = ayar["pivot"]
        kemikler.setdefault(kem, []).append(c)
    pivot = {"head": [0, 24, 0], "body": [0, 24, 0], "rightArm": [-5, 22, 0], "leftArm": [5, 22, 0],
             "pelerin": [0, 24, 2.75]}
    ebeveyn = {"head": "body", "rightArm": "body", "leftArm": "body", "pelerin": "body"}
    bones = []
    for kem in ("body", "head", "rightArm", "leftArm", "pelerin"):
        b = {"name": kem, "pivot": pivot[kem], "cubes": kemikler.get(kem, [])}
        if kem in ebeveyn:
            b["parent"] = ebeveyn[kem]
        bones.append(b)
    geo = {"format_version": "1.12.0", "minecraft:geometry": [{
        "description": {"identifier": "geometry.%s_zirh" % AD, "texture_width": ATLAS, "texture_height": ATLAS,
                        "visible_bounds_width": 3, "visible_bounds_height": 3, "visible_bounds_offset": [0, 1.5, 0]},
        "bones": bones}]}
    return atlas, geo


def uret(klasor, skin=None):
    """(zirhli skin, parca geometrisi, parca dokusu) cizim klasorune."""
    os.makedirs(klasor, exist_ok=True)
    skin = skin or SKIN
    s = os.path.join(klasor, "%s_zirhli.png" % AD)
    g = os.path.join(klasor, "%s_zirh.geo.json" % AD)
    d = os.path.join(klasor, "%s_zirh.png" % AD)
    png_yaz(s, zirhli_skin(png_oku(skin)[2]))
    atlas, geo = atlas_ve_geometri()
    with open(g, "w", encoding="utf-8") as f:
        json.dump(geo, f, indent=1)
    png_yaz(d, atlas)
    return s, g, d


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    for y_ in uret(sys.argv[1]):
        print(y_)
