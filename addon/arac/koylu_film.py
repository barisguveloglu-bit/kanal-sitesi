# -*- coding: utf-8 -*-
"""Koylu filmde: koylu.py'nin modeli kemikli Bedrock geometrisine, dokusu
katmanlardan tek PNG'ye; yurume ve bas oyunun VillagerModel.setupAnim'i.
Blender gerektirmez (blender_film ve yaratik_film cagirir).       2026-11-29

Part 2 plani (kullanici onayli, 2026-11-24), 5. sahne: Pipos koyluleri
kurtariyor ("Evlere girin!"). Kullanici (2026-11-29): "7. madde ve 8. madde
hallet".

Senaryo: aktorde "yaratik": "koylu" ve istege bagli "tip" (biyom, varsayilan
plains), "meslek" (none), "seviye" (stone). Yurumesi ve kosusu "git" ile.

KURAL UYDURULMADI (REFERANS_MOJANG_KILAVUZ.md "Koylu filmde"):
  model    koylu.py (VillagerModel.createBodyModel, LayerDefinitions olcek 0,9375)
  yurume   VillagerModel.setupAnim: bas yRot = bakis, xRot = egim; bacaklar
           cos(yurume * 0,6662) * 1,4 * hiz * 0,5 (sol bacak + pi), yRot 0;
           kollar kavusmus, sabit. Mutsuz koylunun bas sallamasi filmde yok.
  boy      EntityTypes VILLAGER 0,6 x 1,95, goz 1,62
Film araci Bedrock'un "mirror"unu uygulamiyor ve olcekli kutunun kutu UV'si
yanlis alani secer: UV'ler yuz yuz, olceksiz kutudan (bedrock_onizleme.kutu_uv);
aynali kutuda dogu ve bati yer degistirir, her yuz yatayda cevrilir (Java'nin
ModelPart.Cube aynasi). Dokular $KOYLU_DOKU'dan (arac_kur.sh resmi JAR'dan
kurar), cizim aninda birlesir, DEPOYA GIRMEZ.
"""
import json
import math
import os
import struct
import zlib

import koylu

TUR = "koylu"
BOY = (0.6, 1.95, 1.62)                   # EntityTypes VILLAGER: en, boy, goz
VARSAYILAN = {"tip": "plains", "meslek": "none", "seviye": "stone"}
KEMIKLER = tuple(p[0] for p in koylu.PARCALAR)


def ayar(v):
    """aktor ayarindan {"tip", "meslek", "seviye"}; yanlis yazim HATA"""
    s = {k: v.get(k, d) for k, d in VARSAYILAN.items()}
    if s["tip"] not in koylu.TIPLER:
        raise ValueError("koylu: bilinmeyen tip %r (%s)" % (s["tip"], ", ".join(koylu.TIPLER)))
    if s["meslek"] not in koylu.MESLEKLER:
        raise ValueError("koylu: bilinmeyen meslek %r (%s)" % (s["meslek"], ", ".join(koylu.MESLEKLER)))
    if s["seviye"] not in koylu.SEVIYELER:
        raise ValueError("koylu: bilinmeyen seviye %r (%s)" % (s["seviye"], ", ".join(koylu.SEVIYELER)))
    return s


def _mutlak_pivot(ad):
    tablo = {q[0]: q for q in koylu.PARCALAR}
    x = y = z = 0.0
    while ad is not None:
        _, ebeveyn, p, _, _ = tablo[ad]
        x, y, z = x + p[0], y + p[1], z + p[2]
        ad = ebeveyn
    return (x, y, z)


def _yuz_uv(uv, boyut, ayna):
    """Olceksiz kutunun yuz UV'leri (u, v, w, h); aynada dogu-bati takas, w ters."""
    import bedrock_onizleme as B
    r = B.kutu_uv(uv[0], uv[1], boyut[0], boyut[1], boyut[2])
    if ayna:
        r["east"], r["west"] = r["west"], r["east"]
        r = {f: (u + w, v, -w, h) for f, (u, v, w, h) in r.items()}
    return {f: {"uv": [u, v], "uv_size": [w, h]} for f, (u, v, w, h) in r.items()}


