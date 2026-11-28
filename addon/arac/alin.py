# -*- coding: utf-8 -*-
"""Zisa'nin buyu isareti: alnindaki Tanrica sembolu ve percemi. Blender
gerektirmeyen hesap kismi; cizim blender_film.alin_kur.         2026-11-28

Kullanici (2026-11-28): "4. Maddeyi hallet" -- 4. madde: Zisa'nin alnindaki
koruma buyusu isareti ve dokuyla cizilen agzi (agiz zaten var: agiz.py,
Zisa'da 7. satir).

Kararlar (SERI_SEZON1.md "Buyu isareti", kullanici 2026-10-19):
  - Buyu yaptigini belirten tek sey alnindaki sembol; buyu yaparken parlar
    ("oraya bir tane sembol cizecegiz, o sembol buyu yaptiginda parlasin").
  - Sembol Tanrica: sirt sirta iki hilal ")(". Tablonun resmi hicbir yere
    girmiyor; bicim bizim cizimimiz. Renk mor.
  - Alin percemin altinda: sac HAFIFCE kalkar, dik yukari degil ("hafif
    ucmasi gerekiyor"). Percem dis katmanin 1-6. sutunu, alti ayri tel,
    mentese tacin hemen altinda; teller yanlara acilir (ortadakiler 26,
    sonrakiler 19 ve 11 derece; ilk taslak 32/24/14'tu, kullanici:
    "taslaktakinden birazcik daha az olsun"), ~21 derece one-yukari kalkar
    ve titrer. Alin 6x3 skin pikseli; sembol ayri katman, skin pikselinin 8
    kati cozunurlukte. Dinlenmede gorunum skinin aynisi.
  - Ender Armblades cagrilirken de parlar: percem kalkmaz, sembol sacin
    altinda kalir, isigi sacin arasindan sizar; teller sembolun renginde
    hafifce isir (ortadakiler en cok), percemle alin arasindaki kucuk bir
    isik yuze vurur.

Zisa'nin skini (kaynak_doku/aktor/zisa.png, okundu): sapka katmaninin on
yuzu (40, 8)'de; 0-1. satir siyah tac bandi, percem 1-6. sutunda 2-7.
satirlar (araliklar saydam); alin tabanda 3-4. satir, gozler 6. satirda.
Sapka 0,5 px sisik oldugu icin doku pikseli 1,125 px; mentese 2. satirin
ustu.

Senaryo:
  aktorde  "alin": true                (yalniz zisa.png)
  olay     {"t", "aktor": "z", "buyu": sn}                   koruma buyusu
           {"t", "aktor": "z", "buyu": sn, "percem": false}  Ender Armblades
"""
import math

import bedrock_onizleme as B

SKIN = "zisa.png"
SAPKA_ON = (40, 8)              # skinde sapka katmaninin on yuzu
KAFA_ON = (8, 8)                # skinde kafanin on yuzu
PERCEM_SUTUN = (1, 2, 3, 4, 5, 6)
PERCEM_SATIR = (2, 8)           # 2..7
ALIN_SUTUN = (1, 7)             # 1..6
ALIN_SATIR = (2, 5)             # 2..4 (alin 6 x 3)
SEMBOL_KAT = 8                  # skin pikselinin 8 kati
SEMBOL_ONDE = 0.03              # px: yuzun onunde (agiz 0,05; sapka 0,5)

ACILMA = (26.0, 19.0, 11.0)     # derece: ortadan disa
KALKMA = 21.0                   # derece: one-yukari
TITREME = (2.5, 2.0, 7.0)       # derece kalkma, derece acilma, Hz
GIRIS, CIKIS = 0.25, 0.35       # sn: kalkis/parlama girisi, inis/sonme
SIZMA_TEL = (1.0, 0.6, 0.3)     # Armblades: tellerin isimasi, ortadan disa

MOR = (0.62, 0.28, 1.0)         # Zisa'nin buyu rengi (isik)
SEMBOL_RENK = ((246, 196, 255), (150, 70, 230), (70, 20, 130))   # cekirdek, govde, kenar


def alinli_mi(v):
    """Aktor tanimi "alin" istiyor mu; yalniz Zisa'nin skininde (percem ve
    alin onun skininden olculdu)."""
    if not v.get("alin"):
        return False
    skin = str(v.get("skin", ""))
    if not skin.endswith(SKIN):
        raise ValueError("alin: yalniz %s (percem ve alin o skinden olculdu), %s degil" % (SKIN, skin))
    return True


