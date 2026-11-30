# -*- coding: utf-8 -*-
"""Kalkanli sur askeri filmde: sol elde oyunun kalkani, kaldirinca blok
durusu; onden gelen oku sektirir, kalkana vuran saldirganı geri iter.
Blender gerektirmez (blender_film ve ok_film cagirir).             2026-11-29

Part 2 plani (kullanici onayli, 2026-11-24), 4. sahne: "kalkanli sur askerleri
duvar gibi duruyor, zombiler gecemiyor; iskeletler molozun ustunden ok
yagdiriyor". Kullanici (2026-11-29): "7. madde ve 8. madde hallet".

Senaryo: aktorde "kalkan": true (sol elde). Olaylar:
  {"t", "aktor": "s1", "kalkan_kaldir": sn}   kalkani sn boyunca kaldirir
  {"t", "aktor": "z1", "saldir": "s1"}        zombi o aktore vurur (menzilde olmali)

KURAL UYDURULMADI. Java 26.3 istemci JAR'indan javap ile okundu
(REFERANS_MOJANG_KILAVUZ.md "Kalkan"):
  model    ShieldModel: plaka texOffs(0, 0) addBox(-6, -11, -2, 12, 22, 1), sap
           texOffs(26, 0) addBox(-1, -3, -1, 2, 6, 6); doku 64 x 64
           (entity/shield/shield_base_nopattern.png)
  elde     items/shield.json: ozel model, donusum olcek (1, -1, -1);
           models/item/shield.json thirdperson_lefthand donus (0, 90, 0),
           oteleme (10, 6, 12); shield_blocking.json donus (45, 155, 0),
           oteleme (11.51, 7, 2.5); ItemTransform.apply sol elde oteleme x,
           donus y ve z ters; ItemInHandLayer XP(-90), YP(180), (-1, 2, -10)/16
  kol      HumanoidModel.poseBlockingArm: xRot * 0,5 - 0,9424779 + clamp(bas
           egimi, -1,3962634, 0,43633232); yRot (sol) 30 derece + clamp(bas
           donusu, +-0,5235988). Kaldirmazken ITEM: xRot * 0,5 - pi/10
  blok     Items.SHIELD BlocksAttacks: gecikme 0,25 sn; 90 derece icindeki her
           hasar tam karsilanir (taban 0, katsayi 1); delici ok gecer.
           LivingEntity.applyItemBlocking: aci = acos(bas yonu (egimsiz) .
           kaynaga yatay yon)
  ok       karsilanan ok AbstractArrow.onHitEntity: ProjectileDeflection.REVERSE
           (hiz * -0,5, yaw + 170..190) ve 0,2 olcek: hiz * -0,1, dusup saplanir
  itme     blockedByItem: saldiran knockback(0,5); LivingEntity.knockback:
           yatay hiz/2 - 0,5, yerdeyse dusey min(0,4, dusey/2 + 0,5)
  menzil   Mob.DEFAULT_ATTACK_REACH = sqrt(2,04) - 0,6: saldiranin kutusu
           yatayda bu kadar sisirilir, hedefin kutusuyla kesismeli
FILMIN KURALI: blok durusunda ve ITEM'de kolun animasyon xRot'u 0 sayilir
(film setinin kol salinimi kalkan koluna karismaz). Oyunun geri itmesi filmde
YOK (kullanici, 2026-11-30: "zombi ziplar ya, o mekanik olmasin, gercekci
degil; onun yerine sendelesin"): karsilanan saldiran yerden kesilmeden
sendeler (asagida, sendeleme_yolu ve sendeleme_pozu); sendelerken yurumez.
Kalkanin dokusu Mojang'in: arac_kur.sh resmi JAR'dan kurar, DEPOYA GIRMEZ.
"""
import math
import os

AD = "kalkan"
GECIKME = 0.25                                 # BlocksAttacks.blockDelaySeconds
ACI = 90.0                                     # DamageReduction.horizontalBlockingAngle
SEKME = -0.5 * 0.2                             # REVERSE * deflect olcegi
MENZIL = math.sqrt(2.04) - 0.6                 # Mob.DEFAULT_ATTACK_REACH
ZOMBI_HASAR = 3.0                              # Zombie.createAttributes ATTACK_DAMAGE
TASIMA = {"donus": (0.0, 90.0, 0.0), "oteleme": (10.0, 6.0, 12.0), "olcek": 1.0}
BLOK = {"donus": (45.0, 155.0, 0.0), "oteleme": (11.51, 7.0, 2.5), "olcek": 1.0}
EL_OTELEME = (-1.0, 2.0, -10.0)                # ItemInHandLayer, sol el
KUTULAR = (((-6.0, -11.0, -2.0), (12, 22, 1), (0, 0)),       # plaka
           ((-1.0, -3.0, -1.0), (2, 6, 6), (26, 0)))         # sap