def geo():
    """Bedrock geometrisi: Java x ayni, y = 24 - y, z ayni; sonra ayaklar
    etrafinda 0,9375 (koylu._mc ile ayni). Dinlenme donusu Java'yla ayni
    isaretle (film aracinin donus kurali: yaratik_film.yay_durusu)."""
    s = koylu.OLCEK
    kemikler = []
    for ad, ebeveyn, _p, xd, kutular in koylu.PARCALAR:
        px, py, pz = _mutlak_pivot(ad)
        b = {"name": ad, "pivot": [round(px * s, 5) + 0.0, round((24 - py) * s, 5) + 0.0, round(pz * s, 5) + 0.0]}
        if ebeveyn:
            b["parent"] = ebeveyn
        if xd:
            b["rotation"] = [round(math.degrees(xd), 5), 0.0, 0.0]
        b["cubes"] = []
        for (k, boyut, uv, sis, ayna) in kutular:
            o = [px + k[0], 24 - (py + k[1] + boyut[1]), pz + k[2]]
            c = {"origin": [round(v * s, 5) + 0.0 for v in o], "size": [round(v * s, 5) + 0.0 for v in boyut],
                 "uv": _yuz_uv(uv, boyut, ayna)}
            if sis:
                c["inflate"] = round(sis * s, 5)
            b["cubes"].append(c)
        kemikler.append(b)
    return {"format_version": "1.12.0", "minecraft:geometry": [{
        "description": {"identifier": "geometry.koylu", "texture_width": koylu.DOKU,
                        "texture_height": koylu.DOKU, "visible_bounds_width": 2,
                        "visible_bounds_height": 3, "visible_bounds_offset": [0, 1.5, 0]},
        "bones": kemikler}]}


def doku_klasoru():
    return os.environ.get("KOYLU_DOKU", "/opt/araclar/paketler/koylu")


def sapkalar(klasor=None):
    """{"type/x" | "profession/x": "full"|"partial"|"none"} (.mcmeta)"""
    klasor = klasor or doku_klasoru()
    out = {}
    for alt in ("type", "profession"):
        for f in os.listdir(os.path.join(klasor, alt)):
            if f.endswith(".png.mcmeta"):
                veri = json.load(open(os.path.join(klasor, alt, f), encoding="utf-8"))
                out[alt + "/" + f[:-len(".png.mcmeta")]] = veri.get("villager", {}).get("hat", "none")
    return out


