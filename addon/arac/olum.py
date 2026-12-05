# -*- coding: utf-8 -*-
"""Can, hasar ve olum: oka vurulan yaratik can kaybeder, kirmizi yanar; can
bitince oyundaki gibi yan yatar ve 1 sn sonra "puf" diye kaybolur. Blender
gerektirmez (blender_film.zaman_cizelgesi cagirir).                2026-11-29

Kullanici (Part 2 plani, 2026-11-24 onayli): 3. sahnede "okcular creeper'lari
vuruyor"; 5. sahnede Pipos buz oklarini iskeletlere geri savusturuyor.

KURAL UYDURULMADI. Java 26.3 istemci JAR'indan javap ile okundu
(REFERANS_MOJANG_KILAVUZ.md "Olum ve yaralanma"):
  hasar     AbstractArrow.onHitEntity: ceil(hiz * baseDamage) (hiz float'a
            cevrilir), baseDamage 2,0; kritik okta + nextInt(hasar / 2 + 2)
  zirh      CombatRules.getDamageAfterAbsorb: f = clamp(zirh - hasar / (2 +
            sertlik / 4), zirh * 0,2, 20); hasar * (1 - f / 25). Zombinin zirhi 2
  can       Attributes.MAX_HEALTH varsayilan 20 (creeper, iskelet, zombi);
            Spider.createAttributes 16
  koruma    LivingEntity.hurtServer: damageCooldownTime > 10 iken (son tam
            isabetten bu yana 10 tikten az) gelen hasar yalniz lastHurt'ten
            buyukse ve aradaki fark kadar islenir, kirmizi yeniden yanmaz;
            degilse lastHurt = hasar, sayac 20, hurtTime 10 (kirmizi 10 tik).
            Olmekte olan yaratik hasar almaz (isDeadOrDying)
  kirmizi   LivingEntityRenderer: hurtTime > 0 ya da deathTime > 0;
            OverlayTexture satir 3 = ARGB 0xB2FF0000; entity.fsh:
            mix(katman, renk, katman.a) = renk * 178/255 + kirmizi * 77/255
  devrilme  LivingEntityRenderer.setupRotations: YP(180 - govde) sonra
            ZP(f * getFlipDegrees), f = sqrt((deathTime - 1) / 20 * 1,6) en cok 1;
            getFlipDegrees 90, SpiderRenderer 180. Yaratik SOL yanina yatar,
            ayak ortasi etrafinda (govdenin yarisi zemine girer); orumcek sirtustu
  olum      LivingEntity.tickDeath: deathTime her tik +1; 20'de olay 60 (puf)
            ve kaldirilir
  hedef     ok olmekte olan yaratiga carpmaz (canBeHitByProjectile -> isAlive)
  puf       LivingEntity.makePoofParticles: 20 parcacik, hiz Gauss * 0,02, yer
            getRandomX(1) - hiz * 10 (yatayda +- en), getRandomY() - hiz * 10
            ExplodeParticle: hiz += (r * 2 - 1) * 0,05; gri 0,7 + 0,3 r;
            quadSize 0,1 * (r1 * r2 * 6 + 1) (kare kenari 2 kati: QuadParticle
            RenderState koseleri +-1); omur int(16 / (r * 0,8 + 0,2)) + 2 tik;
            Particle.tick: yd -= 0,04 * yercekimi (-0,1: yukselir), surtunme 0,9;
            kare = yas * 7 / omur (MutableSpriteSet), poof.json sirasi
            generic_7 (en buyuk) -> generic_0 (tek piksel)

FILMIN KURALI: filmde zorluk yok, iskelet okunun zorluk payi (ucgen dagilim)
alinmadi, taban 2,0; kritik ekin rastgelesi okun adindan tohumlu (ayni senaryo
ayni hasar); koruma suresinde hasar vermeyen ok oyunda geri seker, filmde temas
noktasinda biter; puf parcaciklari bloklara carpmaz. Aktorde "can" yazilirsa o
(yalniz yaratikta), yazilmazsa oyunun cani. Kirmizi yalniz yaratikta: insan
aktorun darbe tepkisi eskisi gibi (1. bolum bire bir).
"""
import math
import random
import struct
import zlib