DOKU = 64
ITEM_KOL_X = -math.degrees(math.pi / 10.0)


def kalkanli_mi(v):
    return v.get(AD) is True


def araliklar(olaylar, ad):
    """[(bas, son)] kalkanin kaldirildigi araliklar; yanlis yazim HATA"""
    out = []
    for o in olaylar:
        if o.get("aktor") == ad and o.get("kalkan_kaldir") is not None:
            s = o["kalkan_kaldir"]
            if isinstance(s, bool) or not isinstance(s, (int, float)) or s <= 0:
                raise ValueError("kalkan_kaldir: pozitif sure (sn) olmali (%r)" % (s,))
            out.append((float(o["t"]), float(o["t"]) + float(s)))
    return out


def kaldirik(t, aralik):
    return any(a <= t < b for a, b in aralik)


def etkin(t, aralik):
    """kalkan blok ediyor mu: kaldirildiktan GECIKME sonra (blockDelayTicks)"""
    return any(a + GECIKME <= t < b for a, b in aralik)


def bloklar(aci_govde, bas_yaw, konum, kaynak):
    """applyItemBlocking: bas yonu (egimsiz) ile kaynaga yatay yon arasindaki aci
    <= 90 derece mi. aci_govde, bas_yaw: film acisi (derece; 0 = +y)."""
    a = math.radians(aci_govde + bas_yaw)
    gx, gy = -math.sin(a), math.cos(a)
    dx, dy = kaynak[0] - konum[0], kaynak[1] - konum[1]
    n = math.hypot(dx, dy)
    if n < 1e-9:
        return True                         # kaynak ustunde: oyunda yon (0, 0) -> acos(0) = 90
    c = max(-1.0, min(1.0, (gx * dx + gy * dy) / n))
    return math.degrees(math.acos(c)) <= ACI + 1e-9


def kol_durusu(t, aralik, bas=(0.0, 0.0)):
    """sol kol: kaldirikken poseBlockingArm, degilse ITEM. {kemik: [x, y, z]} derece
    (film araci Java isaretiyle cevirir). bas: (yaw, egim) derece."""
    if kaldirik(t, aralik):
        egim = max(-1.3962634, min(0.43633232, math.radians(bas[1])))
        yaw = max(-0.5235988, min(0.5235988, math.radians(bas[0])))
        return {"leftArm": [math.degrees(-0.9424779 + egim), 30.0 + math.degrees(yaw), 0.0]}
    return {"leftArm": [ITEM_KOL_X, 0.0, 0.0]}


def menzilde_mi(saldiran, hedef):
    """Mob.isWithinMeleeAttackRange: saldiranin kutusu yatayda MENZIL sisirilir,
    hedefin kutusuyla kesisir mi. (poz, en) ciftleri."""
    (sp, se), (hp, he) = saldiran, hedef
    sinir = se / 2.0 + MENZIL + he / 2.0
    return abs(sp[0] - hp[0]) < sinir and abs(sp[1] - hp[1]) < sinir


# ---------------------------------------------------------------- sendeleme
# Kullanici (2026-11-30): "normal oyundayken kalkanla bir zombi sana vurdugu
# zaman zombi ziplar ya, o mekanik olmasin, gercekci degil bence; onun yerine
# sendelesin." Filmde oyunun geri itmesi (blockedByItem -> knockback(0,5):
# 2,58 blok geri, 1,15 blok havalanarak) YOK. Saldiran yerden kesilmez: bel,
# bas ve kollar darbeyle hemen geri kacar, ayaklar yumusakca geri gider.
# OLCULER CLAUDE'UN ONERISI (oyunda sendeleme yok), ilk sahne onizlemesinde
# kullaniciya sunulacak.
SENDELE_YOL = 0.6          # blok: geri
SENDELE_SURE = 0.55        # sn: ayaklarin yolu (3u^2 - 2u^3: durarak baslar, durarak biter)
SENDELE_TEPE = 0.06        # sn: govde, bas, kollar darbeyle hemen
SENDELE_BITIS = 0.8        # sn: toparlanma (kosinusle sifira iner)
# acilar 1. bolumun "sendele" film pozunun tepesi (film_poz.py: bel geri,
# kollar dengeye acilir): ayni gorsel dil. Tepe darbeyle hemen (0,06 sn).
SENDELE_ACI = {"waist": [-18.0, 0.0, 4.0], "head": [-15.0, 0.0, 0.0],
               "rightArm": [-20.0, 0.0, 45.0], "leftArm": [-20.0, 0.0, -45.0]}