def png_oku(yol):
    """(w, h, [[(r, g, b, a)]]) saf Python. Mojang'in koylu dokulari paletli
    (renk turu 3, 4 ve 8 bit; tRNS ile saydamlik) ve RGBA (6); RGB (2) da
    okunur. Taramali PNG HATA."""
    b = open(yol, "rb").read()
    if b[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("PNG degil: %s" % yol)
    i, idat, palet, saydam = 8, b"", [], b""
    w = h = derinlik = renk = 0
    while i < len(b):
        n = struct.unpack(">I", b[i:i + 4])[0]
        tur, veri = b[i + 4:i + 8], b[i + 8:i + 8 + n]
        if tur == b"IHDR":
            w, h, derinlik, renk, _, _, tarama = struct.unpack(">IIBBBBB", veri)
            if tarama or renk not in (2, 3, 6) or (renk != 3 and derinlik != 8) or derinlik not in (1, 2, 4, 8):
                raise ValueError("desteklenmeyen PNG (%d bit, renk %d, tarama %d): %s" % (derinlik, renk, tarama, yol))
        elif tur == b"PLTE":
            palet = [tuple(veri[k:k + 3]) for k in range(0, len(veri), 3)]
        elif tur == b"tRNS":
            saydam = veri
        elif tur == b"IDAT":
            idat += veri
        i += 12 + n
    kanal = {2: 3, 3: 1, 6: 4}[renk]
    bit = derinlik * kanal
    bpp = max(1, bit // 8)
    st = (w * bit + 7) // 8
    ham = zlib.decompress(idat)
    onceki, j, satirlar = bytearray(st), 0, []
    for _ in range(h):
        f = ham[j]
        j += 1
        r = bytearray(ham[j:j + st])
        j += st
        for x in range(st):
            a = r[x - bpp] if x >= bpp else 0
            u = onceki[x]
            c = onceki[x - bpp] if x >= bpp else 0
            if f == 1:
                r[x] = (r[x] + a) & 255
            elif f == 2:
                r[x] = (r[x] + u) & 255
            elif f == 3:
                r[x] = (r[x] + (a + u) // 2) & 255
            elif f == 4:
                p = a + u - c
                pa, pb, pc = abs(p - a), abs(p - u), abs(p - c)
                r[x] = (r[x] + (a if pa <= pb and pa <= pc else u if pb <= pc else c)) & 255
        if renk == 3:
            sat = []
            for x in range(w):
                bitler = x * derinlik
                k = (r[bitler // 8] >> (8 - derinlik - bitler % 8)) & ((1 << derinlik) - 1)
                sat.append(palet[k] + ((saydam[k] if k < len(saydam) else 255),))
        elif renk == 2:
            sat = [tuple(r[x * 3:x * 3 + 3]) + (255,) for x in range(w)]
        else:
            sat = [tuple(r[x * 4:x * 4 + 4]) for x in range(w)]
        satirlar.append(sat)
        onceki = r
    return w, h, satirlar


def doku(s, hedef_klasor, kaynak=None):
    """Katmanlari (koylu.katman_listesi, koylu.birlestir) tek PNG'ye; yolu.
    Ayni tip/meslek/seviye bir kez yazilir."""
    import buz_ordu
    kaynak = kaynak or doku_klasoru()
    os.makedirs(hedef_klasor, exist_ok=True)
    yol = os.path.join(hedef_klasor, "koylu_%s_%s_%s.png" % (s["tip"], s["meslek"], s["seviye"]))
    if os.path.isfile(yol):
        return yol
    katmanlar = []
    for goreli, gizli in koylu.katman_listesi(s["tip"], s["meslek"], s["seviye"], sapkalar(kaynak)):
        w, h, satirlar = png_oku(os.path.join(kaynak, goreli))
        if (w, h) != (koylu.DOKU, koylu.DOKU):
            raise ValueError("koylu dokusu %d x %d (64 x 64 bekleniyor): %s" % (w, h, goreli))
        katmanlar.append(([[tuple(c / 255.0 for c in p) for p in sat] for sat in satirlar], gizli))
    cikti = koylu.birlestir(katmanlar)
    buz_ordu.png_yaz(yol, [[tuple(int(round(c * 255)) for c in p) for p in sat] for sat in cikti])
    return yol


def varliklar(s, klasor):
    """yaratik_film.yaratik_varliklari bicimi: {"geo", "doku", "isik", "tislama"}"""
    os.makedirs(klasor, exist_ok=True)
    g = os.path.join(klasor, "koylu.geo.json")
    if not os.path.isfile(g):
        with open(g, "w", encoding="utf-8") as f:
            json.dump(geo(), f, indent=1)
    return {"geo": g, "doku": doku(s, klasor), "isik": None, "tislama": None}


def poz(konum, hiz, bas=(0.0, 0.0)):
    """VillagerModel.setupAnim -> {kemik: [x, y, z]} derece (Java isaretiyle,
    film araci boyle cevirir). konum, hiz: yurume sayaci (yaratik_film)."""
    f = konum * 0.6662
    return {"head": [bas[1], bas[0], 0.0],
            "right_leg": [math.degrees(math.cos(f) * 1.4 * hiz * 0.5), 0.0, 0.0],
            "left_leg": [math.degrees(math.cos(f + math.pi) * 1.4 * hiz * 0.5), 0.0, 0.0]}
