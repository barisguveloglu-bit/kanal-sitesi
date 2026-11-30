# -*- coding: utf-8 -*-
"""Pelerin: oyuncunun pelerini oyunun formuluyle sallanir (Komutan Omer'in
zirhi, omer_zirh.py). Blender gerektirmez (blender_film cagirir).  2026-11-30

Kullanici (2026-11-29): "Her seyi onayliyorum" -- zirhin taslak 3'u ve
pelerinin oyunun pelerin formuluyle sallanmasi (sira olarak onaya sunulmustu;
FILM_YETENEK_HARITASI.md "Komutan Omer'in zirhi").

KURAL UYDURULMADI. Java 26.3 istemci JAR'indan javap ile okundu
(REFERANS_MOJANG_KILAVUZ.md "Pelerin"):
  gecikme  ClientAvatarState.moveCloak, tikin BASINDA (AbstractClientPlayer.tick
           onu hareketten once cagirir): pelerin noktasi her eksende bir onceki
           tikin sonundaki konuma, farkin 0,25'i kadar yaklasir. Fark 10
           bloktan buyukse o eksende konuma atlar (onceki deger de: ara yok)
  aci      AvatarRenderer.extractCapeState (kismi tikle ara degerli):
           d = pelerin - konum, f = govde yonu (derece)
             flap  = clamp(d.y * 10, -6, 32)
             lean  = clamp((d.x sin f - d.z cos f) * 100 * (1 - elitra), 0, 150)
             lean2 = clamp((-d.x cos f - d.z sin f) * 100, -20, 20)
             flap += sin(yurume * 6) * 32 * bob          (kirpmadan SONRA)
  model    PlayerCapeModel: pelerin govdenin alt parcasi; kutu (-5, 0, -1),
           10 x 16 x 1, yer (0, 0, 2), dinlenme Y(pi). setupAnim (Model.setupAnim
           once resetPose): rotateBy(Y(-pi) X(6 + lean/2 + flap) Z(lean2/2)
           Y(180 - lean2/2)); ModelPart.rotateBy = dinlenme * q, ZYX Euler.
           Dinlenmeye gore: X(6 + lean/2 + flap) Z(lean2/2) Y(-lean2/2)
  bob      AbstractClientPlayer.updateBob (aiStep basinda, hareketten once):
           hedef = yerde, olmeyen, yuzmeyen icin min(0,1, |hiz yatay|), yoksa 0;
           bob += (hedef - bob) * 0,4
  hiz      LivingEntity.travelInAir: tikin sonundaki hiz = yer degistirme x
           surtunme; surtunme hareketten ONCE, bir onceki tikin yer durumuyla
           (yerde 0,6 * 0,91 = 0,546, havada 0,91; kalkan_film ile ayni okuma)
  yurume   LocalPlayer.move: yurume += |yatay yer degistirme| * 0,6. YALNIZ
           oyuncunun kendi karakterinde: RemotePlayer'da artmaz, sallanma yok

FILMIN KURALI:
  - Aktor oyuncunun kendi karakteri gibi (LocalPlayer, ucuncu sahis kamera):
    yurume sallanmasi var.
  - Ilk karede gorunen aktor once de ayni hizla geliyordu: 40 tik geriye t = 0
    hiziyla (yatayda) uzatilir; pelerin ilk karede oturmus durur. Yoksa her
    sahne basinda yurumekte olan aktorun pelerini asagidan kalkardi.
  - Gorunmeyen aktor yok sayilir; gorunur oldugu tik yeni varlik gibi baslar
    (oyunda yeni varligin pelerini konumuna atlar: 0'dan 10 bloktan uzak),
    bob ve yurume sifir.
  - Tik konumlari kare kayitlarindan dogrusal ara degerle (kare 24/30 fps, tik
    20 Hz), HIKAYE zamaninda (agir cekimde pelerin de yavas). Konum = kayittaki
    ayak konumu (akici adim cokmesi "bob" gorsel, konum degil).
  - Oyunda float olan bob ve yurume double ile (acida fark 1e-4 dereceden kucuk).
  - Pelerin kendi modelimiz (omer_zirh: 10 x 20,5 x 0,75, pivot govdenin
    arkasinda); aci oyununki.
"""
import bisect
import math

