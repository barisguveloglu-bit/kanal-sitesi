# -*- coding: utf-8 -*-
"""Blok kirma (pencereden atlayis): senaryoda {"t", "blok_kir": [[x, y, z], ...]}
ile kirilan bloklar mekandan kalkar (mekan.ZamanliMekan); burada efektleri
hesaplanir. Blender gerektirmez (blender_film cagirir).            2026-11-30

Part 2 plani (kullanici onayli, 2026-11-24), 7. sahne: "Baris silahini
cikariyor, cami kirip asagi atliyor." Kullanici (2026-11-30): "Devam et"
(9. madde: pencereden atlayis).

Iki tur efekt:
  cam    cam bloklari (adinda "glass") dovus_efekt.cam_parcalari'nin levhasi
         gibi 1/4 blokluk parcalara ayrilip savrulur (REFERANS_DOVUS_KOREOGRAFI
         s.74, filmin yontemi; 2026-11-08'den beri "cam_kir" efekti). Burada
         her parca KENDI dustugu yerin zeminine iner (cicek kutusu ya da sokak).
  oyun   diger bloklar (saksi, vb.) oyunun blok kirilma parcaciklariyla.

KURAL UYDURULMADI (oyun parcaciklari). Java 26.3 istemci JAR'indan javap ile
okundu (REFERANS_MOJANG_KILAVUZ.md "Blok kirilmasi"):
  dagilim  ClientLevel.addDestroyBlockEffect: blogun sekil kutularinin her
           biri icin (kenar en cok 1) eksen basina max(2, ceil(kenar / 0,25))
           bolme; her hucrenin ortasinda bir TerrainParticle, hiz argumani
           (u - 0,5, v - 0,5, w - 0,5) (u, v, w hucrenin kutudaki orani)
  hiz      Particle(..., xd, yd, zd): her bilesene (r * 2 - 1) * 0,4 eklenir;
           sonra buyukluk (r + r + 1) * 0,15 * 0,4'e olceklenir, dusey + 0,1
  omur     Particle: int(4 / (r * 0,9 + 0,1)) tik
  boy      SingleQuadParticle 0,1 * (r * 0,5 + 0,5) * 2, TerrainParticle bunun
           yarisi: koseler +- boy, kenar 0,1-0,2 blok; kameraya donuk
  renk     TerrainParticle: dokunun 0,6 kati (boyasiz blokta); doku blogun
           parcacik dokusunun rastgele bir ceyregi (uo, vo = r * 3; u araligi
           uo/4 .. (uo + 1)/4)
  tik      Particle.tick: yas++ >= omur ise silinir; yd -= 0,04 (yercekimi 1);
           hareket; hiz * 0,98; yerdeyse yatay * 0,7. Particle.move: dusey
           hareketi tamamen kesilen parcacik durur (stoppedByCollision)

FILMIN KURALI: rastgele tohumlu (ayni senaryo ayni parcaciklar, dagitik
cizimde kare kare ayni); duvara carpma yok, yalniz zemine iner (puf gibi);
sekil kutulari blok_kur.kutular'dan (oyunun VoxelShape'i: saksi 5-11, 0-6).
"""
import math
import random
import zlib

TIK = 20.0
BOLME = 0.25              # addDestroyBlockEffect: kenar / 0,25
EN_AZ_BOLME = 2
SAPMA = 0.4               # Particle: (r * 2 - 1) * 0,4
HIZ_TABAN = 0.15          # (r + r + 1) * 0,15
HIZ_KAT = 0.4
YUKARI = 0.1              # yd + 0,1
OMUR_PAY = 4.0            # int(4 / (r * 0,9 + 0,1))
BOY_TABAN = 0.1           # SingleQuadParticle quadSize 0,1 * (r * 0,5 + 0,5) * 2, Terrain / 2
RENK = 0.6                # TerrainParticle rCol = gCol = bCol
YERCEKIMI = 0.04          # yd -= 0,04 * gravity (1)
SURTUNME = 0.98
YER_SURTUNME = 0.7
PARCACIK_YARI = 0.1       # setSize(0,2, 0,2)


def cam_mi(t):
    return "glass" in t


def _rnd(*anahtar):
    return random.Random(zlib.crc32(("kir:" + ":".join(map(str, anahtar))).encode("utf-8")))


