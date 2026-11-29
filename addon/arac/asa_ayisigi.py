# -*- coding: utf-8 -*-
"""Ice-man'in Ay Isigi Asasi filmde: oyundaki esyanin cizimi, sapi dik.
Blender gerektirmez (yaratik_film.silah_varliklari cagirir).   2026-11-29

Kullanici (2026-11-29): "Herseyi onayliyorum ve devam et" -- 5. madde:
"Ice-man'in elinde Ay Isigi Asasi ve firtinayi koyulastiran hareketi".
SERI_SEZON1.md: silahi Ay Isigi Asasi (pa:kns_asa_ayisigi, Konsey esyasi):
lacivert govde, pence bicimli bas, icinde buz mavisi kure; kullanicinin
gonderdigi gorselle model karsilastirilip eslestirildi.

BICIM UYDURULMADI: oyundaki esyanin 32 x 32 cizimi
(Simsek_Kol_Kaynak/textures/entity/kns_asa_ayisigi.png) piksel piksel
alinir; her opak piksel oyundaki gibi 1 x 1 x 2 px kup. Oyunda cizim
kolun yaninda CAPRAZ duruyor (vanilya esya gibi); filmde asa dik tutulsun
diye kupler cizimin duzleminde dondurulur. Donus acisi ve sap ekseni
cizimin kendisinden OLCULUR (basin altindaki piksellerin ana ekseni),
elle yazilmaz. Olcu oyundakiyle ayni (1 piksel = 1 px): asa ~45 px.

Film silahlarinin duzeni (karanlik_tirpan.geo.json gibi): kok kemik
rightItem (pivot [-6, 13.3, 0.5] = el), sap z ekseni boyunca x = -6,
y = 13.3 dogrusunda; bas -Z ucunda. Cizimin duzlemi y-z (kalinlik x'te,
-7..-5). El sapin neresinde: film_poz.asa_tutus (poza gore).

ISIMA: buz mavisi pikseller (kure ve pencenin parlak uclari) kendi
renginde isir, lacivert govde isimaz (Hilal Ay ve buz ordusu gibi).
"""
import json
import math
import os
import struct
import sys
import zlib

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOKU = os.path.join(KOK, "Simsek_Kol_Kaynak", "textures", "entity", "kns_asa_ayisigi.png")
OYUN_GEO = os.path.join(KOK, "Simsek_Kol_Kaynak", "models", "entity", "kns_asa_ayisigi.geo.json")
AD = "ay_isigi_asasi"
KEMIK = "asa"
EL = (-6.0, 13.3, 0.5)          # rightItem pivotu (film silahlari)
KALINLIK = (-7.0, 2.0)          # x baslangici ve kalinlik (oyundaki kupler 2 px)
BAS_SATIR = 14                  # bu satirdan asagisi sap (basin altindaki pikseller)
# isima: buz mavisi (yesil ve mavi kanal yuksek, kirmizi dusuk). Lacivert
# govde (mavi < 150) ve gri pencenin metali (r = g = b) isimaz.
ISIMA_YESIL, ISIMA_MAVI = 150, 190
# Firtinayi koyulastirirken kure parlar (FILMIN KURALI, oyunda yok):
# {"t", "aktor": "i", "asa_parla": sn}. Isima gucu yaratik_film.ISIK_GUC x
# (1 + PARLA_KAT x zarf), kurede buz mavisi nokta isik ISIK_W x zarf.
PARLA_GIRIS, PARLA_CIKIS = 0.35, 0.6     # sn
PARLA_KAT = 3.0
ISIK_W = 40.0
ISIK_RENK = (0.55, 0.88, 1.0)


