# -*- coding: utf-8 -*-
"""Insan okcu filmde: elde oyuncunun yayi (germe kareleriyle), kol durusu ve
normal okun rengi. Blender gerektirmez (blender_film cagirir).     2026-11-29

Part 2 plani (kullanici onayli, 2026-11-24): 3. sahnede "okcular creeper'lari
vuruyor" (sur askerleri). Aktorde "silah": "yay"; ok olayi iskeletinkiyle ayni
({"t", "aktor", "ok": hedef}); okun fizigi ok_film.py'de (oyuncu_atis_hizi).

KURAL UYDURULMADI. Java 26.3 istemci JAR'indan javap ile okundu
(REFERANS_MOJANG_KILAVUZ.md "Okcu"):
  kareler  items/bow.json: kullanirken use_duration * 0,05 (sn) < 0,65 bow_pulling_0,
           0,65..0,9 bow_pulling_1, >= 0,9 bow_pulling_2; kullanmazken bow
  model    ItemModelGenerator: dokunun her opak pikseli 1 px kalin (z 7,5..8,5)
  elde     PlayerModel.translateToHand (ince kolda x 0,5 ice) -> ItemInHandLayer:
           XP(-90), YP(180), oteleme (+-1, 2, -10)/16 -> ItemTransform.apply:
           oteleme (sol elde x ters; JSON / 16), donus rotationXYZ, olcek,
           (-0,5, -0,5, -0,5). bow.json thirdperson_righthand: donus
           (-80, 260, -40), oteleme (-1, -2, 2,5), olcek 0,9
  kol      HumanoidModel.poseRightArm: ITEM sag kol xRot * 0,5 - pi/10, yRot 0;
           BOW_AND_ARROW (germe) yaratik_film.yay_durusu
FILMIN KURALI: ITEM durusunda sag kol sabit -18 derece (yurumede salinimi
yariya inmiyor); yay dokulari MCprep'in (Mojang) ve kup yerleri o dokunun
alfasindan: ikisi de cizim aninda, depoya girmez. Normal okun bicimi buz okunun
(buz_ordu.ok_kupleri, oyunun ok olcusuyle), renkleri oyunun ok dokusundan olculdu.
"""
import math

AD = "yay"
KARE_ESIK = (0.65, 0.9)                    # items/bow.json range_dispatch
DOKULAR = ("bow", "bow_pulling_0", "bow_pulling_1", "bow_pulling_2")   # durum None, 0, 1, 2
GORUNUM = {"donus": (-80.0, 260.0, -40.0), "oteleme": (-1.0, -2.0, 2.5), "olcek": 0.9}
EL_OTELEME = (1.0, 2.0, -10.0)             # ItemInHandLayer (yetiskin, sag el)
ITEM_KOL_X = -math.degrees(math.pi / 10.0)  # ITEM: xRot * 0,5 - pi/10 (filmde xRot 0)
# entity/projectiles/arrow.png'den olculen renkler (buz okunun hucre adlariyla)
NORMAL_OK_RENK = {"sap": (180, 144, 90), "sap2": (180, 144, 90), "sap_k": (159, 132, 77),
                  "uc": (193, 193, 193), "uc2": (158, 158, 158),
                  "kanat": (226, 226, 226), "kanat2": (255, 255, 255)}


def okcu_mu(v):
    return v.get("silah") == AD


def kare(sn):
    """kullanim suresinden (sn) germe karesi 0, 1, 2"""
    if sn < KARE_ESIK[0]:
        return 0
    return 1 if sn < KARE_ESIK[1] else 2


def durum(t, olaylar, ad):
    """yayin o anki karesi: None (gerilmemis) ya da 0, 1, 2. Bırakista ok
    cikar, yay dinlenme karesine doner (kullanim biter)."""
    import ok_film
    for o in olaylar:
        if o.get("aktor") == ad and o.get("ok") is not None:
            bas = o["t"] - ok_film.GERME_SURE
            if bas <= t < o["t"]:
                return kare(t - bas)
    return None


def kol_durusu(t, olaylar, ad, bas=(0.0, 0.0)):
    """germede BOW_AND_ARROW (iskeletteki gibi bırakistan sonra 0,15 sn tutar),
    degilse ITEM (sag kol -18 derece). {kemik: [x, y, z]}"""
    import ok_film
    import yaratik_film
    if any(b <= t <= s for b, s in ok_film.nisan_araliklari(olaylar, ad)):
        return yaratik_film.yay_durusu(bas[0], bas[1])
    return {"rightArm": [ITEM_KOL_X, 0.0, 0.0]}


