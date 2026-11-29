# -*- coding: utf-8 -*-
"""Kar ortusu: firtinada zemin karli. Blender gerektirmez; blender_film.mekan_kur
cizime ekler.                                                    2026-11-29

Kullanici (2026-11-29): "karlarin yagmasina ragmen yerlerin hala dumduz
oldugunu fark ettin mi, bunu ayarlamamiz lazim" (3. maddenin acik birakilan
maddesi: "kar yerde birikmiyor").

KURAL UYDURULMADI. Java 26.3 istemci JAR'indan javap ile okundu
(REFERANS_MOJANG_KILAVUZ.md "Kar ortusu"):
  SnowLayerBlock  SHAPES[i] = Block.column(16, 0, i * 2): katman basina 2 px.
                  Gorunus SHAPES[katman], carpisma SHAPES[katman - 1]: tek
                  katman ayagi tutmaz (aktorun zemini degismez).
                  canSurvive: alttaki blok CANNOT_SUPPORT_SNOW_LAYER (buz,
                  sikistirilmis buz, bariyer) ise HAYIR; SUPPORT_OVERRIDE_SNOW_LAYER
                  (bal blogu, ruh kumu, camur) ise EVET; yoksa alttakinin
                  carpisma bicimi ustte TAM yuz (isFaceFull UP) -- basamak, yarim
                  basamak, cit, cam bolme, fener tutmaz; yaprak tutar.
  Biome.shouldSnow  yer bos (hava) ve blok isigi < 10 ve canSurvive.
  ServerLevel.tickPrecipitation  MOTION_BLOCKING yukseklik haritasinin ustune
                  (cicek, ot, mesale carpismasiz: hareketi engellemez, ama
                  bulundugu goz bos olmadigi icin oraya kar yagmaz);
                  katman en cok min(max_snow_accumulation_height, 8).
  GameRules       max_snow_accumulation_height varsayilan 1 (0..8).
  SnowyBlock      ustunde SNOW etiketli blok (kar katmani, kar blogu, toz
                  kar) olan cimen SNOWY: yan yuzu grass_block_snow.
  Blocks          fener isigi 15, duvar mesalesi 14 (yalniz bu ikisi
                  dogrulandi; hanedanda baska isik blogu yok).
FILMIN KURALI (kullanici, 2026-11-29, secenekli soruda "Yollar, Catilar"):
oyunda kar tutmayan merdivenli catilara, alt yarim basamaklara ve toprak
yollara da kar: blogun kendi ust yuzlerinden ustu acik kalan parcalarina
2 px (basamakta ust basamaga da alt basamaga da). Fenerlerin cevresi
oyundaki gibi karsiz kalir. Isik yayilimi blok blok (opak tam kupten gecmez, her adimda
1 azalir); oyunun isik motoru (LightEngine) okunmadi, yapragin ve suyun
isigi fazladan kismasi yok. Ova duzlemi (ufuk) karin ortalama rengi.

Senaryo: "kar_ortusu": {"katman": 1}
  Yalniz 1 (oyunun varsayilani): kar film aracinda zemin sayilmiyor (aktorun
  ayagi karin icinde, oyunda da tek katman ayagi tutmuyor); 2+ katman
  ayagi kaldirirdi, o yazilmadi.
"""
import math

KATMAN_PX = 2.0                          # Block.column(16, 0, i * 2)
DESTEKLEMEZ = ("ice", "packed_ice", "barrier")                 # CANNOT_SUPPORT_SNOW_LAYER
HER_ZAMAN = ("honey_block", "soul_sand", "mud")                # SUPPORT_OVERRIDE_SNOW_LAYER
ISIK_SINIRI = 10                         # Biome.shouldSnow: blok isigi < 10
ISIK = {"lantern": 15, "wall_torch": 14}  # Blocks (dogrulanan)
# MOTION_BLOCKING olmayan (carpismasiz) bicimler: ustlerinde kar yok, bulundugu
# goz bos olmadigi icin oraya da yagmaz
CARPISMASIZ = ("carpraz", "sarmasik", "mesale", "gecit")
# filmde oyuna ragmen karlanan bicimler (kullanici: "Yollar, Catilar")
FILM_KARLANAN = ("basamak", "yarim", "yol")
IZGARA = 4               # acik ust yuz arastirmasinin blok ici izgarasi (basamak kenarlari 1/2'de)
# karin ortalama rengi: MCprep snow.png ortalamasi sRGB (249, 254, 254) -> dogrusal
KAR_RENK = (0.947, 0.993, 0.993)