# ---------------------------------------------------------------- geometri
def _on_yuz(kemik, tw=64, th=64):
    """Kemigin ilk kupunun on (en kucuk z) yuzu: (4 kose, 4 UV)."""
    tek = B.Model({"minecraft:geometry": [{"description": {"texture_width": tw, "texture_height": th},
                   "bones": [dict(kemik, parent=None, rotation=[0, 0, 0])]}]})
    yuzler = [(pts, u) for pts, u in B.kupler(tek) if len({round(p[2], 9) for p in pts}) == 1]
    return min(yuzler, key=lambda pu: pu[0][0][2])


def _uv_den_nokta(yuz, u, v):
    """Yuzun UV'si (u, v) olan noktasi: yuz eksen hizali, UV dogrusal
    (araç aynalarsa koseler zaten aynali gelir)."""
    pts, uv = yuz
    u0, u1 = min(c[0] for c in uv), max(c[0] for c in uv)
    v0, v1 = min(c[1] for c in uv), max(c[1] for c in uv)
    # u yonu: uv koselerinden hangisi u0'da
    i_u0 = [i for i, c in enumerate(uv) if abs(c[0] - u0) < 1e-12]
    i_u1 = [i for i, c in enumerate(uv) if abs(c[0] - u1) < 1e-12]
    i_v0 = [i for i, c in enumerate(uv) if abs(c[1] - v0) < 1e-12]
    i_v1 = [i for i, c in enumerate(uv) if abs(c[1] - v1) < 1e-12]
    x_u0 = pts[i_u0[0]][0]
    x_u1 = pts[i_u1[0]][0]
    y_v0 = pts[i_v0[0]][1]
    y_v1 = pts[i_v1[0]][1]
    z = pts[0][2]
    x = x_u0 + (x_u1 - x_u0) * (u - u0) / (u1 - u0)
    y = y_v0 + (y_v1 - y_v0) * (v - v0) / (v1 - v0)
    return (x, y, z)


def doku_dortgeni(yuz, x0, y0, x1, y1, tw=64, th=64):
    """Skin piksel dikdortgeni (x0, y0)-(x1, y1) yuzde nerede: 4 kose
    (sol-ust, sag-ust, sag-alt, sol-alt -- doku yonunde) ve UV'leri."""
    kose_doku = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    pts, uvs = [], []
    for (tx, ty) in kose_doku:
        u, v = tx / tw, 1.0 - ty / th
        pts.append(_uv_den_nokta(yuz, u, v))
        uvs.append((u, v))
    return pts, uvs


def teller(sapka):
    """Percemin alti teli, dinlenme konumunda (model px):
    [{"sutun", "koseler", "uv", "mentese", "dis": -1|+1, "sira": 0|1|2}]
    sira: ortadan uzaklik (0 en icteki cift)."""
    yuz = _on_yuz(sapka)
    out = []
    for c in PERCEM_SUTUN:
        x0, y0 = SAPKA_ON[0] + c, SAPKA_ON[1] + PERCEM_SATIR[0]
        pts, uvs = doku_dortgeni(yuz, x0, y0, x0 + 1, SAPKA_ON[1] + PERCEM_SATIR[1])
        ust = [p for p in pts if abs(p[1] - max(q[1] for q in pts)) < 1e-9]
        mentese = (sum(p[0] for p in ust) / len(ust), ust[0][1], ust[0][2])
        out.append({"sutun": c, "koseler": pts, "uv": uvs, "mentese": mentese,
                    "dis": -1 if mentese[0] < 0 else 1})
    for t in out:
        t["sira"] = sorted({round(abs(q["mentese"][0]), 6) for q in out}).index(round(abs(t["mentese"][0]), 6))
    return out


def sapkadan_silinecek():
    """Govdenin skin kopyasinda saydam yapilacak pikseller (teller ayri
    nesne; silinmezse iki kez cizilir)."""
    return [(SAPKA_ON[0] + c, SAPKA_ON[1] + r) for c in PERCEM_SUTUN for r in range(*PERCEM_SATIR)]


def sembol_dortgeni(kafa):
    """Alnin 6x3 pikseli, yuzun SEMBOL_ONDE px onunde: (koseler, uv-kosesiz)."""
    yuz = _on_yuz(kafa)
    x0, y0 = KAFA_ON[0] + ALIN_SUTUN[0], KAFA_ON[1] + ALIN_SATIR[0]
    pts, _ = doku_dortgeni(yuz, x0, y0, KAFA_ON[0] + ALIN_SUTUN[1], KAFA_ON[1] + ALIN_SATIR[1])
    return [(p[0], p[1], p[2] - SEMBOL_ONDE) for p in pts]