def parcaciklar(p, kutular, tohum=1):
    """Kirilan blogun (p: blok x, y, z) parcaciklari. kutular: blok_kur.kutular
    (blok ici, oyunun ekseni: x, y yukari, z). -> [{"p0", "v0", "omur",
    "kenar", "uo", "vo"}] film ekseninde (x, y = -z, z = yukari), hiz blok/tik."""
    rnd = _rnd(tohum, *p)
    out = []
    for k in kutular:
        x0, y0, z0, x1, y1, z1 = k
        dx, dy, dz = min(1.0, x1 - x0), min(1.0, y1 - y0), min(1.0, z1 - z0)
        nx = max(EN_AZ_BOLME, int(math.ceil(dx / BOLME - 1e-9)))
        ny = max(EN_AZ_BOLME, int(math.ceil(dy / BOLME - 1e-9)))
        nz = max(EN_AZ_BOLME, int(math.ceil(dz / BOLME - 1e-9)))
        for i in range(nx):
            for j in range(ny):
                for m in range(nz):
                    u, v, w = (i + 0.5) / nx, (j + 0.5) / ny, (m + 0.5) / nz
                    mx = p[0] + u * dx + x0
                    my = p[1] + v * dy + y0
                    mz = p[2] + w * dz + z0
                    omur = int(OMUR_PAY / (rnd.random() * 0.9 + 0.1))
                    xd = (u - 0.5) + (rnd.random() * 2.0 - 1.0) * SAPMA
                    yd = (v - 0.5) + (rnd.random() * 2.0 - 1.0) * SAPMA
                    zd = (w - 0.5) + (rnd.random() * 2.0 - 1.0) * SAPMA
                    d0 = (rnd.random() + rnd.random() + 1.0) * HIZ_TABAN
                    d1 = math.sqrt(xd * xd + yd * yd + zd * zd) or 1.0
                    xd, yd, zd = xd / d1 * d0 * HIZ_KAT, yd / d1 * d0 * HIZ_KAT + YUKARI, zd / d1 * d0 * HIZ_KAT
                    boy = BOY_TABAN * (rnd.random() * 0.5 + 0.5)
                    out.append({"p0": [mx, -mz, my], "v0": [xd, -zd, yd], "omur": omur,
                                "kenar": 2.0 * boy, "uo": rnd.random() * 3.0, "vo": rnd.random() * 3.0})
    return out


def iz(parcacik, zemin_f):
    """Tik tik yer, yas 0..omur. zemin_f(x, y, z): parcacigin altindaki (z'nin
    altinda ya da hizasinda) en yuksek yuzey. Particle.tick + move: iner,
    degdigi tik yere oturur; bir sonraki tikte dusey hareketi tamamen
    kesilince durur (o tikin yatay hareketi yine olur)."""
    x = list(parcacik["p0"])
    v = list(parcacik["v0"])
    out = [tuple(x)]
    dur = False
    for _ in range(parcacik["omur"]):
        if not dur:
            v[2] -= YERCEKIMI
            yeni = [x[0] + v[0], x[1] + v[1], x[2] + v[2]]
            g = zemin_f(yeni[0], yeni[1], x[2])
            yerde = False
            if v[2] < 0 and yeni[2] <= g:
                if x[2] - g <= 1e-9:          # zaten yerde: dusey hareket tamamen kesildi
                    dur = True
                yeni[2] = g
                yerde = True
            x = yeni
            v = [c * SURTUNME for c in v]
            if yerde:
                v[0] *= YER_SURTUNME
                v[1] *= YER_SURTUNME
                v[2] = 0.0
        out.append(tuple(x))
    return out


def anlik(parcacik, iz_, t0, t):
    """t aninda yer ya da None. Yas 0..omur cizilir (Particle.tick "yas++ >=
    omur" ise silinir: omur + 1 tik, olum.puf_anlik ile ayni)."""
    yas = (t - t0) * TIK
    if yas < 0.0 or yas >= parcacik["omur"] + 1:
        return None
    i = int(yas)
    w = yas - i
    a, b = iz_[i], iz_[min(i + 1, len(iz_) - 1)]
    return tuple(a[k] + (b[k] - a[k]) * w for k in range(3))


def cam_levhasi(bloklar, yon):
    """Kirilan cam bloklari (blok x, y, z) -> levha: {"nokta" (film, ortasi),
    "genislik", "yukseklik", "normal" (film XY, birim)}. Bloklar tek duzlemde
    olmali (ayni blok x'i ya da ayni blok z'si). yon: kirilmanin gittigi yon
    (film XY); normal duzleme dik eksende onun isareti. Tek sutunda eksen
    yonun buyuk bileseninden."""
    xs = sorted({p[0] for p in bloklar})
    zs = sorted({p[2] for p in bloklar})
    ys = sorted({p[1] for p in bloklar})
    if len(xs) > 1 and len(zs) > 1:
        raise ValueError("blok_kir: camlar tek duzlemde degil (x %s, z %s)" % (xs, zs))
    if len(xs) == 1 and len(zs) == 1:
        eksen = "x" if abs(yon[0]) >= abs(yon[1]) else "y"
    else:
        eksen = "x" if len(xs) == 1 else "y"       # blok x sabit: levha film y boyunca, normal x
    if eksen == "x":
        n = (1.0 if yon[0] >= 0 else -1.0, 0.0)
        gen = zs[-1] - zs[0] + 1
        if abs(yon[0]) < 1e-6:
            raise ValueError("blok_kir: yon levhaya paralel (%r)" % (yon,))
    else:
        n = (0.0, 1.0 if yon[1] >= 0 else -1.0)
        gen = xs[-1] - xs[0] + 1
        if abs(yon[1]) < 1e-6:
            raise ValueError("blok_kir: yon levhaya paralel (%r)" % (yon,))
    nokta = [(xs[0] + xs[-1] + 1) / 2.0, -(zs[0] + zs[-1] + 1) / 2.0, (ys[0] + ys[-1] + 1) / 2.0]
    return {"nokta": nokta, "genislik": float(gen), "yukseklik": float(ys[-1] - ys[0] + 1), "normal": list(n)}