def ayar(senaryo):
    """-> katman ya da None (ortu yok). Yanlis yazim HATA."""
    k = senaryo.get("kar_ortusu")
    if k is None:
        return None
    if not isinstance(k, dict):
        raise ValueError("kar_ortusu: {\"katman\": 1} olmali (%r)" % (k,))
    n = k.get("katman", 1)
    if isinstance(n, bool) or n != 1:
        raise ValueError("kar_ortusu: katman yalniz 1 (oyunun varsayilani; kar zemin sayilmiyor) (%r)" % (n,))
    return 1


def _ust_tam(t, s):
    """Blogun carpisma bicimi ustte tam yuz mu (4 x 4 orneklem)."""
    import blok_kur
    kutu = [k for k in blok_kur.kutular(t, s) if k[4] >= 1.0 - 1e-9]
    for i in range(4):
        for j in range(4):
            x, z = (i + 0.5) / 4.0, (j + 0.5) / 4.0
            if not any(k[0] - 1e-9 <= x <= k[3] + 1e-9 and k[2] - 1e-9 <= z <= k[5] + 1e-9 for k in kutu):
                return False
    return True


def kar_tutar_mi(q):
    """Kar katmani bu blogun ustunde durabilir mi (SnowLayerBlock.canSurvive)."""
    import blok_kur
    t = q["t"]
    if blok_kur.sekil(t) == "su" or t in ("lava", "flowing_lava"):
        return False             # akiskanin carpisma bicimi bos: ustte tam yuz yok
    if t in DESTEKLEMEZ:
        return False
    if t in HER_ZAMAN:
        return True
    return _ust_tam(t, q.get("s", {}))


def acik_ustler(t, s):
    """Blogun kutularinin ust yuzlerinden ustu acik kalan parcalar:
    [(x0, z0, x1, z1, y)] blok icinde. Basamakta ust basamak (y 1) ve alt
    basamagin acik yarisi (y 0,5); yol 15/16; alt yarim basamak 0,5."""
    import blok_kur
    kut = blok_kur.kutular(t, s)
    n = IZGARA
    out = []
    for i, b in enumerate(kut):
        y = b[4]
        acik = set()
        for gi in range(n):
            for gj in range(n):
                cx, cz = (gi + 0.5) / n, (gj + 0.5) / n
                if not (b[0] - 1e-9 <= cx <= b[3] + 1e-9 and b[2] - 1e-9 <= cz <= b[5] + 1e-9):
                    continue
                if not any(o[1] <= y + 1e-6 < o[4] and o[0] - 1e-9 <= cx <= o[3] + 1e-9 and o[2] - 1e-9 <= cz <= o[5] + 1e-9
                           for j, o in enumerate(kut) if j != i):
                    acik.add((gi, gj))
        # dikdortgenlere birlestir: once z boyunca seritler, sonra ayni seritler x boyunca
        serit = {}
        for gi in range(n):
            gj = 0
            while gj < n:
                if (gi, gj) in acik:
                    bas = gj
                    while gj + 1 < n and (gi, gj + 1) in acik:
                        gj += 1
                    serit.setdefault((bas, gj), []).append(gi)
                gj += 1
        for (g0, g1), xs in serit.items():
            xs.sort()
            a = xs[0]
            for k in range(1, len(xs) + 1):
                if k == len(xs) or xs[k] != xs[k - 1] + 1:
                    out.append((a / n, g0 / n, (xs[k - 1] + 1) / n, (g1 + 1) / n, y))
                    if k < len(xs):
                        a = xs[k]
    return out