# ---------------------------------------------------------------- sembol
def sembol_deseni():
    """Tanrica: sirt sirta iki hilal ")(", 48 x 24 (alin 6 x 3 piksel x 8).
    Hilal = buyuk dairenin icinde, kaydirilmis ikinci dairenin disinda.
    -> satirlar (yukaridan asagi) [[(r, g, b, a)]]"""
    G, Y = (ALIN_SUTUN[1] - ALIN_SUTUN[0]) * SEMBOL_KAT, (ALIN_SATIR[1] - ALIN_SATIR[0]) * SEMBOL_KAT
    R, kay, bosluk = 10.5, 5.5, 1.5
    cy = Y / 2.0
    cx_sol = G / 2.0 - bosluk - R              # ")": sirti ortaya bakar
    cx_sag = G / 2.0 + bosluk + R              # "(": sirti ortaya bakar

    def icinde(x, y):
        px, py = x + 0.5, y + 0.5
        sol = math.hypot(px - cx_sol, py - cy) <= R and math.hypot(px - (cx_sol - kay), py - cy) > R
        sag = math.hypot(px - cx_sag, py - cy) <= R and math.hypot(px - (cx_sag + kay), py - cy) > R
        return sol or sag
    dolu = [[icinde(x, y) for x in range(G)] for y in range(Y)]
    out = []
    for y in range(Y):
        sat = []
        for x in range(G):
            if not dolu[y][x]:
                sat.append((0, 0, 0, 0))
                continue
            komsu = [dolu[yy][xx] if 0 <= xx < G and 0 <= yy < Y else False
                     for xx, yy in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))]
            ic = [dolu[yy][xx] if 0 <= xx < G and 0 <= yy < Y else False
                  for xx in range(x - 1, x + 2) for yy in range(y - 1, y + 2)]
            if not all(komsu):
                renk = SEMBOL_RENK[2]
            elif all(ic):
                renk = SEMBOL_RENK[0]
            else:
                renk = SEMBOL_RENK[1]
            sat.append(renk + (255,))
        out.append(sat)
    return out


# ---------------------------------------------------------------- zaman
def _yumusak(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3.0 - 2.0 * u)


def buyuler(olaylar, ad):
    """[(t0, t1, percem)] aktorun buyu araliklari."""
    out = []
    for o in olaylar:
        if o.get("aktor") == ad and o.get("buyu") is not None:
            sure = float(o["buyu"])
            if sure <= 0:
                raise ValueError("buyu: sure 0'dan buyuk olmali (t=%s)" % o.get("t"))
            out.append((float(o["t"]), float(o["t"]) + sure, bool(o.get("percem", True))))
    return sorted(out)


def zarf(t0, t1, t):
    """0..1: GIRIS'te yukselir, t1'e kadar 1, CIKIS'ta iner."""
    if t < t0 or t > t1 + CIKIS:
        return 0.0
    if t <= t1:
        return _yumusak((t - t0) / GIRIS)
    return 1.0 - _yumusak((t - t1) / CIKIS)


def durum(olaylar, ad, t):
    """t aninda (parlama, kalkma, sizma) 0..1: parlama sembolun, kalkma
    percemin (yalniz koruma buyusu), sizma tellerin isimasi (Armblades)."""
    parlama = kalkma = sizma = 0.0
    for t0, t1, percem in buyuler(olaylar, ad):
        z = zarf(t0, t1, t)
        parlama = max(parlama, z)
        if percem:
            kalkma = max(kalkma, z)
        else:
            sizma = max(sizma, z)
    return parlama, kalkma, sizma


def tel_acisi(tel, kalkma, t):
    """(kalkma derecesi, acilma derecesi) -- acilma isareti: disa (+ dis yonde).
    Kalkarken titrer (tel basina ayri evre)."""
    if kalkma <= 0.0:
        return 0.0, 0.0
    evre = tel["sutun"] * 1.7
    tk, ta, hz = TITREME
    tit_k = tk * math.sin(2 * math.pi * hz * t + evre)
    tit_a = ta * math.sin(2 * math.pi * hz * 1.13 * t + evre * 0.6)
    return (kalkma * (KALKMA + tit_k), kalkma * (ACILMA[tel["sira"]] + tit_a))


def tel_noktasi(tel, p, kalkma_d, acilma_d):
    """Dinlenme noktasi p'nin tel donunce yeri (model px): mentese etrafinda
    once one-yukari (x ekseni), sonra yana (z ekseni, disa). Blender'da ayni
    donus: rotation_euler (kalkma, -acilma * dis, 0), XYZ sirasi (blender_film
    model (x, y, z) -> Blender (x, -z, y))."""
    m = tel["mentese"]
    x, y, z = p[0] - m[0], p[1] - m[1], p[2] - m[2]
    k = math.radians(kalkma_d)
    # one-yukari: alt uc (-y) one (-z: yuz -z'de) ve yukari gider
    y, z = y * math.cos(k) - z * math.sin(k), y * math.sin(k) + z * math.cos(k)
    a = math.radians(acilma_d) * tel["dis"]
    # yana: alt uc disa (dis yonunde x'e) gider
    x, y = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
    return (x + m[0], y + m[1], z + m[2])