def sendeleme_yolu(u):
    """darbeden u sn sonra geri gidilen yol (blok). Yumusak baslangic: hareket
    denetiminin ani kalkis siniri (18 blok/sn^2) asilmaz (en cok 6 yol / sure^2)."""
    if u <= 0.0:
        return 0.0
    if u >= SENDELE_SURE:
        return SENDELE_YOL
    s = u / SENDELE_SURE
    return SENDELE_YOL * s * s * (3.0 - 2.0 * s)


def sendeleme_pozu(u):
    """darbeden u sn sonra eklenen acilar {kemik: [x, y, z]} derece (Java
    isaretiyle: bel ve bas geri, kollar dengeye yana acilir)."""
    if u < 0.0 or u >= SENDELE_BITIS:
        return {}
    if u < SENDELE_TEPE:
        a = u / SENDELE_TEPE
    else:
        a = 0.5 * (1.0 + math.cos(math.pi * (u - SENDELE_TEPE) / (SENDELE_BITIS - SENDELE_TEPE)))
    return {k: [v * a for v in vs] for k, vs in SENDELE_ACI.items()}


# ---------------------------------------------------------------- model
def _kutu_yuzleri(k, boyut, uv):
    """Java ModelPart.Cube: [(4 kose (px, Java model uzayi), 4 uv (0..1, v yukari))]
    koylu.kutular ile ayni yuz ve UV kurali."""
    import koylu
    x0, y0, z0 = k
    x1, y1, z1 = x0 + boyut[0], y0 + boyut[1], z0 + boyut[2]
    alan = koylu._uv_alanlari(uv, boyut)
    yuzler = {
        "on": [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)],
        "arka": [(x1, y0, z1), (x0, y0, z1), (x0, y1, z1), (x1, y1, z1)],
        "sag": [(x0, y0, z1), (x0, y0, z0), (x0, y1, z0), (x0, y1, z1)],
        "sol": [(x1, y0, z0), (x1, y0, z1), (x1, y1, z1), (x1, y1, z0)],
        "ust": [(x0, y0, z1), (x1, y0, z1), (x1, y0, z0), (x0, y0, z0)],
        "alt": [(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)],
    }
    out = []
    for yuz, koseler in yuzler.items():
        u0, v0, u1, v1 = alan[yuz]
        uvler = [(u0 / DOKU, 1 - v0 / DOKU), (u1 / DOKU, 1 - v0 / DOKU),
                 (u1 / DOKU, 1 - v1 / DOKU), (u0 / DOKU, 1 - v1 / DOKU)]
        out.append((koseler[::-1], uvler[::-1]))
    return out


def el_matrisi(ince=False, blok=False):
    """kalkan modeli (blok birimi, ShieldModel uzayi) -> Java model uzayi, sol el,
    kol dinlenmede"""
    import yay_film as Y
    g = BLOK if blok else TASIMA
    px = 4.5 if ince else 5.0                 # translateToHand: ince kolda x - 0,5 (sol)
    py = 2.5 if ince else 2.0
    m = Y._otele(px / 16.0, py / 16.0, 0.0)
    tx, ty, tz = g["oteleme"]
    rx, ry, rz = g["donus"]
    for parca in (Y._don("x", -90.0), Y._don("y", 180.0), Y._otele(*[v / 16.0 for v in EL_OTELEME]),
                  Y._otele(-tx / 16.0, ty / 16.0, tz / 16.0),       # sol el: x ters
                  Y._don("x", rx), Y._don("y", -ry), Y._don("z", -rz),  # sol el: y, z ters
                  Y._olcek(g["olcek"]), Y._otele(-0.5, -0.5, -0.5),
                  [[1, 0, 0, 0], [0, -1, 0, 0], [0, 0, -1, 0], [0, 0, 0, 1]]):   # ozel model olcegi
        m = Y._carp(m, parca)
    return m


def kupler(ince=False, blok=False):
    """kalkanin yuzleri aktorun Blender uzayinda (sol el, kol dinlenmede):
    [(4 kose, 4 uv)]"""
    import yay_film as Y
    m = el_matrisi(ince, blok)
    out = []
    for k, boyut, uv in KUTULAR:
        for koseler, uvler in _kutu_yuzleri(k, boyut, uv):
            pts = [Y.java_blender(Y._uygula(m, (p[0] / 16.0, p[1] / 16.0, p[2] / 16.0))) for p in koseler]
            out.append((pts, uvler))
    return out


def doku_yolu():
    return os.path.join(os.environ.get("KALKAN_DOKU", "/opt/araclar/paketler/kalkan"),
                        "shield_base_nopattern.png")