# ---------------------------------------------------------------- matris
def _carp(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def _otele(x, y, z):
    return [[1, 0, 0, x], [0, 1, 0, y], [0, 0, 1, z], [0, 0, 0, 1]]


def _olcek(s):
    return [[s, 0, 0, 0], [0, s, 0, 0], [0, 0, s, 0], [0, 0, 0, 1]]


def _don(eksen, derece):
    c, s = math.cos(math.radians(derece)), math.sin(math.radians(derece))
    if eksen == "x":
        return [[1, 0, 0, 0], [0, c, -s, 0], [0, s, c, 0], [0, 0, 0, 1]]
    if eksen == "y":
        return [[c, 0, s, 0], [0, 1, 0, 0], [-s, 0, c, 0], [0, 0, 0, 1]]
    return [[c, -s, 0, 0], [s, c, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]


def el_matrisi(ince=False, gorunum=None):
    """esya modeli (blok, 0..1) -> Java model uzayi (blok, y asagi), sag el,
    kol dinlenmede (donus yok). gorunum: modelin thirdperson_righthand'i
    (varsayilan yayinki; piglinin capasi handheld.json, piglin_film.py)"""
    gorunum = gorunum or GORUNUM
    px = -4.5 if ince else -5.0              # translateToHand: ince kolda x + 0,5
    py = 2.5 if ince else 2.0
    m = _otele(px / 16.0, py / 16.0, 0.0)
    for ad_ in (_don("x", -90.0), _don("y", 180.0), _otele(*[v / 16.0 for v in EL_OTELEME]),
                _otele(*[v / 16.0 for v in gorunum["oteleme"]]),
                _don("x", gorunum["donus"][0]), _don("y", gorunum["donus"][1]), _don("z", gorunum["donus"][2]),
                _olcek(gorunum["olcek"]), _otele(-0.5, -0.5, -0.5)):
        m = _carp(m, ad_)
    return m


def java_blender(p):
    """Java model uzayi (blok, y asagi) -> aktorun Blender uzayi: one +Y, sag +X,
    yukari +Z (B.ic + blender_nokta ile ayni: sag kol +X, govde 24 px)"""
    return (-p[0], -p[2], 1.5 - p[1])


def _uygula(m, p):
    return [sum(m[i][k] * (p[k] if k < 3 else 1.0) for k in range(4)) for i in range(3)]


# kubun yuzleri: (normal yonu, 4 kose; kose (x, y, z) 0/1)
_YUZ = (((0, 0, 1), ((0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1))),
        ((0, 0, -1), ((1, 0, 0), (0, 0, 0), (0, 1, 0), (1, 1, 0))),
        ((1, 0, 0), ((1, 0, 1), (1, 0, 0), (1, 1, 0), (1, 1, 1))),
        ((-1, 0, 0), ((0, 0, 0), (0, 0, 1), (0, 1, 1), (0, 1, 0))),
        ((0, 1, 0), ((0, 1, 1), (1, 1, 1), (1, 1, 0), (0, 1, 0))),
        ((0, -1, 0), ((0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1))))


def kupler(alfa, en=16, ince=False, gorunum=None):
    """alfa: satir satir (ustten) opaklik; her opak piksel 1 px kalin kup.
    -> [(4 kose Blender'da, 4 uv)]; her yuz kendi pikselinin rengini alir."""
    m = el_matrisi(ince, gorunum)
    out = []
    pay = 0.1 / en                           # uv pikselin icinde (komsu sizmasin)
    for v in range(len(alfa)):
        for u in range(en):
            if not alfa[v][u]:
                continue
            x0, y0, z0 = u / 16.0, (15 - v) / 16.0, 7.5 / 16.0
            u0, u1 = u / en + pay, (u + 1) / en - pay
            v0, v1 = 1.0 - (v + 1) / en + pay, 1.0 - v / en - pay
            uv = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
            for _n, koseler in _YUZ:
                pts = []
                for cx, cy, cz in koseler:
                    p = _uygula(m, (x0 + cx / 16.0, y0 + cy / 16.0, z0 + cz / 16.0))
                    pts.append(java_blender(p))
                out.append((pts, uv))
    return out


def normal_ok_paleti():
    """buz_ordu.ok_paleti ile ayni hucreler, normal okun renkleri, isimasiz"""
    import buz_ordu
    s = [[(0, 0, 0, 0)] * 16 for _ in range(16)]
    for ad_, _rgb, _e in buz_ordu.OK_RENK:
        x, y = buz_ordu.OK_HUCRE[ad_]
        s[y][x] = NORMAL_OK_RENK[ad_] + (255,)
    return s