TIK = 20.0
TABAN_HASAR = 2.0                          # AbstractArrow.baseDamage
CAN = {"zombi": 20.0, "iskelet": 20.0, "creeper": 20.0, "orumcek": 16.0, "koylu": 20.0,
       "piglin": 16.0}   # koylu: varsayilan 20; piglin: Piglin.createAttributes
ZIRH = {"zombi": 2.0}                      # Zombie.createAttributes ARMOR
KORUMA_TIK = 20                            # damageCooldownTime
KORUMA_ESIK = 10                           # > 10 iken koruma
YARA_TIK = 10                              # hurtDuration
OLUM_TIK = 20                              # tickDeath: 20'de kaldirilir
DEVRILME = {"orumcek": 180.0}              # getFlipDegrees
DEVRILME_VARSAYILAN = 90.0
KIRMIZI_PAYI = 1.0 - 178.0 / 255.0         # mix(kirmizi, renk, 178/255)
PUF_SAYI = 20
PUF_KARE = 8                               # generic_7 .. generic_0
PUF_YERCEKIMI = -0.1
PUF_SURTUNME = 0.9


def _f32(x):
    return struct.unpack("f", struct.pack("f", x))[0]


def ok_hasari(hiz, kritik=False, tohum=""):
    """AbstractArrow.onHitEntity. hiz: blok/tik (vektor ya da buyukluk).
    Kritik ekin rastgelesi tohumdan (okun adi)."""
    if isinstance(hiz, (list, tuple)):
        hiz = math.sqrt(sum(c * c for c in hiz))
    h = int(math.ceil(min(2147483647.0, max(0.0, _f32(float(hiz)) * TABAN_HASAR))))
    if kritik:
        rnd = random.Random(zlib.crc32(("kritik:%s" % (tohum,)).encode("utf-8")))
        h = min(2147483647, h + rnd.randrange(h // 2 + 2))
    return h


def zirhtan_sonra(hasar, zirh, sertlik=0.0):
    """CombatRules.getDamageAfterAbsorb (buyusuz silah)"""
    if zirh <= 0.0:
        return float(hasar)
    f = min(20.0, max(zirh * 0.2, zirh - hasar / (2.0 + sertlik / 4.0)))
    return hasar * (1.0 - f / 25.0)


def can_ayari(v, yaratik):
    """aktor ayarindaki "can": yalniz yaratikta, pozitif sayi. -> can ya da None"""
    c = v.get("can")
    if c is None:
        return None
    if not yaratik:
        raise ValueError("can: yalniz yaratik aktorde yazilir (insanin cani yok, darbe tepkisi var)")
    if isinstance(c, bool) or not isinstance(c, (int, float)) or c <= 0:
        raise ValueError("can: pozitif sayi olmali (%r)" % (c,))
    return float(c)


class Can:
    """Bir yaratigin cani (LivingEntity.hurtServer). Zamanlar hikaye zamani (sn)."""

    def __init__(self, tur, can=None):
        if tur not in CAN:
            raise ValueError("can: bilinmeyen yaratik %r" % (tur,))
        self.tur = tur
        self.tam = float(CAN[tur] if can is None else can)
        self.can = self.tam
        self.zirh = ZIRH.get(tur, 0.0)
        self.son_hasar = 0.0
        self.koruma_bas = None
        self.yaralar = []                   # kirmizi yanmanin baslangiclari
        self.olum = None
        self.kayit = []                     # (t, gelen, islenen, kalan can)

    def koruma_mi(self, t):
        """damageCooldownTime > 10: son tam isabetten bu yana 10 tikten az"""
        return (self.koruma_bas is not None
                and (t - self.koruma_bas) * TIK < KORUMA_TIK - KORUMA_ESIK - 1e-9)

    def vur(self, t, miktar):
        """-> islenen hasar (0: hasar yok). Olmekte olan yaratik hasar almaz."""
        if self.olum is not None:
            return 0.0
        miktar = float(miktar)
        if self.koruma_mi(t):
            if miktar <= self.son_hasar:
                self.kayit.append((t, miktar, 0.0, self.can))
                return 0.0
            islenen = zirhtan_sonra(miktar - self.son_hasar, self.zirh)
            self.son_hasar = miktar
        else:
            self.son_hasar = miktar
            self.koruma_bas = t
            islenen = zirhtan_sonra(miktar, self.zirh)
            self.yaralar.append(t)
        self.can -= islenen
        if self.can <= 0.0:
            self.olum = t
        self.kayit.append((t, miktar, islenen, self.can))
        return islenen

    def kirmizi_mi(self, t):
        """hurtTime > 0 ya da deathTime > 0 (kaldirilana kadar)"""
        if self.olum is not None and t >= self.olum:
            return True
        return any(y <= t < y + YARA_TIK / TIK for y in self.yaralar)

    def kaldirilma(self):
        return None if self.olum is None else self.olum + OLUM_TIK / TIK

    def devrilme(self, t):
        return devrilme(t, self.olum, self.tur)


def devrilme(t, olum, tur):
    """setupRotations: derece (sol yana; orumcek sirtustu 180)"""
    if olum is None or t <= olum:
        return 0.0
    dT = (t - olum) * TIK                  # deathTime + kismi tik
    if dT < 1.0:
        return 0.0                         # deathTime ilk tikte 1 olur
    f = min(1.0, math.sqrt((dT - 1.0) / 20.0 * 1.6))
    return f * DEVRILME.get(tur, DEVRILME_VARSAYILAN)


def puf(merkez, en, boy, tohum):
    """makePoofParticles + ExplodeParticle. merkez: ayak ortasi, film ekseni
    (x, y yatay, z yukari). -> [{"p0", "v0", "omur", "kenar", "gri"}]"""
    rnd = random.Random(zlib.crc32(("puf:%s" % (tohum,)).encode("utf-8")))
    out = []
    for _ in range(PUF_SAYI):
        d = [rnd.gauss(0.0, 1.0) * 0.02 for _ in range(3)]        # x, z(yukari), y
        p0 = [merkez[0] + en * (2.0 * rnd.random() - 1.0) - d[0] * 10.0,
              merkez[1] + en * (2.0 * rnd.random() - 1.0) - d[2] * 10.0,
              merkez[2] + boy * rnd.random() - d[1] * 10.0]
        v0 = [d[0] + (rnd.random() * 2.0 - 1.0) * 0.05,
              d[2] + (rnd.random() * 2.0 - 1.0) * 0.05,
              d[1] + (rnd.random() * 2.0 - 1.0) * 0.05]
        gri = rnd.random() * 0.3 + 0.7
        kenar = 2.0 * 0.1 * (rnd.random() * rnd.random() * 6.0 + 1.0)
        omur = int(16.0 / (rnd.random() * 0.8 + 0.2)) + 2
        out.append({"p0": p0, "v0": v0, "omur": omur, "kenar": kenar, "gri": gri})
    return out


def puf_izi(p):
    """bir parcacigin tik tik yeri: [(x, y, z), ...] yas 0..omur
    (Particle.tick: once yas, sonra yd -= 0,04 g, yer += hiz, hiz *= 0,9)"""
    x = list(p["p0"])
    v = list(p["v0"])
    iz = [tuple(x)]
    for _ in range(p["omur"]):
        v[2] -= 0.04 * PUF_YERCEKIMI
        x = [x[i] + v[i] for i in range(3)]
        v = [c * PUF_SURTUNME for c in v]
        iz.append(tuple(x))
    return iz


def puf_anlik(p, iz, t0, t):
    """t aninda (yer, kare) ya da None. Kare 0 = generic_7 (buyuk), 7 = generic_0.
    Particle.tick "if (age++ >= lifetime) remove": yas 0..omur cizilir (omur + 1
    tik), son karesi generic_0."""
    yas = (t - t0) * TIK
    if yas < 0.0 or yas >= p["omur"] + 1:
        return None
    i = int(yas)
    w = yas - i
    a, b = iz[i], iz[min(i + 1, len(iz) - 1)]
    yer = tuple(a[k] + (b[k] - a[k]) * w for k in range(3))
    kare = min(PUF_KARE - 1, (i * (PUF_KARE - 1)) // p["omur"])
    return yer, kare