KEMIK = "pelerin"          # omer_zirh geometrisindeki kemik (body'nin alt kemigi)
TIK = 20.0
YAKLASMA = 0.25            # moveCloak
ATLAMA = 10.0              # |fark| > 10 blok: o eksende konuma atlar
BOB_SINIR = 0.1            # updateBob: min(0,1, |hiz|)
BOB_YAKLASMA = 0.4
YER_SURTUNME = 0.546       # 0,6 * 0,91
HAVA_SURTUNME = 0.91
YURUME_KAT = 0.6           # LocalPlayer.move
DINLENME = 6.0             # setupAnim: 6 + lean/2 + flap
FLAP = (-6.0, 32.0)
LEAN = (0.0, 150.0)
LEAN2 = (-20.0, 20.0)
CIRPMA_FREKANS = 6.0       # sin(yurume * 6)
CIRPMA_GENLIK = 32.0       # * 32 * bob
ON_TIK = 40                # filmin kurali: film oncesi uzatma


def _sinir(v, ab):
    return min(ab[1], max(ab[0], v))


class _Ornek:
    """Kare kayitlarindan hikaye zamaninda ornek: (x, y, z), yerde, gorunur."""

    def __init__(self, kayit):
        self.k = kayit
        self.ts = [r["t"] for r in kayit]

    def __call__(self, t):
        k, ts = self.k, self.ts
        if t <= ts[0]:
            r = k[0]
            return (r["x"], r["y"], r["z"]), r.get("yerde", True), r.get("gorunur", True)
        if t >= ts[-1]:
            r = k[-1]
            return (r["x"], r["y"], r["z"]), r.get("yerde", True), r.get("gorunur", True)
        i = bisect.bisect_right(ts, t) - 1          # ts[i] <= t < ts[i + 1]
        a, b = k[i], k[i + 1]
        w = (t - ts[i]) / (ts[i + 1] - ts[i])
        p = tuple(a[c] + (b[c] - a[c]) * w for c in ("x", "y", "z"))
        return p, a.get("yerde", True), a.get("gorunur", True)


def tikler(kayit):
    """Tik tik oyunun durumu: {j: (P, Pon, C, CO, B, BO, W, WO)} j = -ON_TIK .. son.
    P/Pon: tikin sonundaki ve bir onceki konum (yeni varlikta Pon = P);
    C/CO: pelerin noktasi ve onceki; B/BO: bob; W/WO: yurume.
    Film ekseni (x, y yatay, z yukari), blok."""
    orn = _Ornek(kayit)
    son = int(math.floor(kayit[-1]["t"] * TIK)) + 2
    p0, y0, g0 = orn(0.0)
    p1 = orn(1.0 / TIK)[0]
    v0 = (p1[0] - p0[0], p1[1] - p0[1])

    def ornek(j):
        if j >= 0:
            return orn(j / TIK)
        return (p0[0] + v0[0] * j, p0[1] + v0[1] * j, p0[2]), y0, g0

    j0 = -ON_TIK
    P = {j0 - 1: ornek(j0 - 1)[0]}
    yer = {j0 - 1: ornek(j0 - 1)[1]}
    p, yer[j0], onceki_gor = ornek(j0)
    P[j0] = p
    C, CO = list(p), list(p)
    B = BO = W = WO = 0.0
    out = {j0: (p, p, tuple(C), tuple(CO), B, BO, W, WO)}
    for j in range(j0 + 1, son + 1):
        p, yer[j], gor = ornek(j)
        P[j] = p
        pon = P[j - 1]
        if not gor or not onceki_gor:
            # gorunmeyen aktor yok; gorunur oldugu tik yeni varlik gibi baslar
            # (pelerin konumunda, bob ve yurume sifir, onceki konum yok)
            C, CO = list(p), list(p)
            B = BO = W = WO = 0.0
            pon = p
        else:
            # tikin basi: ClientAvatarState.tick (walkDistO, moveCloak) bir onceki konumla
            WO = W
            CO = list(C)
            for i in range(3):
                d = P[j - 1][i] - C[i]
                if d > ATLAMA or d < -ATLAMA:
                    C[i] = P[j - 1][i]
                    CO[i] = C[i]
                else:
                    C[i] += d * YAKLASMA
            # aiStep basi: updateBob (bir onceki tikin sonundaki hiz ve yer durumu)
            BO = B
            if yer[j - 1]:
                f_ = YER_SURTUNME if yer.get(j - 2, True) else HAVA_SURTUNME
                onc = out[j - 1][1]                 # yeni varlikta hiz yok (Pon = P)
                hiz = math.hypot(P[j - 1][0] - onc[0], P[j - 1][1] - onc[1]) * f_
                hedef = min(BOB_SINIR, hiz)
            else:
                hedef = 0.0
            B += (hedef - B) * BOB_YAKLASMA
            # hareket: LocalPlayer.move
            W += math.hypot(p[0] - P[j - 1][0], p[1] - P[j - 1][1]) * YURUME_KAT
        out[j] = (p, pon, tuple(C), tuple(CO), B, BO, W, WO)
        onceki_gor = gor
    return out