def isik_haritasi(harita):
    """{goz: blok isigi} isik bloklarindan blok blok yayilarak (her adim -1,
    opak tam kupten gecmez). Yalniz isigi > 0 olan gozler."""
    import blok_kur
    opak = {}

    def opak_mi(p):
        if p not in opak:
            q = harita.get(p)
            opak[p] = q is not None and blok_kur.opak_tam(q["t"])
        return opak[p]
    seviye = {}
    kuyruk = []
    for p, q in harita.items():
        L = ISIK.get(q["t"], 0)
        if L > seviye.get(p, 0):
            seviye[p] = L
            kuyruk.append(p)
    # en parlaktan baslayan genislik oncelikli yayilim (seviye kovalari)
    kova = {}
    for p in kuyruk:
        kova.setdefault(seviye[p], []).append(p)
    for L in range(15, 0, -1):
        for p in kova.get(L, []):
            if seviye.get(p, 0) != L:
                continue
            for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
                n = (p[0] + d[0], p[1] + d[1], p[2] + d[2])
                if L - 1 > seviye.get(n, 0) and not opak_mi(n):
                    seviye[n] = L - 1
                    kova.setdefault(L - 1, []).append(n)
    return seviye


def ortu(harita, katman=1):
    """-> (kar bloklari, karli cimen gozleri, bilgi). Her sutunun en ustteki
    blogu: carpismasizsa (cicek, ot, mesale) o sutuna kar yok; kar tutuyorsa
    ve ustundeki gozun blok isigi < 10 ise ustune kar katmani; cimense SNOWY."""
    import blok_kur
    ust = {}
    for p in harita:
        k = (p[0], p[2])
        if k not in ust or p[1] > ust[k]:
            ust[k] = p[1]
    isik = isik_haritasi(harita)
    kar, karli, bilgi = [], set(), {"sutun": len(ust), "carpismasiz": 0, "tutmaz": 0, "isikli": 0, "film": 0}
    kal = 2.0 * katman / 16.0
    for (x, z), y in ust.items():
        q = harita[(x, y, z)]
        sk = blok_kur.sekil(q["t"])
        if sk in CARPISMASIZ:
            bilgi["carpismasiz"] += 1
            continue
        oyun = kar_tutar_mi(q)
        if not oyun and sk not in FILM_KARLANAN:
            bilgi["tutmaz"] += 1
            continue
        p = (x, y + 1, z)
        if isik.get(p, 0) >= ISIK_SINIRI:
            bilgi["isikli"] += 1
            continue
        if oyun:
            kar.append({"p": list(p), "t": "snow_layer", "s": {"height": katman - 1}, "_alt": (x, y, z)})
            if q["t"] == "grass_block":
                karli.add((x, y, z))
        else:
            # filmin kurali: acik ust yuzlere, ustteki gozun icinde (asagi kaydirilmis)
            kut = [[r[0], round(r[4] - 1.0, 6), r[1], r[2], round(r[4] - 1.0 + kal, 6), r[3]]
                   for r in acik_ustler(q["t"], q.get("s", {}))]
            kar.append({"p": list(p), "t": "snow_layer", "s": {"height": katman - 1, "kutular": kut},
                        "_alt": (x, y, z), "_film": True})
            bilgi["film"] += 1
    bilgi["kar"] = len(kar)
    return kar, karli, bilgi


def cizime_ekle(bloklar, kar, karli):
    """Cizilecek blok listesine kar: cimenler karli kopya, her kar katmani
    ALTINDAKI blokla ayni listeye (patlamali mekanda ayni gruba: o blok
    kalkinca kar da kalkar; ortu patlamadan onceki dunyadan)."""
    alt = {k["_alt"]: k for k in kar}
    return ([karli_kopya(q, karli) for q in bloklar] +
            [alt[tuple(q["p"])] for q in bloklar if tuple(q["p"]) in alt])


def karli_kopya(q, karli):
    """Cimen blogunun karli kopyasi (SnowyBlock.SNOWY); degilse kendisi."""
    if tuple(q["p"]) in karli:
        r = dict(q)
        r["s"] = dict(q.get("s", {}), snowy=True)
        return r
    return q