def png_oku(yol):
    """(w, h, [[(r, g, b, a)]]) -- saf Python (Blender'in Python'unda PIL yok).
    Yalniz 8 bit RGBA, taramasiz (oyundaki doku boyle; baskasinda HATA)."""
    b = open(yol, "rb").read()
    if b[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("PNG degil: %s" % yol)
    i, idat, w, h = 8, b"", 0, 0
    while i < len(b):
        n = struct.unpack(">I", b[i:i + 4])[0]
        tur, veri = b[i + 4:i + 8], b[i + 8:i + 8 + n]
        if tur == b"IHDR":
            w, h, derinlik, renk, _, _, tarama = struct.unpack(">IIBBBBB", veri)
            if (derinlik, renk, tarama) != (8, 6, 0):
                raise ValueError("desteklenmeyen PNG (%d bit, renk %d, tarama %d): %s"
                                 % (derinlik, renk, tarama, yol))
        elif tur == b"IDAT":
            idat += veri
        i += 12 + n
    ham, bpp = zlib.decompress(idat), 4
    st, onceki, j, satirlar = w * bpp, bytearray(w * bpp), 0, []
    for _ in range(h):
        f = ham[j]
        j += 1
        s = bytearray(ham[j:j + st])
        j += st
        for x in range(st):
            a = s[x - bpp] if x >= bpp else 0
            u = onceki[x]
            c = onceki[x - bpp] if x >= bpp else 0
            if f == 1:
                s[x] = (s[x] + a) & 255
            elif f == 2:
                s[x] = (s[x] + u) & 255
            elif f == 3:
                s[x] = (s[x] + (a + u) // 2) & 255
            elif f == 4:
                p = a + u - c
                pa, pb, pc = abs(p - a), abs(p - u), abs(p - c)
                s[x] = (s[x] + (a if pa <= pb and pa <= pc else u if pb <= pc else c)) & 255
        satirlar.append([tuple(s[k * 4:k * 4 + 4]) for k in range(w)])
        onceki = s
    return w, h, satirlar


def pikseller(satirlar=None):
    """[(sutun, satir, (r, g, b, a))] opak pikseller."""
    if satirlar is None:
        satirlar = png_oku(DOKU)[2]
    return [(c, r, p) for r, sat in enumerate(satirlar) for c, p in enumerate(sat) if p[3] > 0]


def sap_ekseni(px):
    """Basin altindaki piksellerin ana ekseni: (merkez (c, r), birim yon
    (bastan dibe), aci derece). Piksel merkezleri c + 0.5, r + 0.5."""
    s = [(c + 0.5, r + 0.5) for c, r, _ in px if r >= BAS_SATIR]
    n = float(len(s))
    mc, mr = sum(p[0] for p in s) / n, sum(p[1] for p in s) / n
    scc = sum((p[0] - mc) ** 2 for p in s) / n
    srr = sum((p[1] - mr) ** 2 for p in s) / n
    scr = sum((p[0] - mc) * (p[1] - mr) for p in s) / n
    aci = 0.5 * math.atan2(2 * scr, scc - srr)            # ana eksen (c ekseninden)
    d = (math.cos(aci), math.sin(aci))
    if d[0] + d[1] < 0:                                     # bastan (sol ust) dibe (sag alt)
        d = (-d[0], -d[1])
    return (mc, mr), d, math.degrees(math.atan2(d[1], d[0]))


def olculer(px=None):
    """Sap ekseni boyunca uclar: {"merkez", "yon", "aci", "bas", "dip"}; bas
    ve dip eksen uzerindeki izdusumun en kucugu/buyugu (piksel koseleri)."""
    px = px if px is not None else pikseller()
    m, d, aci = sap_ekseni(px)
    s = [((c + dc) - m[0]) * d[0] + ((r + dr) - m[1]) * d[1] for c, r, _ in px for dc in (0, 1) for dr in (0, 1)]
    return {"merkez": m, "yon": d, "aci": aci, "bas": min(s), "dip": max(s)}


def isiyor_mu(p):
    r, g, b, a = p
    return a > 0 and g >= ISIMA_YESIL and b >= ISIMA_MAVI and r < g


def donus(o):
    """Cizimin duzleminde (y-z) sap yonunu +z'ye ceviren x donusu (derece).
    Yerelde sap yonu (z, y) = (d_c, -d_r). Isaret bedrock_onizleme'nin
    kuralina gore (test/asa_ayisigi.mjs olcuyor)."""
    d = o["yon"]
    return -math.degrees(math.atan2(-d[1], d[0]))


def _kupler(px, o):
    """Cizim yerelde eksene hizali: piksel (c, r) -> z = EL.z + (c - merkez.c),
    y = EL.y - (r - merkez.r), kalinlik x'te."""
    (mc, mr) = o["merkez"]
    x0, kal = KALINLIK
    out = []
    for c, r, _ in px:
        yuz = {k: {"uv": [c, r], "uv_size": [1, 1]} for k in ("north", "south", "east", "west", "up", "down")}
        out.append({"origin": [x0, round(EL[1] - (r + 1 - mr), 4), round(EL[2] + (c - mc), 4)],
                    "size": [kal, 1, 1], "uv": yuz})
    return out


def geometri(px=None):
    """Film geometrisi. DONUS KUPLERDE (her kupun pivotu el): film araci
    silahin kendi kemiginin donusunu sifirliyor (blender_film.kemik_kupleri),
    kup donusunu uyguluyor (bedrock_onizleme.kupler)."""
    px = px if px is not None else pikseller()
    o = olculer(px)
    don = round(donus(o), 3)
    kupler = [dict(k, pivot=list(EL), rotation=[don, 0, 0]) for k in _kupler(px, o)]
    return {"format_version": "1.12.0", "minecraft:geometry": [{
        "description": {"identifier": "geometry.%s_film" % AD, "texture_width": 32, "texture_height": 32,
                        "visible_bounds_width": 4, "visible_bounds_height": 4,
                        "visible_bounds_offset": [0, 1.5, 0]},
        "bones": [{"name": "rightItem", "pivot": list(EL)},
                  {"name": KEMIK, "parent": "rightItem", "pivot": list(EL), "cubes": kupler}]}]}


def _dondur(px, o):
    """Yerel (donmemis) dosya noktasini donmus ic uzaya ceviren islev: x
    donusu kemikte olan gecici bir modelle (bedrock_onizleme'nin kendi
    kurali; kup donusuyle ayni -- test olcuyor)."""
    import bedrock_onizleme as B
    don = round(donus(o), 3)
    g = {"minecraft:geometry": [{"description": {"texture_width": 32, "texture_height": 32},
                                 "bones": [{"name": KEMIK, "pivot": list(EL), "rotation": [don, 0, 0]}]}]}
    m = B.Model(g)
    return lambda p: m.nokta(KEMIK, B.ic(p))


def sap_noktalari(px=None):
    """Donmus asada (dosya koordinati) sap ekseninin bas ve dip uclari ve
    cizim duzleminde eksenden 6 px yana bir nokta -- tutus cozucusu
    (film_poz.asa_tutus) icin. Bas -Z, dip +Z ucunda, eksen x = -6, y = 13.3."""
    px = px if px is not None else pikseller()
    o = olculer(px)
    (mc, mr), d = o["merkez"], o["yon"]
    don = _dondur(px, o)

    def nokta(s, yan=0.0):
        # eksen uzerinde s, eksene dik yan (cizim duzleminde) -> yerel -> donmus
        c = mc + d[0] * s - d[1] * yan
        r = mr + d[1] * s + d[0] * yan
        q = don([EL[0], EL[1] - (r - mr), EL[2] + (c - mc)])
        return [round(-q[0], 4), round(q[1], 4), round(q[2], 4)]
    return {"bas": nokta(o["bas"]), "dip": nokta(o["dip"]), "yan": nokta(o["bas"], 6.0),
            "uzunluk": round(o["dip"] - o["bas"], 3)}


def koseler(px=None):
    """Butun kuplerin koseleri, donmus, ic uzayda (zemin olcumu)."""
    px = px if px is not None else pikseller()
    o = olculer(px)
    don = _dondur(px, o)
    out = []
    for k in _kupler(px, o):
        a, z = k["origin"], k["size"]
        for i in (0, 1):
            for j in (0, 1):
                for l in (0, 1):
                    out.append(don([a[0] + z[0] * i, a[1] + z[1] * j, a[2] + z[2] * l]))
    return out


def kure_pikselleri(px=None):
    """Kure: 3 x 3 komsulugunda en az 4 isiyan pikseli olan isiyan pikseller
    (pencenin tek tuk parlak uclari ve saptaki isaretler kureye girmez)."""
    px = px if px is not None else pikseller()
    isi = {(c, r) for c, r, p in px if isiyor_mu(p)}
    return sorted((c, r) for c, r in isi
                  if sum((c + i, r + j) in isi for i in (-1, 0, 1) for j in (-1, 0, 1)) >= 4)


def kure_merkezi(px=None):
    """Kurenin merkezi, donmus asada dosya koordinati (isik buraya)."""
    px = px if px is not None else pikseller()
    o = olculer(px)
    (mc, mr) = o["merkez"]
    k = kure_pikselleri(px)
    c = sum(p[0] + 0.5 for p in k) / len(k)
    r = sum(p[1] + 0.5 for p in k) / len(k)
    q = _dondur(px, o)([KALINLIK[0] + KALINLIK[1] / 2.0, EL[1] - (r - mr), EL[2] + (c - mc)])
    return [round(-q[0], 4), round(q[1], 4), round(q[2], 4)]


def parlamalar(olaylar, ad):
    """[(t0, t1)] aktorun 'asa_parla' araliklari; sure 0 ya da eksi HATA."""
    out = []
    for o in olaylar:
        if o.get("aktor") == ad and o.get("asa_parla") is not None:
            sure = float(o["asa_parla"])
            if sure <= 0:
                raise ValueError("asa_parla: sure 0'dan buyuk olmali (t=%s)" % o.get("t"))
            out.append((float(o["t"]), float(o["t"]) + sure))
    return sorted(out)


def _yumusak(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3.0 - 2.0 * u)


def parlama(olaylar, ad, t):
    """0..1: PARLA_GIRIS'te yukselir, araligin sonuna dek 1, PARLA_CIKIS'ta iner."""
    en = 0.0
    for t0, t1 in parlamalar(olaylar, ad):
        if t0 <= t <= t1:
            en = max(en, _yumusak((t - t0) / PARLA_GIRIS))
        elif t1 < t <= t1 + PARLA_CIKIS:
            en = max(en, 1.0 - _yumusak((t - t1) / PARLA_CIKIS))
    return en


def isima(satirlar=None):
    """Isima haritasi: buz mavisi pikseller kendi renginde, oburleri siyah."""
    if satirlar is None:
        satirlar = png_oku(DOKU)[2]
    return [[(p[0], p[1], p[2], 255) if isiyor_mu(p) else (0, 0, 0, 255) for p in sat] for sat in satirlar]


def png_yaz(yol, satirlar):
    h, w = len(satirlar), len(satirlar[0])
    ham = b"".join(b"\x00" + bytes(v for p in sat for v in p) for sat in satirlar)

    def parca(tur, veri):
        return struct.pack(">I", len(veri)) + tur + veri + struct.pack(">I", zlib.crc32(tur + veri) & 0xffffffff)
    with open(yol, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + parca(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0))
                + parca(b"IDAT", zlib.compress(ham, 9)) + parca(b"IEND", b""))


def uret(klasor):
    """(geo, doku, isima) cizim klasorune; doku oyundakinin bire bir kopyasi."""
    os.makedirs(klasor, exist_ok=True)
    w, h, sat = png_oku(DOKU)
    geo = os.path.join(klasor, AD + ".geo.json")
    png = os.path.join(klasor, AD + ".png")
    isik_png = os.path.join(klasor, AD + "_isik.png")
    with open(geo, "w", encoding="utf-8") as f:
        json.dump(geometri(pikseller(sat)), f, indent=1)
    with open(DOKU, "rb") as f, open(png, "wb") as g:
        g.write(f.read())
    png_yaz(isik_png, isima(sat))
    return geo, png, isik_png


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    for y in uret(sys.argv[1]):
        print(y)