def durum(tik, t, aci, konum):
    """t aninda (flap, lean, lean2): AvatarRenderer.extractCapeState.
    tik: tikler(); aci: govde yonu (film, derece; ileri (-sin, cos));
    konum: aktorun o karede CIZILDIGI yer (oyunda lerp(xo, x) -- cizilen
    konum). Tik konumlarinin ara degeri alinirsa karede olan bir sicrama
    (aktor hala eski yerinde cizilirken) yarim tik once pelerini savuruyordu."""
    n = int(math.floor(t * TIK + 1e-9))
    k = n + 1
    pt = t * TIK - n
    if k not in tik:
        k = max(tik)
        pt = 1.0
    _p, _pon, C, CO, B, BO, W, WO = tik[k]
    pel = [CO[i] + (C[i] - CO[i]) * pt for i in range(3)]
    d = [pel[i] - konum[i] for i in range(3)]
    a = math.radians(aci)
    ileri = (-math.sin(a), math.cos(a))
    sol = (-math.cos(a), -math.sin(a))
    flap = _sinir(d[2] * 10.0, FLAP)
    lean = _sinir(-(d[0] * ileri[0] + d[1] * ileri[1]) * 100.0, LEAN)
    lean2 = _sinir(-(d[0] * sol[0] + d[1] * sol[1]) * 100.0, LEAN2)
    bob = BO + (B - BO) * pt
    yurume = WO + (W - WO) * pt
    flap += math.sin(yurume * CIRPMA_FREKANS) * CIRPMA_GENLIK * bob
    return flap, lean, lean2


def iz(kayit):
    """Her kare icin (flap, lean, lean2). kayit: blender_film aktor kaydi
    (t, x, y, z, aci, gorunur; zirhli aktorde yerde)."""
    if not kayit:
        return []
    tik = tikler(kayit)
    return [durum(tik, r["t"], r["aci"], (r["x"], r["y"], r["z"])) for r in kayit]


def _rx(a):
    c, s = math.cos(a), math.sin(a)
    return [[1, 0, 0], [0, c, -s], [0, s, c]]


def _ry(a):
    c, s = math.cos(a), math.sin(a)
    return [[c, 0, s], [0, 1, 0], [-s, 0, c]]


def _rz(a):
    c, s = math.cos(a), math.sin(a)
    return [[c, -s, 0], [s, c, 0], [0, 0, 1]]


def _mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def matris(flap, lean, lean2):
    """Dinlenmeye gore donus (Java model uzayi): X(6 + lean/2 + flap) Z(lean2/2) Y(-lean2/2)"""
    x = math.radians(DINLENME + lean / 2.0 + flap)
    b = math.radians(lean2 / 2.0)
    return _mm(_mm(_rx(x), _rz(b)), _ry(-b))


def donus(flap, lean, lean2):
    """[x, y, z] derece, Java isaretiyle (film araci boyle cevirir:
    bedrock_onizleme.bb_mat). ZYX: R = Rz(z) Ry(y) Rx(x) -- joml
    getEulerAnglesZYX ile ayni ayristirma (ModelPart.rotateBy)."""
    m = matris(flap, lean, lean2)
    x = math.atan2(m[2][1], m[2][2])
    y = math.atan2(-m[2][0], math.sqrt(max(0.0, 1.0 - m[2][0] * m[2][0])))
    z = math.atan2(m[1][0], m[0][0])
    return [math.degrees(x), math.degrees(y), math.degrees(z)]
