"""Senaryodan Blender filmi: aktorler, dovus, kamera, altyazi.   v7.99.9

Kullanim (Blender'in kendi Python'uyla, ekransiz):
    blender -b -P addon/arac/blender_film.py -- senaryo.json cikti_klasoru [--onizleme]

Cikti: <klasor>/kare/0001.png ... ve <klasor>/film.mp4 (altyazili).
--onizleme: dusuk cozunurluk + az ornek (hizli bakmak icin).

Kullanicinin "B yolu" istegi: oyun ici cekimin (cekim.js) Blender
karsiligi. AYNI kurallar:
  * poz: bedrock_onizleme.py (Epic Fight'a karsi olculmus donus kurali)
  * vurus secimi, hamle izi, temas anlari: _wom_hareket verisi
    (kaynak_anim/wom/wom_kilic.hareket.json) -- oyunla bire bir
  * kamera acilari: cekim.js kameraNoktasi'nin Python'u
Yani sahne once oyunda denenip sonra Blender'da "kaliteli" cekilebilir.

---- SENARYO (JSON) ----
{
  "fps": 24, "sure": 8.0, "cozunurluk": [1280, 720], "ornek": 16,
  "zemin": {"boyut": 40, "agac": 6, "tohum": 3},
  "aktorler": {
    "a": {"skin": "Simsek_Kol_Kaynak/textures/entity/aktor/uzak_akraba.png",
          "isim": "Barış", "silah": "karanlik_tirpan", "set": "antitheus",
          "konum": [-3, 0], "bak": "b"}
  },
  "olaylar": [
    {"t": 0.5, "aktor": "a", "git": "b", "kos": true},
    {"t": 1.5, "aktor": "a", "vur": "oto", "hedef": "b"},
    {"t": 1.6, "aktor": "b", "savun": 0.8},
    {"t": 2.5, "aktor": "b", "kacin": "sol"},
    {"t": 3.0, "aktor": "a", "soyle": "Kaçamazsın!"},
    {"t": 0.0, "anlat": "Yıllar sonra..."},
    {"t": 0.0, "baslik": "DÜELLO"}
  ],
  "kamera": [
    {"t": 0.0, "aci": "genis", "a": "a", "b": "b"},
    {"t": 2.0, "aci": "omuz", "a": "a", "b": "b", "gecis": 0.5}
  ]
}
Koordinatlar Blender'in: x, y zemin (blok), z yukari. `bak`: 0 = +y.

---- OYUNDAN FARKI ----
Oyunda saniyede 20 tick; burada kare basina hesap (fps). Hamle izi
tick basina oldugu icin zamana gore aradegerleniyor. Blender
agir cekimi de yapabiliyor: olayda "hiz": 0.5 animasyonu yarim
hizda oynatir (oyunda yapilamayan sey).
"""
import json
import math
import os
import random
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bedrock_onizleme as B  # noqa: E402
import film_poz  # noqa: E402
import diz_model  # noqa: E402
import form_model  # noqa: E402
import thomas_goz  # noqa: E402
import agiz as AGZ  # noqa: E402
import hareket as H  # noqa: E402
import mekan as MK  # noqa: E402
import dovus_kimlik as DK  # noqa: E402
import dovus_efekt as DE  # noqa: E402
import yaratik_film as YF  # noqa: E402
import ok_film as OK  # noqa: E402
import gedik as GD  # noqa: E402
import firtina as FR  # noqa: E402
import alin as AL  # noqa: E402
import ordu as OR  # noqa: E402
import asa_ayisigi as AS  # noqa: E402
import omer_zirh as OZ  # noqa: E402
import pelerin as PL  # noqa: E402
import kirilma as KR  # noqa: E402
import kar_ortusu as KO  # noqa: E402
import olum as OL  # noqa: E402
import yay_film as YA  # noqa: E402
import koylu_film as KY  # noqa: E402
import piglin_film as PG  # noqa: E402
import kalkan_film as KF  # noqa: E402

KOK = B.KOK
ANIM_WOM = "Simsek_Kol_Kaynak/animations/wom_kilic.animation.json"
ANIM_AKTOR = "Simsek_Kol_Kaynak/animations/aktor.animation.json"
# v7.99.15: dizli bacak (yalniz film; "diz": true aktor). Epic Fight'in diz
# kanallari duz animasyonun USTUNE biner (arac/wom_cevir.py --diz).
ANIM_DIZ = "kaynak_anim/wom/wom_kilic_diz.animation.json"
HAREKET = "kaynak_anim/wom/wom_kilic.hareket.json"
GEO_AKTOR = "Simsek_Kol_Kaynak/models/entity/aktor.geo.json"
# v7.99.15: ince kollu (Alex) skin. Oyunda kol_uret.py ayni skine bu modeli
# veriyor (render controller'da "slim"); film ayni olcuyle secer (skin_ince_mi).
# Iki geometride yalniz bu dort kemik farkli: kol 3 px, pivot y 21.5.
GEO_AKTOR_INCE = "Simsek_Kol_Kaynak/models/entity/aktor_ince.geo.json"
INCE_KEMIKLER = ("rightArm", "rightSleeve", "leftArm", "leftSleeve")
# 2026-11-22: komsu uzuvlarin yuzleri AYNI DUZLEMDE ust uste biniyordu:
# ceket-kol 0,5 birim, iki pantolon 0,7, iki bacak 0,2, ceket-pantolon belde
# 0,5 (Minecraft oyuncu modelinin olcusu). Oyun katmanlari sirayla cizdigi
# icin gorunmez; Cycles'ta hangisinin onde cikacagi uzvun en kucuk hareketiyle
# degisti ve yakin planda serit yanip sondu (2. bolum Part 1: savas 391-445
# omuz, giris 310-317 bacak arasi; FILM_YETENEK_HARITASI.md). Her komsuya az
# farkli sisirme: yuzler artik ayni duzlemde degil; en buyuk pay 0,03 birim
# (~2 mm), gozle gorulmez. Yalniz film: oyunun dosyasi degismez. Dizin eklem
# duzlemi (diz_model, y = DIZ_Y) bilerek ortak: yarilar orada bulusuyor.
# Kilit: test/dis_katman.mjs.
DIS_KATMAN_PAY = {"rightSleeve": 0.02, "leftSleeve": 0.02,
                  "rightPants": 0.01, "leftPants": 0.03, "leftLeg": 0.01}


def dis_katman_ayir(geo):
    """Aktor geometrisi -> komsu yuzleri ayri duzlemde film geometrisi.
    Girdi DEGISMEZ (kopya); yalniz DIS_KATMAN_PAY'daki kemiklerin sisirmesi
    artar, olcu/konum/doku ayni."""
    g = json.loads(json.dumps(geo))
    for b in g["minecraft:geometry"][0]["bones"]:
        pay = DIS_KATMAN_PAY.get(b["name"], 0.0)
        if pay:
            for c in b.get("cubes", []):
                c["inflate"] = round(c.get("inflate", 0) + pay, 6)
    return g
SILAH = {"karanlik_tirpan": ("Simsek_Kol_Kaynak/models/entity/karanlik_tirpan.geo.json",
                             "Simsek_Kol_Kaynak/textures/entity/karanlik_tirpan.png"),
         # v7.99.15: Omer'in silahi; seti "topuz" (Epic Fight baltasindan turetilmis)
         "osmanli_topuzu": ("Simsek_Kol_Kaynak/models/entity/osmanli_topuzu.geo.json",
                            "Simsek_Kol_Kaynak/textures/entity/osmanli_topuzu.png")}


def silah_yollari(ad, klasor):
    """Silahin (geo, doku, isima haritasi) ya da None. SILAH'takiler diskte,
    isima haritasi yok (eski filmler bire bir eskisi). Uretecliler (Hilal Ay,
    buz yayi; yaratik_film.URETECLI_SILAH) cizim klasorune uretilir."""
    if not ad:
        return None
    if ad in SILAH:
        return SILAH[ad][0], SILAH[ad][1], None
    return YF.silah_varliklari(ad, os.path.join(klasor, "varlik"))


MCPREP_DOKU = os.environ.get("MCPREP_DOKU", "")      # .../mcprep_default/assets/minecraft/textures/block
YAZI_TIPI = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
# Mojang kullanim kilavuzu: "title card ... outside of the actual game
# content". Baslik sahnenin ustune basilmaz; film_birlestir onu sahneden
# ONCE ayri siyah karta koyar (REFERANS_MOJANG_KILAVUZ.md madde 7).
BASLIK_SAHNEDE = False
TICK = 20.0
YURU, KOS = 4.3, 5.6          # blok/sn (vanilla)
VARIS = 1.6
MENZIL = 3.5
KACIN, KACIN_SN = 2.4, 0.3
ITME = 0.55
OK_ITME = 0.5                 # ok yakin dovus vurusunun yarisi kadar iter
GECIS = 0.12                  # animasyon gecisi (sn)
POZ_GIRIS = 0.15              # poz katmaninin yumusak girisi (sn)
CARPISMA_ARA = 1.05           # iki aktorun merkezleri arasi en az (blok)
DONUS_HIZI = 540.0            # derece/sn -- "bak" ve yon degisimi tek karede olmuyordu
_POZLAR = None


def film_pozlari(akici=False):
    """arac/film_poz.py'nin pozlari (her surum bir kez hesaplanir).
    akici=False: 1. bolumun cizildigi dogrusal hali."""
    global _POZLAR
    if not isinstance(_POZLAR, dict) or "dogrusal" in _POZLAR:
        _POZLAR = {} if not isinstance(_POZLAR, dict) or "dogrusal" in _POZLAR else _POZLAR
    if akici not in _POZLAR:
        _POZLAR[akici] = film_poz.pozlar(akici=True) if akici else film_poz.pozlar()
    return _POZLAR[akici]


def akici_mi(senaryo):
    """Akici hareket (hareket.py): senaryoda "akici": true. Yazilmazsa ESKI
    hareket -- 1. bolumun senaryolari degismeden ayni filmi versin (dosyayi
    degistirmek ozetini degistirir, cizilmis her blok "baska surumle
    cizilmis" uyarisi verirdi). Yeni her senaryo "akici": true tasimak
    zorunda: test/hareket.mjs film/ altindaki 1. bolum disi her senaryoya
    bakar."""
    return bool(senaryo.get("akici", False))


def zaman_haritasi(senaryo, donmali=True):
    """Film karesi -> hikaye zamani. "zaman": [{"t", "sure", "hiz"}] parcalari
    hikayenin o araligini yavaslatir (hiz 0.25 = dort kat agir cekim, 0.02 =
    vurusta donma). Olaylar, kamera kesmeleri ve fizik HIKAYE zamaninda;
    altyazi ve ses FILM zamaninda (kare / fps).
    "vurus_donmasi": true ise her temas karesinin ardina donma kareleri
    eklenir (donma_noktalari); donmali=False donmasiz haritayi verir."""
    fps = senaryo.get("fps", 24)
    parca = senaryo.get("zaman", [])
    sure = senaryo["sure"]

    def hiz(t):
        h = 1.0
        for z in parca:
            if z["t"] <= t < z["t"] + z["sure"]:
                h = min(h, max(0.01, float(z["hiz"])))
        return h
    harita, t = [0.0], 0.0
    while t < sure - 1e-9:
        t = min(sure, t + hiz(t) / fps)
        harita.append(t)
    if donmali and senaryo.get("vurus_donmasi"):
        harita = donma_ekle(harita, donma_noktalari(senaryo, harita))
    return harita


# ---- vurus donmasi (2026-11-08; REFERANS_DOVUS_KOREOGRAFI §4, §62) ----
# Temas aninda BUTUN sahnenin zamani durur (iki taraf da donar): temas
# karesinin ardina ayni ani tutan kareler eklenir. Kare sayisi saldiranin
# kimlik agirligindan (dovus_kimlik.donma_kare: hafif 1, orta 2, agir 3;
# "saldiri_ii": true +1); savunulan vurus 1 kare. Hikaye zamani donma
# karelerinde DONMA_ADIM kadar ilerler (dt sifir olmasin: bolme yok).
# Kamera sarsintisi film zamaninda surer. Senaryo "vurus_donmasi": true ile
# acilir; yazilmazsa harita bire bir eskisi (1. bolum ve Part 1 degismez).
DONMA_ADIM = 1e-6
_DONMA_ONBELLEK = {}


def donma_ekle(harita, noktalar):
    """noktalar: [(t, kare)] -- t haritadaki bir karenin zamani. O karenin
    ardina kare kadar, zamani DONMA_ADIM adimlarla ilerleyen kare ekler."""
    if not noktalar:
        return list(harita)
    kalan = sorted(noktalar)
    out, j = [], 0
    for t in harita:
        out.append(t)
        while j < len(kalan) and kalan[j][0] <= t + 1e-9:
            if abs(kalan[j][0] - t) <= 1e-9:
                for k in range(1, int(kalan[j][1]) + 1):
                    out.append(t + k * DONMA_ADIM)
            j += 1
    return out


def donma_noktalari(senaryo, harita=None):
    """Otomatik vurus donmasi: [(temas zamani, donma karesi)]. Temaslar
    donmasiz haritayla kosan dovus benzetiminden (zaman_cizelgesi)."""
    if not senaryo.get("vurus_donmasi"):
        return []
    anahtar = json.dumps(senaryo, sort_keys=True, default=str)
    if anahtar not in _DONMA_ONBELLEK:
        h0 = harita if harita is not None else zaman_haritasi(senaryo, donmali=False)
        _, efektler, _, _ = zaman_cizelgesi(senaryo, B.oku(HAREKET)["setler"], {}, harita=h0)
        noktalar = {}
        for e in efektler:
            if e["tur"] not in ("vurus", "kan", "savun"):
                continue
            v = OR.aktorler(senaryo).get(e.get("kim"), {})
            kim = DK.kimlik(v.get("kimlik"))
            agirlik = kim["agirlik"] if kim else "orta"
            n = 1 if e["tur"] == "savun" else DK.donma_kare(agirlik, bool(v.get("saldiri_ii")))
            noktalar[e["t"]] = max(noktalar.get(e["t"], 0), n)
        _DONMA_ONBELLEK[anahtar] = sorted(noktalar.items())
    return list(_DONMA_ONBELLEK[anahtar])


# ---- darbe vurgusu (2026-11-08; REFERANS_DOVUS_KOREOGRAFI §63, §71) ----
# Senaryo "darbe_vurgusu": true: her temas agirligina gore kamerayi sarsar
# (Eiserloh'un travma modeli: her darbe travma ekler, film zamaninda
# dogrusal soner, gorunen sarsinti travmanin KARESI; kare kare ziplayan
# rastgele sayi yerine duzgun gurultu; vurus yonune egilimli), kivilcim
# agirlikla buyur, agir vurusta temas noktasinda kisa isik cakar. Yazilmazsa
# eski sarsinti (yalniz kombonun son vurusu, 0,3 sn) bire bir kalir.
DARBE_TRAVMA = {"hafif": 0.35, "orta": 0.55, "agir": 0.85}
DARBE_SAVUN = 0.5            # savunulan vurusun travmasi bu katla
DARBE_SONUM = 2.4            # travma / sn: 0,85 -> 0 ~0,35 sn
DARBE_KONUM = 0.10           # blok: travma 1'de sarsintinin konum genligi
DARBE_ACI = 1.4              # derece: travma 1'de kameranin yuvarlanmasi
DARBE_YON = 0.45             # 0 rastgele, 1 tamamen vurus yonunde
DARBE_KIVILCIM = {"hafif": 6, "orta": 10, "agir": 16}


def _agirlik(senaryo, ad):
    kim = DK.kimlik(OR.aktorler(senaryo).get(ad, {}).get("kimlik"))
    return kim["agirlik"] if kim else "orta"


def darbe_listesi(senaryo, efektler, sarsinti):
    """[(t, travma, (yx, yy))]: her temas (vurus/kan/savun) saldiranin kimlik
    agirligiyla; temassiz sarsinti (zemin vurusu) agir sayilir."""
    out = []
    for e in efektler:
        if e["tur"] not in ("vurus", "kan", "savun"):
            continue
        tr = DARBE_TRAVMA[_agirlik(senaryo, e.get("kim"))] * (DARBE_SAVUN if e["tur"] == "savun" else 1.0)
        out.append((e["t"], tr, tuple(e.get("yon", (0.0, 0.0))[:2])))
    temas = {round(t, 6) for t, _, _ in out}
    for t in sarsinti:
        if round(t, 6) not in temas:
            out.append((t, DARBE_TRAVMA["agir"], (0.0, 0.0)))
    return sorted(out)


def travma_karaleri(darbeler, harita, fps, n):
    """Kare basina (travma 0..1, (yx, yy)). Her darbe kendi karesinden
    itibaren FILM zamaninda soner (vurus donmasi boyunca da surer); toplam
    1'de kirpilir; yon o karede en guclu darbeninki."""
    out = [(0.0, (0.0, 0.0))] * n
    guclu = [0.0] * n
    for t, tr, yon in darbeler:
        f0 = kare_bul(harita, t)
        f = f0
        while f < n:
            kalan = tr - DARBE_SONUM * (f - f0) / fps
            if kalan <= 0:
                break
            out[f] = (min(1.0, out[f][0] + kalan), yon if kalan >= guclu[f] else out[f][1])
            guclu[f] = max(guclu[f], kalan)
            f += 1
    return out


def darbe_isik_anahtarlari(f0):
    """Agir vurusun temas isigi: [(kare, W)] -- temasta parlar, 5 karede soner."""
    return [(f0 - 1, 0.0), (f0, 420.0), (f0 + 2, 140.0), (f0 + 5, 0.0)]


def _yumusak_gurultu(t, tohum):
    """-1..1 duzgun gurultu: tohumlu uc sinusun ortalamasi (belirleyici,
    kare kare ziplamaz; Perlin'in isini goruyor). Frekans 3-6 Hz: 30 fps'te
    olculdu -- 7-15 Hz kare basina ceyrek-yarim tur ilerliyor ve rastgeleden
    bile kesik cikiyordu (ortalama adim / RMS 1,56; rastgele 1,04; 3-6 Hz 0,83).
    0,35 sn'lik darbe sarsintisinda 1-2 salinim: sarsilip toparlanma."""
    r = random.Random(tohum)
    s = 0.0
    for _ in range(3):
        s += math.sin(2 * math.pi * r.uniform(3.0, 6.0) * t + r.uniform(0.0, 2 * math.pi))
    return s / 3.0


def sarsinti_ofseti(f, travma, yon, fps):
    """(dx, dy, dz, yuvarlanma derecesi). Genlik travma^2 (kucuk vurus zar
    zor, buyuk vurus sert); yatayda vurus yonune DARBE_YON kadar egilimli."""
    g = travma * travma
    if g <= 0.0:
        return (0.0, 0.0, 0.0, 0.0)
    t = f / float(fps)
    nx, ny, nz = _yumusak_gurultu(t, 101), _yumusak_gurultu(t, 202), _yumusak_gurultu(t, 303)
    yl = math.hypot(yon[0], yon[1])
    if yl > 1e-9:
        b = _yumusak_gurultu(t, 404)
        nx = (1 - DARBE_YON) * nx + DARBE_YON * b * yon[0] / yl
        ny = (1 - DARBE_YON) * ny + DARBE_YON * b * yon[1] / yl
    return (DARBE_KONUM * g * nx, DARBE_KONUM * g * ny, DARBE_KONUM * g * nz * 0.6,
            DARBE_ACI * g * _yumusak_gurultu(t, 505))


def esya_anahtarlari(kayit, esya="kagit"):
    """Eldeki esyanin gorunurluk anahtarlari: [(film_karesi, acik)].
    Ilk karede HER ZAMAN anahtar var. Eskiden yalniz degisimde yaziliyordu;
    ilk karede esya yokken anahtar yazilmiyor, ilk anahtar "acik" oluyor ve
    Blender onu geriye uzatip kagidi 1. kareden gosteriyordu (v1 tam
    kalite cizimi: El-Harkos'un elinde acilistan itibaren beyaz tahta)."""
    cikti, onceki = [], object()
    for f, k in enumerate(kayit):
        e = k.get("esya")
        if e != onceki:
            cikti.append((f + 1, e == esya))
            onceki = e
    return cikti


def kare_bul(harita, t):
    """Hikaye zamani t'nin ilk gorundugu film karesi."""
    import bisect
    return min(len(harita) - 1, bisect.bisect_left(harita, t - 1e-9))


def aralik_anahtarlari(harita, t0, t1, acik, kapali):
    """[t0, t1) araliginda acik, disinda kapali bir seyin sabit anahtarlari:
    {Blender karesi (1 tabanli): deger}. t1 sahnenin son anina ya da
    sonrasina dusuyorsa kapanma anahtari YAZILMAZ: kare_bul son kareye
    kirptigi icin "sona kadar" yazilan isik/kar son karede sonuyordu
    (2026-11-08, 2. bolum Part 1 ruh sahnesinin 284. karesi karardi:
    dolgu isigi 6,41-9,81, sahne 9,41'de bitiyor)."""
    f0 = kare_bul(harita, t0) + 1
    anahtar = {1: acik if f0 <= 1 else kapali, f0: acik}
    if harita and t1 < harita[-1] - 1e-9:
        anahtar[kare_bul(harita, t1) + 1] = kapali
    return anahtar


# ============================================================
# 1. ZAMAN CIZELGESI -- saf Python (test Blender'siz calistiriyor)
# ============================================================
def yon_aci(p, q):
    """p'den q'ya bakis acisi (derece, 0 = +y, saat yonu tersine)."""
    return math.degrees(math.atan2(-(q[0] - p[0]), q[1] - p[1]))


def on_yon(aci):
    a = math.radians(aci)
    return (-math.sin(a), math.cos(a))


def sag_yon(aci):
    a = math.radians(aci)
    return (math.cos(a), math.sin(a))


def ince_ayari(v):
    """Senaryodaki "ince" alani: yazilmazsa None (skinden olculur), ya da
    true / false. Baska deger HATA (sessiz varsayilan yok)."""
    if v is None or isinstance(v, bool):
        return v
    raise ValueError("ince ayari: %r (true, false ya da hic yazilmaz)" % (v,))


def skin_ince_mi(gen, yuk, alfa):
    """kol_uret.aktor_ince_mi'nin olcusu, okuyucudan bagimsiz: 64x64 skinde
    sag kolun 4. sutunu (x 54..55, y 20..31) bossa ince kol. alfa(x, y)
    0..1, y yukaridan asagi (PNG sirasi). Film Blender'in Python'unda
    calisiyor ve orada PIL yok: okuyucu bpy, olcu bu."""
    if (gen, yuk) != (64, 64):
        return False
    return all(alfa(x, y) == 0 for x in (54, 55) for y in range(20, 32))


def bpy_alfa(px, gen, yuk):
    """bpy Image.pixels (RGBA float, satirlar ALTTAN uste) -> alfa(x, y),
    y yukaridan asagi."""
    return lambda x, y: px[((yuk - 1 - y) * gen + x) * 4 + 3]


def aktor_geosu(geo, geo_ince, ince, form, diz):
    """Aktorun film geometrisi: taban (genis ya da ince kol) -> form -> diz."""
    taban = geo_ince if ince else geo
    g = form_model.form_geo(taban, form["kol"]) if form else taban
    return diz_model.dizli_geo(g) if diz else g


def kol_pivotlari(model, ince):
    """Ince kollu aktorun kol pivotlari (ic uzay; y 21.5, oyundaki gibi).
    Genis aktorde BOS: yerel() ortak pivot tablosunu okur, eski filmler
    bire bir eskisi."""
    return {k: B.ic(model.kemik[k]["pivot"]) for k in INCE_KEMIKLER} if ince else {}


class Aktor:
    def __init__(self, ad, v, setler):
        self.ad = ad
        self.v = v
        # buz ordusu (yaratik_film.py): {"tur", "asama", "insansi"} ya da None;
        # yanlis tur ya da asama cizim baslamadan HATA. Yaratigin dovus seti
        # yok (yazilmadikca): bekleme durusu dinlenme pozu, saldirisi kolda.
        self.yaratik = YF.yaratik_ayari(v)
        # can (olum.py): yalniz yaratikta; oka vurulunca azalir, bitince olur
        # (yan yatar, kirmizi, 1 sn sonra puf). "can" insanda HATA.
        can_ = OL.can_ayari(v, self.yaratik)
        self.can = OL.Can(self.yaratik["tur"], can_) if self.yaratik else None
        self.puf_yapildi = False
        # kalkan (kalkan_film.py): kaldirma araliklari zaman_cizelgesi'nde dolar
        if v.get("kalkan") is not None and not KF.kalkanli_mi(v):
            raise ValueError("%s: kalkan true olmali (%r)" % (ad, v.get("kalkan")))
        if KF.kalkanli_mi(v) and self.yaratik:
            raise ValueError("%s: kalkan insan aktorun esyasi (yaratikta yok)" % ad)
        self.kalkan_aralik = []
        self.sendele = None      # {"t0", "bas", "yon"}: kalkana vurup sendeleyen saldirgan (yolu)
        self.sendele_t0 = None   # son sendelemenin ani (pozu yolundan uzun surer)
        if self.yaratik:
            self.set = v.get("set")
        else:
            self.set = v.get("set") or ("yumruk" if not v.get("silah") else None)
        self.poz = [float(v.get("konum", [0, 0])[0]), float(v.get("konum", [0, 0])[1])]
        self.z = 0.0
        self.aci = float(v.get("aci", 0))
        self.eylem = None        # {"anim", "bas", "sure", "hiz", "iz", "cikis", "aci"}
        self.tepki = []          # [{"anim", "bas", "sure"}]
        self.savun_bitis = -1
        self.yuru = None         # {"hedef" | "nokta", "hiz"}
        self.itme = [0.0, 0.0]
        self.mesafe = 0.0        # yuruyus animasyonu icin toplam yol
        self.hizli = 0.0         # 0..1 hareket orani (yuruyus agirligi)
        self.seri = {"sira": -1, "son": -99}
        self.kayit = []          # kare basina durum
        # elle yukseklik (cukurda yatan aktor); None: bastigi zemini izler
        self.taban_z = None if v.get("z") is None else float(v["z"])
        self.z = self.taban_z or 0.0
        self.zemin = None        # izlenen zemin (yumusatilmis)
        # blok mekan (mekan.py): baslangic yuksekligi ipucu (kulubenin icinde
        # baslayan aktor catiya degil tabana bassin), dusey hiz, zipla, inisler
        self.kat = float(v.get("kat", 0.0))
        self.havada = None       # {"t0", "z0", "v0"}: kalkis (hareket.yorunge)
        self.zipla = None        # {"t0", "bas", "hedef", "T"}: havadaki yatay yol
        self.kayma = None        # [vx, vy]: zipladiktan sonra iniste sonen yatay hiz (akici)
        self.inisler = []        # [{"bas", "guc"}] iniste diz cokmesi
        self.patladi = False     # creeper patladi (gedik.py): govdesi artik yok
        self.dusuler = []        # [(t, poz)] vurusla yere dusurulme (zemin denetimi okur)
        self.dikey = 0.0         # hava vurusunun zeminden yuksekligi
        self.gorunur = not v.get("gizli", False)
        self.esya = None         # sol eldeki esya ("kagit")
        # bekleme animasyonu: None -> setin kendi durusu; "durus" olayiyla
        # degisir (Baris dovus disinda olum melegi tutusu, dovuste Antitheus)
        self.durus = v.get("durus")
        # Ice-man'in asasi (asa_ayisigi.py): setsiz ve durusu yazilmamissa taban
        # durus asa_bekle. Yoksa film pozu bitince asa varsayilan tutusta yatay
        # ileri donuyordu (ilk onizleme, 2026-11-29: kaldirma 2,6 sn'de bitti,
        # asa 4. saniyede kalcada ileri bakiyordu).
        if self.durus is None and not self.set and v.get("silah") == AS.AD:
            self.durus = film_poz.ONEK + "asa_bekle"
        # Komutan Omer'in zirhi (omer_zirh.py): yanlis yazim cizimden once HATA
        if v.get("zirh") is not None:
            if v["zirh"] != OZ.AD:
                raise ValueError("zirh: bilinmeyen zirh %r (%s)" % (v["zirh"], OZ.AD))
            if v.get("yaratik"):
                raise ValueError("zirh: yaratik zirh giymez (%s)" % ad)
        # silah gorunur mu: "silah_gizli" ile baslar, "silah_goster" olayiyla
        # degisir (Baris'in tirpani guc uyaninca gelir -- kullanici)
        self.silah_gorunur = not v.get("silah_gizli", False)
        self.durus_onceki, self.durus_t = None, -99.0
        self.hedef_aci = None    # donus: aci buna DONUS_HIZI ile yaklasir
        # akici hareket (hareket.py): donus ve yurume hizi, bas takibi
        self.akici = False
        self.aci_hiz = 0.0       # derece/sn
        self.yuru_v = 0.0        # blok/sn
        self.yuru_yon = None     # akici: hareket yonu (birim), kavisle doner
        self.bak_kim = None      # basin baktigi aktor ("bak" olayiyla da)
        self.bas_nokta = None    # basin baktigi nokta [x, y, z] ("bak_bas"; akici)
        # dovus kimligi (dovus_kimlik.py, DOVUS_KIMLIKLERI.md): yanlis yazilmis ad
        # cizimden once HATA. Yalniz "dovus": true halindeyken etkili.
        self.kimlik = DK.kimlik(v.get("kimlik"))
        self.dovus = bool(v.get("dovus", False))
        self.bas = [0.0, 0.0]    # [yaw, pitch] derece
        self.bas_v = [0.0, 0.0]
        self.irkilmeler = []     # [{"bas", "guc", "yan"}] darbe irkilmesi
        self.sirali_irk = False  # govde once, kollar ve bas sonra (darbe_vurgusu)
        # Baris'in formu (form_model.py): 1,5 kat + iki ek kol. Ayar burada
        # cozulur -- yanlis yazilmis "form" cizim baslamadan HATA verir.
        self.form = form_model.form_ayari(v.get("form"))
        self.olcek = self.form["olcek"] if self.form else 1.0
        # dizli bacak (diz_model.py): yanlis yazilmis "diz" de cizimden once HATA
        self.diz = diz_model.diz_ayari(v.get("diz"))
        # ince kol (Alex): None -> sahne kurulurken skinden olculur, oyundaki
        # gibi. Formun ek kollari genis kola gore olculdu; ince kolla HATA.
        self.ince = ince_ayari(v.get("ince"))
        if self.ince and self.form:
            raise ValueError("%s: form ince kolla olculmedi" % ad)
        if self.yaratik:
            self.ince = False            # yaratigin dokusu uretiliyor, skin olculmez


def vurus_sec(setler, set_ad, tur, a, t):
    s = setler.get(set_ad)
    if not s:
        raise ValueError("dovus seti yok: %s" % set_ad)
    if tur not in ("oto", "kosu", "hava"):
        x = next((x for x in s["saldirilar"] if x["ad"] == tur), None)
        if not x:
            raise ValueError("%s setinde vurus yok: %s" % (set_ad, tur))
        return x
    if tur != "oto":
        return next(x for x in s["saldirilar"] if x["tur"] == tur)
    oto = [x for x in s["saldirilar"] if x["tur"] == "oto"]
    if t - a.seri["son"] > 2.0:
        a.seri["sira"] = -1
    a.seri["sira"] = (a.seri["sira"] + 1) % len(oto)
    return oto[a.seri["sira"]]


AYAK_YARI = 0.3              # Minecraft oyuncu ayak izi 0,6 x 0,6 blok
ZEMIN_SURE = 0.05            # cukura inis/cikis zaman sabiti (sn, hikaye zamani)


def cukur_derinligi(ck, cx, cy):
    """Cukurun (cx, cy) blok merkezindeki derinligi. zemin_kur bu
    fonksiyonla CIZER, zaman cizelgesi bununla BASAR -- ikisi ayri
    kalirsa aktor gorunen zeminden kopar."""
    if not ck:
        return 0.0
    d = math.hypot(cx - ck["x"], cy - ck["y"])
    if d <= ck["r"]:
        return ck["derin"]
    if d <= ck["r"] + 0.75:
        return ck["derin"] * 0.45
    return 0.0


def zemin_yuksekligi(senaryo, x, y, t, yari=AYAK_YARI, ust=None):
    """Aktorun bastigi zemin (blok): ayak izinin degdigi bloklarin EN
    YUKSEGI, Minecraft'taki gibi. Cukur `t`'den once kapakli (duz cimen).
    v7.99.14 (kullanici, Part 2: "yavas yavas yuruyup yere yatiyor ya,
    o zaman ucuyormus gibi oluyor"): aktorler hep z = 0'da duruyordu;
    Baris 65. saniyede cukurun ortasindan zemin hizasinda gecti, dovusun
    basinda (kare 1067-1301) cukurun 0,35 blok ustunde durdu.
    Blok mekanda (mekan.py, v7.99.16) bloklardan: `ust` aktorun bulundugu
    yukseklik, ondan en fazla 0,6 blok yukaridaki yuzeylere basilir."""
    M = MK.yukle(senaryo)
    if M is not None:
        z = M.zemin(x, y, ust, yari, t)         # patlamali mekanda t aninin bloklari
        if z <= MK.YOK + 1:
            # bloklarin bittigi yer: cizilen ufuk duzlemi (buyuk ordu ovada)
            h = M.ufuk_yuksekligi(x, y)
            if h is not None and (ust is None or h <= ust + MK.ADIM + 1e-9):
                return h
        return z
    ck = senaryo.get("zemin", {}).get("cukur")
    if not ck or t < ck.get("t", 0.0):
        return 0.0
    return -min(cukur_derinligi(ck, math.floor(x + dx) + 0.5, math.floor(y + dy) + 0.5)
                for dx in (-yari, yari) for dy in (-yari, yari))


def ziplama_tavani(M, bas, hedef, z0, v0, zh, t0, boy, yari=AYAK_YARI):
    """Ziplamanin tik tik tavani (2026-11-30, pencereden atlayis; Zisa'nin
    ust kati 2,94 blok: oyunun ziplamasi 1,25, bas tavana girerdi).
    -> (tavan, T): tavan k. tikte ayagin cikabilecegi en yuksek yer (tavan
    kutusunun tabani - boy) listesi ya da None (hic degmiyor: eski hesap),
    T ucus suresi. Tavan yatay yolun o tikteki yerinde sorulur (yol T'ye
    bagli): T oturana kadar yinelenir."""
    T = H.ucus_suresi(z0, zh, v0)
    if M is None:
        return None, T
    tv = None
    for _ in range(6):
        liste, p, v, degdi = [], z0, v0, False
        for k in range(int(T * H.TIK) + 3):
            u = min(1.0, (k / H.TIK) / T) if T > 1e-9 else 1.0
            x = bas[0] + (hedef[0] - bas[0]) * u
            y = bas[1] + (hedef[1] - bas[1]) * u
            c = M.tavan(x, y, p + boy, yari=yari, t=t0 + k / H.TIK)
            liste.append(None if c is None else c - boy)
            if liste[-1] is not None and v > 0 and p + v > liste[-1]:
                degdi = True
            p, v = H._tavan_adimi(p, v, k, liste)
        if not degdi:
            return tv, T if tv is not None else H.ucus_suresi(z0, zh, v0)
        tv = liste
        T_yeni = H.ucus_suresi(z0, zh, v0, tv)
        if abs(T_yeni - T) < 1e-9:
            return tv, T_yeni
        T = T_yeni
    return tv, T


def kirma_efektleri(senaryo, o, aktorler):
    """blok_kir olayinin efektleri (kirilma.py; bloklarin kalkmasi
    mekan.ZamanliMekan). Camlar tek levha "cam_kir" (parcalar her biri kendi
    dustugu yerin zeminine iner: cicek kutusu ya da sokak), digerleri oyunun
    blok kirilma parcaciklari ("blok_kir"). Camin sacilacagi yon "yon" ya da
    "aktor"un camdan uzaga bakan yonu; ikisi de yoksa HATA."""
    import blok_kur
    M = MK.yukle(senaryo)
    if M is None:
        raise ValueError("blok_kir yalniz blok mekanda (mekan: bataklik/hanedan)")
    e = MK.kir_olaylari({"olaylar": [o]})[0]
    t = e["t"]
    sonra = t + 1e-6

    def zf(x, y, z, yari=0.0):
        g = M.zemin(x, y, ust=z - MK.ADIM, yari=yari, t=sonra)
        if g <= MK.YOK + 1:
            h = M.ufuk_yuksekligi(x, y)
            return h if h is not None else MK.YOK
        return g
    camlar, out = [], []
    for p in e["p"]:
        q = M._blok(p, t - 1e-6)
        if KR.cam_mi(q["t"]):
            camlar.append(p)
            continue
        parc = KR.parcaciklar(p, blok_kur.kutular(q["t"], q.get("s", {})), e["tohum"])
        for pc in parc:
            pc["iz"] = KR.iz(pc, lambda x, y, z: zf(x, y, z, KR.PARCACIK_YARI))
        out.append({"t": t, "tur": "blok_kir", "p": list(p), "blok": q["t"], "parcaciklar": parc})
    if camlar:
        xs, zs = [p[0] for p in camlar], [p[2] for p in camlar]
        orta = ((min(xs) + max(xs) + 1) / 2.0, -(min(zs) + max(zs) + 1) / 2.0)
        if e["yon"] is not None:
            yon = e["yon"]
        elif e["aktor"]:
            a_ = aktorler[e["aktor"]]
            yon = [orta[0] - a_.poz[0], orta[1] - a_.poz[1]]
        else:
            raise ValueError("blok_kir: camin sacilacagi yon icin \"yon\" ya da \"aktor\" yaz (t %.2f)" % t)
        lv = KR.cam_levhasi(camlar, yon)
        parcalar = DE.cam_parcalari(lv["nokta"], lv["genislik"], lv["yukseklik"], lv["normal"], t,
                                    e["tohum"], zemin_f=lambda x, y, z: zf(x, y, z),
                                    dolu_f=lambda x, y, z: M.kati_mi([x, y, z], saydam_gecer=False, t=sonra))
        out.append(dict(lv, t=t, tur="cam_kir", tohum=e["tohum"], butun=False, parcalar=parcalar))
    return out


DUSUS_SES = {"dus": 0.55, "diz_cok": 0.55, "yuzustu": 0.7, "bayil": 0.8}
# olen yaratigin bu anahtarlari tasiyan olaylari sessizce duser (yuruyus, bakis);
# baska anahtar (ok, patla, tisla, saldir...) HATA: olu yaratik yapamaz
OLU_SESSIZ = ("t", "aktor", "git", "adim", "kos", "varinca_bak", "bak", "bak_bas", "_ordu")
PARCA_BOY = 0.5              # yerden kopan toprak parcasi (blok)


def _dunya_nokta(r, p):
    """Aktor kaydi r (x, y, z, aci) + model ic uzayi noktasi p (px) -> dunya (blok).
    Model -Z'ye bakar (ileri = -z); ic uzayda +x karakterin sagi."""
    on, sg = on_yon(r["aci"]), sag_yon(r["aci"])
    return (r["x"] + sg[0] * p[0] / 16 - on[0] * p[2] / 16,
            r["y"] + sg[1] * p[0] / 16 - on[1] * p[2] / 16,
            r["z"] + p[1] / 16)


def _eller(pozlar, poz, yerel):
    """Pozun `yerel` anindaki iki yumrugun orta noktasi (model ic uzayi, px)."""
    a = pozlar[film_poz.ONEK + poz]
    m = B.Model(film_poz._geo(), a, min(yerel, a["animation_length"]))
    s = m.nokta("rightArm", list(film_poz.SAG_YUMRUK))
    l_ = m.nokta("leftArm", list(film_poz.SOL_YUMRUK))
    return [(s[i] + l_[i]) / 2 for i in range(3)]


def toprak_parcalari(senaryo, olaylar, aktorler, harita, pozlar, efektler, sarsinti):
    """Dovus v2 (kullanici: "insan azicik ortamla etkilesime girer"): yere
    inen yumruk toprak sacar ve bir parca koparir; ayni aktor parcayi yerden
    alir (blok_al), firlatir (blok_at), hedefin vurusunda parca kirilir.
      {"aktor", "poz": "yere_yumruk", "yer_vurus": {"parca": ad}}
      {"aktor", "poz": "blok_al", "tut": true, "parca_al": ad}
      {"aktor", "poz": "blok_at", "parca_at": {"parca": ad, "hedef": aktor, "kir": t}}
    Parca kopunca blok_al'in kavrama noktasina (aktorun 12 px onu) duser;
    aktor arada yer degistirirse ya da eller parcaya varmazsa HATA (sessizce
    havada tutulan parca olmasin). Iz hikaye zamaninda: [(t, x, y, z, donus)]."""
    fps = senaryo.get("fps", 24)
    kayit = lambda ad, t_: aktorler[ad].kayit[kare_bul(harita, t_)]
    parca = {}
    for o in olaylar:
        if "aktor" not in o:
            continue
        ad = o["aktor"]
        if "yer_vurus" in o:
            c = pozlar[film_poz.ONEK + "yere_yumruk"]["_cozum"]
            tc = o["t"] + c["temas_t"]
            r = kayit(ad, tc)
            p = _dunya_nokta(r, c["temas"])
            yz = zemin_yuksekligi(senaryo, p[0], p[1], tc)
            efektler.append({"t": tc, "tur": "toprak", "nokta": [p[0], p[1], yz + 0.05], "guc": 0.55,
                             "ses": "yer_vurus", "kim": ad})
            sarsinti.append(tc)
            pid = o["yer_vurus"].get("parca")
            if pid:
                hedef = _dunya_nokta(r, [0.0, 0.0, -12.0])
                hz = zemin_yuksekligi(senaryo, hedef[0], hedef[1], tc) + PARCA_BOY / 2
                parca[pid] = {"iz": [], "kopus": tc, "yer": (hedef[0], hedef[1], hz), "kim": ad,
                              "duruyor": (r["x"], r["y"], r["aci"])}
                uc = 0.45
                for k in range(int(uc * fps) + 1):
                    u = k / (uc * fps)
                    x = p[0] + (hedef[0] - p[0]) * u
                    y = p[1] + (hedef[1] - p[1]) * u
                    z = (yz + 0.1) + (hz - yz - 0.1) * u + 0.9 * 4 * u * (1 - u)
                    parca[pid]["iz"].append((tc + k / fps, x, y, z, 540.0 * k / fps))
                efektler.append({"t": tc + uc, "tur": "dusus", "nokta": list(parca[pid]["yer"]), "ses": "parca_yere"})
        if "parca_al" in o:
            pid = o["parca_al"]
            if pid not in parca:
                raise ValueError("parca_al: %s yok (once yer_vurus)" % pid)
            pc = parca[pid]
            r = kayit(ad, o["t"])
            if ad != pc["kim"] or math.hypot(r["x"] - pc["duruyor"][0], r["y"] - pc["duruyor"][1]) > 0.02 \
                    or abs((r["aci"] - pc["duruyor"][2] + 180) % 360 - 180) > 1.0:
                raise ValueError("parca_al: %s parcayi kopardigi yerde ve yonde degil" % ad)
            pc["al"] = (o["t"], pozlar[film_poz.ONEK + "blok_al"]["_cozum"]["kavra_t"])
        if "parca_at" in o:
            q = o["parca_at"]
            pid = q["parca"]
            pc = parca.get(pid)
            if not pc or "al" not in pc:
                raise ValueError("parca_at: %s elde degil" % pid)
            t_al, kavra = pc["al"]
            tg = t_al + kavra
            ham = _dunya_nokta(kayit(ad, tg), _eller(pozlar, "blok_al", kavra))
            if math.dist(ham, pc["yer"]) > 0.15:
                raise ValueError("parca_al: eller parcaya %.2f blok uzak" % math.dist(ham, pc["yer"]))
            # dinlenme: koptuktan kavrayisa kadar yerinde
            son = pc["iz"][-1]
            t_ = son[0]
            while t_ + 1.0 / fps < tg:
                t_ += 1.0 / fps
                pc["iz"].append((t_, pc["yer"][0], pc["yer"][1], pc["yer"][2], son[4]))
            birak = o["t"] + pozlar[film_poz.ONEK + "blok_at"]["_cozum"]["birak_t"]
            t_ = tg
            while t_ <= birak:
                if t_ < o["t"]:
                    el = _eller(pozlar, "blok_al", t_ - t_al)
                else:
                    el = _eller(pozlar, "blok_at", t_ - o["t"])
                w = _dunya_nokta(kayit(ad, t_), el)
                pc["iz"].append((t_, w[0], w[1], w[2], son[4]))
                t_ += 1.0 / fps
            r0 = pc["iz"][-1]
            kir = float(q["kir"])
            T = kir - r0[0]
            if not 0.15 <= T <= 1.5:
                raise ValueError("parca_at: ucus %.2f sn (birakis %.2f, kirilma %.2f)" % (T, r0[0], kir))
            rh = kayit(q["hedef"], kir)
            on = on_yon(rh["aci"])
            Q = (rh["x"] + on[0] * 0.45, rh["y"] + on[1] * 0.45, rh["z"] + 1.25)
            g = 9.8
            v = [(Q[0] - r0[1]) / T, (Q[1] - r0[2]) / T, (Q[2] - r0[3] + 0.5 * g * T * T) / T]
            k = 1
            while k / fps <= T:
                tt = k / fps
                pc["iz"].append((r0[0] + tt, r0[1] + v[0] * tt, r0[2] + v[1] * tt,
                                 r0[3] + v[2] * tt - 0.5 * g * tt * tt, r0[4] + 720.0 * tt))
                k += 1
            pc["kir"] = kir
            efektler.append({"t": kir, "tur": "toprak", "nokta": list(Q), "guc": 0.6, "doku": True, "parca_boy": 1.5,
                             "ses": "parca_kir", "kim": q["hedef"]})
            efektler.append({"t": r0[0], "tur": "firlat", "nokta": [r0[1], r0[2], r0[3]], "ses": "firlat"})
    for pid, pc in parca.items():
        if "kir" not in pc:
            raise ValueError("parca %s kirilmadi (parca_at yok)" % pid)
        efektler.append({"t": pc["kopus"], "tur": "parca", "ad": pid, "iz": pc["iz"], "kir": pc["kir"],
                         "boy": PARCA_BOY})


def irkilme_bilgisi(h, a, faz, e, t):
    """Darbenin irkilme ayari: gucu vurusun hasari ve itmesinden, yonu
    vuranin kurbanin hangi yaninda oldugundan. Kucuk deterministik
    oynama: ayni darbe iki kez tipatip ayni durmasin (ayni senaryoda ayni)."""
    gel = (a.poz[0] - h.poz[0], a.poz[1] - h.poz[1])
    gb = math.hypot(*gel) or 1.0
    sg = sag_yon(h.aci)
    yan = max(-1.0, min(1.0, (gel[0] * sg[0] + gel[1] * sg[1]) / gb))
    oyna = (math.sin(t * 12.9898 + len(a.ad) * 78.233) * 43758.5453) % 1.0
    guc = max(0.6, min(1.4, faz.get("hasar", 1) * e.get("itme", 1.0))) * (0.85 + 0.3 * oyna)
    return {"guc": round(guc, 4), "yan": round(yan, 4)}


BAS_YUKSEK = 1.62            # gozler zeminden ~26 px (blok)
BAS_MENZIL = 10.0            # bu yakindaki aktore kendiliginden bakar


def bas_takip_adimi(a, aktorler, dt):
    """Basin hedefi: once vurdugu / yurudugu / "bak"tigi aktor, yoksa en
    yakin gorunur aktor. Bas oraya yayla doner (govdeden hizli: donuse
    bas once baslar). Hedef yoksa yavasca ileri doner."""
    if a.bas_nokta is not None:
        # elle verilen nokta (Part 1: cadi yerde yatan Baris'in YUZUNE baksin;
        # en yakin aktor kuraliyla Baris'in ayaklarinin ustundeki bosluga
        # bakiyordu -- kullanici: "cadinin surati hep bir yone bakiyor")
        n_ = a.bas_nokta
        yaw, pitch = H.bas_takibi(a.poz, a.aci, a.z + BAS_YUKSEK * a.olcek, n_[:2], n_[2],
                                  pitch_siniri=H.BAS_PITCH_ELLE)
        for i, h_ in enumerate((yaw, pitch)):
            a.bas[i], a.bas_v[i] = H.yay(a.bas[i], a.bas_v[i], h_, dt, H.BAS_W)
        return
    hedef = aktorler.get(a.bak_kim) if a.bak_kim else None
    if hedef is None or not hedef.gorunur or hedef is a:
        yakin = [b for b in aktorler.values() if b is not a and b.gorunur]
        yakin = [b for b in yakin if math.hypot(b.poz[0] - a.poz[0], b.poz[1] - a.poz[1]) <= BAS_MENZIL]
        hedef = min(yakin, key=lambda b: math.hypot(b.poz[0] - a.poz[0], b.poz[1] - a.poz[1])) if yakin else None
    if hedef is not None:
        yaw, pitch = H.bas_takibi(a.poz, a.aci, a.z + BAS_YUKSEK * a.olcek, hedef.poz,
                                  hedef.z + BAS_YUKSEK * hedef.olcek)
    else:
        yaw, pitch = 0.0, 0.0
    for i, h_ in enumerate((yaw, pitch)):
        a.bas[i], a.bas_v[i] = H.yay(a.bas[i], a.bas_v[i], h_, dt, H.BAS_W)


def zaman_cizelgesi(senaryo, setler, anims, suz=True, harita=None, oklar=None):
    """Her aktor icin kare basina (x, y, z, aci, katmanlar) + efekt ve
    altyazi listeleri. Oyun mantiginin (cekim.js) kare-zamanli karsiligi.
    harita verilirse o kullanilir (vurus donmasinin ilk gecisi: donmasiz).
    oklar bir liste verilirse buz oklarinin kare kayitlari ona eklenir
    (ok_film.OkDunyasi.kayit); verilmese de oklar ucar, isabet eder."""
    fps = senaryo.get("fps", 24)
    if harita is None:
        harita = zaman_haritasi(senaryo)
    akici = akici_mi(senaryo)
    pozlar = film_pozlari(akici)
    KO.ayar(senaryo)                     # kar ortusu: yanlis yazim cizimden once HATA
    aktorler = {ad: Aktor(ad, v, setler) for ad, v in OR.aktorler(senaryo).items()}   # + ordu
    for a_ in aktorler.values():
        AL.alinli_mi(a_.v)                     # "alin" yalniz Zisa'nin skininde (HATA)
    for a in aktorler.values():
        a.akici = akici
        if akici and "diz" not in a.v and not a.form:
            # Epic Fight'in durusu ve vuruslari DIZE kurulu: dizsiz tek kutu
            # bacak uylugun acisini butun bacaga verince ayak govdenin
            # altindan kayiyor, govde ayaklik ustunde durur gibi gorunuyor.
            # Akici senaryoda diz varsayilan; "diz": false ile kapanir.
            a.diz = diz_model.diz_ayari(True)
        if isinstance(a.v.get("bak"), str) and a.v["bak"] in aktorler:
            a.bak_kim = a.v["bak"]
        # sirali irkilme (REFERANS §66): yalniz yeni dovus senaryolarinda
        a.sirali_irk = bool(senaryo.get("darbe_vurgusu"))

    def carpisma_coz(a, onceki):
        _carpisma(a, onceki, aktorler)
    for a in aktorler.values():
        hedef = a.v.get("bak")
        if isinstance(hedef, str) and hedef in aktorler:
            a.aci = yon_aci(a.poz, aktorler[hedef].poz)
        elif isinstance(hedef, (int, float)):
            a.aci = float(hedef)
        elif isinstance(hedef, (list, tuple)):
            # bir noktaya (olaylardaki "bak" gibi). v7.99.16'ya kadar sessizce
            # yok sayiliyordu: aktor kuzeye bakiyordu (kulube denemesinde
            # Baris kitapliga degil duvara uzandi).
            a.aci = yon_aci(a.poz, hedef)
    # suru yardimcisinin olaylari da (yazilmazsa liste bire bir eskisi)
    olaylar = sorted(DE.tum_olaylar(senaryo), key=lambda o: o["t"])
    # "bak_serbest" araliginda yuruyus yonu "bak"i EZMEZ. Engelde takilan
    # yuruyus hic bitmiyor ve her kare yuruyus yonunu hedef aci yapiyordu:
    # 1. bolumun 4. sahnesinde El-Harkos kopyalara hic donmedi (v7.99.12
    # denetimi). Aralik disinda davranis eskisi gibi; araliklar birbirine
    # sizmiyor (test/tek_kare_donus.mjs her araligi ayri olcuyor).
    bak_serbest = senaryo.get("bak_serbest", [])
    blok = MK.yukle(senaryo) is not None     # blok mekan: yer cekimi ve zipla
    efektler, yazilar, sarsinti = [], [], []
    # ---- buz oklari (ok_film.py): atis, ucus, isabet, savusturma ----
    okd = OK.OkDunyasi(olaylar, aktorler, lambda x, y, t_: zemin_yuksekligi(senaryo, x, y, t_))
    for ad_k, a_k in aktorler.items():
        a_k.kalkan_aralik = KF.araliklar(olaylar, ad_k)
        if a_k.kalkan_aralik and not KF.kalkanli_mi(a_k.v):
            raise ValueError("kalkan_kaldir: %s'in elinde kalkan yok (\"kalkan\": true)" % ad_k)

    def ok_isabet(h, ok, nokta, hiz, t_, dusur):
        """ok aktore saplandi: yakin dovus darbesiyle ayni tepki (darbe ya da
        dusurme), hafif itme, buz kiriklari"""
        yb = math.hypot(hiz[0], hiz[1]) or 1.0
        on = (hiz[0] / yb, hiz[1] / yb)
        guc = ITME * OK_ITME
        h.itme = [h.itme[0] + on[0] * guc * 6, h.itme[1] + on[1] * guc * 6]
        efektler.append({"t": t_, "tur": "buz_kirigi" if ok.tur == "buz" else "ok_isabet", "nokta": list(nokta),
                         "kim": ok.atan, "hedef": h.ad})
        if dusur:
            h.tepki.append({"anim": film_poz.ONEK + dusur, "bas": t_, "hiz": 1.0, "ad": dusur,
                            "sure": 1e6, "tut": True, "giris": 0.06})
            efektler.append({"t": t_ + DUSUS_SES.get(dusur, 0.55), "tur": "dusus", "nokta": [h.poz[0], h.poz[1], h.z]})
            h.dusuler.append((t_, dusur))
        else:
            h.tepki.append({"anim": "animation.aktor.darbe", "bas": t_, "sure": 0.4})
            if akici:
                sg = sag_yon(h.aci)
                yan = max(-1.0, min(1.0, -(on[0] * sg[0] + on[1] * sg[1])))
                h.irkilmeler.append({"guc": 0.8, "yan": round(yan, 4), "bas": t_})
        if h.can is not None:
            # olum.py: oyunun ok hasari (hiz * 2, kritikte ek), koruma suresi,
            # zirh; can biterse olur (hareketi durur, yan yatar, 1 sn sonra puf)
            h.can.vur(t_, OL.ok_hasari(hiz, getattr(ok, "kritik", False), ok.ad))
            if h.can.olum is not None:
                h.yuru, h.eylem, h.zipla = None, None, None
                h.yuru_v, h.hedef_aci = 0.0, None

    def ok_bloklandi(h, ok, nokta, t_):
        """ok kalkandan sekti (kalkan_film.py): kalkan sesi, kalkanli hafif sarsilir"""
        efektler.append({"t": t_, "tur": "kalkan_blok", "nokta": list(nokta), "kim": h.ad})
        if akici:
            h.irkilmeler.append({"guc": 0.25, "yan": 0.0, "bas": t_})

    def ok_savustu(s_, ok, nokta, t_):
        """ok savusturuldu: buz kiriklari, savusturan hafif sarsilir"""
        if ok.tur == "buz":
            efektler.append({"t": t_, "tur": "buz_kirigi", "nokta": list(nokta), "sayi": 18, "kim": s_.ad})
        else:
            efektler.append({"t": t_, "tur": "ok_savustu", "nokta": list(nokta), "kim": s_.ad})
        if akici:
            s_.irkilmeler.append({"guc": 0.35, "yan": 0.0, "bas": t_})

    def ok_hazirlan(s_, t_):
        """ok gelmeden savunma durusu (yakin dovusteki 'savun'un kisa hali)"""
        s_.tepki.append({"anim": "animation.aktor.savun", "bas": t_, "sure": OK.SAVUSTURMA_SURE,
                         "tut": True, "giris": 0.05})
        s_.savun_bitis = max(s_.savun_bitis, t_ + OK.SAVUSTURMA_SURE)

    # ---- creeper patlamasi (gedik.py): kirilan bloklar ve moloz mekanda
    # (mekan.ZamanliMekan, senaryodan); burada gorunus, efekt ve itme ----
    mk_ = MK.yukle(senaryo)

    def patla_isle(o, a, t_):
        if not a.yaratik or a.yaratik["tur"] != "creeper":
            raise ValueError("patla: yalniz creeper patlar (%s)" % a.ad)
        if YF.sisme(t_ + 1e-6, olaylar, a.ad) < 0.999:
            raise ValueError("patla: %s tam sismemis: once 'tisla' (oyunda %d tik = %.1f sn sisip patlar)"
                             % (a.ad, GD.SISME_TIK, GD.SISME_TIK / GD.TIK))
        e = None
        if mk_ is not None and hasattr(mk_, "patlamalar"):
            e = next((p_ for p_ in mk_.patlamalar if abs(p_["t"] - o["t"]) < 1e-9 and p_["aktor"] == a.ad), None)
        if e is not None:
            nx, ny, nz = e["nokta"]
            R = e["yaricap"]
            tohum = e["tohum"]
            say = {}
            for t__ in e["turler"].values():
                say[t__] = say.get(t__, 0) + 1
            tas = [k_ for k_ in sorted(say, key=lambda k_: (-say[k_], k_)) if GD.direnc(k_) >= GD.MOLOZ_TAS]
        else:                                   # blok mekan degil: blok kirilmaz
            nx, ny = float(o["patla"][0]), float(o["patla"][1])
            nz = zemin_yuksekligi(senaryo, nx, ny, t_)
            R = float(o.get("guc", GD.CREEPER_YARICAP))
            tohum = int(o.get("tohum", 1))
            tas = []
        if math.hypot(a.poz[0] - nx, a.poz[1] - ny) > 0.6 or abs(a.z - nz) > 0.6:
            raise ValueError("patla: %s patlama noktasinda degil (yazili %.2f, %.2f, %.2f; creeper %.2f, %.2f, %.2f)"
                             % (a.ad, nx, ny, nz, a.poz[0], a.poz[1], a.z))
        a.gorunur = False                       # oyunda discard
        a.patladi = True                        # artik ses de cikarmaz (gorunmez govde cukura duser)
        guc = R / GD.CREEPER_YARICAP
        import blok_kur
        efektler.append({"t": t_, "tur": "patlama", "nokta": [nx, ny, nz + 0.6], "guc": guc, "tohum": tohum,
                         "doku": (blok_kur.taban_doku(tas[0]) if tas else "dirt") + ".png", "kim": a.ad})
        efektler.append({"t": t_, "tur": "toz", "nokta": [nx, ny, nz], "guc": guc, "tohum": tohum,
                         "ruzgar": list(senaryo.get("ruzgar", [0.0, 0.0])), "kim": a.ad})
        sarsinti.append(t_)
        # itme (hurtEntities): bloklar henuz yerinde
        mc = (nx, nz, -ny)
        once = t_ - 1e-6
        kati = ((lambda q: mk_.kati_mi((q[0], -q[2], q[1]), saydam_gecer=False, t=once))
                if mk_ is not None else (lambda q: False))
        for h in aktorler.values():
            if h is a or not h.gorunur:
                continue
            en, boy, goz = OK.boyut(h)
            ayak = (h.poz[0], h.z, -h.poz[1])
            if math.dist(ayak, mc) > 2.0 * R:
                continue
            kutu = (ayak[0] - en / 2, ayak[1], ayak[2] - en / 2, ayak[0] + en / 2, ayak[1] + boy, ayak[2] + en / 2)
            r_ = GD.itme(mc, R, ayak, en, boy, goz, GD.gorunurluk(kati, mc, kutu))
            if r_ is None or r_[1] <= 1e-6:
                continue
            (vx, _vy, vz), k = r_
            h.itme = [h.itme[0] + vx * GD.TIK, h.itme[1] - vz * GD.TIK]      # Minecraft z -> Blender -y
            if h.yaratik and h.yaratik["tur"] not in ("zombi", "iskelet"):
                continue                        # dort ayakli: yalniz itilir (aktorun pozlari yok)
            if k >= GD.PATLAMA_DUSURME and not h.yaratik:
                h.tepki.append({"anim": film_poz.ONEK + "dus", "bas": t_, "hiz": 1.0, "ad": "dus",
                                "sure": 1e6, "tut": True, "giris": 0.06})
                efektler.append({"t": t_ + DUSUS_SES["dus"], "tur": "dusus", "nokta": [h.poz[0], h.poz[1], h.z]})
                h.dusuler.append((t_, "dus"))
            else:
                h.tepki.append({"anim": "animation.aktor.darbe", "bas": t_, "sure": 0.4})
                if akici:
                    yb = math.hypot(vx, vz) or 1.0
                    sg = sag_yon(h.aci)
                    yan = max(-1.0, min(1.0, -((vx / yb) * sg[0] + (-vz / yb) * sg[1])))
                    h.irkilmeler.append({"guc": min(1.0, 0.5 + k), "yan": round(yan, 4), "bas": t_})
    i = 0
    for f, t in enumerate(harita):
        dt = t - harita[f - 1] if f else 1.0 / fps
        while i < len(olaylar) and olaylar[i]["t"] <= t + 1e-9:
            o = olaylar[i]
            i += 1
            if "anlat" in o:
                yazilar.append({"t": o["t"], "sure": o.get("sure", yazi_suresi(o["anlat"])),
                                "metin": o["anlat"], "tur": "anlat"})
                continue
            if "baslik" in o:
                yazilar.append({"t": o["t"], "sure": o.get("sure", 2.5), "metin": o["baslik"],
                                "tur": "baslik"})
                continue
            if "efekt" in o and o["efekt"] in YENI_EFEKT:
                # dovus efektleri (dovus_efekt.py): ayarlari olayin kendisinde
                e_ = {k_: v_ for k_, v_ in o.items() if k_ not in ("efekt", "aktor")}
                e_.update({"tur": o["efekt"], "nokta": list(o["nokta"]) if "nokta" in o else None})
                efektler.append(e_)
                if o["efekt"] == "patlama":
                    sarsinti.append(o["t"])
            elif "efekt" in o:
                efektler.append({"t": o["t"], "tur": o["efekt"], "nokta": list(o["nokta"])})
            if "blok_kir" in o:
                # pencere (kirilma.py): bloklar mekandan kalkar, camlar savrulur,
                # digerleri oyunun kirilma parcaciklariyla dagilir
                efektler.extend(kirma_efektleri(senaryo, o, aktorler))
            if "aktor" not in o:
                continue                      # sahne olayi (kapi, goz): Blender kurucusu okur
            a = aktorler[o["aktor"]]
            if isinstance(o.get("saldir"), str) and not (a.can is not None and a.can.olum is not None
                                                          and o["t"] > a.can.olum + 1e-9):
                # kalkan_film.py: hedefli vurus. Menzil Mob.isWithinMeleeAttackRange;
                # etkin kalkan 90 derece icinde karsilar ve saldirani geri iter
                h = aktorler.get(o["saldir"])
                if h is None:
                    raise ValueError("saldir: hedef aktor yok: %s" % o["saldir"])
                if not KF.menzilde_mi((a.poz, OK.boyut(a)[0]), (h.poz, OK.boyut(h)[0])):
                    raise ValueError("saldir: %s %.2f sn'de %s'e menzilde degil (%.2f blok)"
                                     % (a.ad, o["t"], h.ad, math.hypot(h.poz[0] - a.poz[0], h.poz[1] - a.poz[1])))
                if (h.kalkan_aralik and KF.etkin(t, h.kalkan_aralik)
                        and KF.bloklar(h.aci, (getattr(h, "bas", None) or [0.0])[0], h.poz, a.poz)):
                    yb = math.hypot(a.poz[0] - h.poz[0], a.poz[1] - h.poz[1]) or 1.0
                    # kullanici (2026-11-30): oyunun geri sicramasi yerine sendeleme
                    a.sendele = {"t0": t, "bas": list(a.poz),
                                 "yon": ((a.poz[0] - h.poz[0]) / yb, (a.poz[1] - h.poz[1]) / yb)}
                    a.sendele_t0 = t
                    efektler.append({"t": t, "tur": "kalkan_blok", "kim": h.ad,
                                     "nokta": [(a.poz[0] + h.poz[0]) / 2, (a.poz[1] + h.poz[1]) / 2, h.z + 1.2]})
                    if akici:
                        h.irkilmeler.append({"guc": 0.35, "yan": 0.0, "bas": t})
                else:
                    efektler.append({"t": t, "tur": "zombi_vurus", "kim": a.ad, "hedef": h.ad,
                                     "nokta": [h.poz[0], h.poz[1], h.z + 1.2]})
                    if h.can is not None:
                        h.can.vur(t, KF.ZOMBI_HASAR)
                    else:
                        h.tepki.append({"anim": "animation.aktor.darbe", "bas": t, "sure": 0.4})
                        if akici:
                            h.irkilmeler.append({"guc": 0.8, "yan": 0.0, "bas": t})
            if a.can is not None and a.can.olum is not None and o["t"] > a.can.olum + 1e-9:
                # olen yaratik: yuruyus, bakis ve uretecin (ordu, suru) olaylari
                # sessizce duser; elle yazilmis bir eylem yapilamaz
                eylem_ = sorted(k_ for k_ in o if k_ not in OLU_SESSIZ)
                if eylem_ and "_ordu" not in o and "_suru" not in o:
                    raise ValueError("%s %.3f sn'de oldu (oka vuruldu); %.3f sn'deki olayi yapamaz: %s"
                                     % (a.ad, a.can.olum, o["t"], ", ".join(eylem_)))
                continue
            if "bak" in o:
                h = o["bak"]
                if isinstance(h, str):
                    a.hedef_aci = yon_aci(a.poz, aktorler[h].poz)
                    a.bak_kim = h
                elif isinstance(h, (list, tuple)):
                    a.hedef_aci = yon_aci(a.poz, h)    # bir noktaya bak (cukur)
                else:
                    a.hedef_aci = float(h)
            if "dovus" in o:
                a.dovus = bool(o["dovus"])     # dovus haline gir / cik (kimlik)
            if "bak_bas" in o:
                b_ = o["bak_bas"]
                a.bas_nokta = None if b_ is None else [float(b_[0]), float(b_[1]), float(b_[2])]
            if "gizle" in o:
                a.gorunur = False
            if "goster" in o:
                a.gorunur = True
            if o.get("patla") is not None:
                patla_isle(o, a, t)
            if o.get("asa_parla") is not None:
                if YF.silah_adi(a.v, a.yaratik) != AS.AD:
                    raise ValueError("asa_parla: %s'in elinde Ay Isigi Asasi yok (\"silah\": \"%s\")" % (a.ad, AS.AD))
                AS.parlamalar([o], a.ad)            # sure 0 ya da eksi: HATA
            if o.get("buyu") is not None and not AL.alinli_mi(a.v):
                raise ValueError("buyu: %s'in alin isareti yok (aktorde \"alin\": true, Zisa)" % a.ad)
            if "isinlan" in o:
                # mor flas eski yerde, yeni yerde belirme (gucun gostergesi)
                efektler.append({"t": t, "tur": "isik", "nokta": [a.poz[0], a.poz[1], a.z + 1.0]})
                a.poz = [float(o["isinlan"][0]), float(o["isinlan"][1])]
                a.itme = [0.0, 0.0]
                efektler.append({"t": t, "tur": "isik", "nokta": [a.poz[0], a.poz[1], a.z + 1.0]})
                if isinstance(o.get("yuz"), str):
                    a.aci = yon_aci(a.poz, aktorler[o["yuz"]].poz)   # belirdigi an yuzu donuk
                    a.hedef_aci = None
            if "esya" in o:
                a.esya = o["esya"]
            if "silah_goster" in o:
                a.silah_gorunur = bool(o["silah_goster"])
            if "durus" in o:
                a.durus_onceki, a.durus_t = a.durus or "_set", t
                a.durus = o["durus"]
            if "z" in o:
                # sayi: elle yukseklik (cukura dustu); null: zemini izle
                a.taban_z = None if o["z"] is None else float(o["z"])
            if "poz" in o:
                ad_p = film_poz.ONEK + o["poz"]
                if ad_p not in pozlar:
                    raise ValueError("film pozu yok: %s" % o["poz"])
                hz = float(o.get("hiz", 1.0))
                uz = pozlar[ad_p]["animation_length"] / hz
                # "atla": poz bu kadar saniye ONCE baslamis gibi (film Baris
                # zaten yerde yatarken acilir -- dususu gorunmez)
                giris_ = float(o.get("giris", POZ_GIRIS))
                if akici:
                    # poz devri: ayni anda biten poz, yenisi TAM girene kadar
                    # tutulur -- gecis iki poz arasinda olur. Yoksa ikisi tabanin
                    # ustune yarim yarim karisiyor, arada ayakta durus one
                    # cikiyordu (Part 1 onizlemesi: Baris dogrulurken bir an
                    # kalkip geri yatti; kitap pozlarinda kol bir an dustu)
                    for rr in a.tepki:
                        son_ = rr["bas"] + rr["sure"] - GECIS
                        if rr.get("ad") and abs(son_ - t) < 1e-6:
                            rr["sure"] += giris_
                a.tepki.append({"anim": ad_p, "bas": t - float(o.get("atla", 0.0)), "hiz": hz, "ad": o["poz"],
                                "sure": 1e6 if o.get("tut") else uz,
                                "tut": True, "giris": giris_})
            if "poz_bitir" in o:
                yeni_ = [r_ for r_ in a.tepki if akici and r_.get("ad") and abs(r_["bas"] - t) < 1e-6]
                for rr in a.tepki:
                    if rr.get("ad") and rr not in yeni_ and (o["poz_bitir"] is True or rr["ad"] == o["poz_bitir"]):
                        rr["sure"] = min(rr["sure"], t - rr["bas"] + GECIS)
                        if yeni_:          # yeni poz once yazilmis: o girene kadar tut
                            rr["sure"] += max(r_.get("giris", POZ_GIRIS) for r_ in yeni_)
            if "zipla" in o:
                # Minecraft ziplamasi (0,42 blok/tik) ve hedef noktaya inecek
                # yatay hiz; yalniz blok mekanda (kulubenin verandasindan inis:
                # kullanici "atlasin"). "guc": dusey hiz carpani.
                if not blok:
                    raise ValueError("zipla yalniz blok mekanda (mekan: bataklik/hanedan)")
                hx, hy = float(o["zipla"][0]), float(o["zipla"][1])
                z0 = a.zemin if a.zemin is not None else a.kat
                v0 = H.ZIPLA_TIK * float(o.get("guc", 1.0))
                zh = zemin_yuksekligi(senaryo, hx, hy, t, ust=z0 + 1.0)
                # yatay konum kalkistan beri gecen zamana bagli (dusey yorunge
                # gibi): artimla ilerletilince bir kare once basliyor, hedefi
                # 0,26 blok asiyordu (olculdu)
                # akici: kalkis olayin karesinde baslamis sayilir (bir kare
                # once). Yoksa o kare yerinde kalip sonra hizlaniyordu:
                # yurumeden atlayista 2,6 -> 0 -> 2,6 blok/sn (denetim, 78)
                t_k = t - dt if akici else t
                # tavan (2026-11-30, pencereden atlayis): bas bloga degince
                # durur; hic degmeyen ziplamada None, hesap bire bir eskisi
                tv, T = ziplama_tavani(MK.yukle(senaryo), list(a.poz), (hx, hy), z0, v0, zh, t_k,
                                       OK.boyut(a)[1])
                a.zipla = {"t0": t_k, "bas": list(a.poz), "hedef": [hx, hy], "T": T}
                a.havada = {"t0": t_k, "z0": z0, "v0": v0, "tavan": tv}
                a.yuru = None
                a.yuru_v = 0.0
                a.yuru_yon = None
                a.hedef_aci = yon_aci(a.poz, (hx, hy))
            if "git" in o:
                g = o["git"]
                a.yuru = ({"hedef": g} if isinstance(g, str) else {"nokta": [float(g[0]), float(g[1])]})
                if isinstance(g, str):
                    a.bak_kim = g
                a.yuru["hiz"] = float(o["adim"]) if "adim" in o else (KOS if o.get("kos") else YURU)
                if o.get("varinca_bak"):
                    # varinca o aktore don (suru: halkada yer degistiren hedefe bakar)
                    a.yuru["varinca_bak"] = o["varinca_bak"]
            if "vur" in o:
                hedef = aktorler.get(o.get("hedef")) if o.get("hedef") else None
                vur_aci = yon_aci(a.poz, hedef.poz) if hedef else (a.hedef_aci if a.hedef_aci is not None else a.aci)
                a.hedef_aci = vur_aci
                s = vurus_sec(setler, o.get("set") or a.set, o["vur"], a, t)
                hiz = float(o.get("hiz", 1.0))
                a.eylem = {"anim": s["anim"], "bas": t, "sure": s["sure"] / hiz, "hiz": hiz,
                           "iz": s["iz"], "cikis": list(a.poz), "aci": vur_aci,
                           "dikey": o["vur"] == "hava" or s.get("dikey", False),
                           "fazlar": s["fazlar"], "hedef": hedef, "vuruldu": set(),
                           "kan": bool(o.get("kan")), "dusur": o.get("dusur"),
                           "iz_carpan": float(o.get("hamle", 1.0)), "itme": float(o.get("itme", 1.0))}
                a.seri["son"] = t + s["sure"] / hiz
                a.yuru = None
                a.yuru_v = 0.0
                if hedef:
                    a.bak_kim = hedef.ad
                a.savun_bitis = -1
            if "savun" in o:
                sure = float(o["savun"]) if not isinstance(o["savun"], bool) else 1.1
                a.savun_bitis = t + sure
                a.tepki.append({"anim": "animation.aktor.savun", "bas": t, "sure": sure, "tut": True})
            if "kacin" in o:
                yon = o["kacin"]
                on = on_yon(a.aci)
                sg = sag_yon(a.aci)
                d = {"geri": (-on[0], -on[1]), "sag": sg, "sol": (-sg[0], -sg[1])}[yon]
                a.eylem = {"kacin": d, "bas": t, "sure": KACIN_SN, "cikis": list(a.poz)}
                a.tepki.append({"anim": "animation.aktor.kacin_" + yon, "bas": t, "sure": 0.35})
            if "soyle" in o:
                sure = o.get("sure", yazi_suresi(o["soyle"]))
                yazilar.append({"t": o["t"], "sure": sure, "metin": o["soyle"], "tur": "soyle",
                                "isim": a.v.get("isim", a.ad.capitalize())})   # "" -> isimsiz (ana kotu)
                a.tepki.append({"anim": "animation.aktor.konus", "bas": t, "sure": sure})
        okd.nisan_et(t)                    # ok olayindan once atan hedefe doner
        # ---- donus: ani degil, en kisa yoldan DONUS_HIZI ile ----
        for a in aktorler.values():
            if a.hedef_aci is None:
                continue
            if akici:
                # yayla: yavas baslar, hizlanir, yavaslayarak oturur
                a.aci, a.aci_hiz, vardi = H.aci_yayi(a.aci, a.aci_hiz, a.hedef_aci, dt)
                if vardi:
                    a.hedef_aci = None
                continue
            fark_ = (a.hedef_aci - a.aci + 180.0) % 360.0 - 180.0
            adim_ = DONUS_HIZI * dt
            if abs(fark_) <= adim_:
                a.aci, a.hedef_aci = a.aci + fark_, None
            else:
                a.aci += math.copysign(adim_, fark_)
        # ---- hareket ----
        for a in aktorler.values():
            onceki = list(a.poz)
            if a.can is not None and a.can.olum is not None:
                a.yuru, a.eylem, a.zipla, a.hedef_aci = None, None, None, None
            if a.sendele is not None:
                # kalkana vurup sendeleyen saldirgan (kalkan_film.sendeleme_yolu;
                # kullanici: oyunun geri sicramasi degil): yerden kesilmez, yurumez
                u_ = t - a.sendele["t0"]
                d_ = KF.sendeleme_yolu(u_)
                a.poz = [a.sendele["bas"][0] + a.sendele["yon"][0] * d_,
                         a.sendele["bas"][1] + a.sendele["yon"][1] * d_]
                a.yuru, a.eylem, a.zipla = None, None, None
                if u_ >= KF.SENDELE_SURE:
                    a.sendele = None
            e = a.eylem
            if e and "kacin" in e:
                u = min(1.0, (t - e["bas"]) / e["sure"])
                y = 1 - (1 - u) * (1 - u)
                a.poz = [e["cikis"][0] + e["kacin"][0] * KACIN * y, e["cikis"][1] + e["kacin"][1] * KACIN * y]
                if u >= 1:
                    a.eylem = None
            elif e:
                yerel = (t - e["bas"]) * e["hiz"]          # animasyonun kendi zamani
                n = yerel * TICK
                iz = e["iz"]
                k = min(len(iz) - 1, int(n))
                k2 = min(len(iz) - 1, k + 1)
                w = n - int(n)
                p = [iz[k][j] + (iz[k2][j] - iz[k][j]) * w for j in range(3)]
                on, sg = on_yon(e["aci"]), sag_yon(e["aci"])
                # hamle izi formda 1,5 kat: buyuk beden buyuk adim atar
                ic_ = e.get("iz_carpan", 1.0) * a.olcek
                ham = [e["cikis"][0] + (on[0] * p[1] + sg[0] * p[0]) * ic_,
                       e["cikis"][1] + (on[1] * p[1] + sg[1] * p[0]) * ic_]
                # ARTISLA: engelde duran aktorde hamlenin kalani birikmesin
                # (mutlak konum rakibin otesinde birikip bir karede 1.7 blok
                # yana isinlaniyordu -- kamera denetimi yakaladi)
                eski = e.get("ham", e["cikis"])
                a.poz = [a.poz[0] + ham[0] - eski[0], a.poz[1] + ham[1] - eski[1]]
                e["ham"] = ham
                a.dikey = max(0.0, p[2]) * a.olcek if e["dikey"] else 0.0
                # temas yonu GERCEK konumdan: hamle rakibin otesine gecemez
                carpisma_coz(a, onceki)
                for fi, faz in enumerate(e["fazlar"]):
                    if fi in e["vuruldu"] or yerel < faz["contact"]:
                        continue
                    e["vuruldu"].add(fi)
                    h = e["hedef"]
                    if not h:
                        continue
                    if h.eylem and "kacin" in h.eylem:
                        continue                    # kacarken darbe almaz (Epic Fight'ta oyle; dovus v2)
                    if math.hypot(h.poz[0] - a.poz[0], h.poz[1] - a.poz[1]) > MENZIL * (a.olcek + h.olcek) / 2:
                        continue
                    hon = on_yon(h.aci)
                    gel = (a.poz[0] - h.poz[0], a.poz[1] - h.poz[1])
                    gb = math.hypot(*gel) or 1
                    savundu = t <= h.savun_bitis and (hon[0] * gel[0] + hon[1] * gel[1]) / gb > 0.3
                    carp = 0.35 if savundu else 1.0
                    guc = ITME * faz.get("hasar", 1) * carp * e.get("itme", 1.0)
                    h.itme = [h.itme[0] + on[0] * guc * 6, h.itme[1] + on[1] * guc * 6]
                    tur = "savun" if savundu else ("kan" if e.get("kan") else "vurus")
                    if savundu and akici:
                        ir_ = irkilme_bilgisi(h, a, faz, e, t)
                        ir_["guc"] *= 0.35            # savunan da sarsilir, az
                        h.irkilmeler.append(dict(ir_, bas=t))
                    efektler.append({"t": t, "tur": tur, "yon": list(on), "kim": a.ad, "hedef": h.ad,
                                     "nokta": [h.poz[0] - on[0] * 0.3, h.poz[1] - on[1] * 0.3, h.z + 1.15 * h.olcek]})
                    if not savundu:
                        son = fi == len(e["fazlar"]) - 1
                        if son and e.get("dusur"):
                            ad_p = film_poz.ONEK + e["dusur"]
                            h.tepki.append({"anim": ad_p, "bas": t, "hiz": 1.0, "ad": e["dusur"],
                                            "sure": 1e6, "tut": True, "giris": 0.06})
                            efektler.append({"t": t + DUSUS_SES.get(e["dusur"], 0.55), "tur": "dusus",
                                             "nokta": [h.poz[0], h.poz[1], h.z]})
                            h.dusuler.append((t, e["dusur"]))
                        else:
                            h.tepki.append({"anim": "animation.aktor.darbe", "bas": t, "sure": 0.4})
                            if akici:
                                h.irkilmeler.append(dict(irkilme_bilgisi(h, a, faz, e, t), bas=t))
                        if son:
                            sarsinti.append(t)
                if yerel >= e["sure"] * e["hiz"]:
                    a.eylem = None
                    a.dikey = 0.0
            elif a.zipla:
                u = min(1.0, (t - a.zipla["t0"]) / a.zipla["T"])
                b0, h0 = a.zipla["bas"], a.zipla["hedef"]
                a.poz = [b0[0] + (h0[0] - b0[0]) * u, b0[1] + (h0[1] - b0[1]) * u]
            elif a.yuru:
                hedef = aktorler[a.yuru["hedef"]].poz if "hedef" in a.yuru else a.yuru["nokta"]
                dur = (VARIS * (a.olcek + aktorler[a.yuru["hedef"]].olcek) / 2) if "hedef" in a.yuru else 0.05
                dx, dy = hedef[0] - a.poz[0], hedef[1] - a.poz[1]
                uz = math.hypot(dx, dy)
                if uz <= dur or (akici and uz - dur < H.VARIS_ESIK):
                    if a.yuru.get("varinca_bak"):
                        a.hedef_aci = yon_aci(a.poz, aktorler[a.yuru["varinca_bak"]].poz)
                        a.bak_kim = a.yuru["varinca_bak"]
                    a.yuru = None
                    a.yuru_v = 0.0
                    a.yuru_yon = None
                else:
                    mx, my = dx / uz, dy / uz
                    if akici:
                        # yol kavisli: hareket yonu hedefe yan ivme sinirli doner
                        # (yururken verilen yeni "git" yolu tek karede kirmasin);
                        # son 0,15 blokta dogrudan hedefe (hedefi cevrelemesin)
                        istek = (mx, my)
                        yon_ = istek if uz - dur < 0.15 else H.yon_dondur(a.yuru_yon, istek, a.yuru_v, dt)
                        cos_ = yon_[0] * istek[0] + yon_[1] * istek[1]
                        # hedef yanda/arkada kaldikca yavaslar (donus yaricapi kuculur)
                        istek_hiz = a.yuru["hiz"] * (0.35 + 0.65 * max(0.0, cos_))
                        # ivmeyle kalkar, varisa yaklasirken yavaslar
                        a.yuru_v = H.yuru_hizi(a.yuru_v, istek_hiz, uz - dur, dt)
                        adim = min(max(a.yuru_v, 0.05) * dt, uz - dur)
                        a.yuru_yon = yon_
                        mx, my = yon_
                    else:
                        adim = min(a.yuru["hiz"] * dt, uz - dur)
                    a.poz = [a.poz[0] + mx * adim, a.poz[1] + my * adim]
                    if not any(b0 <= t <= b1 for b0, b1 in bak_serbest):
                        a.hedef_aci = yon_aci((0, 0), (mx, my))
            # geri itilme: sonumlenen hiz
            if abs(a.itme[0]) + abs(a.itme[1]) > 1e-4:
                a.poz = [a.poz[0] + a.itme[0] * dt, a.poz[1] + a.itme[1] * dt]
                c_ = H.itme_sonumu(dt) if akici else 0.8
                a.itme = [a.itme[0] * c_, a.itme[1] * c_]
            # inis kaymasi (akici): yere degen ziplayisin yatay hizi soner
            if a.kayma:
                a.poz = [a.poz[0] + a.kayma[0] * dt, a.poz[1] + a.kayma[1] * dt]
                c_ = math.exp(-dt / H.INIS_KAYMA_TAU)
                a.kayma = [a.kayma[0] * c_, a.kayma[1] * c_]
                if abs(a.kayma[0]) + abs(a.kayma[1]) < 1e-3:
                    a.kayma = None
            carpisma_coz(a, onceki)
            yol = math.hypot(a.poz[0] - onceki[0], a.poz[1] - onceki[1])
            yuruyor = a.eylem is None and yol > 1e-4
            a.mesafe += yol if yuruyor else 0.0
            hedef_h = min(1.3, (yol / dt) / YURU) if yuruyor else 0.0
            a.hizli += (hedef_h - a.hizli) * 0.35
            a.tepki = [r for r in a.tepki if t - r["bas"] <= r["sure"] + GECIS]
            # zemin: ayagin altindaki en yuksek blok. Basamaga CIKIS aninda
            # (Minecraft'taki gibi; yumusatilinca ayak basamagin icine giriyordu),
            # INIS ZEMIN_SURE ile yumusak (hikaye zamani)
            if blok:
                # Blok mekan: yukari basamaga aninda (Minecraft), asagi YER
                # CEKIMIYLE (verandadan atlayis, basamaktan inis). Inen hizli
                # gelirse diz cokmesi ve ses.
                hz_ = zemin_yuksekligi(senaryo, a.poz[0], a.poz[1], t,
                                       ust=a.zemin if a.zemin is not None else a.kat)
                if a.zemin is None:
                    a.zemin = hz_
                elif a.havada or hz_ < a.zemin - 1e-6:
                    if not a.havada:              # kenardan yurudu: bir onceki karede dusmeye basladi
                        a.havada = {"t0": t - dt, "z0": a.zemin, "v0": 0.0}
                    yeni, vz = H.yorunge(a.havada["z0"], a.havada["v0"], t - a.havada["t0"],
                                         a.havada.get("tavan"))
                    if vz <= 0 and yeni <= hz_:
                        if -vz > H.INIS_ESIK and not a.patladi:
                            a.inisler.append({"bas": t, "guc": min(1.0, -vz / 16.0)})
                            efektler.append({"t": t, "tur": "dusus", "ses": "inis", "nokta": [a.poz[0], a.poz[1], hz_]})
                        if akici and a.zipla:
                            # yere degme iki kare arasinda: o karenin degmeden
                            # sonraki parcasi da kayar (yoksa yatay yol hedefte
                            # kesilip bir kare yavas, sonra yine hizli -- denetim)
                            zp = a.zipla
                            v_ = [(zp["hedef"][0] - zp["bas"][0]) / zp["T"],
                                  (zp["hedef"][1] - zp["bas"][1]) / zp["T"]]
                            asim = max(0.0, t - (zp["t0"] + zp["T"]))
                            tau_ = H.INIS_KAYMA_TAU
                            k_ = tau_ * (1.0 - math.exp(-asim / tau_))
                            a.poz = [a.poz[0] + v_[0] * k_, a.poz[1] + v_[1] * k_]
                            c_ = math.exp(-asim / tau_)
                            a.kayma = [v_[0] * c_, v_[1] * c_]
                        a.zemin, a.havada, a.zipla = hz_, None, None
                    else:
                        a.zemin = yeni
                else:
                    a.zemin = hz_
            else:
                hz_ = zemin_yuksekligi(senaryo, a.poz[0], a.poz[1], t)
                if a.zemin is None or hz_ >= a.zemin:
                    a.zemin = hz_
                else:
                    a.zemin += (hz_ - a.zemin) * (1.0 - math.exp(-dt / ZEMIN_SURE))
            a.z = (a.taban_z if a.taban_z is not None else a.zemin) + a.dikey
            ek_ = {}
            if akici:
                bas_takip_adimi(a, aktorler, dt)
                a.irkilmeler = [r for r in a.irkilmeler
                                if t - r["bas"] <= 0.6 + (H.IRK_BAS_GECIKME if a.sirali_irk else 0.0)]
                ek_ = {"bas": list(a.bas), "bob": H.adim_cokmesi(a.mesafe, a.hizli, a.olcek),
                       "irk": [dict(r) for r in a.irkilmeler]}
                if a.kimlik:
                    ek_["dovus"] = a.dovus
                a.inisler = [r for r in a.inisler if t - r["bas"] <= 0.6]
                if a.inisler:
                    ek_["inis"] = [dict(r) for r in a.inisler]
                    ek_["bob"] += sum(H.inis_cokmesi(t - r["bas"], r["guc"], a.olcek, bool(a.diz))[0]
                                      for r in a.inisler)
            if a.can is not None:
                # olum.py: kirmizi (hurtTime/deathTime), yan yatis, 20 tikte puf
                kal_ = a.can.kaldirilma()
                if kal_ is not None and t >= kal_ - 1e-9 and not a.puf_yapildi:
                    a.puf_yapildi = True
                    a.gorunur = False
                    en_, boy_, _ = OK.boyut(a)
                    efektler.append({"t": kal_, "tur": "puf", "nokta": [a.poz[0], a.poz[1], a.z],
                                     "en": en_, "boy": boy_, "kim": a.ad})
                ek_["kirmizi"] = a.can.kirmizi_mi(t)
                ek_["olum"] = round(a.can.devrilme(t), 4)
            if a.v.get("zirh"):
                # pelerin.py: bob'un hedefi yalniz yerdeyken (updateBob: onGround)
                ek_["yerde"] = a.havada is None and a.dikey <= 1e-6
            if a.sendele_t0 is not None and t - a.sendele_t0 < KF.SENDELE_BITIS:
                ek_["sendele"] = a.sendele_t0       # kalkan_film.sendeleme_pozu (Blender)
            a.kayit.append(dict(ek_, **{"t": t, "x": a.poz[0], "y": a.poz[1], "z": a.z, "aci": a.aci,
                            "eylem": dict(a.eylem) if a.eylem and "anim" in a.eylem else None,
                            "tepki": [dict(r) for r in a.tepki], "mesafe": a.mesafe,
                            "hizli": a.hizli, "gorunur": a.gorunur, "esya": a.esya, "durus": a.durus,
                            "durus_onceki": a.durus_onceki, "durus_t": a.durus_t,
                            "silah": a.silah_gorunur}))
        okd.adim(f, t, ok_isabet, ok_savustu, ok_hazirlan, ok_bloklandi)
    if oklar is not None:
        oklar.extend(okd.kayit())
    # altyazi FILM zamaninda: agir cekimde yazi da uzun kalir
    for y in yazilar:
        y["t"] = kare_bul(harita, y["t"]) / fps
    if suz:
        tek_kare_donus_suz(aktorler)
    toprak_parcalari(senaryo, olaylar, aktorler, harita, pozlar, efektler, sarsinti)
    return aktorler, efektler, yazilar, sarsinti


def tek_kare_donus_suz(aktorler):
    """Bir karede donup bir sonraki karede geri gelen govde acisini komsusuna
    esitler; {aktor: [kare, ...]} (1 tabanli) doner. Baska hicbir kare degismez.

    v7.99.12 denetimi: El-Harkos'un 592'de baslayan yuruyusu carpisma yuzunden
    hedefe 5 cm kala takiliyor, bitmiyordu; yuruyus yonu her karede "bak"i
    eziyordu ve her "bak" TEK KARELIK 18 derecelik titreme birakiyordu
    (Part 1: 849, 900, 945). Kok neden (takilan yuruyus) bu bolumde
    BILEREK duzeltilmedi: duzeltmek 850-1038 ve Part 2'nin neredeyse
    tamamini degistiriyor. Bkz. SERI_SEZON1.md, bilinen hatalar."""
    duzelen = {}
    for ad, a in aktorler.items():
        k = a.kayit
        for f in range(1, len(k) - 1):
            if (abs(_aci_farki(k[f]["aci"], k[f - 1]["aci"])) > 0.5
                    and abs(_aci_farki(k[f + 1]["aci"], k[f - 1]["aci"])) < 0.5):
                k[f]["aci"] = k[f - 1]["aci"]
                duzelen.setdefault(ad, []).append(f + 1)
    return duzelen


def _aci_farki(x, y):
    return (x - y + 180.0) % 360.0 - 180.0


def _parca_kesiyor(p0, p1, c, r):
    """p0->p1 dogru parcasi c merkezli r yaricapli daireye giriyor mu."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = dx * dx + dy * dy
    if L < 1e-12:
        return False
    u = ((c[0] - p0[0]) * dx + (c[1] - p0[1]) * dy) / L
    if u <= 0.0 or u >= 1.0:
        return False                      # en yakin nokta uclarda: ici gecmedi
    return math.hypot(p0[0] + dx * u - c[0], p0[1] + dy * u - c[1]) < r


def _carpisma(a, onceki, aktorler):
    # carpisma: gorunur iki aktor 0.75 bloktan yakin olamaz (hamle izi
    # Baris'i El-Harkos'un ICINDEN geciriyordu -- onizlemede goruldu;
    # oyunda varlik carpismasi zaten bunu engelliyor)
    if a.gorunur:
        for b2 in aktorler.values():
            if b2 is a or not b2.gorunur:
                continue
            # Baris'in formu (1,5 kat): gerekli ara iki bedenin boyuyla buyur
            # (formun govdesi ve vurusta one egilisi de 1,5 kat; sabit 1.05'te
            # tirpanla vururken rakibin icine giriyordu -- hareket onizlemesi).
            # Iki aktor de normal boydayken ara birebir CARPISMA_ARA.
            ara = CARPISMA_ARA * (a.olcek + b2.olcek) / 2
            d_eski = math.hypot(onceki[0] - b2.poz[0], onceki[1] - b2.poz[1])
            d_yeni = math.hypot(a.poz[0] - b2.poz[0], a.poz[1] - b2.poz[1])
            gecti = d_eski >= ara * 0.999 and _parca_kesiyor(onceki, a.poz, b2.poz, ara)
            if (d_yeni < ara and d_yeni < d_eski) or gecti:
                # GELDIGI taraftan temas noktasinda durur: hamle tek karede
                # rakibin otesine gecebiliyor; yeni konuma gore cozmek onu
                # arkaya isinliyordu (kamera denetimi yakaladi)
                dx, dy = onceki[0] - b2.poz[0], onceki[1] - b2.poz[1]
                d = math.hypot(dx, dy) or 1.0
                a.poz = [b2.poz[0] + dx / d * ara, b2.poz[1] + dy / d * ara]


def yazi_suresi(metin):
    return max(2.5, len(metin) * 0.065)


# ============================================================
# 2. POZ -- kemik basina (donus matrisi, konum) katmanlari
# ============================================================
def kanal_pozu(anim, kemik, t):
    b = anim.get("bones", {}).get(kemik)
    if not b:
        return None
    r = B.deger(b["rotation"], t) if "rotation" in b else [0, 0, 0]
    p = B.deger(b["position"], t) if "position" in b else [0, 0, 0]
    o = B.deger(b["scale"], t) if "scale" in b else [1, 1, 1]
    return r, p, o


def durus_animi(a, setler, k=None, ad=None):
    """Bekleme animasyonu: kayittaki "durus" (ya da verilen ad); yoksa ya
    da "_set" ise setin kendi durusu."""
    ad = ad if ad is not None else (k.get("durus") if k else None)
    if ad and ad != "_set":
        return ad
    s = setler.get(a.set or "")
    return s.get("durus") if s else None


DURUS_GECIS = 0.35      # sn -- bekleme durusu degisince yumusak gecis (silah sicramasin)


NEFES_SURE = 3.6        # sn -- duran karakterin nefes dongusu
NEFES_BAS, NEFES_GOVDE, NEFES_KOL = 1.4, 0.7, 1.2   # derece


def kare_pozu(a, k, kemikler, anims, setler):
    """{kemik: (euler_derece, konum_dosya)} ve karisim agirliklari."""
    t = k["t"]
    poz = {}
    temel = durus_animi(a, setler, k)
    # YURURKEN UST BEDEN DURUSU (akici). Oyun hareket eden aktorde setin
    # tam durusundan "durus_ust"une geciyor (kol_uret.py: modified_move_speed
    # >= 0.1): bacaklar ve kok durustan cikar, yalniz yuruyusun salinimi
    # kalir. Film bunu hic yapmiyordu: Baris antitheus durusunun 21 derece
    # yana donuk kokuyle ve 12-20 derece burulmus bacaklariyla, salinim
    # USTUNE eklenerek yuruyordu -- kullanicinin gordugu "durus bozuklugu"
    # (1. bolumde de vardi).
    ust, w_ust = None, 0.0
    if a.akici and k["hizli"] > 0.01:
        s_ = setler.get(a.set or "") or {}
        if temel and temel == s_.get("durus") and s_.get("durus_ust") in anims:
            ust = s_["durus_ust"]
            w_ust = H.yumusak(min(1.0, k["hizli"] / YURU_UST_ESIK))
    eski, w_eski = None, 0.0
    if k.get("durus_onceki") and t - k.get("durus_t", -99) < DURUS_GECIS:
        eski = durus_animi(a, setler, ad=k["durus_onceki"])
        u = (t - k["durus_t"]) / DURUS_GECIS
        w_eski = 1.0 - u * u * (3 - 2 * u)
    for kem in kemikler:
        v = None
        if temel and temel in anims:
            an = anims[temel]
            uzun = an.get("animation_length", 1.0) or 1.0
            v = kanal_pozu(an, kem, t % uzun)
        if ust and w_ust > 0:
            an_u = anims[ust]
            vu = kanal_pozu(an_u, kem, t % (an_u.get("animation_length", 1.0) or 1.0)) or (
                [0, 0, 0], [0, 0, 0], [1, 1, 1])
            v0 = v or ([0, 0, 0], [0, 0, 0], [1, 1, 1])
            v = tuple([v0[j][i] * (1 - w_ust) + vu[j][i] * w_ust for i in range(3)] for j in range(3))
        if eski and eski in anims and w_eski > 0:
            an = anims[eski]
            ve = kanal_pozu(an, kem, t % (an.get("animation_length", 1.0) or 1.0)) or ([0, 0, 0], [0, 0, 0], [1, 1, 1])
            vy = v or ([0, 0, 0], [0, 0, 0], [1, 1, 1])
            v = tuple([vy[j][i] * (1 - w_eski) + ve[j][i] * w_eski for i in range(3)] for j in range(3))
        poz[kem] = [(v or ([0, 0, 0], [0, 0, 0], [1, 1, 1])), 1.0]
    # yuruyus (oyundaki animation.simsek_bot.yuru formulu)
    h = k["hizli"]
    if h > 0.01:
        # MoLang math.cos derece aliyor: cos(modified_distance_moved * 38.17)
        # Formda adim 1,5 kat uzun: ayni yolda bacak 1,5 kat yavas donmezse
        # ayak yerde kayar (olcek 1 iken bolme birebir -- eski filmler ayni).
        aci = k["mesafe"] * 38.17 / a.olcek
        for kem, isaret, genlik in (("rightLeg", 1, 40), ("leftLeg", -1, 40),
                                     ("rightArm", -1, 30), ("leftArm", 1, 30)):
            if kem in poz:
                r, p, o = poz[kem][0]
                poz[kem][0] = ([r[0] + isaret * math.cos(math.radians(aci)) * genlik * h, r[1], r[2]], p, o)
        if a.akici:
            # yurumenin govdesi: hiza gore one egilme, kollarin karsisinda
            # gogus burulmasi (bas sabit kalir), kollar govdeye surtmesin
            c_ = math.cos(math.radians(aci))
            for kem, d in (("waist", [YURU_EGIL * min(h, 1.3), 0, 0]), ("body", [0, -YURU_BURUL * h * c_, 0]),
                           ("head", [0, YURU_BURUL * h * c_, 0]), ("rightArm", [0, 0, 3.0 * h]),
                           ("leftArm", [0, 0, -3.0 * h])):
                if kem in poz:
                    r, p, o = poz[kem][0]
                    poz[kem][0] = ([r[0] + d[0], r[1] + d[1], r[2] + d[2]], p, o)
    # nefes: duran karakter heykel gibi durmasin (kullanici: "hareketler
    # donuk gibi"). Bas ve govde; kollar yalniz silahsizda (iki elle tutus
    # bozulmasin). Yururken soner. Faz aktore gore: herkes ayni anda solumaz.
    nef = max(0.0, 1.0 - min(1.0, h))
    # dovus kimligi (DOVUS_KIMLIKLERI.md): dovus halinde nefes, agirlik
    # aktarmasi ve dovuse hazir bekleme durusu karaktere gore (Ice-man
    # kipirtisiz, Baris hizli solur ve one egik, Pipos genis ve yavas...).
    # Dovus disinda her sayi bire bir eskisi.
    kim = a.kimlik if (a.akici and a.kimlik and k.get("dovus")) else None
    if nef > 0:
        faz = (sum(map(ord, str(a.v.get("skin", "")) + str(a.v.get("isim", "")))) % 97) / 97 * 2 * math.pi
        sn = math.sin(2 * math.pi * t / (kim["nefes_sure"] if kim else NEFES_SURE) + faz)
        sn2 = 0.0
        ng = kim["nefes_genlik"] if kim else 1.0
        ekler = [("head", NEFES_BAS * ng, 0), ("body", NEFES_GOVDE * ng, 0)]
        if not a.v.get("silah"):
            ekler += [("rightArm", NEFES_KOL * ng, 2), ("leftArm", -NEFES_KOL * ng, 2)]
        if a.akici:
            # agirlik bir ayaktan otekine yavasca aktarilir (heykel gibi durmaz)
            ekler += [("waist", AGIRLIK_SALINIM * (kim["salinim"] if kim else 1.0), 2)]
            sn2 = math.sin(2 * math.pi * t / AGIRLIK_SURE + faz * 1.7)
        for kem, gen, eks in ekler:
            if kem in poz:
                r, p, o = poz[kem][0]
                r = list(r)
                r[eks] += gen * (sn2 if a.akici and kem == "waist" else sn) * nef
                poz[kem][0] = (r, p, o)
        if kim:
            # dovuse hazir bekleme durusu: dururken tam, yururken soner
            for kem, d in kim["bekleme"].items():
                if kem in poz:
                    r, p, o = poz[kem][0]
                    poz[kem][0] = ([r[i] + d[i] * nef for i in range(3)], p, o)
    katman = []
    e = k["eylem"]
    if e:
        yerel = (t - e["bas"]) * e["hiz"]
        sure = e["sure"] * e["hiz"]
        w = min(1.0, yerel / GECIS, max(0.0, (sure - yerel) / GECIS)) if sure > 0 else 1.0
        if a.akici:
            w = H.yumusak(w)
        katman.append((e["anim"], yerel, max(0.0, w)))
    for r in k["tepki"]:
        yerel = t - r["bas"]
        if r.get("tut"):
            w = min(1.0, yerel / r.get("giris", 0.08), max(0.0, (r["sure"] - yerel) / GECIS))
        else:
            w = min(1.0, max(0.0, (r["sure"] + GECIS - yerel) / GECIS))
        w = max(0.0, min(1.0, w))
        katman.append((r["anim"], yerel * r.get("hiz", 1.0), H.yumusak(w) if a.akici else w))
    return poz, katman


YURU_EGIL = 4.0          # derece: yururken one egilme (kosuda 1,3 kat)
YURU_UST_ESIK = 0.5      # bu yurume oraninda ust beden durusuna tam gecilmis olur
YURU_BURUL = 5.0         # derece: gogus burulmasi
AGIRLIK_SALINIM = 0.9    # derece: duran karakterin agirlik aktarmasi
AGIRLIK_SURE = 5.3       # sn


def kare_ekleri(a, k, katman):
    """Katmanlar karistiktan SONRA eklenen acilar (akici): basin hedefe
    bakmasi ve darbe irkilmesi. {kemik: [x, y, z]} derece. Bas takibi
    vurusta azalir (vurusun kendi basi var), film pozunda kalkar (poz
    basi yonetir: kagida bakmak, yere yatmak)."""
    if not a.akici:
        return {}
    w_eylem = max([w for an, _, w in katman if k.get("eylem") and an == k["eylem"]["anim"]] or [0.0])
    # "_bas_serbest" poz basi yonetmez (eller_arkada): bas takibi surer
    P_ = film_pozlari(True)
    w_film = max([w for an, _, w in katman if isinstance(an, str) and an.startswith(film_poz.ONEK)
                  and not P_.get(an, {}).get("_bas_serbest")] or [0.0])
    wt = max(0.0, 1.0 - 0.7 * w_eylem - w_film)
    ek = {}
    yaw, pitch = k.get("bas", (0.0, 0.0))
    if wt > 0:
        ek["head"] = [pitch * wt, yaw * wt, 0.0]
    for r in k.get("irk", []):
        for kem, v in H.irkilme(k["t"] - r["bas"], r["guc"], r["yan"], getattr(a, "sirali_irk", False)).items():
            e0 = ek.setdefault(kem, [0.0, 0.0, 0.0])
            ek[kem] = [e0[i] + v[i] for i in range(3)]
    for r in k.get("inis", []):
        for kem, v in H.inis_cokmesi(k["t"] - r["bas"], r["guc"], a.olcek, bool(a.diz))[1].items():
            e0 = ek.setdefault(kem, [0.0, 0.0, 0.0])
            ek[kem] = [e0[i] + v[i] for i in range(3)]
    return ek


# ============================================================
# 3. KAMERA -- cekim.js kameraNoktasi'nin karsiligi
# ============================================================
def kamera_noktasi(aci, A, Bp, ilerleme=0.0, taraf=1, a0=None):
    """A, Bp: (x, y, z, bakis_acisi[, olcek]). Doner (kamera, bakilan) Blender koordinati.
    taraf: -1 kamerayi a->b ekseninin obur yanina alir (180 derece kilidi
    kamera_izi'de). a0: yorungenin baslangic acisi (cekim basinda sabit).
    olcek: aktorun boy carpani (Baris'in formu 1,5 -- form_model.py). Basa
    bagli yukseklik ve uzakliklar onunla carpilir; iki kisilik cekimde
    buyuk olaninki. Olcek 1 iken her sayi birebir eskisi (1.0 ile carpim)."""
    ax, ay, az, aaci = A[:4]
    sa = A[4] if len(A) > 4 else 1.0
    sb = (Bp[4] if len(Bp) > 4 else 1.0) if Bp else sa
    s2 = max(sa, sb)
    bas = (ax, ay, az + 1.62 * sa)
    if Bp:
        bx, by, bz = Bp[:3]
        orta = ((ax + bx) / 2, (ay + by) / 2, (az + bz) / 2)
        dx, dy = bx - ax, by - ay
        ara = math.hypot(dx, dy) or 1e-6
        eksen = (dx / ara, dy / ara)
    else:
        orta = (ax, ay, az)
        ara = 0.0
        eksen = on_yon(aaci)
    dik = (eksen[1] * taraf, -eksen[0] * taraf)
    if aci == "genis":
        u = max(6 * s2, ara * 1.6)
        return (orta[0] + dik[0] * u, orta[1] + dik[1] * u, orta[2] + 2.8 * s2), (orta[0], orta[1], orta[2] + 1.0 * s2)
    if aci == "yan":
        # 1.5: kacan/hamle yapan aktor yumusak takipte de kadrajda kalsin
        u = max(3.8 * s2, ara * 1.6)
        return (orta[0] + dik[0] * u, orta[1] + dik[1] * u, orta[2] + 1.5 * s2), (orta[0], orta[1], orta[2] + 1.2 * s2)
    if aci == "omuz":
        # yanal 1.6 / geri 2.0: B'ye bakis cizgisi A'nin yanindan en az
        # 0.55 blok gecer (gövde yari genisligi 0.25 + kol). 0.9 / 2.2'de
        # 0.29'du: B, A'nin omzunun ARKASINDA kaliyordu (onizleme).
        # aktorler yakinken (1 blok) 1.6 yetmiyordu: yanal kayma B'ye bakis
        # cizgisini A'dan en az 0.75 blok uzak tutacak kadar (1.6-2.4)
        yanal = min(2.4, max(1.6, 0.75 * (2.0 + ara) / max(ara, 0.5))) * sa
        kam = (ax - eksen[0] * 2.0 * sa + dik[0] * yanal, ay - eksen[1] * 2.0 * sa + dik[1] * yanal, az + 2.0 * sa)
        bak = (Bp[0], Bp[1], Bp[2] + 1.62 * sb) if Bp else (ax + eksen[0] * 5, ay + eksen[1] * 5, az + 1.62 * sa)
        return kam, bak
    if aci == "yakin":
        on = eksen if Bp else on_yon(aaci)
        return (bas[0] + on[0] * 2.0 * sa, bas[1] + on[1] * 2.0 * sa, bas[2] + 0.1 * sa), (bas[0], bas[1], bas[2] - 0.15 * sa)
    if aci == "ust":
        return (orta[0] + 0.01, orta[1], orta[2] + 9 * s2), orta
    if aci == "dusuk":
        if Bp:
            # YANDAN alcak: A'nin onune 2.6 blok koymak, dovus mesafesinde
            # (1-2 blok) kamerayi B'nin ARKASINA atiyordu -- B kadraji kapatti.
            # bakis A'nin basi ile B arasina (A'ya yakin): yalniz A'nin basina
            # bakinca B kadraj kenarina kaciyordu (ilk delisin ikinci acisi)
            return ((ax + eksen[0] * 0.5 + dik[0] * 2.5 * s2, ay + eksen[1] * 0.5 + dik[1] * 2.5 * s2, az + 0.3),
                    (ax * 0.6 + bx * 0.4, ay * 0.6 + by * 0.4, bas[2] + 0.1 * sa))
        on = on_yon(aaci)
        return ((ax + on[0] * 2.6 * sa + dik[0] * 0.8 * sa, ay + on[1] * 2.6 * sa + dik[1] * 0.8 * sa, az + 0.3),
                (bas[0], bas[1], bas[2] + 0.2 * sa))
    if aci == "yorunge":
        r = max(4.5 * s2, ara * 1.3)
        a0 = (math.atan2(dik[0], dik[1]) if a0 is None else a0) + ilerleme * math.pi * 2
        return (orta[0] + math.sin(a0) * r, orta[1] + math.cos(a0) * r, orta[2] + 2.2 * s2), (orta[0], orta[1], orta[2] + 1.1 * s2)
    if aci == "takip":
        on = on_yon(aaci)
        return ((ax - on[0] * 4 * sa + dik[0] * 0.6 * sa, ay - on[1] * 4 * sa + dik[1] * 0.6 * sa, az + 2.4 * sa),
                (bas[0] + on[0] * 2 * sa, bas[1] + on[1] * 2 * sa, bas[2]))
    if aci == "goz":
        # aktorun gozunden (POV): bakilan B ya da baktigi yon. Kamera BAKIS
        # yonunde basin disina konur: aktor hedefe donerken (540 derece/sn)
        # yuzunun yonuyle konmus kamera kendi kafasinin icinde kaliyordu.
        bak = (Bp[0], Bp[1], Bp[2] + 0.3 * sb) if Bp else (ax + on_yon(aaci)[0] * 5, ay + on_yon(aaci)[1] * 5, az + 1.0 * sa)
        bx_, by_ = bak[0] - ax, bak[1] - ay
        n_ = math.hypot(bx_, by_) or 1e-6
        on = (bx_ / n_, by_ / n_)
        kam = (ax + on[0] * 0.4 * sa, ay + on[1] * 0.4 * sa, az + 1.55 * sa)
        return kam, bak
    if aci == "yakin_on":
        # aktorun yuzune, kendi baktigi yonden (B'siz yakin plan)
        on = on_yon(aaci)
        # 2 blok: bas + omuzlar (1.4'te yuz kadraji tasiyordu -- onizleme)
        return (bas[0] + on[0] * 2.2 * sa, bas[1] + on[1] * 2.2 * sa, bas[2] + 0.05 * sa), (bas[0], bas[1], bas[2] - 0.15 * sa)
    raise ValueError("kamera acisi yok: %s" % aci)


KAMERA_TAKIP = 0.12           # s -- hareketli cekimde kameranin yumusak takip suresi
KAMERA_SABIT = {"elle", "goz", "ust"}


def kamera_izi(senaryo, aktorler):
    """Kare basina (kamera, bakilan, lens, yatik_derece, odak_aktor|None).
    Kesme zamanlari HIKAYE zamaninda (agir cekimle uyumlu).
    Atis alanlari: aci, a, b, gecis, lens, yatik (derece, ufku egik),
    odak (aktor adi: alan derinligi o aktore), kam/bak (aci "elle":
    mutlak Blender noktalari; bak aktor adi da olabilir), kaydir
    ([dx, dy, dz] /sn: elle atista yavas kayma), hedef ([x, y, z]:
    "goz" acisinda bakilan nokta), taraf (+1/-1: 180 derece kilidini ez).

    v7.99.10 (kamera denetimi + onizleme):
      * 180 KILIDI: iki kisilik cekimde kamera, o cift icin ilk kurulan
        tarafta kalir (senaryo "kural180_serbest" araliginda serbest).
        Ilk surumde a/b sirasi degisen her cekim eksenin obur yanina
        geciyordu.
      * YORUNGE acisi cekim basinda sabitlenir (aktorler hareket edince
        ziplamasin).
      * YUMUSAK TAKIP: hareketli cekimlerde kamera ve bakis noktasi
        KAMERA_TAKIP surede yetisir (hamlede kamera bir karede metrelerce
        sicriyordu); her kesmede sifirlanir."""
    fps = senaryo.get("fps", 24)
    atislar = sorted(senaryo.get("kamera", []), key=lambda c: c["t"])
    kare = len(next(iter(aktorler.values())).kayit)
    harita = zaman_haritasi(senaryo)
    serbest = senaryo.get("kural180_serbest", [])
    cikti = []
    taraflar, atis_ayar = {}, {}

    def kayit(ad, f):
        r = aktorler[ad].kayit[min(f, len(aktorler[ad].kayit) - 1)]
        return (r["x"], r["y"], r["z"], r["aci"], aktorler[ad].olcek)

    def taraf_isareti(a, b, kp):
        ex, ey = b[0] - a[0], b[1] - a[1]
        return 1 if ex * (kp[1] - a[1]) - ey * (kp[0] - a[0]) > 0 else -1

    def nokta(c, f, no):
        tt = harita[min(f, len(harita) - 1)]
        if c["aci"] == "elle":
            ge = tt - c["t"]
            kd = c.get("kaydir", [0, 0, 0])
            kam = tuple(c["kam"][i] + kd[i] * ge for i in range(3))
            b = c["bak"]
            if isinstance(b, str):
                r = aktorler[b].kayit[f]
                b = (r["x"], r["y"], r["z"] + c.get("bak_yuks", 1.3 * aktorler[b].olcek))
            return kam, tuple(b)
        A = kayit(c["a"], f) if c.get("a") else None
        B_ = kayit(c["b"], f) if c.get("b") else None
        if c["aci"] == "goz" and c.get("hedef"):
            h = c["hedef"]
            B_ = (h[0], h[1], h[2] - 0.3, 0)
        ay = atis_ay(c, f, no, A, B_)
        u = (tt - c["t"]) / c.get("sure", 4.0) if c["aci"] == "yorunge" else 0.0
        kam, bak = kamera_noktasi(c["aci"], A, B_, u, ay["taraf"], ay.get("a0"))
        # kam_dz / bak_dz: kalibin yuksekligini ez (orn. diz cokmus konu)
        if c.get("kam_dz") or c.get("bak_dz"):
            kam = (kam[0], kam[1], kam[2] + c.get("kam_dz", 0.0))
            bak = (bak[0], bak[1], bak[2] + c.get("bak_dz", 0.0))
        if c["aci"] in ("yakin", "yakin_on"):
            # yakin plan: kamera ilk karedeki yerinde durur, yalniz basi izler
            # (aktor donunce kamera yuzun onunde savrulmasin)
            ay.setdefault("kam", kam)
            kam = ay["kam"]
        if c.get("kaydir"):
            # elle olmayan cekimde de yavas kayma (v7.99.12: acilistaki "genis"
            # cekim 3 sn kipirdamiyordu). Cekimin turu degismez: 180 kilidi ve
            # taraf secimi kamera_noktasi'ndan, kaymadan once -- sonraki
            # cekimler ayni kalir (turu "elle"ye cevirmek 2170'e kadar
            # kamerayi degistiriyordu, olculdu).
            ge = tt - c["t"]
            kam = tuple(kam[i] + c["kaydir"][i] * ge for i in range(3))
        return kam, bak

    def atis_ay(c, f, no, A, B_):
        """Cekimin ilk karesinde taraf ve yorunge acisini sabitle."""
        if no in atis_ay_onbellek:
            return atis_ay_onbellek[no]
        ay = {"taraf": c.get("taraf", 1)}
        if A and B_ and c.get("b") and "taraf" not in c and c["aci"] not in ("ust", "goz"):
            cift = tuple(sorted((c["a"], c["b"])))
            a_, b_ = (A, B_) if c["a"] == cift[0] else (B_, A)
            t0 = harita[min(f, len(harita) - 1)]
            sec = None
            for tr in (1, -1):
                kp, _ = kamera_noktasi(c["aci"], A, B_, 0.0, tr)
                if cift not in taraflar or taraf_isareti(a_, b_, kp) == taraflar[cift]:
                    sec = tr
                    break
            ay["taraf"] = sec if sec is not None else 1
            kp, _ = kamera_noktasi(c["aci"], A, B_, 0.0, ay["taraf"])
            if not any(s0 <= t0 <= s1 for s0, s1 in serbest):
                taraflar.setdefault(cift, taraf_isareti(a_, b_, kp))
        if c["aci"] == "yorunge" and A and B_:
            ex, ey = B_[0] - A[0], B_[1] - A[1]
            n = math.hypot(ex, ey) or 1e-6
            dk = (ey / n * ay["taraf"], -ex / n * ay["taraf"])
            ay["a0"] = math.atan2(dk[0], dk[1])
        atis_ay_onbellek[no] = ay
        return ay
    atis_ay_onbellek = {}

    ham, atis_no = [], []
    for f in range(kare):
        t = harita[min(f, len(harita) - 1)]
        suan = [i for i, c in enumerate(atislar) if c["t"] <= t + 1e-9]
        no = suan[-1] if suan else 0
        c = atislar[no]
        kam, bak = nokta(c, f, no)
        g = c.get("gecis", 0.0)
        if len(suan) >= 2 and g > 0 and t - c["t"] < g:
            eski_k, eski_b = nokta(atislar[suan[-2]], f, suan[-2])
            u = (t - c["t"]) / g
            u = u * u * (3 - 2 * u)
            kam = tuple(e + (n - e) * u for e, n in zip(eski_k, kam))
            bak = tuple(e + (n - e) * u for e, n in zip(eski_b, bak))
        ham.append((kam, bak, c))
        atis_no.append(no)
    durum = None
    for f, (kam, bak, c) in enumerate(ham):
        # takip: aktor donerken arkadaki kamera daha yavas yetissin (savrulmasin)
        alfa = 1.0 - math.exp(-1.0 / (fps * (0.4 if c["aci"] == "takip" else KAMERA_TAKIP)))
        if f == 0 or atis_no[f] != atis_no[f - 1] or c["aci"] in KAMERA_SABIT:
            durum = [list(kam), list(bak)]
        else:
            durum = [[d + (n - d) * alfa for d, n in zip(durum[0], kam)],
                     [d + (n - d) * alfa for d, n in zip(durum[1], bak)]]
        cikti.append((tuple(durum[0]), tuple(durum[1]), c.get("lens", 35), c.get("yatik", 0.0), c.get("odak")))
    return cikti


# ============================================================
# 4. BLENDER
# ============================================================
def blender_filmi(senaryo, klasor, onizleme=False, tek_kare=None, adim=1, aralik=None):
    import bpy
    from mathutils import Matrix, Quaternion, Vector, Euler

    setler = B.oku(HAREKET)["setler"]
    anims = {}
    anims.update(B.oku(ANIM_WOM)["animations"])
    anims.update(B.oku(ANIM_AKTOR)["animations"])
    anims.update(film_pozlari(akici_mi(senaryo)))
    oklar = []
    aktorler, efektler, yazilar, sarsinti = zaman_cizelgesi(senaryo, setler, anims, oklar=oklar)
    # buz ordusu: geo, doku ve isima haritasi cizim klasorune uretilir
    # (yaratik_film.yaratik_varliklari); senaryo sozlugu degistirilmez
    yaratik_varlik = {ad: YF.yaratik_varliklari(a.yaratik["tur"], a.yaratik["asama"],
                                                os.path.join(klasor, "varlik"), a.yaratik)
                      for ad, a in aktorler.items() if a.yaratik}
    kam_iz = kamera_izi(senaryo, aktorler)
    fps = senaryo.get("fps", 24)
    harita = zaman_haritasi(senaryo)
    # dizli aktor: ayni adli WoM animasyonlarinin dizli hali (bacaklar + kok)
    anims_diz = anims
    if any(a.diz for a in aktorler.values()):
        anims_diz = dict(anims, **diz_model.bindir(anims, B.oku(ANIM_DIZ)["animations"]))

    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = 6 if onizleme else senaryo.get("ornek", 16)
    sc.cycles.use_denoising = True
    # Kareler arasi sahne verisini koru (BVH yeniden kurulmaz). Goruntuye
    # etkisi yok -- yalniz her karedeki hazirlik suresini kisaltir.
    sc.render.use_persistent_data = True
    # Hiz ayarlari (v7.99.10, olculdu): senaryo vermezse Blender varsayilani.
    # Gurultu giderici albedo+normal ile dokuyu korur (az ornekte camur olmasin).
    sc.cycles.denoising_input_passes = "RGB_ALBEDO_NORMAL"
    for anahtar, ozellik in (("sekme", "max_bounces"), ("yayilma_sekme", "diffuse_bounces"),
                             ("parlak_sekme", "glossy_bounces"), ("seffaf_sekme", "transparent_max_bounces")):
        if anahtar in senaryo:
            setattr(sc.cycles, ozellik, int(senaryo[anahtar]))
    if senaryo.get("motor") == "workbench":
        # Hizli motor: dokulu duz isik + golge + girinti karartmasi.
        sc.render.engine = "BLENDER_WORKBENCH"
        sh = sc.display.shading
        sh.light = "STUDIO"
        sh.color_type = "TEXTURE"
        sh.show_shadows = True
        sh.shadow_intensity = 0.55
        sh.show_cavity = True
        sh.cavity_type = "WORLD"
        sh.show_specular_highlight = False
        sc.display.render_aa = senaryo.get("kenar", "8")
    if "uyarlamali" in senaryo:
        sc.cycles.use_adaptive_sampling = True
        sc.cycles.adaptive_threshold = float(senaryo["uyarlamali"])
    en, boy = senaryo.get("cozunurluk", [1280, 720])
    if onizleme:
        en, boy = en // 2, boy // 2
    sc.render.resolution_x, sc.render.resolution_y = en, boy
    sc.render.fps = fps
    sc.frame_start, sc.frame_end = 1, len(kam_iz)
    sc.render.image_settings.file_format = "PNG"
    # Minecraft'in canli renkleri: AgX/Filmic soldurur, Standard birebir
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.look = "None"
    sc.view_settings.exposure = senaryo.get("pozlama", -0.45)
    sc.render.filepath = os.path.join(klasor, "kare", "")

    # ---- gokyuzu + gunes ----
    w = bpy.data.worlds.new("gok")
    w.use_nodes = True
    nt = w.node_tree
    gok = nt.nodes.new("ShaderNodeTexSky")
    try:
        gok.sky_type = "NISHITA"
        gok.sun_elevation = math.radians(senaryo.get("gunes_yukseklik", 35))
    except Exception:
        pass
    nt.links.new(gok.outputs["Color"], nt.nodes["Background"].inputs["Color"])
    nt.nodes["Background"].inputs["Strength"].default_value = senaryo.get("gok_parlaklik", 0.18)
    sc.world = w
    gunes = bpy.data.objects.new("gunes", bpy.data.lights.new("gunes", "SUN"))
    gunes.data.energy = senaryo.get("gunes_guc", 1.7)
    gunes.data.angle = math.radians(2)
    gunes.rotation_euler = (math.radians(55), 0, math.radians(senaryo.get("gunes_yon", 40)))
    sc.collection.objects.link(gunes)
    ay = bpy.data.objects.new("ay", bpy.data.lights.new("ay", "SUN"))
    ay.data.color = (0.55, 0.66, 1.0)
    ay.data.energy = 0.0
    ay.data.angle = math.radians(1)
    ay.rotation_euler = (math.radians(40), 0, math.radians(senaryo.get("gunes_yon", 40) + 160))
    sc.collection.objects.link(ay)
    isik_anahtar = sorted(senaryo.get("isik", []), key=lambda x: x["t"])
    if isik_anahtar:
        # "isik": [{"t", "gunes", "gok", "yukseklik", "ay"}] -- hikaye zamaninda,
        # aradegerli; sabahtan geceye gecis (kullanici: "ilk basta sabah sonradan gece")
        def isik_deger(tt, ad, vars_):
            on = [x for x in isik_anahtar if x["t"] <= tt and ad in x]
            son = [x for x in isik_anahtar if x["t"] > tt and ad in x]
            if not on:
                return son[0][ad] if son else vars_
            if not son:
                return on[-1][ad]
            a0, a1 = on[-1], son[0]
            u = (tt - a0["t"]) / (a1["t"] - a0["t"])
            u = u * u * (3 - 2 * u)
            return a0[ad] + (a1[ad] - a0[ad]) * u
        bg = nt.nodes["Background"]
        # ADI "adim" OLMASIN: fonksiyonun --adim parametresini ezer ve
        # cizim 30 fps'de 7 karede bir atlar (v7.99.10'da yasandi)
        isik_adim = max(1, int(fps / 4))
        for f in list(range(0, len(harita), isik_adim)) + [len(harita) - 1]:
            tt = harita[f]
            gunes.data.energy = isik_deger(tt, "gunes", 1.7)
            gunes.data.keyframe_insert("energy", frame=f + 1)
            ay.data.energy = isik_deger(tt, "ay", 0.0)
            ay.data.keyframe_insert("energy", frame=f + 1)
            bg.inputs["Strength"].default_value = isik_deger(tt, "gok", 0.18)
            bg.inputs["Strength"].keyframe_insert("default_value", frame=f + 1)
            try:
                gok.sun_elevation = math.radians(isik_deger(tt, "yukseklik", 35))
                gok.keyframe_insert("sun_elevation", frame=f + 1)
            except Exception:
                pass
            gunes.rotation_euler = (math.radians(90 - max(-10, isik_deger(tt, "yukseklik", 35))), 0,
                                    math.radians(senaryo.get("gunes_yon", 40)))
            gunes.keyframe_insert("rotation_euler", frame=f + 1)

    firtina_gok_kur(bpy, senaryo, harita, fps, nt, gok, gunes)

    malz = {}

    tislama_dugum = {}         # aktor -> (karisim faktoru soketi): creeper tislamasi
    kirmizi_dugum = {}         # aktor -> kirmizi katmanin faktoru (olum.py)

    def doku_malzemesi(yol, renk=None, isik=0.0, isik_yol=None, tislama_yol=None, ozel=None, kirmizi=False):
        anahtar = (yol, renk, isik, isik_yol, tislama_yol, ozel, kirmizi)
        if anahtar in malz:
            return malz[anahtar]
        m = bpy.data.materials.new(os.path.basename(yol))
        m.use_nodes = True
        n = m.node_tree
        bsdf = n.nodes["Principled BSDF"]
        tex = n.nodes.new("ShaderNodeTexImage")
        dosya = B.yol(yol)
        if renk:
            # Biyom rengi (cimen, yaprak) dokuya ONCEDEN basiliyor: gri tonlu
            # doku + karisim dugumu Blender surumleri arasinda farkli
            # davraniyordu (5.2'de renk tutmadi, cimen sari cikti).
            dosya = boyali_doku(dosya, renk, klasor)
        tex.image = bpy.data.images.load(dosya)
        tex.interpolation = "Closest"
        cikis = tex.outputs["Color"]
        if kirmizi:
            # olum.py: oyunun kirmizi katmani (entity.fsh: mix(katman, renk, 178/255)).
            # Oyun karisimi ekranin sRGB degerinde yapiyor: once 1/2,2 gama, sonra
            # geri (sRGB egrisinin gama 2,2 yaklasimi). Faktor 0 ya da KIRMIZI_PAYI.
            g1 = n.nodes.new("ShaderNodeGamma")
            g1.inputs["Gamma"].default_value = 1.0 / 2.2
            kx = n.nodes.new("ShaderNodeMix")
            kx.data_type = "RGBA"
            ks = {x.identifier: x for x in kx.inputs}
            ks["Factor_Float"].default_value = 0.0
            ks["B_Color"].default_value = (1.0, 0.0, 0.0, 1.0)
            g2 = n.nodes.new("ShaderNodeGamma")
            g2.inputs["Gamma"].default_value = 2.2
            n.links.new(cikis, g1.inputs["Color"])
            n.links.new(g1.outputs["Color"], ks["A_Color"])
            n.links.new([x for x in kx.outputs if x.identifier == "Result_Color"][0], g2.inputs["Color"])
            cikis = g2.outputs["Color"]
            kirmizi_dugum[ozel] = ks["Factor_Float"]
        n.links.new(cikis, bsdf.inputs["Base Color"])
        n.links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
        bsdf.inputs["Roughness"].default_value = 0.95
        if isik:
            bsdf.inputs["Emission Color"].default_value = (0.78, 0.49, 1.0, 1)
            bsdf.inputs["Emission Strength"].default_value = isik
        if isik_yol:
            # piksel piksel isima (buz ordusu, Hilal Ay): haritanin pikseli kendi
            # renginde isir, siyah piksel isimaz
            it = n.nodes.new("ShaderNodeTexImage")
            it.image = bpy.data.images.load(B.yol(isik_yol))
            it.interpolation = "Closest"
            renk_cikis = it.outputs["Color"]
            if tislama_yol:
                # creeper: tislarken ikinci harita, oyunun yanip sonme ritmiyle
                tt = n.nodes.new("ShaderNodeTexImage")
                tt.image = bpy.data.images.load(B.yol(tislama_yol))
                tt.interpolation = "Closest"
                mx = n.nodes.new("ShaderNodeMix")
                mx.data_type = "RGBA"
                soket = {x.identifier: x for x in mx.inputs}
                soket["Factor_Float"].default_value = 0.0
                n.links.new(renk_cikis, soket["A_Color"])
                n.links.new(tt.outputs["Color"], soket["B_Color"])
                renk_cikis = [x for x in mx.outputs if x.identifier == "Result_Color"][0]
                tislama_dugum[ozel] = soket["Factor_Float"]
            n.links.new(renk_cikis, bsdf.inputs["Emission Color"])
            bsdf.inputs["Emission Strength"].default_value = YF.ISIK_GUC
        malz[anahtar] = m
        return m

    P = Matrix(((1, 0, 0), (0, 0, -1), (0, 1, 0)))

    def blender_nokta(p):
        return Vector((p[0] / 16.0, -p[2] / 16.0, p[1] / 16.0))

    if senaryo.get("mekan") == "oda":
        gok_kapat(bpy, sc, gunes, ay)
    elif MK.yukle(senaryo) is not None:
        mekan_kur(bpy, MK.yukle(senaryo), klasor, kare=lambda t_: kare_bul(harita, t_) + 1,
                  kar=KO.ayar(senaryo))
        lav_canlandir(bpy, harita)
        if (MK.yukle(senaryo).bilgi or {}).get("boyut") == "nether":
            nether_kur(bpy, sc, gunes, ay, MK.yukle(senaryo).bilgi)
    else:
        # ---- zemin ----
        zemin_kur(bpy, senaryo, doku_malzemesi,
                  kare_bul(harita, senaryo.get("zemin", {}).get("cukur", {}).get("t", 0.0)) + 1)
        # ufuk: oyun alaninin otesinde duz, ayni renkte genis zemin
        ufuk = bpy.data.materials.new("ufuk")
        ufuk.use_nodes = True
        ufuk.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.24, 0.42, 0.13, 1)
        ufuk.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 1.0
        # ORTASI BOS: oyun alanini dokulu zemin zaten ortuyor. Eskiden tam
        # duzlemdi ve cukurun deligini kapatiyordu -- cukur tabani (z<0)
        # altinda kaliyor, yerine parlayan duz bir yuzey gorunuyordu.
        ic, dis = int(senaryo.get("zemin", {}).get("boyut", 40)) // 2, 300.0
        me = bpy.data.meshes.new("ufuk")
        me.from_pydata([(-dis, -dis, -0.01), (dis, -dis, -0.01), (dis, dis, -0.01), (-dis, dis, -0.01),
                        (-ic, -ic, -0.01), (ic, -ic, -0.01), (ic, ic, -0.01), (-ic, ic, -0.01)], [],
                       [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
        me.materials.append(ufuk)
        sc.collection.objects.link(bpy.data.objects.new("ufuk", me))

    # ---- aktorler: kemik bos nesneleri + kup parcalari ----
    geo = dis_katman_ayir(B.oku(GEO_AKTOR))
    geo_ince = dis_katman_ayir(B.oku(GEO_AKTOR_INCE))
    govde_model = B.Model(geo)
    # Baris'in formu (form_model.py): ek kollu model, yerlesim basina bir kez.
    # Formsuz, dizsiz, genis kollu aktor govde_model'i kullanir -- onun modeli
    # hic degismez.
    form_modelleri = {}

    def ince_mi(a):
        if a.ince is not None:
            return a.ince
        im = bpy.data.images.load(B.yol(a.v["skin"]))
        try:
            w, h = im.size
            return skin_ince_mi(w, h, bpy_alfa(im.pixels[:], w, h))
        finally:
            bpy.data.images.remove(im)

    def aktor_modeli(a, ince):
        if a.yaratik:
            g = yaratik_varlik[a.ad]["geo"]
            if g not in form_modelleri:
                form_modelleri[g] = B.Model(B.oku(g))
            return form_modelleri[g]
        if ince and a.form:
            raise ValueError("%s: skin ince kollu, form ince kolla olculmedi"
                             " (\"ince\": false yazilabilir)" % a.ad)
        if not a.form and not a.diz and not ince:
            return govde_model
        anahtar = (a.form["kol"] if a.form else None, a.diz, ince)
        if anahtar not in form_modelleri:
            form_modelleri[anahtar] = B.Model(aktor_geosu(geo, geo_ince, ince, a.form, a.diz))
        return form_modelleri[anahtar]
    aktor_ince = {ad: ince_mi(a) for ad, a in aktorler.items()}
    # oka vurulup kirmizi yanan yaratiklar kendi malzemesini alir (olum.py)
    kirmizi_aktor = {ad for ad, a in aktorler.items() if any(k.get("kirmizi") for k in a.kayit)}
    kok_nesne = {}
    kemik_nesne = {}
    silah_nesneleri = {}
    pelerin_nesne = {}        # aktor -> (pelerin bos nesnesi, pivot); pelerin.py
    asa_malzeme = {}          # aktor -> Ay Isigi Asasi'nin malzemesi (parlayacaksa; asa_kur)
    aktor_model = {}
    aktor_parcalari = {}      # aktor -> cizilen orgu nesneleri (oda: kotunun isik baglamasi)
    for ad, a in aktorler.items():
        model_a = aktor_model[ad] = aktor_modeli(a, aktor_ince[ad])
        kok = bpy.data.objects.new("aktor_" + ad, None)
        sc.collection.objects.link(kok)
        kok_nesne[ad] = kok
        # formun 1,5 kati AYRI bir bosta: kok olcegi gorunurluk icin 0/1
        # anahtarlaniyor (asagida), oraya yazilsa ilk gizle/goster silerdi
        ust = kok
        if a.olcek != 1.0:
            ust = bpy.data.objects.new("aktor_%s_olcek" % ad, None)
            sc.collection.objects.link(ust)
            ust.parent = kok
            ust.scale = (a.olcek, a.olcek, a.olcek)
        kn = {}
        for kem, b in model_a.kemik.items():
            o = bpy.data.objects.new("%s_%s" % (ad, kem), None)
            o.rotation_mode = "QUATERNION"
            sc.collection.objects.link(o)
            kn[kem] = o
        for kem, b in model_a.kemik.items():
            ana = b.get("parent")
            kn[kem].parent = kn[ana] if ana else ust
        kemik_nesne[ad] = kn
        if a.yaratik:
            yv = yaratik_varlik[ad]
            parcalar = [(model_a, yv["doku"], 0.0, yv["isik"], yv["tislama"])]
        else:
            # Zisa'nin alin isareti: percem telleri ayri nesne, govdenin skininden silinir
            govde_skin = alin_govde_skini(bpy, a, klasor)
            zirh = None
            if a.v.get("zirh"):
                # Komutan Omer'in zirhi (omer_zirh.py, TASLAK): zirhli skin + ek parcalar
                if a.v["zirh"] != OZ.AD:
                    raise ValueError("zirh: bilinmeyen zirh %r (%s)" % (a.v["zirh"], OZ.AD))
                govde_skin, zg, zd = OZ.uret(os.path.join(klasor, "varlik"), B.yol(govde_skin))
                zirh = (B.Model(B.oku(zg)), zd, 0.0, None, None)
            parcalar = [(model_a, govde_skin, 0.0, None, None)]
        sil = silah_yollari(YF.silah_adi(a.v, a.yaratik), klasor)
        silah_sira = None
        if sil:
            silah_sira = len(parcalar)
            parcalar.append((B.Model(B.oku(sil[0])), sil[1], 0.0, sil[2], None))
        zirh_sira = None
        if not a.yaratik and zirh:
            zirh_sira = len(parcalar)
            parcalar.append(zirh)
        # Ice-man'in asasi parlayacaksa malzemesi aktore ozel (isimasi anahtarlanir)
        asa_parlar = (YF.silah_adi(a.v, a.yaratik) == AS.AD
                      and bool(AS.parlamalar(senaryo.get("olaylar", []), ad)))
        silah_nesneleri[ad] = []
        for sira, (model, doku, isik, isik_yol, tislama_yol) in enumerate(parcalar):
            for kem, b in model.kemik.items():
                yuzler = kemik_kupleri(model, kem)
                if not yuzler:
                    continue
                hedef = kem if kem in kn else (b.get("parent") or "rightItem")
                while hedef not in kn:
                    hedef = model.kemik[hedef].get("parent") or "rightItem"
                me = bpy.data.meshes.new("m")
                ks, ps, uv = [], [], []
                for pts, u in yuzler:
                    i0 = len(ks)
                    ks.extend(blender_nokta(p) for p in pts)
                    ps.append((i0, i0 + 1, i0 + 2, i0 + 3))
                    uv.extend(u)
                me.from_pydata(ks, [], ps)
                lay = me.uv_layers.new()
                for j, dd in enumerate(lay.data):
                    dd.uv = uv[j]
                # elde tutulan esya kirmizi yanmaz (ItemInHandLayer: NO_OVERLAY)
                kirmizi_ = sira != silah_sira and ad in kirmizi_aktor
                ozel_ = ad if (tislama_yol or kirmizi_) else ("asa_" + ad if sira == silah_sira and asa_parlar else None)
                me.materials.append(doku_malzemesi(doku, isik=isik, isik_yol=isik_yol, tislama_yol=tislama_yol,
                                                   ozel=ozel_, kirmizi=kirmizi_))
                if sira == silah_sira and asa_parlar:
                    asa_malzeme[ad] = me.materials[0]
                ob = bpy.data.objects.new("%s_%s_m" % (ad, kem), me)
                sc.collection.objects.link(ob)
                ob.parent = kn[hedef]
                if sira == zirh_sira and kem == PL.KEMIK:
                    # pelerin.py: govdenin alt kemigi, kendi pivotu etrafinda
                    # oyunun pelerin formuluyle doner (asagida kare kare)
                    if ad not in pelerin_nesne:
                        pe = bpy.data.objects.new("%s_%s" % (ad, PL.KEMIK), None)
                        pe.rotation_mode = "QUATERNION"
                        sc.collection.objects.link(pe)
                        pe.parent = kn[hedef]
                        pelerin_nesne[ad] = (pe, B.ic(b["pivot"]))
                    ob.parent = pelerin_nesne[ad][0]
                aktor_parcalari.setdefault(ad, []).append(ob)
                if sira == silah_sira:              # zirh parcalari silahla gizlenmez
                    silah_nesneleri[ad].append(ob)

    # ---- agiz ve boynuz (v7.99.16; kullanici: 2. bolumun tamami, 2026-11-07'den
    # beri Part 1 dahil) ----
    # Senaryo "agiz": true (ya da aktorde "agiz": true/false) acar; yazilmazsa
    # hicbir sey eklenmez, 1. bolum bire bir eskisi (arac/agiz.py).
    agiz_nesne = {}            # {aktor: {sekil: nesne}}
    for ad, a in aktorler.items():
        if a.yaratik:
            continue                        # yaratikta agiz yok (dokusu uretiliyor)
        if not a.v.get("agiz", senaryo.get("agiz", False)):
            continue
        ciz = AGZ.agiz_cizelgesi(senaryo.get("olaylar", []), ad, fps, yazi_suresi)
        kullanilan = sorted({s_ for _t, s_ in ciz if s_ != "X"})
        if not kullanilan:
            continue
        model_a = aktor_model[ad]
        satir = int(a.v.get("agiz_satir", AGZ.agiz_satiri(a.v["skin"])))
        n_ = 8 - satir
        im_s = bpy.data.images.load(B.yol(a.v["skin"]))
        gw, gh = im_s.size
        k_ = gw // 64 or 1
        px_s = list(im_s.pixels[:])
        yuz = [[None] * 8 for _ in range(8)]
        for r in range(8):
            for c in range(8):
                x_, y_ = (8 + c) * k_, (8 + r) * k_
                i_ = ((gh - 1 - y_) * gw + x_) * 4          # Blender resmi alttan yukari
                yuz[r][c] = tuple(int(round(v * 255)) for v in px_s[i_:i_ + 4])
        bas = model_a.kemik["head"]
        agiz_nesne[ad] = {}
        atlas = None
        ozel = AGZ.ozel_atlas(a.v["skin"])
        if ozel:                       # kullanicinin cizdigi agizlar
            im_a = bpy.data.images.load(ozel)
            aw, ah = im_a.size
            pa = list(im_a.pixels[:])
            atlas = [[tuple(int(round(v * 255)) for v in pa[((ah - 1 - y_) * aw + x_) * 4:((ah - 1 - y_) * aw + x_) * 4 + 4])
                      for x_ in range(aw)] for y_ in range(ah)]
        for sekil in kullanilan:
            hucre = (AGZ.atlas_hucresi(atlas, sekil, n_) if atlas is not None
                     else AGZ.agiz_hucresi(yuz, sekil, satir))
            ad_r = "agiz_%s_%s" % (ad, sekil)
            im = bpy.data.images.new(ad_r, 8, n_, alpha=True)
            duz = []
            for satir_px in reversed(hucre):
                for rgba in satir_px:
                    duz += [v / 255.0 for v in rgba]
            im.pixels = duz
            hedef_k = os.path.join(klasor, "_doku")
            os.makedirs(hedef_k, exist_ok=True)
            im.filepath_raw = os.path.join(hedef_k, ad_r + ".png")
            im.file_format = "PNG"
            im.save()
            # kafanin on yuzunun agiz satirlari: ayni UV kurali (B.kupler) --
            # skin aynasi dahil yuzle bire bir hizali; yuzun 0,05 px onunde
            # (sapka katmani 0,5 px'te, onun arkasinda)
            tek = B.Model({"minecraft:geometry": [{"description": {"texture_width": 8, "texture_height": n_},
                           "bones": [dict(bas, parent=None, rotation=[0, 0, 0], cubes=[
                               {"origin": [-4, 24, -4.05], "size": [8, n_, 0],
                                "uv": {"north": {"uv": [0, 0], "uv_size": [8, n_]}}}])]}]})
            me = bpy.data.meshes.new(ad_r)
            ks, ps, uv = [], [], []
            for pts, u in B.kupler(tek):
                i0 = len(ks)
                ks.extend(blender_nokta(p) for p in pts)
                ps.append((i0, i0 + 1, i0 + 2, i0 + 3))
                uv.extend(u)
            me.from_pydata(ks, [], ps)
            lay = me.uv_layers.new()
            for j, dd in enumerate(lay.data):
                dd.uv = uv[j]
            me.materials.append(doku_malzemesi(im.filepath_raw))
            ob = bpy.data.objects.new(ad_r, me)
            sc.collection.objects.link(ob)
            ob.parent = kemik_nesne[ad]["head"]
            agiz_nesne[ad][sekil] = ob
        # gorunurluk: her sekil kendi karelerinde (mantiksal anahtar = aninda).
        # Thomas kafasinin planlarinda o kafanin kendi 3B agzi konusur; bizim
        # kafa gizli, doku agzi da gizli kalmali (yoksa yuzun onunde asili kalir)
        t_plan = thomas_goz.plan(senaryo, harita, {k: v.v for k, v in aktorler.items()}).get(ad, {})
        t_kare = set()
        for a0, b0 in t_plan.get("araliklar", []):
            t_kare.update(range(a0, b0 + 1))
        onceki_s = None
        for f in range(len(kam_iz)):
            s_ = "X" if (f + 1) in t_kare else AGZ.sekil_karede(ciz, harita[f])
            if s_ != onceki_s:
                for sekil, ob in agiz_nesne[ad].items():
                    ob.hide_render = sekil != s_
                    ob.keyframe_insert("hide_render", frame=f + 1)
                onceki_s = s_
    for ad, a in aktorler.items():
        tur = a.v.get("boynuz")
        if not tur:
            continue
        tur_ad = tur if isinstance(tur, str) else tur.get("tur", "seytan")
        renkler = (tur.get("renk") if isinstance(tur, dict) else None) or [[0.22, 0.015, 0.02], [0.02, 0.01, 0.012]]
        bas = aktor_model[ad].kemik["head"]
        kupler_ = AGZ.boynuz_kupleri(tur_ad)
        yari = len(kupler_) // 2
        mats = []
        for i in range(yari):
            u_ = i / max(1, yari - 1)
            c0, c1 = renkler[0], renkler[-1]
            m = bpy.data.materials.new("boynuz_%s_%d" % (ad, i))
            m.use_nodes = True
            bs = m.node_tree.nodes["Principled BSDF"]
            bs.inputs["Base Color"].default_value = tuple(c0[k] + (c1[k] - c0[k]) * u_ for k in range(3)) + (1,)
            bs.inputs["Roughness"].default_value = 0.55
            mats.append(m)
        for i, kp in enumerate(kupler_):
            tek = B.Model({"minecraft:geometry": [{"description": {"texture_width": 64, "texture_height": 64},
                           "bones": [dict(bas, parent=None, rotation=[0, 0, 0], cubes=[kp])]}]})
            me = bpy.data.meshes.new("boynuz_%s_%d" % (ad, i))
            ks, ps = [], []
            for pts, _u in B.kupler(tek):
                i0 = len(ks)
                ks.extend(blender_nokta(p) for p in pts)
                ps.append((i0, i0 + 1, i0 + 2, i0 + 3))
            me.from_pydata(ks, [], ps)
            me.materials.append(mats[i % yari])
            ob = bpy.data.objects.new("boynuz_%s_%d" % (ad, i), me)
            sc.collection.objects.link(ob)
            ob.parent = kemik_nesne[ad]["head"]

    # ---- Zisa'nin alin isareti (alin.py): percem telleri, sembol, isik ----
    alin_kur(bpy, senaryo, harita, aktorler, aktor_model, kemik_nesne, klasor, blender_nokta)
    asa_kur(bpy, senaryo, harita, asa_malzeme, kemik_nesne, blender_nokta)
    # insan okcunun yayi (yay_film.py): germe kareleriyle, sag elde
    yay_kur(bpy, senaryo, aktorler, kemik_nesne, aktor_ince, kam_iz)
    # piglinin altin capasi (piglin_film.py): handheld gorunumuyle sag elde
    capa_kur(bpy, senaryo.get("olaylar", []), aktorler, kemik_nesne, kam_iz)
    # basin ustunde soru isareti (piglin_film.py "soru" olayi)
    soru_kur(bpy, senaryo, harita, aktorler, kok_nesne)
    # sur askerinin kalkani (kalkan_film.py): sol elde, kaldirinca blok hali
    kalkan_kur(bpy, aktorler, kemik_nesne, aktor_ince, kam_iz)

    # ---- kareler: kok + kemik anahtarlari ----
    kemikler = list(govde_model.kemik.keys())
    pivot = {k: B.ic(govde_model.kemik[k]["pivot"]) for k in kemikler}
    _dizli = B.Model(diz_model.dizli_geo(geo))
    pivot.update({k: B.ic(_dizli.kemik[k]["pivot"]) for k in diz_model.ALT_KEMIKLER})

    def yerel(kem, euler, poz_d, olc=(1, 1, 1), pv=None):
        R = Matrix(B.bb_mat(euler))
        pv = Vector(pivot[kem] if pv is None else pv)
        pos = Vector((-poz_d[0], poz_d[1], poz_d[2]))
        # Bedrock: olcek pivot etrafinda, donusten once (bedrock_onizleme ile ayni)
        L = (Matrix.Translation(pos) @ Matrix.Translation(pv) @ R.to_4x4()
             @ Matrix.Diagonal((olc[0], olc[1], olc[2], 1)) @ Matrix.Translation(-pv))
        # ic uzay (px) -> Blender (blok)
        P4 = P.to_4x4()
        S = Matrix.Diagonal((1 / 16, 1 / 16, 1 / 16, 1))
        return S @ P4 @ L @ P4.inverted() @ S.inverted()

    kagit_m = bpy.data.materials.new("kagit")
    kagit_m.use_nodes = True
    kagit_m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.86, 0.8, 0.66, 1)
    kagitlar = {}
    for ad, a in aktorler.items():
        if any(k.get("esya") == "kagit" for k in a.kayit):
            # sol yumrugun onunde 5x7 px ince kagit (leftItem'e bagli)
            bpy.ops.mesh.primitive_cube_add(size=1)
            kg = bpy.context.object
            kg.data.materials.append(kagit_m)
            # dinlenmede YATAY: "kagit" pozunda kol -80 derece one kalkinca
            # dikilir ve yuzu El-Harkos'a doner. Dik kurulunca kalkan kolla
            # yatiyor, yandan bakan kamerada ince bir cizgi kaliyordu.
            kg.scale = (5 / 16, 7 / 16, 0.2 / 16)
            # MUTLAK model koordinati (govde parcalari gibi): kemik nesneleri
            # model kokunde duruyor, donus pivot etrafinda matrisin icinde.
            # Eskiden pivot cikariliyordu -> kagit yumruktan 6 px yana kayik
            # havada duruyordu (kullanici: "kagitla arasinda ucurum farki").
            # Yer: sol kol kutusunun (ic x -8..-4, y 12.., z -2..2) alt ucu;
            # kagit yumrugun onunden 7 px ileri uzanir, alt kenari yumrukta.
            kg.location = blender_nokta([-6.0, 11.6, -5.5])
            kg.parent = kemik_nesne[ad]["leftArm"]
            kagitlar[ad] = kg

    # ---- kitap (v7.99.16, 2. bolum Part 1: kitapliktaki ates kitabi) ----
    # Kagit gibi sol yumrukta, ayni yerde: dinlenmede yatay, "kitap_oku"
    # pozunda kol -80 derece kalkinca dikilir, kapagi Baris'a doner. Kapali
    # kitap: iki kapak (6x8 px, 0.35 kalin), sirt (yumruk tarafinda), arada
    # krem sayfalar -- acik kenardan, ustten ve alttan gorunur.
    kitaplar = {}            # {(aktor, esya): nesne}; esya "kitap" (kapali) ya da "kitap_acik"
    istenen = {k.get("esya") for a in aktorler.values() for k in a.kayit} & set(KITAP_ESYA)
    if istenen:
        kapak_m = bpy.data.materials.new("kitap_kapak")
        kapak_m.use_nodes = True
        kapak_m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.32, 0.06, 0.035, 1)
        sayfa_m = bpy.data.materials.new("kitap_sayfa")
        sayfa_m.use_nodes = True
        sayfa_m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.86, 0.8, 0.64, 1)
        for ad, a in aktorler.items():
            for es in sorted({k.get("esya") for k in a.kayit} & set(KITAP_ESYA)):
                ks, ys, mi = kitap_ormesi(es == "kitap_acik")
                me = bpy.data.meshes.new("%s_%s" % (es, ad))
                me.from_pydata(ks, [], ys)
                me.materials.append(kapak_m)
                me.materials.append(sayfa_m)
                for p_, m_ in zip(me.polygons, mi):
                    p_.material_index = m_
                kt = bpy.data.objects.new("%s_%s" % (es, ad), me)
                sc.collection.objects.link(kt)
                kt.location = blender_nokta([-6.0, 11.6, -5.5])      # kagidin yeri: sol yumruk
                kt.parent = kemik_nesne[ad]["leftArm"]
                kitaplar[(ad, es)] = kt

    # ---- el feneri (v7.99.16, 2. bolum Part 1: cadinin el lambasi) ----
    # "esya": "fener": Minecraft'in asili feneri (blok_kur'un fener orgusu,
    # MCprep dokusu) sol yumruktan sarkar; kancasi yumrugun altinda. Icinde
    # sicak bir nokta isigi: gecede cadinin yuzunu ve yolu o aydinlatir.
    fenerler = {}            # {aktor: [nesne, ...]} (orgu parcalari + isik)
    if any(k.get("esya") == "fener" for a in aktorler.values() for k in a.kayit):
        import blok_kur
        var = ({f[:-4] for f in os.listdir(MCPREP_DOKU) if f.endswith(".png")}
               if MCPREP_DOKU and os.path.isdir(MCPREP_DOKU) else set())
        org = blok_kur.orgu([{"p": [0, 0, 0], "t": "lantern", "s": {"hanging": True}}], blok_kur.Dokular(var))
        fener_m = {}
        for (doku, renk, isik, saydam), c in org.items():
            m = bpy.data.materials.new("fener_" + doku)
            m.use_nodes = True
            n_ = m.node_tree
            bsdf = n_.nodes["Principled BSDF"]
            yol = os.path.join(MCPREP_DOKU, doku + ".png")
            if os.path.isfile(yol):
                tex = n_.nodes.new("ShaderNodeTexImage")
                tex.image = bpy.data.images.load(yol)
                tex.interpolation = "Closest"
                n_.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
                n_.links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
                if isik:
                    n_.links.new(tex.outputs["Color"], bsdf.inputs["Emission Color"])
                    bsdf.inputs["Emission Strength"].default_value = isik
            fener_m[doku] = m
        for ad, a in aktorler.items():
            if not any(k.get("esya") == "fener" for k in a.kayit):
                continue
            parca = []
            for (doku, renk, isik, saydam), c in org.items():
                if not c["f"]:
                    continue
                me = bpy.data.meshes.new("fener_%s_%s" % (ad, doku))
                # kanca tepesi (blogun 10/16'si) yumrugun altina gelsin
                me.from_pydata([(v[0] - 0.5, v[1] + 0.5, v[2] - 10 / 16.0) for v in c["v"]], [], c["f"])
                lay = me.uv_layers.new()
                for j, d in enumerate(lay.data):
                    d.uv = c["uv"][j]
                me.materials.append(fener_m[doku])
                ob_f = bpy.data.objects.new("fener_%s_%s" % (ad, doku), me)
                sc.collection.objects.link(ob_f)
                ob_f.location = blender_nokta([-6.0, 12.0, 0.0])      # sol yumrugun alti
                ob_f.parent = kemik_nesne[ad]["leftArm"]
                parca.append(ob_f)
            li_f = bpy.data.lights.new("fener_isik_%s" % ad, "POINT")
            li_f.energy = float(senaryo.get("fener_guc", 25.0))
            li_f.color = (1.0, 0.72, 0.42)
            li_f.shadow_soft_size = 0.06
            ob_li = bpy.data.objects.new("fener_isik_%s" % ad, li_f)
            sc.collection.objects.link(ob_li)
            ob_li.location = blender_nokta([-6.0, 7.5, 0.0])          # fenerin govdesi
            ob_li.parent = kemik_nesne[ad]["leftArm"]
            parca.append(ob_li)
            fenerler[ad] = parca

    def sabit_anahtar(ob, yol):
        for fc in egriler(ob):
            if fc.data_path == yol:
                for kp in fc.keyframe_points:
                    kp.interpolation = "CONSTANT"

    # Anahtarlar TOPLU yaziliyor: keyframe_insert 2666 kare x 5 aktor x 10 kemik
    # icin sahne kurulumu 12 dakika suruyordu (olculdu).
    tampon = {}

    def tampona(ob, yol, f, deger):
        tampon.setdefault((ob, yol), []).append((f, tuple(deger)))
    unwrap_euler = {}
    for ad, a in aktorler.items():
        kok = kok_nesne[ad]
        kn = kemik_nesne[ad]
        onceki_g, onceki_s = None, None
        if ad in kagitlar:                 # ilk karede de anahtar (bkz. esya_anahtarlari)
            for f_, acik in esya_anahtarlari(a.kayit[:len(kam_iz)]):
                kagitlar[ad].hide_render = not acik
                kagitlar[ad].keyframe_insert("hide_render", frame=f_)
        for es in KITAP_ESYA:
            if (ad, es) in kitaplar:
                for f_, acik in esya_anahtarlari(a.kayit[:len(kam_iz)], esya=es):
                    kitaplar[(ad, es)].hide_render = not acik
                    kitaplar[(ad, es)].keyframe_insert("hide_render", frame=f_)
        for ob_f in fenerler.get(ad, []):
            for f_, acik in esya_anahtarlari(a.kayit[:len(kam_iz)], esya="fener"):
                ob_f.hide_render = not acik
                ob_f.keyframe_insert("hide_render", frame=f_)
        if a.form:
            # ek kollar (form_model.py): ana kolun alt kemigi; kendi pivotlari
            # yerlesime gore degisir, govde_model'in pivot tablosunda yok
            pivot_ek = {ek: B.ic(aktor_model[ad].kemik[ek]["pivot"]) for ek in form_model.EK_KOL}
            faz_a = (sum(map(ord, str(a.v.get("skin", "")) + str(a.v.get("isim", "")))) % 97) / 97 * 2 * math.pi
        pv_a = kol_pivotlari(aktor_model[ad], aktor_ince[ad])
        yr = a.yaratik
        if yr:
            # yaratik kendi pivotlariyla doner (iskeletin bacagi +-2, aktorunku +-1,9)
            pv_a = {kem: B.ic(b["pivot"]) for kem, b in aktor_model[ad].kemik.items()}
            sayac = YF.yurume_sayaci([(k_["x"], k_["y"]) for k_ in a.kayit], fps)
            dinlenme = {kem: list(b.get("rotation", [0, 0, 0])) for kem, b in aktor_model[ad].kemik.items()}
            kendi_kemik = [kem for kem in aktor_model[ad].kemik
                           if not kem.startswith(("kristal_", "buz_"))]
            onceki_tis = None
        onceki_kirmizi = None
        # olen yaratigin kendi pozu (sisme, kollar) olum aninda donar (oyunda
        # Creeper.tick yalniz isAlive iken sisirir; yapay zeka durur)
        olum_t = a.can.olum if a.can is not None else None
        # pelerin.py: oyunun pelerin formulu, hikaye zamaninda tik tik
        pel_iz = PL.iz(a.kayit) if ad in pelerin_nesne else None
        for f, k in enumerate(a.kayit[:len(kam_iz)]):
            t_poz = k["t"] if olum_t is None else min(k["t"], olum_t)
            # adim cokmesi (akici): sert bacak acilinca govde iner, iki ayak yerde.
            # Dort ayakli yaratikta yok (insan adiminin olcusu).
            bob = 0.0 if (yr and not yr["insansi"]) else k.get("bob", 0.0)
            tampona(kok, "location", f + 1, (k["x"], k["y"], k["z"] + bob))
            # aci surekli kalsin (359 -> 1 derece gecisinde ters tur atmasin)
            z_ = math.radians(k["aci"])
            if kok in unwrap_euler:
                z_ = unwrap_euler[kok] + ((z_ - unwrap_euler[kok] + math.pi) % (2 * math.pi) - math.pi)
            unwrap_euler[kok] = z_
            if k.get("olum"):
                # olum.py: YP(180 - govde) sonra ZP(aci): yaratik SOL yanina yatar,
                # ayak ortasi (kok) etrafinda. Yerel ileri +Y, sag +X: -Y donusu.
                tampona(kok, "rotation_euler", f + 1, (0, -math.radians(k["olum"]), z_))
            else:
                tampona(kok, "rotation_euler", f + 1, (0, 0, z_))
            if pel_iz is not None:
                # AvatarRenderer.extractCapeState + PlayerCapeModel.setupAnim:
                # dinlenmeye gore X(6 + lean/2 + flap) Z(lean2/2) Y(-lean2/2)
                pe, pv_pe = pelerin_nesne[ad]
                l_pe, q_pe, _o_pe = yerel(None, PL.donus(*pel_iz[f]), (0, 0, 0), pv=pv_pe).decompose()
                onq = tampon.get((pe, "rotation_quaternion"))
                if onq and sum(x * y for x, y in zip(onq[-1][1], q_pe)) < 0:
                    q_pe = -q_pe                    # kuaterniyon isaret surekliligi
                tampona(pe, "rotation_quaternion", f + 1, q_pe)
                tampona(pe, "location", f + 1, l_pe)
            if ad in kirmizi_dugum and k.get("kirmizi", False) != onceki_kirmizi:
                kirmizi_dugum[ad].default_value = OL.KIRMIZI_PAYI if k.get("kirmizi") else 0.0
                kirmizi_dugum[ad].keyframe_insert("default_value", frame=f + 1)
                onceki_kirmizi = k.get("kirmizi", False)
            if k["gorunur"] != onceki_g:
                # gizle/goster: kok olcegi 0/1, iki ardisik karede (ara olcek yok)
                kok.scale = (1, 1, 1) if onceki_g in (None, True) else (0, 0, 0)
                if f:
                    kok.keyframe_insert("scale", frame=f)
                kok.scale = (1, 1, 1) if k["gorunur"] else (0, 0, 0)
                kok.keyframe_insert("scale", frame=f + 1)
                onceki_g = k["gorunur"]
            if silah_nesneleri.get(ad) and k.get("silah", True) != onceki_s:
                for ob_ in silah_nesneleri[ad]:
                    ob_.hide_render = not k.get("silah", True)
                    ob_.keyframe_insert("hide_render", frame=f + 1)
                onceki_s = k.get("silah", True)
            anims_a = anims_diz if a.diz else anims
            kemikler_a = kemikler + list(diz_model.ALT_KEMIKLER) if a.diz else kemikler
            ezme = {}
            if yr and not yr["insansi"]:
                # creeper ve orumcek: oyunun bacak formulleri (yaratik_film), katman yok
                kemikler_a = kendi_kemik
                kon_, hiz_ = sayac[f]
                bas_ = k.get("bas", (0.0, 0.0))
                if yr["tur"] == "creeper":
                    p_ = YF.creeper_pozu(kon_, hiz_, bas_)
                    s_ = YF.sisme(t_poz, senaryo.get("olaylar", []), ad)
                    sx_, sy_ = YF.sisme_olcegi(s_)
                    olc_ = {"root": (sx_, sy_, sx_)}
                    if ad in tislama_dugum:
                        # kirmiziyken beyaz yanip sonme gorunmez (OverlayTexture: v = 3)
                        tis = 0.0 if k.get("kirmizi") else YF.yanip_sonme(s_)
                        if tis != onceki_tis:
                            tislama_dugum[ad].default_value = tis
                            tislama_dugum[ad].keyframe_insert("default_value", frame=f + 1)
                            onceki_tis = tis
                elif yr["tur"] == "koylu":
                    # koylu_film.py: VillagerModel.setupAnim (kollar dinlenmede kavusmus)
                    p_ = KY.poz(kon_, hiz_, bas_)
                    olc_ = {}
                else:
                    p_ = YF.orumcek_pozu(dinlenme, kon_, hiz_, bas_)
                    olc_ = {}
                poz = {kem: [(p_.get(kem, dinlenme.get(kem, [0, 0, 0])), (0, 0, 0), olc_.get(kem, (1, 1, 1))), None]
                       for kem in kemikler_a}
                katman, ekler = [], {}
            else:
                if yr:
                    kemikler_a = [kem for kem in kemikler_a if kem in kn]
                    ezme = YF.kol_ezmesi(yr, t_poz, senaryo.get("olaylar", []), ad, k.get("bas", (0.0, 0.0)))
                    if yr["tur"] == "piglin":
                        # AbstractPiglinModel.setupAnim: kulaklar yasla ve yurumeyle salinir
                        kemikler_a = kemikler_a + [kem for kem in PG.KULAKLAR if kem in kn]
                        ezme = dict(ezme, **PG.kulaklar(t_poz, *sayac[f]))
                elif YA.okcu_mu(a.v):
                    # yay_film.py: gererken iki kol ileri (BOW_AND_ARROW), degilse sag kol -18 (ITEM)
                    ezme = YA.kol_durusu(k["t"], senaryo.get("olaylar", []), ad, k.get("bas", (0.0, 0.0)))
                if not yr and KF.kalkanli_mi(a.v):
                    # kalkan_film.py: sol kol kaldirikken blok durusu, degilse ITEM (-18)
                    ezme = dict(ezme, **KF.kol_durusu(k["t"], a.kalkan_aralik, k.get("bas", (0.0, 0.0))))
                poz, katman = kare_pozu(a, k, kemikler_a, anims_a, setler)
                ekler = kare_ekleri(a, k, katman)
            son_kol = {}
            # kalkana vurup sendeleyen (kalkan_film.sendeleme_pozu): bel, bas ve
            # kollar; zombinin ezilen kollarina da eklenir
            sd_ek = KF.sendeleme_pozu(k["t"] - k["sendele"]) if k.get("sendele") is not None else {}
            for kem in kemikler_a:
                (eu, ps, ol), _ = poz[kem]
                ek = ekler.get(kem)
                if kem in sd_ek:
                    ek = [(ek[i] if ek else 0.0) + sd_ek[kem][i] for i in range(3)]
                if ek:
                    eu = [eu[i] + ek[i] for i in range(3)]
                l, q, o3 = yerel(kem, eu, ps, ol, pv=pv_a.get(kem)).decompose()
                if kem in ezme:
                    # zombi kollari, iskeletin yay durusu: oyunun durusu tum katmanlari ezer
                    ez_ = ezme[kem]
                    if kem in sd_ek:
                        ez_ = [ez_[i] + sd_ek[kem][i] for i in range(3)]
                    l, q, o3 = yerel(kem, ez_, (0, 0, 0), (1, 1, 1), pv=pv_a.get(kem)).decompose()
                for an, t_an, wgt in ([] if kem in ezme else katman):
                    if an not in anims_a or wgt <= 0:
                        continue
                    v = kanal_pozu(anims_a[an], kem, t_an)
                    if not v:
                        continue
                    e2 = [v[0][i] + ek[i] for i in range(3)] if ek else v[0]
                    l2, q2, o2 = yerel(kem, e2, v[1], v[2], pv=pv_a.get(kem)).decompose()
                    q = q.slerp(q2, wgt)
                    l = l.lerp(l2, wgt)
                    o3 = o3.lerp(o2, wgt)
                if a.form and kem in form_model.EK_KOL.values():
                    son_kol[kem] = (l.copy(), q.copy(), o3.copy())
                o = kn[kem]
                onq = tampon.get((o, "rotation_quaternion"))
                if onq and sum(x * y for x, y in zip(onq[-1][1], q)) < 0:
                    q = -q                          # kuaterniyon isaret surekliligi
                tampona(o, "rotation_quaternion", f + 1, q)
                tampona(o, "location", f + 1, l)
                tampona(o, "scale", f + 1, o3)
            if a.form:
                for ek, ana in form_model.EK_KOL.items():
                    # Ek kol ana kolun alt kemigi: ana kolla birlikte doner.
                    # Ana kol TAKIP_SINIR'dan cok donerse ek kol o acida kalir;
                    # ana kolun olcegi (WoM sol el uzatmasi) ek kola gecmez.
                    # Yerel donusum = Mm^-1 . Mc . sallanma (Mc: sinirli donus,
                    # ana kolun pivotu etrafinda, ana kolun oteleme payiyla).
                    lm, qm, om = son_kol[ana]
                    if qm.w < 0:
                        qm = -qm
                    w = form_model.sinir_orani(math.degrees(qm.angle))
                    qc = Quaternion().slerp(qm, w) if w < 1.0 else qm
                    pm = blender_nokta(pivot[ana])
                    tas = lm - (pm - qm @ pm)
                    Mc = Matrix.Translation(tas + pm - qc @ pm) @ qc.to_matrix().to_4x4()
                    L = (Matrix.LocRotScale(lm, qm, om).inverted() @ Mc
                         @ yerel(ek, [0, 0, form_model.sallanma(k["t"], ek, faz_a)], [0, 0, 0], pv=pivot_ek[ek]))
                    l, q, o3 = L.decompose()
                    o = kn[ek]
                    onq = tampon.get((o, "rotation_quaternion"))
                    if onq and sum(x * y for x, y in zip(onq[-1][1], q)) < 0:
                        q = -q
                    tampona(o, "rotation_quaternion", f + 1, q)
                    tampona(o, "location", f + 1, l)
                    tampona(o, "scale", f + 1, o3)

    # ---- buz oklari (ok_film.py): her ok bir nesne, konum ve yon kare kare ----
    if oklar:
        ok_g, ok_d, ok_i = YF.ok_varliklari(os.path.join(klasor, "varlik"))
        ok_orgu = {}
        for tur_ in sorted({ok.get("tur", "buz") for ok in oklar}):
            ok_me = bpy.data.meshes.new("%s_ok" % tur_)
            ks, ps, uv = [], [], []
            for pts, u in B.kupler(B.Model(B.oku(ok_g))):
                i0 = len(ks)
                ks.extend(blender_nokta(p) for p in pts)
                ps.append((i0, i0 + 1, i0 + 2, i0 + 3))
                uv.extend(u)
            ok_me.from_pydata(ks, [], ps)
            lay = ok_me.uv_layers.new()
            for j, dd in enumerate(lay.data):
                dd.uv = uv[j]
            if tur_ == "buz":
                ok_me.materials.append(doku_malzemesi(ok_d, isik_yol=ok_i))
            else:
                # insan okcunun oku (yay_film.py): buz okunun bicimi, oyunun ok renkleri
                nd = os.path.join(klasor, "varlik", "normal_ok.png")
                YF._yaz(nd, YA.normal_ok_paleti())
                ok_me.materials.append(doku_malzemesi(nd))
            ok_orgu[tur_] = ok_me
        for ok in oklar:
            ob = bpy.data.objects.new(ok["ad"], ok_orgu[ok.get("tur", "buz")])
            ob.rotation_mode = "XYZ"
            sc.collection.objects.link(ob)
            onceki_g = None
            for f, r in enumerate(ok["kareler"][:len(kam_iz)]):
                gor = bool(r and r[5])
                if gor:
                    tampona(ob, "location", f + 1, (r[0], r[1], r[2]))
                    tampona(ob, "rotation_euler", f + 1, (math.radians(r[4]), 0.0, math.radians(r[3])))
                if gor != onceki_g:
                    ob.hide_render = not gor
                    ob.keyframe_insert("hide_render", frame=f + 1)
                    onceki_g = gor

    # creeper tislamasi yanip soner (oyunun getWhiteOverlayProgress ritmi): kayarak degil
    for soket in tislama_dugum.values():
        for fc in egriler(soket.id_data):
            for kp in fc.keyframe_points:
                kp.interpolation = "CONSTANT"

    # ---- dolgu isiklari (v7.99.16) ----
    # "isiklar": [{"nokta": [x, y, z], "guc": W, "renk": [r, g, b], "yaricap": r,
    #              "t": [bas, son]}] -- gorunmeyen nokta isigi (sinemadaki
    # dolgu isigi). Kulubenin ici yalniz pencere ve kapidan isik aliyordu;
    # Baris'in siyah kiyafeti zeminle birlesiyordu (ilk onizleme). Sahneye
    # blok eklemeden aydinlatir; "t" verilirse yalniz o aralikta yanar.
    for i, li in enumerate(senaryo.get("isiklar", [])):
        lamba = bpy.data.lights.new("dolgu_%d" % i, "POINT")
        lamba.energy = float(li.get("guc", 30.0))
        lamba.color = tuple(li.get("renk", [1.0, 0.86, 0.68]))
        lamba.shadow_soft_size = float(li.get("yaricap", 0.3))
        ob_l = bpy.data.objects.new("dolgu_%d" % i, lamba)
        ob_l.location = Vector(li["nokta"])
        sc.collection.objects.link(ob_l)
        if "t" in li:
            guc = lamba.energy
            anahtar = aralik_anahtarlari(harita, li["t"][0], li["t"][1], guc, 0.0)
            for f_ in sorted(anahtar):
                lamba.energy = anahtar[f_]
                lamba.keyframe_insert("energy", frame=f_)
            for fc in egriler(lamba):
                for kp in fc.keyframe_points:
                    kp.interpolation = "CONSTANT"     # yanip soner, yavasca kararmaz

    # ---- kivilcimlar ----
    kivilcim_kur(bpy, efektler, fps, doku_malzemesi, harita,
                 zemin=lambda x, y, t_: zemin_yuksekligi(senaryo, x, y, t_),
                 vurgu=({ad: _agirlik(senaryo, ad) for ad in OR.aktorler(senaryo)}
                        if senaryo.get("darbe_vurgusu") else None))

    # ---- kamera ----
    kam = bpy.data.objects.new("kamera", bpy.data.cameras.new("kamera"))
    sc.collection.objects.link(kam)
    sc.camera = kam
    soru_kameraya(bpy, kam)
    # olen yaratigin "puf"u (olum.py): kameraya donuk parcaciklar, kamera kurulunca
    puf_kur(bpy, efektler, harita, kam)
    kirilma_kur(bpy, efektler, harita, kam)
    kam.data.clip_start = 0.05
    rnd = random.Random(7)
    sars_kare = [kare_bul(harita, s) for s in sarsinti]
    # darbe vurgusu (senaryo "darbe_vurgusu"): travma modeli eski sarsintinin yerine
    darbe_kare = (travma_karaleri(darbe_listesi(senaryo, efektler, sarsinti), harita, fps, len(kam_iz))
                  if senaryo.get("darbe_vurgusu") else None)
    dof_kendi = any(c[4] for c in kam_iz)
    bulanik_kare = bulaniklik_karaleri(senaryo, harita, len(kam_iz))
    # bulaniklik disinda keskin kalsin: yalniz bulaniklik icin acilan alan
    # derinligi tabanda f/128 (1. bolum gibi odak yazmayan cekimler degismez)
    fstop_taban = float(senaryo.get("fstop", 2.2)) if dof_kendi else 128.0
    if dof_kendi or bulanik_kare:
        kam.data.dof.use_dof = True
        kam.data.dof.aperture_fstop = fstop_taban
    kam.rotation_mode = "QUATERNION"
    titreme_kare = titreme_karaleri(senaryo, harita, len(kam_iz))
    karar_kare = kararma_karaleri(senaryo, harita, len(kam_iz))
    rnd_t = random.Random(11)
    if titreme_kare or karar_kare:
        # pozlama kirpismasi: titreme suresince her karede biraz karanlik;
        # kararma: siyaha iner. rnd_t yalniz titreme karesinde cagrilir
        # (kararma eklenince titremenin dizisi degismesin)
        taban_poz = sc.view_settings.exposure
        for f in range(len(kam_iz)):
            g_ = titreme_kare.get(f, 0.0)
            k_ = karar_kare.get(f, 0.0)
            sc.view_settings.exposure = (taban_poz - (rnd_t.uniform(0.0, 0.9) * g_ if g_ else 0.0)
                                         - KARARMA_EV * k_)
            if (g_ or k_ or titreme_kare.get(f - 1) or titreme_kare.get(f + 1)
                    or karar_kare.get(f - 1) or karar_kare.get(f + 1) or f == 0):
                sc.view_settings.keyframe_insert("exposure", frame=f + 1)
        sc.view_settings.exposure = taban_poz
    for f, (kp, bk, lens, yatik, odak) in enumerate(kam_iz):
        yuvarla = 0.0
        if darbe_kare is not None:
            dx_, dy_, dz_, yuvarla = sarsinti_ofseti(f, darbe_kare[f][0], darbe_kare[f][1], fps)
            titre = Vector((dx_, dy_, dz_))
        else:
            sars = sum(max(0.0, 1 - (f - s) / (0.3 * fps)) for s in sars_kare if 0 <= f - s < 0.3 * fps)
            titre = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1))) * 0.06 * sars
        q = (Vector(bk) - Vector(kp)).to_track_quat("-Z", "Y")
        if yatik:
            q = q @ Quaternion((0, 0, 1), math.radians(yatik))
        if yuvarla:
            q = q @ Quaternion((0, 0, 1), math.radians(yuvarla))
        onq = tampon.get((kam, "rotation_quaternion"))
        if onq and sum(x * y for x, y in zip(onq[-1][1], q)) < 0:
            q = -q
        if titreme_kare.get(f):
            # goruntu titremesi (senaryo "titreme"): ayri tohumla, 1. bolumun
            # sarsinti dizisi degismesin
            g_ = titreme_kare[f]
            titre = titre + Vector((rnd_t.uniform(-1, 1), rnd_t.uniform(-1, 1), rnd_t.uniform(-1, 1))) * 0.035 * g_
            eksen_ = Vector((rnd_t.uniform(-1, 1), rnd_t.uniform(-1, 1), rnd_t.uniform(-1, 1))).normalized()
            q = q @ Quaternion(eksen_, math.radians(1.6 * g_))
        tampona(kam, "location", f + 1, Vector(kp) + titre)
        tampona(kam, "rotation_quaternion", f + 1, q)
        tampona(kam.data, "lens", f + 1, (lens,))
        if kam.data.dof.use_dof:
            if odak:
                r_ = aktorler[odak].kayit[min(f, len(aktorler[odak].kayit) - 1)]
                d = (Vector((r_["x"], r_["y"], r_["z"] + 1.3 * aktorler[odak].olcek)) - Vector(kp)).length
            else:
                d = (Vector(bk) - Vector(kp)).length
            if bulanik_kare:
                b_ = bulanik_kare.get(f)
                fs_ = fstop_taban
                if b_:
                    u_, fs_b, md_ = b_
                    d = d + (md_ - d) * u_
                    fs_ = math.exp(math.log(fstop_taban) + (math.log(fs_b) - math.log(fstop_taban)) * u_)
                tampona(kam.data.dof, "aperture_fstop", f + 1, (fs_,))
            tampona(kam.data.dof, "focus_distance", f + 1, (d,))
    toplu_anahtar(bpy, tampon, kam)
    # birakilan capa takili kaldigi yerde (anahtarlar yazildiktan sonra okunur)
    capa_birak_kur(bpy, senaryo, aktorler, kam_iz)

    # ---- Satanachia'nin ruhu: siyah bulutlu kure (senaryo "ruh") ----
    ruh_kur(bpy, senaryo, harita)
    kar_kur(bpy, senaryo, harita, [c[0] for c in kam_iz])
    firtina_kar_kur(bpy, senaryo, harita, kam)

    # ---- Thomas gozleri: goz ayarli aktorler, goz="thomas" planlarda (REFERANS_THOMAS_RIG.md) ----
    def _agiz_c(ad):
        a_ = aktorler[ad]
        if not a_.v.get("agiz", senaryo.get("agiz", False)):
            return None
        c_ = AGZ.agiz_cizelgesi(senaryo.get("olaylar", []), ad, fps, yazi_suresi)
        return c_ if any(s_ != "X" for _t, s_ in c_) else None
    thomas_goz.kur(bpy, senaryo, harita, aktorler, kemik_nesne, kare_bul, B.yol, agiz_cizelgesi=_agiz_c)

    if senaryo.get("mekan") == "oda":
        oda_kur(bpy, senaryo, doku_malzemesi, harita, fps, kam_iz, aktor_parcalari, kemik_nesne,
                {ad: a.kayit for ad, a in aktorler.items()})
    # sis perdesi ve darbe karesi: oda kompozitorunden SONRA (zincire eklenir)
    kompozitor_kur(bpy, senaryo, harita, efektler)

    os.makedirs(os.path.join(klasor, "kare"), exist_ok=True)
    if isinstance(tek_kare, list):           # denetim: secili kareler, tek kurulumla
        for f in tek_kare:
            sc.frame_set(f)
            sc.render.filepath = os.path.join(klasor, "kare", "%04d.png" % f)
            bpy.ops.render.render(write_still=True)
        return
    if tek_kare:
        sc.frame_start = sc.frame_end = tek_kare
    if aralik:
        sc.frame_start, sc.frame_end = max(1, aralik[0]), min(sc.frame_end, aralik[1])
    sc.frame_step = max(1, adim)
    # kaldigi yerden devam: var olan kareyi yeniden cizme (uzun cizimler parca parca)
    sc.render.use_overwrite = False
    sc.render.use_placeholder = True
    bpy.ops.render.render(animation=True)
    with open(os.path.join(klasor, "yazilar.json"), "w", encoding="utf-8") as fh:
        json.dump({"fps": fps, "yazilar": yazilar, "kare": len(kam_iz)}, fh, ensure_ascii=False)


def egriler(veri):
    """Bir veri blogunun animasyon egrileri, Blender surumunden bagimsiz.
    Blender 5'te action katmanli: egriler katman > serit > kanal torbasinda,
    action.fcurves YOK. Eski yol (hasattr(action, "fcurves")) 5.2'de sessizce
    bos liste veriyordu: dolgu isiginin "t" araligi CONSTANT olmadi, isik
    5,6-8,6 sn boyunca yavas yavas sondu (kure onizlemesi, v7.99.16).
    thomas_goz.py ayni yolu kullaniyor."""
    ad = getattr(veri, "animation_data", None)
    if not ad or not ad.action:
        return []
    if hasattr(ad.action, "fcurves"):
        return list(ad.action.fcurves)
    out = []
    for katman in getattr(ad.action, "layers", []):
        for serit in katman.strips:
            for kanal in serit.channelbags:
                out += list(kanal.fcurves)
    return out


def toplu_anahtar(bpy, tampon, kam=None):
    """{(nesne, yol): [(kare, deger...)]} -> fcurve'lere tek seferde (DOGRUSAL).
    kamera.data.dof gibi ic yapilarin yolu kamera verisine gore yazilir.
    Kesme anlari: kamera iki ardisik karede farkli atisa gecince dogrusal
    ara deger zaten kare basina anahtar oldugu icin olusmuyor."""
    for (ob, yol), seri in tampon.items():
        hedef, tam_yol = ob, yol
        if kam is not None and ob == kam.data.dof:
            hedef, tam_yol = kam.data, "dof." + yol
        ad = hedef.animation_data_create()
        if ad.action is None:
            ad.action = bpy.data.actions.new((getattr(hedef, "name", "x")) + "_hareket")
        k = len(seri[0][1])
        for i in range(k):
            fc = ad.action.fcurve_ensure_for_datablock(hedef, tam_yol, index=i if k > 1 else 0)
            fc.keyframe_points.add(len(seri))
            co = []
            for f, d in seri:
                co += (f, d[i])
            fc.keyframe_points.foreach_set("co", co)
            fc.keyframe_points.foreach_set("interpolation", [1] * len(seri))   # LINEAR
            fc.update()


def gok_kapat(bpy, sc, gunes, ay):
    """Kapali oda: dis isik yok, dunya simsiyah."""
    sc.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.0
    gunes.data.energy = 0.0
    ay.data.energy = 0.0


KOTU_GOZ_GRUBU = "kotu_goz"
KOTU_KARANLIK = (2.2, 3.5)   # karanlik bolge: bu yaricapa kadar TAM karanlik, ikincisinde normal (blok)


def kotu_karanlik_kur(bpy, beden, gozler, merkez=None, yaricap=KOTU_KARANLIK, sis=None):
    """Kotunun bedeninin kapladigi piksellerde YALNIZ kendi gozlerinin isigi kalir.

    Kullanici (2026-10-12, onizlemede x8 bakinca): "340 daha beyaz, 610 kare
    siyah". Olculdu (960x540, 64 ornek): 340'ta beden 6,69/255, sis gizlenince
    0,08/255 -- bedene isik GELMIYOR; griyi kamerayla kotu arasindaki SIS
    veriyor (kapi acik, hüzme odayi aydinlatiyor). 610'da kapi kapali, sisi
    yalniz gozler aydinlatiyor, o yuzden siyah. Ayni kotu iki planda farkli
    gorunuyordu.
    Isik baglamasi bunu cozemez: sis kotunun onunde, odanin ortasinda; sisi
    kapi isigindan dislamak hüzmeyi de yok eder. O yuzden kompozitorde:
    bedenin kapsami (Cryptomatte, kenar yumusakligi ve alan derinligi dahil)
    icinde goruntu = gozlerin isik grubu (ayni gurultu gidericiden gecmis),
    disinda goruntu aynen. Gozler ayri nesne, bedenin onunde: kapsamin
    disinda kalir, kendileri degismez. Kapi kapaliyken (610) iki yol ayni
    sonucu verir; kotu kadrajda degilse kapsam 0, kare bire bir eskisi.

    KARANLIK BOLGE (kullanici, ayni gun, 8 kat parlatilmis 340'a bakinca):
    "sadece karakterin kendisine karaltı uygulanmış ... etrafı da karanlık
    kendisi de karanlık, sadece gözleri gözükecek". Kotunun merkezine
    (`merkez`, kokun 1 blok ustu) `yaricap[0]`'dan yakin her yuzey (duvar,
    zemin, toz) TAM karanlik, `yaricap[1]`'e kadar yumusakca normale doner:
    piksel, ilk carptigi yuzeyin dunya konumuna (Position gecisi) gore
    karartilir; karanlikta yine yalniz gozlerin isik grubu kalir. 340'ta
    arkasindaki duvarlar 2,1 blokta -- ic yaricap 2,2 onlari tam kapsar.
    Konum ana katmandan ALINMAZ: sis isinlarin bir kismini duvara varmadan
    saciyor, ortalama konum kayiyor ve maske gurultulu cikiyordu (ilk
    onizleme: 340'ta duvarlar aydinlik kaldi, sag yari karincalandi). Konum
    ayri, sissiz, 4 ornekli bir katmandan ("kotu_konum") okunur; o katman
    yalniz konum verir, gurultu gidericiden gecmez (ucuz)."""
    sc = bpy.context.scene
    vl = sc.view_layers[0]
    grup = vl.lightgroups.add(name=KOTU_GOZ_GRUBU)
    for g in gozler:
        g.lightgroup = grup.name
    vl.use_pass_cryptomatte_object = True
    vl.cycles.denoising_store_passes = True
    ng = bpy.data.node_groups.new("kotu_karanlik", "CompositorNodeTree")
    ng.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    rl = ng.nodes.new("CompositorNodeRLayers")
    rl.scene = sc
    rl.layer = vl.name
    cr = ng.nodes.new("CompositorNodeCryptomatteV2")
    cr.source = "RENDER"
    cr.scene = sc
    cr.layer_name = vl.name + ".CryptoObject"
    cr.matte_id = ",".join(ob.name for ob in beden)
    gg = ng.nodes.new("CompositorNodeDenoise")
    mx = ng.nodes.new("ShaderNodeMix")
    mx.data_type = "RGBA"
    cikis = ng.nodes.new("NodeGroupOutput")
    soket = lambda n, kim: next(s for s in n if s.identifier == kim)
    ng.links.new(rl.outputs["Image"], cr.inputs["Image"])
    ng.links.new(rl.outputs["Combined_" + grup.name], gg.inputs["Image"])
    ng.links.new(rl.outputs["Denoising Albedo"], gg.inputs["Albedo"])
    ng.links.new(rl.outputs["Denoising Normal"], gg.inputs["Normal"])
    kapsam = cr.outputs["Matte"]
    if merkez is not None:
        vk = sc.view_layers.new("kotu_konum")
        vk.samples = 4
        vk.cycles.use_denoising = False
        vk.use_pass_position = True
        if sis is not None:
            ks = bpy.data.collections.new("kotu_sis")
            sc.collection.children.link(ks)
            for c in list(sis.users_collection):
                c.objects.unlink(sis)
            ks.objects.link(sis)
            vk.layer_collection.children[ks.name].exclude = True
        rk = ng.nodes.new("CompositorNodeRLayers")
        rk.scene = sc
        rk.layer = vk.name
        uz = ng.nodes.new("ShaderNodeVectorMath")
        uz.operation = "DISTANCE"
        ng.links.new(rk.outputs["Position"], uz.inputs[0])
        uz.inputs[1].default_value = tuple(merkez)
        mr = ng.nodes.new("ShaderNodeMapRange")
        mr.interpolation_type = "SMOOTHSTEP"
        mr.clamp = True
        ng.links.new(soket(uz.outputs, "Value"), soket(mr.inputs, "Value"))
        soket(mr.inputs, "From Min").default_value = yaricap[0]
        soket(mr.inputs, "From Max").default_value = yaricap[1]
        soket(mr.inputs, "To Min").default_value = 1.0
        soket(mr.inputs, "To Max").default_value = 0.0
        en = ng.nodes.new("ShaderNodeMath")
        en.operation = "MAXIMUM"
        ng.links.new(kapsam, en.inputs[0])
        ng.links.new(soket(mr.outputs, "Result"), en.inputs[1])
        kapsam = en.outputs[0]
    ng.links.new(kapsam, soket(mx.inputs, "Factor_Float"))
    ng.links.new(rl.outputs["Image"], soket(mx.inputs, "A_Color"))
    ng.links.new(gg.outputs["Image"], soket(mx.inputs, "B_Color"))
    ng.links.new(soket(mx.outputs, "Result_Color"), cikis.inputs[0])
    sc.compositing_node_group = ng
    sc.render.use_compositing = True
    # CPU: Blender 5.2'de kompozitorun varsayilan aygiti GPU ve EGL baglami
    # aciyor (olculdu: LD_DEBUG'da 2 libEGL yuklemesi, CPU'da 0). Bulut
    # iscisinde libEGL yok -- oda iscisi o01 "libEGL.so.1 missing" ile durdu.
    sc.render.compositor_device = "CPU"
    return ng


def _kup_ekle(bpy, merkez, boyut, malz, ad="kup"):
    bpy.ops.mesh.primitive_cube_add(size=1, location=merkez)
    ob = bpy.context.object
    ob.name = ad
    ob.scale = boyut
    ob.data.materials.append(malz)
    # UV: her yuz tek blok dokusu, boyutla tekrarlanir
    uvs = []
    for poly in ob.data.polygons:
        n = poly.normal
        if abs(n.z) > 0.5:
            sx, sy = boyut[0], boyut[1]
        elif abs(n.x) > 0.5:
            sx, sy = boyut[1], boyut[2]
        else:
            sx, sy = boyut[0], boyut[2]
        uvs.extend((0, 0, sx, 0, sx, sy, 0, sy))
    ob.data.uv_layers.active.data.foreach_set("uv", uvs)
    return ob


def oda_kur(bpy, senaryo, doku_malzemesi, harita, fps, kam_iz, aktor_parcalari=None, kemik_nesne=None,
            aktor_kayit=None):
    """7. sahne: karanlik oda (SERI_SEZON1.md).

    Tam karanlik; yalniz iki beyaz goz. Kapi acildigi an BEMBEYAZ, hüzmede
    yogun toz (yillardir acilmamis oda). Kural: kapidan giren isik kotuye
    ULASMAZ -- isik seridi yerde onun onunde biter; gozler kendi isigiyla
    parlar, bedenden hicbir yuzey aydinlanmaz (beden "kotu" aktoru, isik
    baglamasiyla butun isiklardan dislanir -- v7.99.14).
    "oda": {"genis", "derin", "yuks", "kapi_x", "goz": [x, y, z], "goz_aci"}
    Sahne olaylari: {"t", "kapi": "ac"|"kapat", "sure"},
                    {"t", "goz_bak": "kapi"|"kamera"|[x, y], "sure"}."""
    from mathutils import Vector
    o = senaryo.get("oda", {})
    G, D, Y = o.get("genis", 12), o.get("derin", 12), o.get("yuks", 5)
    kx = o.get("kapi_x", 0.0)
    yol = MCPREP_DOKU
    duvar = doku_malzemesi(os.path.join(yol, "deepslate_bricks.png"))
    zemin = doku_malzemesi(os.path.join(yol, "deepslate_tiles.png"))
    _kup_ekle(bpy, (0, 0, -0.5), (G, D, 1), zemin, "oda_zemin")
    _kup_ekle(bpy, (0, 0, Y + 0.5), (G, D, 1), duvar, "oda_tavan")
    _kup_ekle(bpy, (-G / 2 - 0.5, 0, Y / 2), (1, D, Y), duvar, "oda_sol")
    _kup_ekle(bpy, (G / 2 + 0.5, 0, Y / 2), (1, D, Y), duvar, "oda_sag")
    _kup_ekle(bpy, (0, -D / 2 - 0.5, Y / 2), (G, 1, Y), duvar, "oda_arka")
    # kapili on duvar (y = +D/2): kapi boslugu kx..kx+1, yukseklik 2
    yd = D / 2 + 0.5
    sol_g = (kx + G / 2)
    _kup_ekle(bpy, (-G / 2 + sol_g / 2, yd, Y / 2), (sol_g, 1, Y), duvar, "oda_on_sol")
    sag_g = G / 2 - (kx + 1)
    _kup_ekle(bpy, (kx + 1 + sag_g / 2, yd, Y / 2), (sag_g, 1, Y), duvar, "oda_on_sag")
    _kup_ekle(bpy, (kx + 0.5, yd, 2 + (Y - 2) / 2), (1, 1, Y - 2), duvar, "oda_kapi_ust")
    # disaridaki bembeyaz: kapinin ardinda isik saçan duz yuzey
    beyaz = bpy.data.materials.new("kapi_beyaz")
    beyaz.use_nodes = True
    bb = beyaz.node_tree.nodes["Principled BSDF"]
    bb.inputs["Base Color"].default_value = (1, 1, 1, 1)
    bb.inputs["Emission Color"].default_value = (1, 0.98, 0.94, 1)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(kx + 0.5, D / 2 + 1.6, 1.0))
    dis = bpy.context.object
    dis.rotation_euler = (math.radians(90), 0, 0)
    dis.scale = (6, 4, 1)
    dis.data.materials.append(beyaz)
    # kapi kanadi: mentese kx'te, 0 -> 100 derece disari acilir
    mentese = bpy.data.objects.new("kapi_mentese", None)
    mentese.location = (kx, D / 2 + 0.5, 0)
    bpy.context.scene.collection.objects.link(mentese)
    kanat = _kup_ekle(bpy, (0.5, 0, 1.0), (1, 0.18, 2), doku_malzemesi(os.path.join(yol, "dark_oak_planks.png")), "kapi")
    kanat.parent = mentese
    # hüzme: kapidan iceri bakan spot + odayi dolduran ince sis
    spot = bpy.data.objects.new("kapi_spot", bpy.data.lights.new("kapi_spot", "SPOT"))
    spot.data.spot_size = math.radians(o.get("huzme_aci", 38))
    spot.data.spot_blend = 0.25
    spot.data.shadow_soft_size = 0.4
    spot.location = (kx + 0.5, D / 2 + 1.4, 1.6)
    spot.rotation_euler = (math.radians(o.get("huzme_egim", 62)), 0, math.radians(180))
    bpy.context.scene.collection.objects.link(spot)
    sis = bpy.data.materials.new("sis")
    sis.use_nodes = True
    nt = sis.node_tree
    for n in list(nt.nodes):
        if n.type != "OUTPUT_MATERIAL":
            nt.nodes.remove(n)
    vol = nt.nodes.new("ShaderNodeVolumePrincipled")
    vol.inputs["Density"].default_value = o.get("sis", 0.06)
    nt.links.new(vol.outputs[0], nt.nodes["Material Output"].inputs["Volume"])
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, Y / 2))
    sk = bpy.context.object
    sk.scale = (G, D, Y)
    sk.data.materials.append(sis)
    # toz: hüzmenin icinde yavas suzulen zerreler (yalniz isikta gorunur)
    toz_m = bpy.data.materials.new("toz")
    toz_m.use_nodes = True
    toz_m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.9, 0.88, 0.82, 1)
    rnd = random.Random(23)
    son = len(harita)
    for _ in range(int(o.get("toz", 160))):
        u = rnd.uniform(0.05, 1.0)
        merkez = (kx + 0.5 + rnd.uniform(-0.8, 0.8) * u * 2, D / 2 - u * D * 0.6, rnd.uniform(0.1, 2.4) * (1 - u * 0.5))
        tz = _kup_nesne(bpy, toz_m, rnd.uniform(0.012, 0.03), merkez, "toz")
        p = Vector(merkez)
        for f in range(1, son + 1, int(fps)):
            tz.location = p
            tz.keyframe_insert("location", frame=f)
            p = p + Vector((rnd.uniform(-0.05, 0.05), rnd.uniform(-0.05, 0.05), rnd.uniform(-0.03, 0.02)))
    # gozler: tek karakter, iki goz; beden senaryodaki "kotu" aktoru (karanlikta, asagida)
    gz = o.get("goz", [kx - 3.5, -D / 2 + 2.0, 1.75])
    kotu = o.get("kotu")
    goz_k = bpy.data.objects.new("gozler", None)
    bpy.context.scene.collection.objects.link(goz_k)
    if kotu:
        # gozler KAFAYA bagli: kotu donunce kafasiyla doner. Kafanin yerel
        # uzayi model uzayi (Blender ekseni, blok): yuz +Y'de 0.25'te; gozler
        # yuzun 0.004 onunde, eskisiyle ayni yukseklik ve aralikta.
        # (Ilk denemede gozler kendi merkezleri etrafinda doniyordu: son
        # 73 derecelik donuste sol goz kafanin icinde kaldi -- onizleme.)
        if any("goz_bak" in ol for ol in senaryo.get("olaylar", [])):
            raise ValueError("oda: kotu aktoru varken goz_bak kullanilmaz -- kotuye 'bak' olayi ver")
        goz_k.parent = kemik_nesne[kotu]["head"]
        goz_k.location = (0.0, 0.25 + 0.004, gz[2])
    else:
        goz_k.location = gz
        goz_k.rotation_euler = (0, 0, math.radians(o.get("goz_aci", 0)))
    gm = bpy.data.materials.new("goz")
    gm.use_nodes = True
    gb = gm.node_tree.nodes["Principled BSDF"]
    gb.inputs["Base Color"].default_value = (1, 1, 1, 1)
    gb.inputs["Emission Color"].default_value = (1, 1, 1, 1)
    gb.inputs["Emission Strength"].default_value = o.get("goz_parlaklik", 6.0)
    # IKI goz (kullanici: "ben 2 tane goz istemistim"). Ilk surum "iki cift
    # goz" sozunu dort goz diye okumustu.
    for (dx, dz, w, h) in ((-0.15, 0.0, 0.11, 0.055), (0.15, 0.0, 0.11, 0.055)):
        bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0))
        g = bpy.context.object
        g.rotation_euler = (math.radians(90), 0, 0)
        g.scale = (w, h, 1)
        g.location = (dx, 0, dz)
        g.data.materials.append(gm)
        g.parent = goz_k
    # KOTUNUN BEDENI (kullanici, 2026-10-12): "karanlik gozukmesi lazimdi,
    # isigin gelmemesi lazimdi ... bedeni yok sadece gozu var". Ilk cizimde
    # beden hic yoktu, duvarin isigi gozlerin arasindan gorunuyordu. Beden
    # senaryodaki "kotu" aktoru (kullanicinin skini); HICBIR isik ona
    # ulasmaz: kapi spotu, kapinin ardindaki parlak yuzey ve gozlerin kendi
    # isigi bedeni ISIK BAGLAMASIYLA disarida birakir (yalniz dislama:
    # odanin geri kalani eskisi gibi aydinlanir).
    # Isik baglamasi YALNIZ dogrudan isigi keser: zeminden ve sisten seken
    # isik dislanan bir kupu yine aydinlatti (olculdu: 208 -> 91) ve ilk
    # onizlemede kotunun taci karanlikta parladi. O yuzden beden malzemesi
    # SIMSIYAH: renk yok, yansima yok; skinden yalniz saydamlik (tacin ve
    # katmanlarin silueti skindeki gibi kalsin).
    kotu_parca = (aktor_parcalari or {}).get(kotu, [])
    if kotu_parca:
        kc = bpy.data.collections.new("kotu_beden")
        siyahlar = {}
        for ob in kotu_parca:
            kc.objects.link(ob)
            for i, m in enumerate(ob.data.materials):
                if m.name not in siyahlar:
                    k = m.copy()
                    k.name = m.name + "_zifiri"
                    bs = k.node_tree.nodes["Principled BSDF"]
                    for l in list(bs.inputs["Base Color"].links):
                        k.node_tree.links.remove(l)
                    bs.inputs["Base Color"].default_value = (0, 0, 0, 1)
                    bs.inputs["Specular IOR Level"].default_value = 0.0
                    bs.inputs["Roughness"].default_value = 1.0
                    siyahlar[m.name] = k
                ob.data.materials[i] = siyahlar[m.name]
        for co in kc.collection_objects:
            co.light_linking.link_state = "EXCLUDE"
        for em in [spot, dis] + list(goz_k.children):
            em.light_linking.receiver_collection = kc
        kayit = aktor_kayit[kotu] if aktor_kayit else []
        if kayit and any(abs(r["x"] - kayit[0]["x"]) + abs(r["y"] - kayit[0]["y"]) > 1e-6 for r in kayit):
            raise ValueError("oda: kotu yer degistiriyor, karanlik bolgenin merkezi sabit")
        merkez = (kayit[0]["x"], kayit[0]["y"], kayit[0]["z"] + 1.0) if kayit else None
        kotu_karanlik_kur(bpy, kotu_parca, list(goz_k.children), merkez, tuple(o.get("karanlik", KOTU_KARANLIK)), sk)
    # sahne olaylari
    acik, goz_aci = 0.0, o.get("goz_aci", 0)
    dis_guc, spot_guc = o.get("kapi_parlaklik", 30.0), o.get("huzme_guc", 2500.0)

    def anahtar_kapi(f, a):
        mentese.rotation_euler = (0, 0, math.radians(100 * a))
        mentese.keyframe_insert("rotation_euler", frame=f)
        bb.inputs["Emission Strength"].default_value = dis_guc * a
        bb.inputs["Emission Strength"].keyframe_insert("default_value", frame=f)
        spot.data.energy = spot_guc * a
        spot.data.keyframe_insert("energy", frame=f)
    anahtar_kapi(1, 0.0)
    goz_k.keyframe_insert("rotation_euler", frame=1)
    for ol in sorted(senaryo.get("olaylar", []), key=lambda x: x["t"]):
        f0 = kare_bul(harita, ol["t"]) + 1
        f1 = kare_bul(harita, ol["t"] + ol.get("sure", 0.6)) + 1
        if "kapi" in ol:
            hedef = 1.0 if ol["kapi"] == "ac" else 0.0
            anahtar_kapi(f0, acik)
            anahtar_kapi(max(f1, f0 + 1), hedef)
            acik = hedef
        if "goz_bak" in ol:
            h = ol["goz_bak"]
            if h == "kapi":
                hp = (kx + 0.5, D / 2)
            elif h == "kamera":
                kp = kam_iz[min(len(kam_iz) - 1, f1)][0]
                hp = (kp[0], kp[1])
            else:
                hp = (h[0], h[1])
            yeni = yon_aci((gz[0], gz[1]), hp)
            yeni = goz_aci + ((yeni - goz_aci + 180) % 360 - 180)
            goz_k.rotation_euler = (0, 0, math.radians(goz_aci))
            goz_k.keyframe_insert("rotation_euler", frame=f0)
            goz_k.rotation_euler = (0, 0, math.radians(yeni))
            goz_k.keyframe_insert("rotation_euler", frame=max(f1, f0 + 1))
            goz_aci = yeni


# ---- kitap esyasi (v7.99.16, 2. bolum Part 1: kitapliktaki ates kitabi) ----
# Kagit gibi sol yumrukta, ayni yerde; dinlenmede yatay. "kitap": kapali (iki
# kapak, sirt, krem sayfalar; raftan alirken ve koyarken). "kitap_acik": sirttan
# V acilmis iki yari, sayfalar ustte (okurken; kapali kitapla okumak garip
# duruyordu, ilk onizleme).
KITAP_ESYA = ("kitap", "kitap_acik")
KITAP_ACI = 20.0              # acik kitabin her yarisi duzden bu kadar kalkik


def kitap_ormesi(acik=False):
    """(koseler, yuzler, malzeme) -- kagidin merkezine gore, blok biriminde
    (Blender ekseni: x yan, y kagidin uzunlugu, z kalinlik). Malzeme 0 kapak,
    1 sayfa. Kutu: (x0, x1, uzunluk0, uzunluk1, kalinlik0, kalinlik1, malzeme,
    sirt ekseni etrafinda donus derecesi)."""
    if acik:
        KUTU = []
        for yon in (1, -1):
            x0, x1 = (0.0, 5.0) if yon > 0 else (-5.0, 0.0)
            KUTU += [(x0, x1, -4.0, 4.0, -0.35, 0.0, 0, yon * KITAP_ACI),
                     (x0 * 0.96, x1 * 0.96, -3.8, 3.8, 0.0, 0.55, 1, yon * KITAP_ACI)]
    else:
        KUTU = [(-3.0, 3.0, -4.0, 4.0, 0.65, 1.0, 0, 0.0), (-3.0, 3.0, -4.0, 4.0, -1.0, -0.65, 0, 0.0),
                (-3.0, -2.65, -4.0, 4.0, -0.65, 0.65, 0, 0.0), (-2.65, 2.85, -3.85, 3.85, -0.65, 0.65, 1, 0.0)]
    ks, ys, mi = [], [], []
    for x0, x1, u0, u1, k0, k1, m_, aci in KUTU:
        c, s = math.cos(math.radians(aci)), math.sin(math.radians(aci))
        i0 = len(ks)
        for xx in (x0, x1):
            for kk in (k0, k1):
                for uu in (u0, u1):
                    ks.append(((xx * c - kk * s) / 16.0, uu / 16.0, (xx * s + kk * c) / 16.0))
        for f_ in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)):
            ys.append(tuple(i0 + v for v in f_))
            mi.append(m_)
    return ks, ys, mi


# ---- goruntu titremesi (v7.99.16, 2. bolum Part 1) ----
# Kullanici (Satanachia'nin ruhu girerken): "arasi titresin biraz". Senaryo:
# "titreme": [{"t": [bas, son], "guc": 1.0}]. Kamera kare kare sarsilir,
# pozlama kirpisir (karanliga). Sarsinti (vurusun son temasi) ayri kalir.
def titreme_karaleri(senaryo, harita, n):
    """{kare: guc}: titreme araliklarinda; uclarda 0,15 sn yumusak giris/cikis."""
    out = {}
    for ti in senaryo.get("titreme", []):
        t0, t1 = ti["t"]
        g = float(ti.get("guc", 1.0))
        for f in range(min(n, len(harita))):
            t = harita[f]
            if t0 <= t <= t1:
                u = min(1.0, (t - t0) / 0.15, (t1 - t) / 0.15)
                out[f] = max(out.get(f, 0.0), g * max(0.0, u))
    return {f: g for f, g in out.items() if g > 0}


def _aralik_gucu(t, t0, t1, giris, cikis):
    """t0-t1 araliginda 0..1: giriste ve cikista yumusak (smoothstep)."""
    if t < t0 or t > t1:
        return 0.0
    u = 1.0
    if giris > 0:
        u = min(u, (t - t0) / giris)
    if cikis > 0:
        u = min(u, (t1 - t) / cikis)
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


# Kararma (v7.99.16): "kararma": [{"t": [t0, t1], "giris": sn, "cikis": sn}]
# goruntu pozlamayla siyaha iner ve geri acilir (goz kapanip acilmasi, bayilma).
# KARARMA_EV kadar: -0,45 tabanda ~-12,5 EV, siyah.
KARARMA_EV = 12.0


def kararma_karaleri(senaryo, harita, n):
    """{kare: 0..1} (1 = tam siyah)."""
    out = {}
    for ka in senaryo.get("kararma", []):
        t0, t1 = ka["t"]
        gi, ci = float(ka.get("giris", 0.3)), float(ka.get("cikis", 0.3))
        for f in range(min(n, len(harita))):
            u = _aralik_gucu(harita[f], t0, t1, gi, ci)
            if u > 0:
                out[f] = max(out.get(f, 0.0), u)
    return out


# Bulaniklik (v7.99.16, Part 1 2. sahne: Baris'in gozunden, gelenin yuzu
# bulanik): "bulaniklik": [{"t": [t0, t1], "fstop": 0.3, "mesafe": 0.2,
# "gecis": sn}]. Odak gozun hemen onune cekilir, diyafram acilir; gecis
# suresince eski odaktan kayar (goz toparlanmaya calisir gibi).
def bulaniklik_karaleri(senaryo, harita, n):
    """{kare: (u, fstop, mesafe)}; u 0..1 bulanikligin agirligi."""
    out = {}
    for bu in senaryo.get("bulaniklik", []):
        t0, t1 = bu["t"]
        g = float(bu.get("gecis", 0.3))
        for f in range(min(n, len(harita))):
            u = _aralik_gucu(harita[f], t0, t1, g, g)
            if u > 0 and u >= out.get(f, (0,))[0]:
                out[f] = (u, float(bu.get("fstop", 0.3)), float(bu.get("mesafe", 0.2)))
    return out


# ---- Satanachia'nin ruhu (v7.99.16, 2. bolum Part 1) ----
# Kullanici: "siyah bir top ciz, bulutlu ruh olarak uygun". Senaryo:
# "ruh": {"yaricap": 0.3, "yol": [{"t", "nokta": [x, y, z]}, ...], "gir": t,
#         "parilti": {"renk", "guc", "isik"} (istege bagli; yoksa katiksiz
#         kara duman; "isik" icindeki kizil nokta isiginin gucu, W)}.
# Ilk noktada buyuyerek belirir (gecitten cikar), yol boyunca yumusak
# egriyle gider, "gir" aninda son noktada kuculup kaybolur (Baris'in
# bedenine girer). Siyah cekirdek + cevresinde dalgalanan siyah duman.
def ruh_yolu(ruh, t):
    """(nokta, olcek) ya da None (gorunmuyor). Saf Python, test edilir."""
    yol = sorted(ruh["yol"], key=lambda k: k["t"])
    t0, t_son = yol[0]["t"], ruh.get("gir", yol[-1]["t"])
    if t < t0 or t > t_son:
        return None
    if t >= yol[-1]["t"]:
        p = list(yol[-1]["nokta"])
    else:
        i = max(j for j in range(len(yol)) if yol[j]["t"] <= t)
        a, b = yol[i], yol[i + 1]
        dt = b["t"] - a["t"]
        u = (t - a["t"]) / dt

        def teget(j):
            # zamana gore Catmull-Rom tegeti (blok/sn). Duz Catmull-Rom
            # anahtarlar arasi sureler esit degilken her noktada hizi
            # sicratiyordu (test/ruh_kure.mjs: 1,4 blok/sn). Uclarda tek yanli
            # farkin yarisi (eski egrinin ucla ayni davranisi).
            if j == 0 or j == len(yol) - 1:
                k0, k1 = (0, 1) if j == 0 else (j - 1, j)
                return [0.5 * (yol[k1]["nokta"][k] - yol[k0]["nokta"][k]) / (yol[k1]["t"] - yol[k0]["t"])
                        for k in range(3)]
            return [(yol[j + 1]["nokta"][k] - yol[j - 1]["nokta"][k]) / (yol[j + 1]["t"] - yol[j - 1]["t"])
                    for k in range(3)]
        ma, mb = teget(i), teget(i + 1)
        h00, h10 = 2 * u ** 3 - 3 * u * u + 1, u ** 3 - 2 * u * u + u
        h01, h11 = -2 * u ** 3 + 3 * u * u, u ** 3 - u * u
        p = [h00 * a["nokta"][k] + h10 * dt * ma[k] + h01 * b["nokta"][k] + h11 * dt * mb[k] for k in range(3)]
    s = min(1.0, (t - t0) / 0.35)
    if "gir" in ruh and t > yol[-1]["t"]:
        s = min(s, max(0.0, (t_son - t) / max(1e-6, t_son - yol[-1]["t"])))
    return p, s * s * (3 - 2 * s)


# ---- seyrek kar (v7.99.16, 2. bolum Part 1: kulubeden cikista usume) ----
# "kar": {"t": [t0, t1], "merkez": [x, y], "alan": 10, "sayi": 120,
#         "hiz": 0.7, "ruzgar": [-0.35, 0.0], "tohum": 3}
# Minecraft'in kar tanesi gibi kucuk beyaz kareler; "ruzgar" yatay kayma
# (blok/sn; varsayilan bati yonu: soguk doguda). Tane alanin tepesine
# ulasinca alttan degil USTTEN yeniden baslar (sonsuz dusus). Saf Python
# kismi kar_yolu, test edilir.
def kar_yolu(kar, i, t):
    """i. tanenin t anindaki yeri (x, y, z)."""
    rnd = random.Random(int(kar.get("tohum", 3)) * 7919 + i)
    alan = float(kar.get("alan", 10.0))
    yuks = float(kar.get("yukseklik", 7.0))
    taban = float(kar.get("taban", 0.0))
    mx, my = kar.get("merkez", [0.0, 0.0])
    x0, y0 = mx + rnd.uniform(-alan, alan), my + rnd.uniform(-alan, alan)
    hiz = float(kar.get("hiz", 0.7)) * rnd.uniform(0.75, 1.25)
    faz = rnd.uniform(0.0, yuks)
    rx, ry = kar.get("ruzgar", [-0.35, 0.0])
    sal = rnd.uniform(0.0, 2 * math.pi)
    z = taban + yuks - ((faz + hiz * t) % yuks)
    x = x0 + rx * t + 0.12 * math.sin(1.7 * t + sal)
    y = y0 + ry * t + 0.12 * math.cos(1.3 * t + sal)
    # alanin disina kayan tane karsi kenardan girer
    x = mx - alan + ((x - (mx - alan)) % (2 * alan))
    y = my - alan + ((y - (my - alan)) % (2 * alan))
    return x, y, z


# Kameraya bundan yakin kar tanesi o karede gizlenir (blok). 2026-11-08 kare
# incelemesi: kulubenin 534-562. karelerinde bir tane kameranin 0,6-0,86 m
# onunden gecti, ekranda 150-218 px beyaz kup oldu (dusen blok sanilir).
# 1,5 blokta 7 cm'lik tane 35 mm'de ~87 px; oteki karlarin en buyugu ~80 px.
KAR_YAKIN = 1.5


def kar_gizli_kareler(kar, harita, kam_konum, i, yakin=KAR_YAKIN):
    """i. tanenin kameraya `yakin`dan yakin oldugu kareler (0 tabanli)."""
    return [f for f, t in enumerate(harita)
            if f < len(kam_konum) and math.dist(kar_yolu(kar, i, t), kam_konum[f]) < yakin]


def alin_govde_skini(bpy, a, klasor):
    """Aktorun govdesine giden skin: "alin" (Zisa) ise percemin pikselleri
    saydam bir kopya (teller ayri nesne olarak ciziliyor, alin_kur), degilse
    skinin kendisi. Kullanicinin skin dosyasi degismez."""
    yol = a.v["skin"]
    if not AL.alinli_mi(a.v):
        return yol
    hedef_k = os.path.join(klasor, "_doku")
    os.makedirs(hedef_k, exist_ok=True)
    hedef = os.path.join(hedef_k, "%s_percemsiz.png" % os.path.splitext(os.path.basename(yol))[0])
    im = bpy.data.images.load(B.yol(yol))
    w, h = im.size
    k_ = w // 64 or 1
    px = list(im.pixels[:])
    for (x, y) in AL.sapkadan_silinecek():
        for dy in range(k_):
            for dx in range(k_):
                i = ((h - 1 - (y * k_ + dy)) * w + (x * k_ + dx)) * 4     # Blender resmi alttan yukari
                px[i + 3] = 0.0
    yeni = bpy.data.images.new("percemsiz_" + a.ad, w, h, alpha=True)
    yeni.pixels = px
    yeni.filepath_raw = hedef
    yeni.file_format = "PNG"
    yeni.save()
    bpy.data.images.remove(im)
    return hedef


def yay_kur(bpy, senaryo, aktorler, kemik_nesne, aktor_ince, kam_iz):
    """"silah": "yay" tasiyan insan aktorun elinde oyuncunun yayi: MCprep'in
    bow / bow_pulling_0..2 dokulari, her opak piksel 1 px kup (oyunun eşya
    modeli), oyunun el zinciriyle sag ele (yay_film.kupler). Dort orgu, kare
    kare yalniz o anki (germe karesi) gorunur; silah gizliyken hicbiri."""
    okcular = [ad for ad, a in aktorler.items() if not a.yaratik and YA.okcu_mu(a.v)]
    if not okcular:
        return
    klasor = os.path.join(os.path.dirname(MCPREP_DOKU), "item")
    olaylar = senaryo.get("olaylar", [])
    orguler = {}
    for ince in sorted({bool(aktor_ince[ad]) for ad in okcular}):
        for i, ad_d in enumerate(YA.DOKULAR):
            im = bpy.data.images.load(os.path.join(klasor, ad_d + ".png"))
            w, h = im.size
            px = list(im.pixels)
            # Blender'in pikselleri alttan yukari; kupler ustten satir bekler
            alfa = [[px[((h - 1 - v) * w + u) * 4 + 3] > 0.5 for u in range(w)] for v in range(h)]
            me = bpy.data.meshes.new("yay_%s_%d" % ("ince" if ince else "genis", i))
            ks, ps, uv = [], [], []
            for pts, u_ in YA.kupler(alfa, w, ince):
                i0 = len(ks)
                ks.extend(pts)
                ps.append((i0, i0 + 1, i0 + 2, i0 + 3))
                uv.extend(u_)
            me.from_pydata(ks, [], ps)
            lay = me.uv_layers.new()
            for j, dd in enumerate(lay.data):
                dd.uv = uv[j]
            m = bpy.data.materials.new("yay_%d" % i)
            m.use_nodes = True
            tx = m.node_tree.nodes.new("ShaderNodeTexImage")
            tx.image = im
            tx.interpolation = "Closest"
            bs = m.node_tree.nodes["Principled BSDF"]
            m.node_tree.links.new(tx.outputs["Color"], bs.inputs["Base Color"])
            bs.inputs["Roughness"].default_value = 0.95
            me.materials.append(m)
            orguler[(ince, i)] = me
    sc = bpy.context.scene
    for ad in okcular:
        a = aktorler[ad]
        nesneler = []
        for i in range(len(YA.DOKULAR)):
            ob = bpy.data.objects.new("%s_yay_%d" % (ad, i), orguler[(bool(aktor_ince[ad]), i)])
            sc.collection.objects.link(ob)
            ob.parent = kemik_nesne[ad]["rightItem"]
            nesneler.append(ob)
        onceki = [None] * len(nesneler)
        for f, k in enumerate(a.kayit[:len(kam_iz)]):
            d = YA.durum(k["t"], olaylar, ad)
            acik = 0 if d is None else d + 1
            for i, ob in enumerate(nesneler):
                gor = k.get("silah", True) and i == acik
                if gor != onceki[i]:
                    ob.hide_render = not gor
                    ob.keyframe_insert("hide_render", frame=f + 1)
                    onceki[i] = gor


def capa_kur(bpy, olaylar, aktorler, kemik_nesne, kam_iz):
    """piglinin elinde altin capa (piglin_film.py): MCprep'in golden_hoe
    dokusu, her opak piksel 1 px kup, oyunun el zinciri + handheld.json
    gorunumu (yay_film.kupler). Silah gizliyken gorunmez."""
    piglinler = [ad for ad, a in aktorler.items() if a.yaratik and a.yaratik["tur"] == PG.TUR]
    if not piglinler:
        return
    yol = PG.capa_doku_yolu()
    if not os.path.isfile(yol):
        raise ValueError("capa dokusu yok: %s (MCprep, arac/arac_kur.sh)" % yol)
    im = bpy.data.images.load(yol)
    w, h = im.size
    px = list(im.pixels)
    alfa = [[px[((h - 1 - v) * w + u) * 4 + 3] > 0.5 for u in range(w)] for v in range(h)]
    me = bpy.data.meshes.new("altin_capa")
    ks, ps, uv = [], [], []
    for pts, u_ in YA.kupler(alfa, w, False, PG.CAPA_GORUNUM):
        i0 = len(ks)
        ks.extend(pts)
        ps.append((i0, i0 + 1, i0 + 2, i0 + 3))
        uv.extend(u_)
    me.from_pydata(ks, [], ps)
    lay = me.uv_layers.new()
    for j, dd in enumerate(lay.data):
        dd.uv = uv[j]
    m = bpy.data.materials.new("altin_capa")
    m.use_nodes = True
    tx = m.node_tree.nodes.new("ShaderNodeTexImage")
    tx.image = im
    tx.interpolation = "Closest"
    bs = m.node_tree.nodes["Principled BSDF"]
    m.node_tree.links.new(tx.outputs["Color"], bs.inputs["Base Color"])
    bs.inputs["Roughness"].default_value = 0.6
    me.materials.append(m)
    sc = bpy.context.scene
    for ad in piglinler:
        ob = bpy.data.objects.new("%s_capa" % ad, me)
        sc.collection.objects.link(ob)
        ob.parent = kemik_nesne[ad]["rightItem"]
        ob["capa_aktor"] = ad
        tb = PG.birakma_ani(olaylar, ad)
        onceki = None
        for f, k in enumerate(aktorler[ad].kayit[:len(kam_iz)]):
            gor = k.get("silah", True) and (tb is None or k["t"] < tb)
            if gor != onceki:
                ob.hide_render = not gor
                ob.keyframe_insert("hide_render", frame=f + 1)
                onceki = gor


def capa_birak_kur(bpy, senaryo, aktorler, kam_iz):
    """"birak": capa birakildigi karede eldeki yerinde kalir (takili). Anahtarlar
    yazildiktan SONRA: son elde kareye gidilir, capanin dunya matrisi okunur,
    ayni orgu o matrisle sabit nesne olur; birakma karesinden itibaren gorunur."""
    sc = bpy.context.scene
    for ob in [o for o in bpy.data.objects if o.get("capa_aktor")]:
        ad = ob["capa_aktor"]
        tb = PG.birakma_ani(senaryo.get("olaylar", []), ad)
        if tb is None:
            continue
        kayit = aktorler[ad].kayit[:len(kam_iz)]
        son = max([f for f, k in enumerate(kayit) if k["t"] < tb] or [0])
        sc.frame_set(son + 1)
        yer = bpy.data.objects.new("%s_capa_takili" % ad, ob.data)
        sc.collection.objects.link(yer)
        yer.matrix_world = ob.matrix_world.copy()
        yer["capa_takili"] = ad
        yer.hide_render = True
        yer.keyframe_insert("hide_render", frame=1)
        yer.hide_render = False
        yer.keyframe_insert("hide_render", frame=son + 2)
    sc.frame_set(1)


def soru_kur(bpy, senaryo, harita, aktorler, kok_nesne):
    """"soru": sn olayi: aktorun basinin ustunde piksel soru isareti
    (piglin_film.SORU_GLIF, Minecraft yazisinin golgesiyle). Filmin kurali:
    0,16 sn'de buyuyerek belirir, hafifce suzulur, 0,12 sn'de kaybolur;
    kameraya doner (kamera kurulunca soru_kameraya)."""
    olaylar = [o for o in senaryo.get("olaylar", []) if o.get("soru") and o.get("aktor") in aktorler]
    if not olaylar:
        return
    sc = bpy.context.scene

    def malzeme(ad, renk, isik):
        m = bpy.data.materials.new(ad)
        m.use_nodes = True
        bs = m.node_tree.nodes["Principled BSDF"]
        bs.inputs["Base Color"].default_value = renk + (1.0,)
        bs.inputs["Emission Color"].default_value = renk + (1.0,)
        bs.inputs["Emission Strength"].default_value = isik
        return m
    on = malzeme("soru_on", PG.SORU_RENK, PG.SORU_ISIK)
    golge = malzeme("soru_golge", PG.SORU_GOLGE, 0.0)
    me = bpy.data.meshes.new("soru")
    ks, ps, mi = [], [], []
    for (x0, z0, y0, boy, kat) in PG.soru_kupleri():
        i0 = len(ks)
        for dx, dy, dz in ((0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0), (0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)):
            ks.append((x0 + dx * boy, y0 + dy * boy, z0 + dz * boy))
        for q in ((0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)):
            ps.append(tuple(i0 + i for i in q))
            mi.append(kat)
    me.from_pydata(ks, [], ps)
    me.materials.append(on)
    me.materials.append(golge)
    for i, pl in enumerate(me.polygons):
        pl.material_index = mi[i]
    for n, o in enumerate(olaylar):
        ob = bpy.data.objects.new("soru_%s_%d" % (o["aktor"], n), me)
        sc.collection.objects.link(ob)
        ob.parent = kok_nesne[o["aktor"]]
        ob["soru_isareti"] = True
        z0 = PG.soru_yuksekligi(aktorler[o["aktor"]])
        for f, t in enumerate(harita):
            olc, dz = PG.soru_zarfi(t, o["t"], float(o["soru"]))
            on_olc = PG.soru_zarfi(harita[f - 1], o["t"], float(o["soru"]))[0] if f else 0.0
            son_olc = PG.soru_zarfi(harita[f + 1], o["t"], float(o["soru"]))[0] if f + 1 < len(harita) else 0.0
            if olc == 0.0 and on_olc == 0.0 and son_olc == 0.0 and f:
                continue
            ob.scale = (olc, olc, olc)
            ob.location = (0.0, 0.0, z0 + dz)
            ob.keyframe_insert("scale", frame=f + 1)
            ob.keyframe_insert("location", frame=f + 1)


def soru_kameraya(bpy, kam):
    """soru isaretleri kameraya doner (yalniz dikey eksen etrafinda)"""
    for ob in bpy.data.objects:
        if ob.get("soru_isareti"):
            c = ob.constraints.new("LOCKED_TRACK")
            c.target = kam
            c.track_axis = "TRACK_NEGATIVE_Y"
            c.lock_axis = "LOCK_Z"


def kalkan_kur(bpy, aktorler, kemik_nesne, aktor_ince, kam_iz):
    """"kalkan": true tasiyan aktorun sol elinde oyunun kalkani (ShieldModel,
    oyunun el zinciri; kalkan_film.kupler). Iki orgu: tasima ve blok; kare
    kare kaldirma araligina gore biri gorunur."""
    kalkanlilar = [ad for ad, a in aktorler.items() if not a.yaratik and KF.kalkanli_mi(a.v)]
    if not kalkanlilar:
        return
    dy = KF.doku_yolu()
    if not os.path.isfile(dy):
        raise ValueError("kalkan dokusu yok: %s (arac/arac_kur.sh resmi JAR'dan kurar)" % dy)
    im = bpy.data.images.load(dy)
    m = bpy.data.materials.new("kalkan")
    m.use_nodes = True
    tx = m.node_tree.nodes.new("ShaderNodeTexImage")
    tx.image = im
    tx.interpolation = "Closest"
    bs = m.node_tree.nodes["Principled BSDF"]
    m.node_tree.links.new(tx.outputs["Color"], bs.inputs["Base Color"])
    m.node_tree.links.new(tx.outputs["Alpha"], bs.inputs["Alpha"])
    bs.inputs["Roughness"].default_value = 0.9
    orguler = {}
    for ince in sorted({bool(aktor_ince[ad]) for ad in kalkanlilar}):
        for blok in (False, True):
            me = bpy.data.meshes.new("kalkan_%s_%s" % ("ince" if ince else "genis", "blok" if blok else "tasima"))
            ks, ps, uv = [], [], []
            for pts, u_ in KF.kupler(ince, blok):
                i0 = len(ks)
                ks.extend(pts)
                ps.append((i0, i0 + 1, i0 + 2, i0 + 3))
                uv.extend(u_)
            me.from_pydata(ks, [], ps)
            lay = me.uv_layers.new()
            for j, dd in enumerate(lay.data):
                dd.uv = uv[j]
            me.materials.append(m)
            orguler[(ince, blok)] = me
    sc = bpy.context.scene
    for ad in kalkanlilar:
        a = aktorler[ad]
        nes = {}
        for blok in (False, True):
            ob = bpy.data.objects.new("%s_kalkan_%s" % (ad, "blok" if blok else "tasima"),
                                      orguler[(bool(aktor_ince[ad]), blok)])
            sc.collection.objects.link(ob)
            ob.parent = kemik_nesne[ad]["leftItem"]
            nes[blok] = ob
        onceki = None
        for f, k in enumerate(a.kayit[:len(kam_iz)]):
            d = KF.kaldirik(k["t"], a.kalkan_aralik)
            if d != onceki:
                for blok, ob in nes.items():
                    ob.hide_render = blok != d
                    ob.keyframe_insert("hide_render", frame=f + 1)
                onceki = d


def asa_kur(bpy, senaryo, harita, asa_malzeme, kemik_nesne, blender_nokta):
    """Ice-man'in asasi (asa_ayisigi.py): "asa_parla" araliginda kurenin ve
    asanin buz mavisi piksellerinin isimasi ISIK_GUC'ten (1 + PARLA_KAT) katina
    cikar, kurede buz mavisi nokta isik yanar. Anahtarlar hikaye zamaninda
    (agir cekimde parlama da yavaslar); yalniz parlayan karelere ve iki
    yanina (alin_kur gibi)."""
    sc = bpy.context.scene
    olaylar = senaryo.get("olaylar", [])
    kure = blender_nokta(B.ic(AS.kure_merkezi()))
    for ad, mat in asa_malzeme.items():
        bs = mat.node_tree.nodes["Principled BSDF"]
        li = bpy.data.lights.new("kure_" + ad, "POINT")
        li.color = AS.ISIK_RENK
        li.shadow_soft_size = 0.05
        li.energy = 0.0
        ob = bpy.data.objects.new("kure_" + ad, li)
        sc.collection.objects.link(ob)
        ob.parent = kemik_nesne[ad]["rightItem"]
        ob.location = kure
        zarf = [AS.parlama(olaylar, ad, t) for t in harita]
        etkin = [z > 0.0 for z in zarf]
        for f in range(len(harita)):
            if not (f == 0 or etkin[f] or (f > 0 and etkin[f - 1]) or (f + 1 < len(etkin) and etkin[f + 1])):
                continue
            fk = f + 1
            bs.inputs["Emission Strength"].default_value = YF.ISIK_GUC * (1.0 + AS.PARLA_KAT * zarf[f])
            bs.inputs["Emission Strength"].keyframe_insert("default_value", frame=fk)
            li.energy = AS.ISIK_W * zarf[f]
            li.keyframe_insert("energy", frame=fk)


def alin_kur(bpy, senaryo, harita, aktorler, aktor_model, kemik_nesne, klasor, blender_nokta):
    """Zisa'nin buyu isareti (alin.py): sapka katmaninin percemi alti ayri tel
    (mentese tac bandinin altinda), alnin 6x3 pikselinde Tanrica sembolu (8
    kat cozunurluk), alnin onunde mor isik. "buyu" olayinda sembol parlar,
    teller kalkip acilir ve titrer; "percem": false (Ender Armblades) iken
    teller kalkmaz, sembolun renginde isir. "alin" yazilmazsa hicbir sey
    eklenmez."""
    sc = bpy.context.scene
    olaylar = senaryo.get("olaylar", [])
    for ad, a in aktorler.items():
        if not AL.alinli_mi(a.v):
            continue
        model_a = aktor_model[ad]
        ust_kem = "hat" if "hat" in kemik_nesne[ad] else "head"
        # ---- sembol: 48 x 24, kenari koyu mor, cekirdegi acik ----
        desen = AL.sembol_deseni()
        G, Y = len(desen[0]), len(desen)
        im = bpy.data.images.new("tanrica_" + ad, G, Y, alpha=True)
        duz = []
        for satir_px in reversed(desen):
            for rgba in satir_px:
                duz += [v / 255.0 for v in rgba]
        im.pixels = duz
        hedef_k = os.path.join(klasor, "_doku")
        os.makedirs(hedef_k, exist_ok=True)
        im.filepath_raw = os.path.join(hedef_k, "tanrica_%s.png" % ad)
        im.file_format = "PNG"
        im.save()
        m = bpy.data.materials.new("tanrica_" + ad)
        m.use_nodes = True
        mt = m.node_tree
        bs = mt.nodes["Principled BSDF"]
        tx = mt.nodes.new("ShaderNodeTexImage")
        tx.image = im
        tx.interpolation = "Closest"
        mt.links.new(tx.outputs["Color"], bs.inputs["Base Color"])
        mt.links.new(tx.outputs["Color"], bs.inputs["Emission Color"])
        gor = mt.nodes.new("ShaderNodeMath")                 # gorunurluk = desenin alfasi x parlama
        gor.operation = "MULTIPLY"
        mt.links.new(tx.outputs["Alpha"], gor.inputs[0])
        mt.links.new(gor.outputs[0], bs.inputs["Alpha"])
        kos = AL.sembol_dortgeni(model_a.kemik["head"])
        me = bpy.data.meshes.new("tanrica_" + ad)
        me.from_pydata([blender_nokta(p) for p in kos], [], [(0, 1, 2, 3)])
        lay = me.uv_layers.new()
        for j, uv_ in enumerate(((0.0, 1.0), (1.0, 1.0), (1.0, 0.0), (0.0, 0.0))):
            lay.data[j].uv = uv_
        me.materials.append(m)
        sembol = bpy.data.objects.new("tanrica_" + ad, me)
        sembol.visible_shadow = False
        sc.collection.objects.link(sembol)
        sembol.parent = kemik_nesne[ad]["head"]
        # ---- alnin onunde mor isik (yuze vurur, sacin arasindan sizar) ----
        isik = bpy.data.objects.new("alin_isik_" + ad, bpy.data.lights.new("alin_isik_" + ad, "POINT"))
        isik.data.color = AL.MOR
        isik.data.shadow_soft_size = 0.02
        isik.location = blender_nokta((0.0, 28.5, -5.5))           # alnin 1,5 px onu
        sc.collection.objects.link(isik)
        isik.parent = kemik_nesne[ad]["head"]
        # ---- teller: dinlenmede sapka katmaninin bire bir aynisi ----
        tel_ob = []
        for tel in AL.teller(model_a.kemik["hat"]):
            mo = blender_nokta(tel["mentese"])
            me = bpy.data.meshes.new("percem_%s_%d" % (ad, tel["sutun"]))
            me.from_pydata([tuple(blender_nokta(p)[k] - mo[k] for k in range(3)) for p in tel["koseler"]], [],
                           [(0, 1, 2, 3)])
            lay = me.uv_layers.new()
            for j, uv_ in enumerate(tel["uv"]):
                lay.data[j].uv = uv_
            tm = bpy.data.materials.new("percem_%s_%d" % (ad, tel["sutun"]))
            tm.use_nodes = True
            tt = tm.node_tree
            tb = tt.nodes["Principled BSDF"]
            ti = tt.nodes.new("ShaderNodeTexImage")
            ti.image = bpy.data.images.load(B.yol(a.v["skin"]), check_existing=True)
            ti.interpolation = "Closest"
            tt.links.new(ti.outputs["Color"], tb.inputs["Base Color"])
            tt.links.new(ti.outputs["Alpha"], tb.inputs["Alpha"])
            tb.inputs["Roughness"].default_value = 0.95
            tb.inputs["Emission Color"].default_value = tuple(AL.MOR) + (1.0,)
            tb.inputs["Emission Strength"].default_value = 0.0
            me.materials.append(tm)
            ob = bpy.data.objects.new("percem_%s_%d" % (ad, tel["sutun"]), me)
            ob.rotation_mode = "XYZ"
            sc.collection.objects.link(ob)
            ob.parent = kemik_nesne[ad][ust_kem]
            ob.location = mo
            tel_ob.append((tel, ob, tb))
        # ---- anahtarlar: hikaye zamaninda (agir cekimde buyu de yavaslar) ----
        # Yalniz buyulu karelere ve onlarin iki yanina: buyusuz aralikta anahtar
        # yok, ama sinirdaki sifir anahtari sart (yoksa onceki sifirdan ilk
        # buyu karesine kadar dogrusal ara deger parlamayi erkene yayar)
        durumlar = [AL.durum(olaylar, ad, t) for t in harita]
        etkin = [any(v > 0.0 for v in d_) for d_ in durumlar]
        for f, t in enumerate(harita):
            if not (f == 0 or etkin[f] or (f > 0 and etkin[f - 1]) or (f + 1 < len(etkin) and etkin[f + 1])):
                continue
            parlama, kalkma, sizma = durumlar[f]
            fk = f + 1
            gor.inputs[1].default_value = parlama
            gor.inputs[1].keyframe_insert("default_value", frame=fk)
            bs.inputs["Emission Strength"].default_value = 6.0 * parlama
            bs.inputs["Emission Strength"].keyframe_insert("default_value", frame=fk)
            isik.data.energy = 0.4 * parlama
            isik.data.keyframe_insert("energy", frame=fk)
            for tel, ob, tb in tel_ob:
                k_d, a_d = AL.tel_acisi(tel, kalkma, t)
                ob.rotation_euler = (math.radians(k_d), math.radians(-a_d * tel["dis"]), 0.0)
                ob.keyframe_insert("rotation_euler", frame=fk)
                tb.inputs["Emission Strength"].default_value = 1.6 * sizma * AL.SIZMA_TEL[tel["sira"]]
                tb.inputs["Emission Strength"].keyframe_insert("default_value", frame=fk)


def firtina_gok_kur(bpy, senaryo, harita, fps, nt, gok, gunes):
    """Kar firtinasi (firtina.py): gogun firtina tarafi kararir, gunes soner,
    firtina duvari yaklasir, yildirimlar duser (oyunun bicim ve zamanlamasi),
    cakista gok ve sahne aydinlanir. Kar firtina_kar_kur'da, sis kompozitorde.
    Firtina yazilmazsa hicbir sey eklenmez."""
    f = FR.ayar(senaryo)
    if not f:
        return
    sc = bpy.context.scene
    son = len(harita) - 1
    adim_ = max(1, int(fps / 6))
    kareler = list(range(0, len(harita), adim_)) + [son]
    # ---- gogun gunes diski: firtinada kapali (2026-12-05, olculdu) ----
    # Blender 5.2'nin varsayilan gogu (MULTIPLE_SCATTERING) kendi gunes
    # diskini tasiyor ve sahnenin asil isigi o oluyordu: senaryodaki gunes
    # lambasi 0,9'dan 0,25'e inince kare yalniz %1,5 karardi, karli zeminin
    # %32'si -2 pozlamada bile doymustu. Disk kapaninca doyma %0. Firtinada
    # gunesi yalniz lamba temsil eder ("isik" ya da asagidaki sonme).
    gok.sun_disc = False
    # ---- gok: firtinanin geldigi yon kararir; cakista parlar ----
    bg = nt.nodes["Background"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    yon = nt.nodes.new("ShaderNodeVectorMath")
    yon.operation = "DOT_PRODUCT"
    nt.links.new(tc.outputs["Generated"], yon.inputs[0])
    yon.inputs[1].default_value = (f["gelis"][0], f["gelis"][1], 0.0)
    aralik = nt.nodes.new("ShaderNodeMapRange")
    aralik.interpolation_type = "SMOOTHSTEP"
    aralik.inputs["From Min"].default_value = -0.25
    aralik.inputs["From Max"].default_value = 0.45
    nt.links.new(yon.outputs["Value"], aralik.inputs["Value"])
    pay = nt.nodes.new("ShaderNodeMath")
    pay.operation = "MULTIPLY"
    nt.links.new(aralik.outputs["Result"], pay.inputs[0])
    kar_ = nt.nodes.new("ShaderNodeMix")
    kar_.data_type = "RGBA"
    soket = lambda nl, kim: next(s_ for s_ in nl if s_.identifier == kim)
    nt.links.new(pay.outputs[0], soket(kar_.inputs, "Factor_Float"))
    nt.links.new(gok.outputs["Color"], soket(kar_.inputs, "A_Color"))
    soket(kar_.inputs, "B_Color").default_value = tuple(f["gok"]["renk"]) + (1.0,)
    flas = nt.nodes.new("ShaderNodeMix")
    flas.data_type = "RGBA"
    flas.blend_type = "ADD"
    nt.links.new(soket(kar_.outputs, "Result_Color"), soket(flas.inputs, "A_Color"))
    soket(flas.inputs, "B_Color").default_value = (0.75, 0.8, 1.0, 1.0)
    flas_fak = soket(flas.inputs, "Factor_Float")
    flas_fak.default_value = 0.0
    nt.links.new(soket(flas.outputs, "Result_Color"), bg.inputs["Color"])
    for f_ in kareler:
        pay.inputs[1].default_value = FR.gok_payi(f, harita[f_])
        pay.inputs[1].keyframe_insert("default_value", frame=f_ + 1)
    # ---- gunes: firtina gogu kapladikca soner (isik anahtarlari yoksa) ----
    if not senaryo.get("isik"):
        taban = gunes.data.energy
        for f_ in kareler:
            gunes.data.energy = taban * (1.0 - 0.55 * FR.yogunluk(f, harita[f_]))
            gunes.data.keyframe_insert("energy", frame=f_ + 1)
    # ---- firtina duvari: firtinanin yonunde, yaklasan yay ----
    d = f["duvar"]
    a0 = math.atan2(f["gelis"][1], f["gelis"][0])
    yari = math.radians(float(d["aci"])) / 2.0
    n_a, n_z = 64, 8
    ks, ps = [], []
    for i in range(n_a + 1):
        a = a0 - yari + 2.0 * yari * i / n_a
        for j in range(n_z + 1):
            ks.append((math.cos(a), math.sin(a), j / n_z))
    for i in range(n_a):
        for j in range(n_z):
            k = i * (n_z + 1) + j
            ps.append((k, k + n_z + 1, k + n_z + 2, k + 1))
    me = bpy.data.meshes.new("firtina_duvari")
    me.from_pydata(ks, [], ps)
    uv = me.uv_layers.new()                           # U: yay boyunca 0..1 (uclarda solma)
    for poli in me.polygons:
        for li in poli.loop_indices:
            vi = me.loops[li].vertex_index
            uv.data[li].uv = (vi // (n_z + 1) / n_a, (vi % (n_z + 1)) / n_z)
    m = bpy.data.materials.new("firtina_duvari")
    m.use_nodes = True
    mt = m.node_tree
    bs = mt.nodes["Principled BSDF"]
    bs.inputs["Base Color"].default_value = tuple(d["renk"]) + (1.0,)
    bs.inputs["Roughness"].default_value = 1.0
    gtc = mt.nodes.new("ShaderNodeTexCoord")
    gur = mt.nodes.new("ShaderNodeTexNoise")
    gur.noise_dimensions = "4D"
    gur.inputs["Scale"].default_value = 5.0
    gur.inputs["Detail"].default_value = 6.0
    gur.inputs["Roughness"].default_value = 0.6
    mt.links.new(gtc.outputs["Generated"], gur.inputs["Vector"])
    esik = mt.nodes.new("ShaderNodeMapRange")
    esik.inputs["From Min"].default_value = 0.32
    esik.inputs["From Max"].default_value = 0.62
    mt.links.new(gur.outputs["Fac"], esik.inputs["Value"])
    ayir = mt.nodes.new("ShaderNodeSeparateXYZ")
    mt.links.new(gtc.outputs["Generated"], ayir.inputs[0])
    dik = mt.nodes.new("ShaderNodeMapRange")          # tabanda dolu, tepede seyrek
    dik.inputs["From Min"].default_value = 1.0
    dik.inputs["From Max"].default_value = 0.0
    mt.links.new(ayir.outputs["Z"], dik.inputs["Value"])
    ust = mt.nodes.new("ShaderNodeMath")
    ust.operation = "POWER"
    ust.inputs[1].default_value = 0.6
    mt.links.new(dik.outputs["Result"], ust.inputs[0])
    alfa = mt.nodes.new("ShaderNodeMath")
    alfa.operation = "MULTIPLY"
    mt.links.new(esik.outputs["Result"], alfa.inputs[0])
    mt.links.new(ust.outputs["Value"], alfa.inputs[1])
    # yayin iki ucu solar (ilk onizlemede uc keskin dikey bir cizgiydi)
    uvn = mt.nodes.new("ShaderNodeUVMap")
    uva = mt.nodes.new("ShaderNodeSeparateXYZ")
    mt.links.new(uvn.outputs["UV"], uva.inputs[0])
    uc1 = mt.nodes.new("ShaderNodeMapRange")
    uc1.interpolation_type = "SMOOTHSTEP"
    uc1.inputs["From Min"].default_value = 0.0
    uc1.inputs["From Max"].default_value = 0.18
    mt.links.new(uva.outputs["X"], uc1.inputs["Value"])
    uc2 = mt.nodes.new("ShaderNodeMapRange")
    uc2.interpolation_type = "SMOOTHSTEP"
    uc2.inputs["From Min"].default_value = 1.0
    uc2.inputs["From Max"].default_value = 0.82
    mt.links.new(uva.outputs["X"], uc2.inputs["Value"])
    uclar = mt.nodes.new("ShaderNodeMath")
    uclar.operation = "MULTIPLY"
    mt.links.new(uc1.outputs["Result"], uclar.inputs[0])
    mt.links.new(uc2.outputs["Result"], uclar.inputs[1])
    alfa_u = mt.nodes.new("ShaderNodeMath")
    alfa_u.operation = "MULTIPLY"
    mt.links.new(alfa.outputs["Value"], alfa_u.inputs[0])
    mt.links.new(uclar.outputs["Value"], alfa_u.inputs[1])
    alfa2 = mt.nodes.new("ShaderNodeMath")
    alfa2.operation = "MULTIPLY"
    mt.links.new(alfa_u.outputs["Value"], alfa2.inputs[0])
    mt.links.new(alfa2.outputs["Value"], bs.inputs["Alpha"])
    me.materials.append(m)
    duvar = bpy.data.objects.new("firtina_duvari", me)
    duvar.visible_shadow = False
    sc.collection.objects.link(duvar)
    mx, my = d["merkez"]
    duvar.location = (mx, my, -2.0)
    for f_ in kareler:
        t_ = harita[f_]
        r_ = FR.duvar_uzakligi(f, t_)
        duvar.scale = (r_, r_, float(d["yukseklik"]))
        duvar.keyframe_insert("scale", frame=f_ + 1)
        alfa2.inputs[1].default_value = min(1.0, 0.35 + FR.yogunluk(f, t_))
        alfa2.inputs[1].keyframe_insert("default_value", frame=f_ + 1)
        gur.inputs["W"].default_value = 0.12 * t_
        gur.inputs["W"].keyframe_insert("default_value", frame=f_ + 1)
    # ---- yildirimlar: oyunun bicimi (4 katman, toplanarak) ve zamanlamasi ----
    ym = bpy.data.materials.new("yildirim")
    ym.use_nodes = True
    yt = ym.node_tree
    for n_ in list(yt.nodes):
        if n_.type != "OUTPUT_MATERIAL":
            yt.nodes.remove(n_)
    ycik = [n_ for n_ in yt.nodes if n_.type == "OUTPUT_MATERIAL"][0]
    saydam = yt.nodes.new("ShaderNodeBsdfTransparent")
    isima = yt.nodes.new("ShaderNodeEmission")
    isima.inputs["Color"].default_value = tuple(FR.RENK) + (1.0,)
    isima.inputs["Strength"].default_value = 40.0 * FR.SAYDAM
    topla = yt.nodes.new("ShaderNodeAddShader")
    yt.links.new(saydam.outputs[0], topla.inputs[0])
    yt.links.new(isima.outputs[0], topla.inputs[1])
    yt.links.new(topla.outputs[0], ycik.inputs["Surface"])
    kare = lambda t_: kare_bul(harita, t_) + 1
    for i, y_ in enumerate(FR.yildirimlar(f, harita[-1])):
        zx = 0.9                                  # hanedanin ufku; uzak ovaya duser
        bicimler = {}
        for k in y_["omur"]:
            bicimler.setdefault(k["bicim"], []).append(k["tik"])
        for b, tikler in bicimler.items():
            ks, ps = [], []
            for p_ in FR.yildirim_bicimi(y_["tohum"] * 101 + b):
                for katman in range(FR.KATMAN):
                    w = FR.yari_genislik(katman)
                    w_a, w_u = w * p_["k_alt"], w * p_["k_ust"]
                    (xa, ya, za), (xu, yu, zu) = p_["alt"], p_["ust"]
                    i0 = len(ks)
                    for (sx, sz) in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                        ks.append((xa + sx * w_a, -(za + sz * w_a), ya))
                    for (sx, sz) in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                        ks.append((xu + sx * w_u, -(zu + sz * w_u), yu))
                    for c in range(4):
                        ps.append((i0 + c, i0 + (c + 1) % 4, i0 + 4 + (c + 1) % 4, i0 + 4 + c))
            me = bpy.data.meshes.new("yildirim_%d_%d" % (i, b))
            me.from_pydata(ks, [], ps)
            me.materials.append(ym)
            ob = bpy.data.objects.new("yildirim_%d_%d" % (i, b), me)
            ob.location = (y_["nokta"][0], y_["nokta"][1], zx)
            ob.visible_shadow = False
            sc.collection.objects.link(ob)
            t_bas = y_["t"] + min(tikler) / FR.TIK
            t_son = y_["t"] + (max(tikler) + 1) / FR.TIK
            _gorun_kare(ob, kare(t_bas), True)
            _gorun_kare(ob, max(kare(t_bas) + 1, kare(t_son)), False)
            ob.hide_render = True
            ob.keyframe_insert("hide_render", frame=0)
        # cakis isigi: gok parlar, yildirim yonunden gunes gibi beyaz isik
        isik = bpy.data.objects.new("yildirim_isik_%d" % i, bpy.data.lights.new("yildirim_isik_%d" % i, "SUN"))
        isik.data.color = (0.75, 0.8, 1.0)
        isik.data.angle = math.radians(8)
        # gunes isigi -Z'ye bakar; Rz(a) Rx(70) ile yatay yonu (-sin a, cos a).
        # Isik yildirimdan sahneye (d = -nokta) gitsin: a = atan2(dy, dx) - 90
        dx, dy = -y_["nokta"][0], -y_["nokta"][1]
        isik.rotation_euler = (math.radians(70), 0.0, math.atan2(dy, dx) - math.pi / 2)
        sc.collection.objects.link(isik)
        isik.data.energy = 0.0
        isik.data.keyframe_insert("energy", frame=0)
        for k in y_["omur"]:
            if not k["parlama"]:
                continue
            fk0 = kare(y_["t"] + k["tik"] / FR.TIK)
            fk1 = max(fk0 + 1, kare(y_["t"] + (k["tik"] + 1) / FR.TIK))
            for fk, e_, fl_ in ((fk0 - 1, 0.0, 0.0), (fk0, 4.0, 1.2), (fk1, 0.0, 0.0)):
                isik.data.energy = e_
                isik.data.keyframe_insert("energy", frame=max(0, fk))
                flas_fak.default_value = fl_
                flas_fak.keyframe_insert("default_value", frame=max(0, fk))
    # cakis keskin: isik ve gok parlamasi tik boyunca sabit, sonra kapanir
    for nesne in (isik_ for isik_ in bpy.data.lights if isik_.name.startswith("yildirim_isik")):
        for fc in egriler(nesne):
            for kp in fc.keyframe_points:
                kp.interpolation = "CONSTANT"
    yol = flas_fak.path_from_id("default_value")
    for fc in egriler(nt):
        if fc.data_path == yol:
            for kp in fc.keyframe_points:
                kp.interpolation = "CONSTANT"
    return duvar


def firtina_kar_kur(bpy, senaryo, harita, kam):
    """Firtinanin kari (firtina.py): kamerayla giden bir kutuda geometri
    dugumleriyle; taneler dunyaya bagli (ruzgar ve dusus hikaye zamaninda),
    kutudan cikan karsi yuzden girer. Yogunluk artinca yeni taneler eklenir
    (sira numarasiyla), kameraya 'yakin'dan yakin tane gizli (kar_kur gibi)."""
    f = FR.ayar(senaryo)
    if not f:
        return None
    k = f["kar"]
    sc = bpy.context.scene
    rnd = random.Random(int(f["tohum"]) * 7919 + 101)
    n = int(k["sayi"])
    me = bpy.data.meshes.new("firtina_kar_tohum")
    me.from_pydata([(rnd.random(), rnd.random(), rnd.random()) for _ in range(n)], [], [])
    ob = bpy.data.objects.new("firtina_kar", me)
    sc.collection.objects.link(ob)
    kutu = [float(v) for v in k["kutu"]]
    rz = FR.ruzgar(f)
    ng = bpy.data.node_groups.new("firtina_kar", "GeometryNodeTree")
    ng.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    ng.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    N = ng.nodes
    L = ng.links
    gir = N.new("NodeGroupInput")
    cik = N.new("NodeGroupOutput")
    nokta = N.new("GeometryNodeMeshToPoints")
    L.new(gir.outputs[0], nokta.inputs["Mesh"])
    konum = N.new("GeometryNodeInputPosition")
    zaman = N.new("ShaderNodeValue")
    zaman.label = "hikaye zamani"
    sayi = N.new("ShaderNodeValue")
    sayi.label = "gorunen tane"
    hiz_r = N.new("FunctionNodeRandomValue")          # tane basina hiz 0,75..1,25
    hiz_r.data_type = "FLOAT"                         # Blender 5.2: yalniz secili turun soketleri var
    hiz_r.inputs["Min"].default_value = 0.75
    hiz_r.inputs["Max"].default_value = 1.25
    zt = N.new("ShaderNodeMath")
    zt.operation = "MULTIPLY"
    L.new(zaman.outputs[0], zt.inputs[0])
    L.new(hiz_r.outputs["Value"], zt.inputs[1])
    kay = N.new("ShaderNodeCombineXYZ")              # (ruzgar x t, ruzgar y t, -dusus t)
    for i_, c_ in enumerate((rz[0], rz[1], -float(k["dusus"]))):
        m_ = N.new("ShaderNodeMath")
        m_.operation = "MULTIPLY"
        m_.inputs[1].default_value = c_
        L.new(zt.outputs[0], m_.inputs[0])
        L.new(m_.outputs[0], kay.inputs[i_])
    olcek = N.new("ShaderNodeVectorMath")
    olcek.operation = "MULTIPLY"
    olcek.inputs[1].default_value = kutu
    L.new(konum.outputs[0], olcek.inputs[0])
    dunya = N.new("ShaderNodeVectorMath")
    dunya.operation = "ADD"
    L.new(olcek.outputs[0], dunya.inputs[0])
    L.new(kay.outputs[0], dunya.inputs[1])
    kam_bilgi = N.new("GeometryNodeObjectInfo")
    kam_bilgi.transform_space = "ORIGINAL"
    kam_bilgi.inputs["Object"].default_value = kam
    kose = N.new("ShaderNodeVectorMath")             # kutunun kosesi: kamera - kutu / 2
    kose.operation = "SUBTRACT"
    L.new(kam_bilgi.outputs["Location"], kose.inputs[0])
    kose.inputs[1].default_value = [v / 2.0 for v in kutu]
    goreli = N.new("ShaderNodeVectorMath")
    goreli.operation = "SUBTRACT"
    L.new(dunya.outputs[0], goreli.inputs[0])
    L.new(kose.outputs[0], goreli.inputs[1])
    sar = N.new("ShaderNodeVectorMath")
    sar.operation = "WRAP"
    L.new(goreli.outputs[0], sar.inputs[0])
    sar.inputs[1].default_value = kutu
    sar.inputs[2].default_value = (0.0, 0.0, 0.0)
    son_ = N.new("ShaderNodeVectorMath")
    son_.operation = "ADD"
    L.new(sar.outputs[0], son_.inputs[0])
    L.new(kose.outputs[0], son_.inputs[1])
    yerlestir = N.new("GeometryNodeSetPosition")
    L.new(nokta.outputs[0], yerlestir.inputs["Geometry"])
    L.new(son_.outputs[0], yerlestir.inputs["Position"])
    # silinecekler: sira >= gorunen ya da kameraya yakin. Secim silme dugumunde,
    # yani TASINMIS noktalarda hesaplanir: orada konum zaten dunyadaki yer (son_
    # yeniden kullanilirsa tasima ikinci kez uygulanir, yakinlik ve cati yanlis
    # tanede sorulur; 2026-12-03'e kadar boyleydi, kameranin dibindeki tane
    # gizlenmiyordu)
    yer_ = N.new("GeometryNodeInputPosition")
    sira = N.new("GeometryNodeInputIndex")
    fazla = N.new("ShaderNodeMath")
    fazla.operation = "GREATER_THAN"
    L.new(sira.outputs[0], fazla.inputs[0])
    L.new(sayi.outputs[0], fazla.inputs[1])
    uzak = N.new("ShaderNodeVectorMath")
    uzak.operation = "DISTANCE"
    L.new(yer_.outputs[0], uzak.inputs[0])
    L.new(kam_bilgi.outputs["Location"], uzak.inputs[1])
    yakin = N.new("ShaderNodeMath")
    yakin.operation = "LESS_THAN"
    yakin.inputs[1].default_value = float(k["yakin"])
    L.new(uzak.outputs["Value"], yakin.inputs[0])
    veya = N.new("ShaderNodeMath")
    veya.operation = "MAXIMUM"
    L.new(fazla.outputs[0], veya.inputs[0])
    L.new(yakin.outputs[0], veya.inputs[1])
    # cati altindaki tane de silinir (2026-12-03): blok mekanda her sutunun en
    # ust kati yuzeyi (mekan.cati_haritasi) bir goruntude; kar kutusu kamerayla
    # gittigi icin kamera odadayken kar odanin icine yagiyordu
    M_ = MK.yukle(senaryo)
    cati_ = M_.cati_haritasi() if M_ is not None else None
    if cati_:
        img = bpy.data.images.new("firtina_cati", cati_["en"], cati_["boy"], alpha=False,
                                  float_buffer=True)
        img.colorspace_settings.name = "Non-Color"
        piks = []
        for h_ in cati_["h"]:
            piks += (h_, h_, h_, 1.0)
        img.pixels.foreach_set(piks)
        img.pack()
        uv0 = N.new("ShaderNodeVectorMath")
        uv0.operation = "SUBTRACT"
        L.new(yer_.outputs[0], uv0.inputs[0])
        uv0.inputs[1].default_value = (float(cati_["x0"]), float(cati_["y0"]), 0.0)
        uv1 = N.new("ShaderNodeVectorMath")
        uv1.operation = "DIVIDE"
        L.new(uv0.outputs[0], uv1.inputs[0])
        uv1.inputs[1].default_value = (float(cati_["en"]), float(cati_["boy"]), 1.0)
        doku = N.new("GeometryNodeImageTexture")
        doku.interpolation = "Closest"              # hucre hucre, yuksekligi karistirmasin
        doku.extension = "EXTEND"                   # kenar hucresi YOK: haritanin disi acik
        doku.inputs["Image"].default_value = img
        L.new(uv1.outputs[0], doku.inputs["Vector"])
        kirmizi = N.new("FunctionNodeSeparateColor")
        L.new(doku.outputs["Color"], kirmizi.inputs["Color"])
        ayir_ = N.new("ShaderNodeSeparateXYZ")
        L.new(yer_.outputs[0], ayir_.inputs[0])
        altta = N.new("ShaderNodeMath")
        altta.operation = "LESS_THAN"
        L.new(ayir_.outputs["Z"], altta.inputs[0])
        L.new(kirmizi.outputs["Red"], altta.inputs[1])
        veya2 = N.new("ShaderNodeMath")
        veya2.operation = "MAXIMUM"
        L.new(veya.outputs[0], veya2.inputs[0])
        L.new(altta.outputs[0], veya2.inputs[1])
        veya = veya2
    sil = N.new("GeometryNodeDeleteGeometry")
    sil.domain = "POINT"
    L.new(yerlestir.outputs[0], sil.inputs["Geometry"])
    L.new(veya.outputs[0], sil.inputs["Selection"])
    kup = N.new("GeometryNodeMeshCube")
    kup.inputs["Size"].default_value = (float(k["boy"]),) * 3
    km = bpy.data.materials.new("firtina_kar")
    km.use_nodes = True
    kb = km.node_tree.nodes["Principled BSDF"]
    kb.inputs["Base Color"].default_value = (0.95, 0.97, 1.0, 1)
    kb.inputs["Roughness"].default_value = 0.9
    kb.inputs["Emission Color"].default_value = (0.95, 0.97, 1.0, 1)
    kb.inputs["Emission Strength"].default_value = float(k["parlaklik"])
    malz = N.new("GeometryNodeSetMaterial")
    malz.inputs["Material"].default_value = km
    L.new(kup.outputs["Mesh"], malz.inputs["Geometry"])
    ornek = N.new("GeometryNodeInstanceOnPoints")
    L.new(sil.outputs[0], ornek.inputs["Points"])
    L.new(malz.outputs[0], ornek.inputs["Instance"])
    L.new(ornek.outputs[0], cik.inputs[0])
    mod = ob.modifiers.new("firtina_kar", "NODES")
    mod.node_group = ng
    for f_, t_ in enumerate(harita):
        zaman.outputs[0].default_value = t_
        zaman.outputs[0].keyframe_insert("default_value", frame=f_ + 1)
        sayi.outputs[0].default_value = FR.kar_sayisi(f, t_) - 0.5
        sayi.outputs[0].keyframe_insert("default_value", frame=f_ + 1)
    return ob


def kar_kur(bpy, senaryo, harita, kam_konum=None):
    kar = senaryo.get("kar")
    if not kar:
        return
    t0, t1 = kar.get("t", [0.0, harita[-1] if harita else 0.0])
    sc = bpy.context.scene
    me = bpy.data.meshes.new("kar_tanesi")
    a = 0.035                                  # yarim kenar: ~1 px'lik tane
    me.from_pydata([(-a, -a, -a), (a, -a, -a), (a, a, -a), (-a, a, -a),
                    (-a, -a, a), (a, -a, a), (a, a, a), (-a, a, a)], [],
                   [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)])
    m = bpy.data.materials.new("kar")
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (0.95, 0.97, 1.0, 1)
    b.inputs["Roughness"].default_value = 0.9
    b.inputs["Emission Color"].default_value = (0.95, 0.97, 1.0, 1)
    b.inputs["Emission Strength"].default_value = float(kar.get("parlaklik", 0.25))
    me.materials.append(m)
    tampon = {}
    for i in range(int(kar.get("sayi", 120))):
        ob = bpy.data.objects.new("kar_%03d" % i, me)
        sc.collection.objects.link(ob)
        for f, t in enumerate(harita):
            tampon.setdefault((ob, "location"), []).append((f + 1, kar_yolu(kar, i, t)))
        gizli = set(kar_gizli_kareler(kar, harita, kam_konum, i)) if kam_konum else set()
        if gizli:                                # yalniz kameraya yaklasan tane anahtarlanir
            for f in range(len(harita)):
                tampon.setdefault((ob, "scale"), []).append((f + 1, (0.0,) * 3 if f in gizli else (1.0,) * 3))
        # aralik disinda gorunmez (sabit anahtar: hide_render mantiksal)
        for f_, acik in sorted(aralik_anahtarlari(harita, t0, t1, True, False).items()):
            ob.hide_render = not acik
            ob.keyframe_insert("hide_render", frame=f_)
    toplu_anahtar(bpy, tampon)


def ruh_kur(bpy, senaryo, harita):
    ruh = senaryo.get("ruh")
    if not ruh:
        return
    from mathutils import Vector
    sc = bpy.context.scene
    r = float(ruh.get("yaricap", 0.3))
    # cekirdek: kucuk, mat siyah; dumanin icinde kalir, kurenin govdesini
    # koyulastirir (ilk denemede buyuk ve parlak cekirdek bilye gibi duruyordu)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=1.0)
    cek = bpy.context.object
    cek.name = "ruh_cekirdek"
    m = bpy.data.materials.new("ruh_cekirdek")
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (0.002, 0.002, 0.002, 1)
    b.inputs["Roughness"].default_value = 0.95
    cek.data.materials.append(m)
    bpy.ops.object.shade_smooth()
    # bulut: kara duman. Yogunluk = kuresel egim + 4B gurultu; esik gurultuyle
    # oynadigi icin govde dolu, kenar lime lime. Renk siyah: isigi yutar,
    # sacmaz (gri sis gibi degil, kara duman gibi gorunsun)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1.0)
    bul = bpy.context.object
    bul.name = "ruh_bulut"
    mv = bpy.data.materials.new("ruh_bulut")
    mv.use_nodes = True
    nt = mv.node_tree
    for n in list(nt.nodes):
        if n.type != "OUTPUT_MATERIAL":
            nt.nodes.remove(n)
    cikis = [n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"][0]
    hv = nt.nodes.new("ShaderNodeVolumePrincipled")
    hv.inputs["Color"].default_value = (0.003, 0.003, 0.003, 1)
    hv.inputs["Absorption Color"].default_value = (0.0, 0.0, 0.0, 1)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    gur = nt.nodes.new("ShaderNodeTexNoise")
    gur.noise_dimensions = "4D"
    gur.inputs["Scale"].default_value = 2.2
    gur.inputs["Detail"].default_value = 8.0
    gur.inputs["Roughness"].default_value = 0.62
    egim = nt.nodes.new("ShaderNodeTexGradient")
    egim.gradient_type = "SPHERICAL"
    # egim + (gurultu - 0,5) x 0,7: kenar gurultuyle iceri/disari tasiyor
    kay = nt.nodes.new("ShaderNodeMath")
    kay.operation = "MULTIPLY_ADD"
    kay.inputs[1].default_value = 0.7
    kay.inputs[2].default_value = -0.35
    top = nt.nodes.new("ShaderNodeMath")
    top.operation = "ADD"
    aralik = nt.nodes.new("ShaderNodeMapRange")
    aralik.inputs["From Min"].default_value = 0.12
    aralik.inputs["From Max"].default_value = 0.42
    yog = nt.nodes.new("ShaderNodeMath")
    yog.operation = "MULTIPLY"
    yog.inputs[1].default_value = 45.0
    nt.links.new(tc.outputs["Object"], gur.inputs["Vector"])
    nt.links.new(tc.outputs["Object"], egim.inputs["Vector"])
    nt.links.new(gur.outputs["Fac"], kay.inputs[0])
    nt.links.new(kay.outputs["Value"], top.inputs[0])
    nt.links.new(egim.outputs["Fac"], top.inputs[1])
    nt.links.new(top.outputs["Value"], aralik.inputs["Value"])
    nt.links.new(aralik.outputs["Result"], yog.inputs[0])
    nt.links.new(yog.outputs["Value"], hv.inputs["Density"])
    nt.links.new(hv.outputs["Volume"], cikis.inputs["Volume"])
    if ruh.get("parilti"):
        # CLAUDE'UN ONERISI, varsayilan degil: gecede katiksiz kara duman kara
        # gokte kayboluyordu (ilk onizleme). Kayit: ruh "buyuk bir kinle
        # yaniyor". Dumanin ICINDE seyrek, sonuk korlar: ikinci bir gurultunun
        # tepeleri, yalniz dumanin dolu yerinde (yogunlukla carpilir).
        pr = ruh["parilti"]
        hv.inputs["Emission Color"].default_value = tuple(pr.get("renk", [0.6, 0.03, 0.02])) + (1,)
        koz = nt.nodes.new("ShaderNodeTexNoise")
        koz.noise_dimensions = "4D"
        koz.inputs["Scale"].default_value = 5.0
        koz.inputs["Detail"].default_value = 3.0
        koz_esik = nt.nodes.new("ShaderNodeMapRange")
        koz_esik.inputs["From Min"].default_value = 0.58
        koz_esik.inputs["From Max"].default_value = 0.78
        koz_carp = nt.nodes.new("ShaderNodeMath")
        koz_carp.operation = "MULTIPLY"
        koz_guc = nt.nodes.new("ShaderNodeMath")
        koz_guc.operation = "MULTIPLY"
        koz_guc.inputs[1].default_value = float(pr.get("guc", 2.0))
        nt.links.new(tc.outputs["Object"], koz.inputs["Vector"])
        nt.links.new(koz.outputs["Fac"], koz_esik.inputs["Value"])
        nt.links.new(koz_esik.outputs["Result"], koz_carp.inputs[0])
        nt.links.new(aralik.outputs["Result"], koz_carp.inputs[1])
        nt.links.new(koz_carp.outputs["Value"], koz_guc.inputs[0])
        nt.links.new(koz_guc.outputs["Value"], hv.inputs["Emission Strength"])
        gur_w = [gur, koz]
    else:
        gur_w = [gur]
    isik = None
    if ruh.get("parilti", {}).get("isik"):
        # CLAUDE'UN ONERISI: kurenin icinde sonuk kizil bir nokta isigi;
        # yaklastigi yuzu (Baris'in yuzu, yatak) hafifce kizila boyar.
        # Karanlik odada kara duman ancak boyle okunuyor (onizleme, 6,8 sn).
        pr = ruh["parilti"]
        isik = bpy.data.objects.new("ruh_isik", bpy.data.lights.new("ruh_isik", "POINT"))
        sc.collection.objects.link(isik)
        isik.data.color = tuple(pr.get("renk", [0.6, 0.03, 0.02]))
        isik.data.shadow_soft_size = r * 0.5
    bul.data.materials.append(mv)
    fps = senaryo.get("fps", 24)
    for f, t in enumerate(harita):
        yer = ruh_yolu(ruh, t)
        if yer is None:
            p, s = ruh["yol"][0]["nokta"], 0.0
        else:
            p, s = yer
        # duman kat 1,5: gorunen kenar ~1,1 r, uclar 1,4 r'ye uzanir;
        # cekirdek 0,6 r, dumanin dolu govdesinin icinde kalir
        for ob, kat in ((cek, 0.6), (bul, 1.5)):
            ob.location = Vector(p)
            # sifira yakin olcek hacmi cokertiyor (openvdb: "Non-zero scale
            # values required", ilk denemede Blender dustu): gorunmezken
            # olcek tabanda kalir, nesne gizlenir
            ob.scale = (max(r * kat * s, 0.02),) * 3
            ob.rotation_euler = (0.0, 0.0, t * 0.8)
            ob.hide_render = s < 0.03
            ob.keyframe_insert("location", frame=f + 1)
            ob.keyframe_insert("scale", frame=f + 1)
            ob.keyframe_insert("rotation_euler", frame=f + 1)
            ob.keyframe_insert("hide_render", frame=f + 1)
        if isik is not None:
            isik.location = Vector(p)
            isik.data.energy = float(ruh["parilti"]["isik"]) * s
            isik.keyframe_insert("location", frame=f + 1)
            isik.data.keyframe_insert("energy", frame=f + 1)
        for g_ in gur_w:                                 # duman kivranir
            g_.inputs["W"].default_value = t * 0.9
            g_.inputs["W"].keyframe_insert("default_value", frame=f + 1)


# ---- sancak ve savas haritasi (v7.99.16, 2. bolum Part 1: Omer'in savas odasi) ----
# Ikisi de KENDI cizimimiz, Mojang dokusu degil: desen kodla piksel piksel
# uretilir (dosya yok, depoya bir sey girmez). Sancak Minecraft sancagi
# olcusunde (20 x 40 piksel kumas, kullanici: "Minecraft sancagi olsun").
# Renkler Minecraft boya renkleri (sRGB; sayilar, dosya degil).
BOYA = {"kirmizi": (0xB0, 0x2E, 0x26), "sari": (0xFE, 0xD8, 0x3D), "gri": (0x47, 0x4F, 0x52),
        "acik_gri": (0x9D, 0x9D, 0x97), "beyaz": (0xF9, 0xFF, 0xFE), "siyah": (0x1D, 0x1D, 0x21),
        "mavi": (0x3C, 0x44, 0xAA), "acik_mavi": (0x3A, 0xB3, 0xDA), "mor": (0x89, 0x32, 0xB8),
        "turuncu": (0xF9, 0x80, 0x1D), "yesil": (0x5E, 0x7C, 0x16), "kahve": (0x83, 0x54, 0x32)}
# "Surda Safak": CLAUDE'UN ONERISI, kullanici onayi bekliyor (SERI_SEZON1.md
# "Bayraklar"). v7.99.16 ikinci surum (kullanici: "daha iyi yap, detayli"):
# duz uc renk yerine Minecraft sancagi olcusunde (20 x 40) elle cizilmis
# gibi piksel doku. Ustte gece cekiliyor (son yildizlar), kizil gok ufka
# dogru turuncu, gunes mazgalli surun ARKASINDAN dogar (on alti isin, ikisi
# bir uzun), sur tuglali ve ortasinda kapali tahta kapi, kenarda altin
# serit. Anlam: kizil = cesaret ve dokulen kan, altin = umut ve soyluluk,
# gri sur = savunma ve sabir, kapi = korunan halk.
SANCAK_GUNES = (9.5, 22.5, 5.2)       # merkez x, y (ustten) ve yaricap, piksel
SANCAK_UFUK = 22                       # mazgallarin ust satiri
SANCAK_MAZGAL = [(1, 3), (6, 8), (11, 13), (16, 18)]   # dolu sutunlar (dahil)
SANCAK_KAPI = (7, 12, 30)              # kapi: sol, sag sutun, kemerin ust satiri
SANCAK_MAZGAL_DELIGI = [3, 16]         # ok mazgallari (sutun), kapinin iki yaninda


def _karis(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def _surda_safak():
    sari, oz, safak = BOYA["sari"], (0xFF, 0xF4, 0xB0), BOYA["turuncu"]
    altin, altin_k = (0xD8, 0xA8, 0x2C), (0x9C, 0x6C, 0x14)
    tas, tas_a, tas_k, harc = BOYA["gri"], (0x5E, 0x67, 0x6A), (0x3E, 0x45, 0x48), (0x26, 0x2A, 0x2D)
    tepe, golge, delik = (0x84, 0x8C, 0x8E), (0x30, 0x35, 0x38), (0x14, 0x14, 0x18)
    sicak = (0xE6, 0xA0, 0x60)                       # gunesin surda biraktigi isik
    tahta, tahta_k, demir, halka = BOYA["kahve"], (0x5A, 0x39, 0x22), (0x2E, 0x30, 0x34), (0x9A, 0x9E, 0xA2)
    bayer = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
    # gok: gece -> kizil -> safak, sekiz durak; titreme yalniz duraklar arasindaki dar bantta
    gok_durak = [(0.00, (0x22, 0x0B, 0x12)), (0.14, (0x4A, 0x12, 0x18)), (0.28, (0x6E, 0x1A, 0x18)),
                 (0.42, (0x90, 0x22, 0x1E)), (0.56, BOYA["kirmizi"]), (0.72, (0xD4, 0x4C, 0x2A)),
                 (0.86, (0xE8, 0x66, 0x24)), (1.00, safak)]
    gx, gy, gr = SANCAK_GUNES
    out = [[gok_durak[0][1]] * 20 for _ in range(40)]
    for y in range(40):
        for x in range(20):
            t = min(1.0, y / (SANCAK_UFUK + 0.5))
            for (t0, c0), (t1, c1) in zip(gok_durak, gok_durak[1:]):
                if t <= t1:
                    u = min(1.0, max(0.0, ((t - t0) / (t1 - t0) - 0.35) / 0.3))
                    c = c1 if u * 16 > bayer[y % 4][x % 4] + 0.5 else c0
                    break
            r = math.hypot(x + 0.5 - gx, y + 0.5 - gy)
            if r < 10.5:                                   # gunesin cevresi aydinlik
                c = _karis(c, safak, 0.42 * (1 - r / 10.5) ** 1.6)
            out[y][x] = c
    # isinlar: on alti dogru cizgi, ikisi bir uzun (uzunlar sari, kisalar kehribar)
    for i in range(16):
        aci = math.radians(i * 22.5)
        uzun = i % 2 == 0
        r = gr + 1.2
        while r <= (9.8 if uzun else 7.6):
            x, y = int(math.floor(gx + math.cos(aci) * r)), int(math.floor(gy + math.sin(aci) * r))
            if 0 <= x < 20 and 0 <= y < SANCAK_UFUK:
                out[y][x] = sari if uzun else (0xFF, 0xB4, 0x34)   # kisa isin kehribar: parlamadan ayrilsin
            r += 0.25
    for y in range(SANCAK_UFUK):                          # gunes kursu: oz, sari, turuncu halka
        for x in range(20):
            r = math.hypot(x + 0.5 - gx, y + 0.5 - gy)
            if r <= gr:
                out[y][x] = oz if r <= gr - 2.4 else (sari if r <= gr - 0.8 else safak)
    yildiz = (0xEC, 0xDE, 0xD0)
    for (x, y) in ((4, 3), (12, 1), (2, 8), (17, 9)):    # cekilen gecenin son yildizlari
        out[y][x] = yildiz
    out[5][15] = yildiz                                    # sabah yildizi: kucuk hac
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        out[5 + dy][15 + dx] = _karis(out[5 + dy][15 + dx], yildiz, 0.45)
    # sur: mazgallar, siper ustu, golge, tugla siralari (her tasin kendi tonu)
    for y in range(SANCAK_UFUK, 40):
        for x in range(20):
            yakin = max(0.0, 1.0 - abs(x + 0.5 - gx) / 7.5)     # gunese bakan yuz isinir
            if y < SANCAK_UFUK + 2:
                if not any(a <= x <= b for a, b in SANCAK_MAZGAL):
                    continue
                c = _karis(tepe, sicak, 0.55 * yakin) if y == SANCAK_UFUK else _karis(tas_a, sicak, 0.2 * yakin)
            elif y == SANCAK_UFUK + 2:
                c = _karis(tepe, sicak, 0.4 * yakin)               # siper ustu
            elif y == SANCAK_UFUK + 3:
                c = golge                                          # siperin golgesi
            else:
                sira = (y - SANCAK_UFUK - 4) // 3
                kay = 2 if sira % 2 else 0
                if (y - SANCAK_UFUK - 4) % 3 == 2 or (x + kay) % 5 == 0:
                    c = harc
                else:
                    c = (tas, tas_a, tas_k)[((x + kay) // 5 * 7 + sira * 13) % 3]
            out[y][x] = c
    for x in SANCAK_MAZGAL_DELIGI:                         # ok mazgallari
        for y in range(SANCAK_UFUK + 6, SANCAK_UFUK + 9):
            out[y][x] = delik
    # kapi: kemerli, iki kanat tahta, demir kusak, halkalar, kemer taslari acik
    sol, sag, ust = SANCAK_KAPI
    for y in range(ust - 1, 40):
        for x in range(sol - 1, sag + 2):
            ic = sol <= x <= sag and (y > ust or sol + 1 <= x <= sag - 1)
            kemer = not ic and (y >= ust + 1 and x in (sol - 1, sag + 1) or
                                y == ust and x in (sol, sag) or y == ust - 1 and sol + 1 <= x <= sag - 1)
            if ic:
                if x == 9:
                    c = tahta_k                             # iki kanadin birlesimi
                elif y in (ust + 3, ust + 6):
                    c = demir
                else:
                    c = tahta_k if (x - sol) % 2 else tahta
                out[y][x] = c
            elif kemer:
                out[y][x] = tepe
    out[ust + 4][8] = out[ust + 4][11] = halka
    # kenar: altin serit (ust kenar sopaya baglanir, serit yok)
    for y in range(40):
        for x in range(20):
            if x in (0, 19) or y == 39:
                out[y][x] = altin if (x + y) % 2 else altin_k
    return out


SANCAK_DESEN = {"surda_safak": _surda_safak}


def sancak_pikselleri(desen):
    """20 x 40 kumas: satir satir (ustten) [(r, g, b) 0..255]."""
    return SANCAK_DESEN[desen]()


def _deger_gurultu(x, y, tohum):
    """Deterministik deger gurultusu, 0..1 (yumusak)."""
    def h(i, j):
        n = (i * 374761393 + j * 668265263 + tohum * 2147483647) & 0xFFFFFFFF
        n = (n ^ (n >> 13)) * 1274126177 & 0xFFFFFFFF
        return (n & 0xFFFF) / 65535.0
    i, j = math.floor(x), math.floor(y)
    fx, fy = x - i, y - j
    sx, sy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    a = h(i, j) + (h(i + 1, j) - h(i, j)) * sx
    b = h(i, j + 1) + (h(i + 1, j + 1) - h(i, j + 1)) * sx
    return a + (b - a) * sy


# Savas haritasi (CLAUDE'UN ONERISI; kayitta haritanin icerigi yok): eski
# parsomen uzerinde kita, deniz, bolge sinirlari. Dogu buz rengine boyali
# (kayit: Ice-man'in ordusu Dogu bolgesinde); ortada bizim hanedanin
# kirmizi isareti; baska ulkelerin isaretleri baska renkte.
HARITA_ISARET = [  # (x, y) 0..1 haritada, renk, yaricap piksel
    ((0.42, 0.52), "kirmizi", 3.2),      # hanedan (biz)
    ((0.18, 0.30), "mavi", 2.4), ((0.24, 0.80), "sari", 2.4), ((0.40, 0.17), "yesil", 2.4),
    ((0.82, 0.18), "acik_mavi", 2.8), ((0.86, 0.80), "acik_mavi", 2.2)]


def harita_pikselleri(gen=160, yuk=96, tohum=11):
    """Savas haritasi: satir satir [(r, g, b) 0..255]."""
    parsomen, deniz = (214, 196, 152), (126, 146, 150)
    kara, kiyi, sinir = (190, 170, 118), (92, 70, 44), (120, 86, 52)
    buz = (206, 222, 230)
    out = []
    yuks = [[0.0] * gen for _ in range(yuk)]
    for y in range(yuk):
        for x in range(gen):
            u, v = x / gen, y / yuk
            n = (_deger_gurultu(u * 5, v * 3, tohum) * 0.6 + _deger_gurultu(u * 12, v * 7, tohum + 1) * 0.3
                 + _deger_gurultu(u * 26, v * 15, tohum + 2) * 0.1)
            kenar = min(u, 1 - u, v * 1.4, (1 - v) * 1.4)        # kenarlarda deniz
            yuks[y][x] = n - 0.55 + min(0.0, kenar - 0.12) * 2.5
    for y in range(yuk):
        satir = []
        for x in range(gen):
            h_ = yuks[y][x]
            if h_ < 0:
                c = deniz
            else:
                c = buz if x / gen > 0.7 + 0.05 * _deger_gurultu(y / 8.0, 0.5, tohum + 3) else kara
                kom = [yuks[y + dy][x + dx] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))
                       if 0 <= x + dx < gen and 0 <= y + dy < yuk]
                if any(k_ < 0 for k_ in kom):
                    c = kiyi
                # bolge sinirlari: kesik cizgi (iki dikey, bir yatay egri)
                for sx_ in (0.3, 0.68):
                    bx = sx_ + 0.04 * math.sin(y / 9.0 + sx_ * 10)
                    if abs(x / gen - bx) < 0.5 / gen and (y // 3) % 2 == 0:
                        c = sinir
                by_ = 0.45 + 0.05 * math.sin(x / 11.0)
                if x / gen < 0.3 and abs(y / yuk - by_) < 0.5 / yuk and (x // 3) % 2 == 0:
                    c = sinir
            # parsomen lekesi
            lek = _deger_gurultu(x / 7.0, y / 7.0, tohum + 5) * 0.12 - 0.06
            c = tuple(max(0, min(255, int(k * (1 + lek)))) for k in c)
            satir.append(c)
        out.append(satir)
    for (u, v), renk, r in HARITA_ISARET:
        cx, cy = u * gen, v * yuk
        for y in range(int(cy - r - 1), int(cy + r + 2)):
            for x in range(int(cx - r - 1), int(cx + r + 2)):
                if 0 <= x < gen and 0 <= y < yuk:
                    d_ = math.hypot(x + 0.5 - cx, y + 0.5 - cy)
                    if d_ <= r:
                        out[y][x] = BOYA[renk]
                    elif d_ <= r + 1:
                        out[y][x] = kiyi
    # cerceve
    for x in range(gen):
        out[0][x] = out[yuk - 1][x] = kiyi
    for y in range(yuk):
        out[y][0] = out[y][gen - 1] = kiyi
    return out


def _resim(bpy, ad, piksel):
    """[(r, g, b)] satirlari (ustten) -> Blender resmi (alttan yazilir)."""
    yuk, gen = len(piksel), len(piksel[0])
    im = bpy.data.images.new(ad, gen, yuk)
    duz = []
    for satir in reversed(piksel):
        for r, g, b in satir:
            duz += (r / 255.0, g / 255.0, b / 255.0, 1.0)
    im.pixels = duz
    im.pack()
    return im


def _duz_malzeme(bpy, ad, im=None, renk=None, rough=0.9):
    m = bpy.data.materials.new(ad)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = rough
    if im is not None:
        tex = m.node_tree.nodes.new("ShaderNodeTexImage")
        tex.image = im
        tex.interpolation = "Closest"
        m.node_tree.links.new(tex.outputs["Color"], b.inputs["Base Color"])
    if renk is not None:
        b.inputs["Base Color"].default_value = tuple(renk) + (1,)
    return m


def savas_odasi_esyalari(bpy, so):
    """Harita (masanin ustunde duzlem) ve sancaklar (direk, ust cubuk, kumas)."""
    from mathutils import Vector
    sc = bpy.context.scene
    # harita: Minecraft (x, z) -> Blender (x, -z)
    h = so["harita"]
    (x0, x1), (z0, z1), y = h["x"], h["z"], h["y"]
    me = bpy.data.meshes.new("savas_haritasi")
    me.from_pydata([(x0, -z1, y), (x1, -z1, y), (x1, -z0, y), (x0, -z0, y)], [], [(0, 1, 2, 3)])
    lay = me.uv_layers.new()
    for j, uv in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]):
        lay.data[j].uv = uv
    me.materials.append(_duz_malzeme(bpy, "savas_haritasi", _resim(bpy, "savas_haritasi", harita_pikselleri())))
    ob = bpy.data.objects.new("savas_haritasi", me)
    sc.collection.objects.link(ob)
    # sancaklar
    PX = 1 / 16.0
    direk_m = _duz_malzeme(bpy, "sancak_direk", renk=(0.16, 0.10, 0.06))
    for i, sn in enumerate(so.get("sancaklar", [])):
        mx, my, mz = sn["p"]
        kok = Vector((mx, -mz, my))
        # kumas kuzeye (+Y) bakar; direk arkasinda
        on = {"kuzey": (0, 1), "guney": (0, -1), "dogu": (1, 0), "bati": (-1, 0)}[sn.get("bak", "kuzey")]
        yan = (on[1], -on[0])
        parcalar = []

        def kutu(c, yar, mal):
            cx, cy, cz = c
            ax, ay_, az = yar
            v = [(cx + sx * ax, cy + sy * ay_, cz + sz * az) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
            f = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
            m_ = bpy.data.meshes.new("sancak_%d" % i)
            m_.from_pydata(v, [], f)
            m_.materials.append(mal)
            o_ = bpy.data.objects.new("sancak_%d" % i, m_)
            sc.collection.objects.link(o_)
            return o_
        # direk 2 px kalin, 44 px boy; ust cubuk 20 px
        parcalar.append(kutu((kok.x, kok.y, kok.z + 22 * PX), (PX, PX, 22 * PX), direk_m))
        parcalar.append(kutu((kok.x + on[0] * 1.5 * PX, kok.y + on[1] * 1.5 * PX, kok.z + 43 * PX),
                             (abs(yan[0]) * 10 * PX + abs(on[0]) * PX + 0.001,
                              abs(yan[1]) * 10 * PX + abs(on[1]) * PX + 0.001, PX), direk_m))
        # kumas: 20 x 40 px, diregin onunde, ust cubuktan sarkar
        im = _resim(bpy, "sancak_%s_%d" % (sn.get("desen", "surda_safak"), i), sancak_pikselleri(sn.get("desen", "surda_safak")))
        kum_m = _duz_malzeme(bpy, "sancak_kumas_%d" % i, im, rough=1.0)
        d_ = 2.6 * PX
        c = (kok.x + on[0] * d_, kok.y + on[1] * d_, kok.z + 22 * PX)
        k_ = [(c[0] - yan[0] * 10 * PX, c[1] - yan[1] * 10 * PX, c[2] - 20 * PX),
              (c[0] + yan[0] * 10 * PX, c[1] + yan[1] * 10 * PX, c[2] - 20 * PX),
              (c[0] + yan[0] * 10 * PX, c[1] + yan[1] * 10 * PX, c[2] + 20 * PX),
              (c[0] - yan[0] * 10 * PX, c[1] - yan[1] * 10 * PX, c[2] + 20 * PX)]
        # TEK yuz: iki ters yuz ust uste konunca biri digerini karartiyordu
        # (ilk onizlemede kumas simsiyah); Cycles tek yuzu iki yandan da cizer
        m_ = bpy.data.meshes.new("sancak_kumas_%d" % i)
        m_.from_pydata(k_, [], [(0, 1, 2, 3)])
        lay = m_.uv_layers.new()
        for j, uv in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]):
            lay.data[j].uv = uv
        m_.materials.append(kum_m)
        o_ = bpy.data.objects.new("sancak_kumas_%d" % i, m_)
        sc.collection.objects.link(o_)


def mekan_kur(bpy, M, klasor, kare=None, kar=None):
    """Blok mekan (mekan.py): doku basina tek orgu (blok_kur), ortasi bos
    ufuk. Kendi malzemesi var: fener, mesale ve gecit DOKUNUN rengiyle
    isir (doku_malzemesi'nin isigi Baris'in mor flasi; ona dokunulmadi,
    1. bolumun gorunusu degismesin).
    Patlamali mekanda (mekan.ZamanliMekan) kalkan bloklar ve moloz ayri
    nesneler: her grup kendi aninda belirir ya da kaybolur (kare: t -> kare).
    kar: kar ortusunun katmani (kar_ortusu.py) ya da None. Kar katmani
    altindaki blogun grubuna girer (patlamayla o blok kalkinca kar da kalkar);
    ova duzlemi karin rengine doner."""
    import blok_kur
    kar_bl, karli = [], set()
    if kar:
        kar_bl, karli, bilgi_k = KO.ortu(M.harita, kar)
        print("kar ortusu:", bilgi_k)

    def karla(bl):
        return KO.cizime_ekle(bl, kar_bl, karli) if kar else bl
    sc = bpy.context.scene
    malz = {}

    def blok_malz(yol, renk=None, isik=0.0):
        anahtar = (yol, renk, isik)
        if anahtar in malz:
            return malz[anahtar]
        m = bpy.data.materials.new(os.path.basename(yol))
        m.use_nodes = True
        n = m.node_tree
        bsdf = n.nodes["Principled BSDF"]
        tex = n.nodes.new("ShaderNodeTexImage")
        tex.image = bpy.data.images.load(boyali_doku(yol, renk, klasor) if renk else yol)
        tex.interpolation = "Closest"
        n.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
        n.links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
        bsdf.inputs["Roughness"].default_value = 0.95
        if isik:
            n.links.new(tex.outputs["Color"], bsdf.inputs["Emission Color"])
            bsdf.inputs["Emission Strength"].default_value = isik
        malz[anahtar] = m
        return m

    var = ({f[:-4] for f in os.listdir(MCPREP_DOKU) if f.endswith(".png")}
           if MCPREP_DOKU and os.path.isdir(MCPREP_DOKU) else set())
    dk = blok_kur.Dokular(var, renkler=M.renkler)
    if hasattr(M, "cizim_gruplari"):
        sabit, gruplar = M.cizim_gruplari()
        sabit, gruplar = karla(sabit), [(a, b, karla(bl)) for a, b, bl in gruplar]
        blok_kur.blender_ekle(bpy, M.ad, blok_kur.orgu(sabit, dk), blok_malz, MCPREP_DOKU)
        for i, (a, b, bl) in enumerate(gruplar):
            for ob in blok_kur.blender_ekle(bpy, "%s_g%02d" % (M.ad, i), blok_kur.orgu(bl, dk), blok_malz,
                                            MCPREP_DOKU):
                if a > -math.inf:
                    _gorun_kare(ob, kare(a), True)
                if b < math.inf:
                    _gorun_kare(ob, kare(b), False)
    else:
        orguler = blok_kur.orgu(karla(M.bloklar), dk)
        blok_kur.blender_ekle(bpy, M.ad, orguler, blok_malz, MCPREP_DOKU)
    if dk.eksik:
        print("UYARI: dokusu bulunmayan bloklar gri cizildi:", sorted(dk.eksik))
    if (M.bilgi or {}).get("savas_odasi"):
        savas_odasi_esyalari(bpy, M.bilgi["savas_odasi"])
    ufuk = bpy.data.materials.new("ufuk")
    ufuk.use_nodes = True
    ufuk.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (
        tuple(KO.KAR_RENK if kar else M.ufuk["renk"]) + (1,))
    ufuk.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 1.0
    k, y = MK.ufuk_ormesi(M.ufuk)
    me = bpy.data.meshes.new("ufuk")
    me.from_pydata(k, [], y)
    me.materials.append(ufuk)
    sc.collection.objects.link(bpy.data.objects.new("ufuk", me))


def lav_canlandir(bpy, harita):
    """Lavin dokusu oyundaki gibi akar (blok_kur.LAV_*): lava_still.mcmeta,
    her kare 2 tik, 0..19..1 sirasi. Malzemenin UV'si kare kare kaydirilir
    (sabit ara deger); hikaye zamaniyla (agir cekimde lav da yavaslar)."""
    import blok_kur
    n = blok_kur.KARELI["lava_still"]
    for m in bpy.data.materials:
        if not m.name.startswith("lava_still") or not m.use_nodes:
            continue
        nt = m.node_tree
        tx = next((d for d in nt.nodes if d.type == "TEX_IMAGE"), None)
        if tx is None:
            continue
        uv = nt.nodes.new("ShaderNodeUVMap")
        mp = nt.nodes.new("ShaderNodeMapping")
        nt.links.new(uv.outputs["UV"], mp.inputs["Vector"])
        nt.links.new(mp.outputs["Vector"], tx.inputs["Vector"])
        onceki = None
        for f, t in enumerate(harita):
            k = blok_kur.LAV_SIRA[int(t * 20.0 / blok_kur.LAV_KARE_TIK) % len(blok_kur.LAV_SIRA)]
            if k == onceki:
                continue
            mp.inputs["Location"].default_value[1] = -k / float(n)
            mp.inputs["Location"].keyframe_insert("default_value", frame=f + 1)
            onceki = k
        eg = m.node_tree.animation_data.action if m.node_tree.animation_data else None
        for fc in (eg.fcurves if eg is not None and hasattr(eg, "fcurves") else []):
            for kp in fc.keyframe_points:
                kp.interpolation = "CONSTANT"


def nether_kur(bpy, sc, gunes, ay, bilgi):
    """Nether mekani (mekan bilgisi "boyut": "nether", lav_koyu.py):
    gok yok, gunes yok; arka plan biyomun sis rengi (nether_wastes #330808).
    Lav varsa altina sis hacmi (lav alti gorusu), iskelet varsa iskelet."""
    import lav_koyu as LK
    h = LK.NETHER_SIS.lstrip("#")
    renk = tuple(MK.dogrusal(int(h[i:i + 2], 16) / 255.0) for i in (0, 2, 4))
    w = sc.world.node_tree
    for d in list(w.nodes):
        if d.type == "TEX_SKY":
            w.nodes.remove(d)
    w.nodes["Background"].inputs["Color"].default_value = renk + (1.0,)
    w.nodes["Background"].inputs["Strength"].default_value = 1.0
    gunes.data.energy = 0.0
    ay.data.energy = 0.0
    if bilgi.get("lav_kutusu"):
        lav_hacmi_kur(bpy, bilgi["lav_kutusu"])
    if bilgi.get("iskelet"):
        iskelet_kur(bpy, bilgi["iskelet"])


def lav_hacmi_kur(bpy, kutu):
    """Lavin icindeki sis: kapali kutu, yalniz hacim (yuzeyi saydam).
    Emisyon = yogunluk x renk: icindeki her sey uzakligi d olan yuzeyi
    T = e^(-yogunluk d) ile gorur, kalan pay lavin sis rengi (lav_koyu)."""
    import lav_koyu as LK
    (x0, y0, z0), (x1, y1, z1) = kutu["min"], kutu["max"]
    k = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
         (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
    y = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    me = bpy.data.meshes.new("lav_hacmi")
    me.from_pydata(k, [], y)
    m = bpy.data.materials.new("lav_hacmi")
    m.use_nodes = True
    nt = m.node_tree
    for d in list(nt.nodes):
        if d.type != "OUTPUT_MATERIAL":
            nt.nodes.remove(d)
    cik = next(d for d in nt.nodes if d.type == "OUTPUT_MATERIAL")
    renk = tuple(MK.dogrusal(c) for c in LK.LAV_SIS_RENK) + (1.0,)
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = renk
    em.inputs["Strength"].default_value = LK.LAV_SIS_YOGUNLUK
    yut = nt.nodes.new("ShaderNodeVolumeAbsorption")
    yut.inputs["Color"].default_value = (0.0, 0.0, 0.0, 1.0)
    yut.inputs["Density"].default_value = LK.LAV_SIS_YOGUNLUK
    top = nt.nodes.new("ShaderNodeAddShader")
    nt.links.new(em.outputs[0], top.inputs[0])
    nt.links.new(yut.outputs[0], top.inputs[1])
    nt.links.new(top.outputs[0], cik.inputs["Volume"])
    me.materials.append(m)
    ob = bpy.data.objects.new("lav_hacmi", me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def iskelet_kur(bpy, parcalar):
    """Satanachia'nin kemikleri (lav_koyu.iskelet): voksel orgusu, yuz basina
    renk (komurlesmis / kemik / kor); kor kendi isigiyla parlar."""
    import lav_koyu as LK
    k, y, tur = LK.iskelet_orgusu(parcalar)
    me = bpy.data.meshes.new("iskelet")
    me.from_pydata(k, [], y)
    renk = me.attributes.new("renk", "FLOAT_COLOR", "FACE")
    kor = me.attributes.new("kor", "FLOAT", "FACE")
    for i, t in enumerate(tur):
        renk.data[i].color = tuple(MK.dogrusal(c) for c in LK.ISKELET_RENK[t]) + (1.0,)
        kor.data[i].value = LK.KOR_ISIK if t == "kor" else 0.0
    m = bpy.data.materials.new("iskelet")
    m.use_nodes = True
    nt = m.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    a_renk = nt.nodes.new("ShaderNodeAttribute")
    a_renk.attribute_name = "renk"
    a_kor = nt.nodes.new("ShaderNodeAttribute")
    a_kor.attribute_name = "kor"
    nt.links.new(a_renk.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(a_renk.outputs["Color"], bsdf.inputs["Emission Color"])
    nt.links.new(a_kor.outputs["Fac"], bsdf.inputs["Emission Strength"])
    bsdf.inputs["Roughness"].default_value = 0.9
    me.materials.append(m)
    ob = bpy.data.objects.new("iskelet", me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def boyali_doku(dosya, renk, klasor):
    """Dokunun biyom rengiyle carpilmis kopyasi (Blender'in kendi resim
    islemleriyle -- Blender'in Python'unda PIL yok)."""
    import bpy
    hedef_k = os.path.join(klasor, "_doku")
    os.makedirs(hedef_k, exist_ok=True)
    hedef = os.path.join(hedef_k, "%s_%d%d%d.png" % (os.path.splitext(os.path.basename(dosya))[0],
                                                     *[int(c * 100) for c in renk]))
    if not os.path.exists(hedef):
        im = bpy.data.images.load(dosya)
        px = list(im.pixels[:])
        for k in range(0, len(px), 4):
            px[k] *= renk[0]; px[k + 1] *= renk[1]; px[k + 2] *= renk[2]
        yeni = bpy.data.images.new("boya", im.size[0], im.size[1], alpha=True)
        yeni.pixels = px
        yeni.filepath_raw = hedef
        yeni.file_format = "PNG"
        yeni.save()
    return hedef


def kemik_kupleri(model, kem):
    """Tek kemigin kupleri, DINLENME pozunda, ic uzayda (kemik zinciri yok)."""
    b = model.kemik[kem]
    tek = B.Model({"minecraft:geometry": [{"description": {"texture_width": model.tw,
                                                            "texture_height": model.th},
                                           "bones": [dict(b, parent=None, rotation=[0, 0, 0])]}]})
    return B.kupler(tek)


def _gorun_kare(ob, f, gorunur_sonra):
    """f karesinden itibaren gorunur (True) ya da gizli (False)."""
    ob.hide_render = gorunur_sonra
    ob.keyframe_insert("hide_render", frame=max(0, f - 1))
    ob.hide_render = not gorunur_sonra
    ob.keyframe_insert("hide_render", frame=f)


def agac_yerleri(senaryo):
    """[(x, y, tur, boy)] -- Blender'siz (kamera denetimi agaclari bilsin)."""
    z = senaryo.get("zemin", {})
    h = int(z.get("boyut", 40)) // 2
    rnd = random.Random(z.get("tohum", 3))
    bos_r = float(z.get("aciklik", 9))          # dovus alani: agacsiz aciklik yaricapi
    dikili, out = [], []
    for _ in range(int(z.get("agac", 6))):
        for _deneme in range(200):
            ax, ay = rnd.randint(-h + 2, h - 3), rnd.randint(-h + 2, h - 3)
            if math.hypot(ax, ay) > bos_r and all(math.hypot(ax - bx, ay - by) >= 4 for bx, by in dikili):
                break
        dikili.append((ax, ay))
        tur = rnd.choice(("oak", "oak", "birch", "dark_oak"))
        boy = rnd.randint(4, 7)
        out.append((ax, ay, tur, boy))
    return out


def zemin_kur(bpy, senaryo, doku_malzemesi, cukur_kare=1):
    z = senaryo.get("zemin", {})
    n = int(z.get("boyut", 40))
    yol = MCPREP_DOKU
    if not yol or not os.path.isdir(yol):
        m = bpy.data.materials.new("zemin")
        m.use_nodes = True
        m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.3, 0.45, 0.22, 1)
        bpy.ops.mesh.primitive_plane_add(size=n)
        bpy.context.object.data.materials.append(m)
        return
    cimen = (0.49, 0.73, 0.30)
    ks, ps, uv, mi = [], [], [], []
    h = n // 2
    # "cukur": Baris'in dustugu yer zeminden ezik (kullanici: "hirpalanmis
    # o havayi verebilelim"). Merkeze yakin bloklar `derin` kadar asagida,
    # halka yarim derinlikte; kenarlarda toprak yuzeyi gorunur.
    ck = z.get("cukur")

    def cukur_derin(cx, cy):
        return cukur_derinligi(ck, cx, cy)
    cukur_ust, kenar = [], []
    for x in range(-h, h):
        for y in range(-h, h):
            dz = cukur_derin(x + 0.5, y + 0.5)
            if dz > 0:
                cukur_ust.append((x, y, -dz))
                for nx, ny, kose in ((x - 1, y, ((x, y), (x, y + 1))), (x + 1, y, ((x + 1, y + 1), (x + 1, y))),
                                     (x, y - 1, ((x + 1, y), (x, y))), (x, y + 1, ((x, y + 1), (x + 1, y + 1)))):
                    dn = cukur_derin(nx + 0.5, ny + 0.5)
                    if dn < dz:
                        kenar.append((kose, -dz, -dn))
                continue
            i0 = len(ks)
            ks += [(x, y, 0), (x + 1, y, 0), (x + 1, y + 1, 0), (x, y + 1, 0)]
            ps.append((i0, i0 + 1, i0 + 2, i0 + 3))
            uv += [(0, 0), (1, 0), (1, 1), (0, 1)]
    me = bpy.data.meshes.new("zemin")
    me.from_pydata(ks, [], ps)
    lay = me.uv_layers.new()
    for j, d in enumerate(lay.data):
        d.uv = uv[j]
    me.materials.append(doku_malzemesi(os.path.join(yol, "grass_block_top.png"), renk=cimen))
    ob = bpy.data.objects.new("zemin", me)
    bpy.context.scene.collection.objects.link(ob)
    if ck:
        ks, ps, uv = [], [], []
        for x, y, zz in cukur_ust:
            i0 = len(ks)
            ks += [(x, y, zz), (x + 1, y, zz), (x + 1, y + 1, zz), (x, y + 1, zz)]
            ps.append((i0, i0 + 1, i0 + 2, i0 + 3))
            uv += [(0, 0), (1, 0), (1, 1), (0, 1)]
        me = bpy.data.meshes.new("cukur")
        me.from_pydata(ks, [], ps)
        lay = me.uv_layers.new()
        for j, d in enumerate(lay.data):
            d.uv = uv[j]
        me.materials.append(doku_malzemesi(os.path.join(yol, "coarse_dirt.png")))
        cob = bpy.data.objects.new("cukur", me)
        bpy.context.scene.collection.objects.link(cob)
        # kapak: darbe anina kadar cukurun ustunu duz cimen ortuyor
        ks2, ps2, uv2 = [], [], []
        for x, y, _zz in cukur_ust:
            i0 = len(ks2)
            ks2 += [(x, y, 0), (x + 1, y, 0), (x + 1, y + 1, 0), (x, y + 1, 0)]
            ps2.append((i0, i0 + 1, i0 + 2, i0 + 3))
            uv2 += [(0, 0), (1, 0), (1, 1), (0, 1)]
        me2 = bpy.data.meshes.new("cukur_kapak")
        me2.from_pydata(ks2, [], ps2)
        l2 = me2.uv_layers.new()
        for j, d in enumerate(l2.data):
            d.uv = uv2[j]
        me2.materials.append(doku_malzemesi(os.path.join(yol, "grass_block_top.png"), renk=cimen))
        kap = bpy.data.objects.new("cukur_kapak", me2)
        bpy.context.scene.collection.objects.link(kap)
        cukur_nesneleri = [cob]
        if cukur_kare > 1:
            _gorun_kare(kap, cukur_kare, False)
        else:
            kap.hide_render = True          # cukur filmin basindan beri acik
        ks, ps, uv = [], [], []
        for (p0, p1), alt, ust in kenar:
            i0 = len(ks)
            ks += [(p0[0], p0[1], alt), (p1[0], p1[1], alt), (p1[0], p1[1], ust), (p0[0], p0[1], ust)]
            ps.append((i0, i0 + 1, i0 + 2, i0 + 3))
            uv += [(0, 0), (1, 0), (1, ust - alt), (0, ust - alt)]
        me = bpy.data.meshes.new("cukur_kenar")
        me.from_pydata(ks, [], ps)
        lay = me.uv_layers.new()
        for j, d in enumerate(lay.data):
            d.uv = uv[j]
        me.materials.append(doku_malzemesi(os.path.join(yol, "dirt.png")))
        kob = bpy.data.objects.new("cukur_kenar", me)
        bpy.context.scene.collection.objects.link(kob)
        cukur_nesneleri.append(kob)
        # sacilmis toprak: halkanin disina dusmus kucuk parcalar
        rnd_c = random.Random(z.get("tohum", 3) + 17)
        for _ in range(int(ck.get("parca", 12))):
            a_ = rnd_c.uniform(0, math.tau)
            rr = ck["r"] + rnd_c.uniform(0.3, 1.4)
            boy = rnd_c.uniform(0.08, 0.18)
            pob = _kup_nesne(bpy, doku_malzemesi(os.path.join(yol, rnd_c.choice(("dirt.png", "coarse_dirt.png")))),
                             boy, (ck["x"] + math.cos(a_) * rr, ck["y"] + math.sin(a_) * rr, boy / 2), "cukur_parca")
            pob.rotation_euler = (0, 0, rnd_c.uniform(0, math.tau))
            cukur_nesneleri.append(pob)
        if cukur_kare > 1:
            for ob_ in cukur_nesneleri:
                _gorun_kare(ob_, cukur_kare, True)
    # agaclar: govde + yaprak kupleri, oyun alaninin disinda
    gruplar = {}
    for ax, ay, tur, boy in agac_yerleri(senaryo):
        govde = doku_malzemesi(os.path.join(yol, tur + "_log.png"))
        yaprak = doku_malzemesi(os.path.join(yol, tur + "_leaves.png"),
                                renk=(0.42, 0.62, 0.30) if tur == "birch" else (0.35, 0.62, 0.22))
        g, y_ = gruplar.setdefault(govde.name, (govde, []))[1], gruplar.setdefault(yaprak.name, (yaprak, []))[1]
        for k in range(boy):
            g.append((ax, ay, k))
        for dx in range(-2, 3):
            for dy in range(-2, 3):
                for dz in (boy - 1, boy):
                    if abs(dx) == 2 and abs(dy) == 2:
                        continue
                    if dx == 0 and dy == 0 and dz == boy - 1:
                        continue
                    y_.append((ax + dx, ay + dy, dz))
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            y_.append((ax + dx, ay + dy, boy + 1))
    for ad_, (m_, kup_l) in gruplar.items():
        _kup_ormesi(bpy, "agac_" + ad_, kup_l, m_)


_KUP_YUZ = (((0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)), ((1, 1, 0), (0, 1, 0), (0, 1, 1), (1, 1, 1)),
            ((0, 1, 0), (0, 0, 0), (0, 0, 1), (0, 1, 1)), ((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)),
            ((0, 1, 1), (0, 0, 1), (1, 0, 1), (1, 1, 1)), ((0, 0, 0), (0, 1, 0), (1, 1, 0), (1, 0, 0)))
_KUP_ME = {}


def _kup_ormesi(bpy, ad, kupler, malz):
    """Bircok blok kupunu TEK ormede birlestirir (agaclar): her kup ayri nesne
    olunca sahne kurulumu dakikalar suruyordu. kupler: [(x, y, z)] blok koseleri."""
    ks, ps, uv = [], [], []
    for x, y, z in kupler:
        for yuz in _KUP_YUZ:
            i0 = len(ks)
            ks += [(x + a, y + b, z + c) for a, b, c in yuz]
            ps.append((i0, i0 + 1, i0 + 2, i0 + 3))
            uv += [(0, 0), (1, 0), (1, 1), (0, 1)]
    me = bpy.data.meshes.new(ad)
    me.from_pydata(ks, [], ps)
    lay = me.uv_layers.new()
    lay.data.foreach_set("uv", [c for p in uv for c in p])
    me.materials.append(malz)
    ob = bpy.data.objects.new(ad, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def _kup_nesne(bpy, malz, boy, konum, ad="parca"):
    """Ortak birim kup verisini paylasan kucuk nesne (parcacik, toz, leke)."""
    me = _KUP_ME.get(malz.name)
    if me is None or me.name not in bpy.data.meshes:
        me = bpy.data.meshes.new("kup_" + malz.name)
        ks, ps = [], []
        for yuz in _KUP_YUZ:
            i0 = len(ks)
            ks += [(a - 0.5, b - 0.5, c - 0.5) for a, b, c in yuz]
            ps.append((i0, i0 + 1, i0 + 2, i0 + 3))
        me.from_pydata(ks, [], ps)
        me.uv_layers.new().data.foreach_set("uv", [0, 0, 1, 0, 1, 1, 0, 1] * 6)
        me.materials.append(malz)
        _KUP_ME[malz.name] = me
    ob = bpy.data.objects.new(ad, me)
    ob.location = konum
    ob.scale = (boy, boy, boy) if not isinstance(boy, tuple) else boy
    bpy.context.scene.collection.objects.link(ob)
    return ob


def _isik_malz(bpy, ad, renk, guc):
    m = bpy.data.materials.new(ad)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*renk, 1)
    b.inputs["Emission Color"].default_value = (*renk, 1)
    b.inputs["Emission Strength"].default_value = guc
    return m


# Kan (kullanicinin B secimi, v7.99.10, Mojang kilavuzu "violence / mature
# content" maddesi): kan kalir ama AZ ve KUCUK -- 18 damladan her 3'unden
# biri, %60 boy, daha koyu. Yerdeki lekeler DEGISMEDI (yerleri ayni rnd
# dizisinden geliyor): boylece ucus disindaki kareler eski kodla cizilmis
# karelerle bire bir ayni kalir (cizim surerken degisti).
KAN_GORUNEN = 3
KAN_OLCEK = 0.6
KAN_RENK = (0.20, 0.0, 0.0, 1)


def _parca(bpy, nokta, boy, malz, f0, f1, son_nokta, ara=None, kalici=False):
    """f0'da `nokta`da belirip f1'de `son_nokta`da sonen kucuk kup.
    ara: [(kare, nokta)] -- yay (yercekimi) icin ara anahtarlar.
    kalici: f1'den sonra yerinde kalir (yere dusen toprak); degilse KAYBOLUR
    (v7.99.10 onizlemesi: sonmeyen kivilcimlar sahnede birikip goruntuyu
    beyaz kuplerle kapatiyordu)."""
    ob = _kup_nesne(bpy, malz, boy, nokta)
    ob.scale = (0, 0, 0)
    ob.keyframe_insert("scale", frame=max(0, f0 - 1))
    ob.scale = (boy, boy, boy)
    ob.keyframe_insert("scale", frame=f0)
    ob.keyframe_insert("location", frame=f0)
    for fk, nk in (ara or []):
        ob.location = nk
        ob.keyframe_insert("location", frame=fk)
    ob.location = son_nokta
    ob.keyframe_insert("location", frame=f1)
    if not kalici:
        ob.keyframe_insert("scale", frame=f1)
        ob.scale = (0, 0, 0)
        ob.keyframe_insert("scale", frame=f1 + 1)
    return ob


def toz_kur(bpy, e, kare, fps):
    """Creeper patlamasinin toz bulutu (gedik.toz_ayari, filmin kurali): kure
    hacim, yogunlugu kuresel egim + 4B gurultu (ruh bulutunun yontemi);
    buyur, ruzgarla kayar, yukselir, TOZ_SURE icinde soner."""
    toz = GD.toz_ayari(e["nokta"], e["t"], float(e.get("guc", 1.0)), e.get("tohum", 1), e.get("ruzgar", (0, 0)))
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1.0)
    ob = bpy.context.object
    ob.name = "toz_%s" % e.get("kim", "")
    m = bpy.data.materials.new("toz_%s" % e.get("kim", ""))
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != "OUTPUT_MATERIAL":
            nt.nodes.remove(n)
    cikis = [n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"][0]
    hv = nt.nodes.new("ShaderNodeVolumePrincipled")
    hv.inputs["Color"].default_value = tuple(toz["renk"]) + (1,)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    gur = nt.nodes.new("ShaderNodeTexNoise")
    gur.noise_dimensions = "4D"
    gur.inputs["Scale"].default_value = 1.8
    gur.inputs["Detail"].default_value = 4.0
    gur.inputs["W"].default_value = float(toz["tohum"])
    egim = nt.nodes.new("ShaderNodeTexGradient")
    egim.gradient_type = "SPHERICAL"
    kay = nt.nodes.new("ShaderNodeMath")
    kay.operation = "MULTIPLY_ADD"
    kay.inputs[1].default_value = 0.8
    kay.inputs[2].default_value = -0.4
    top = nt.nodes.new("ShaderNodeMath")
    top.operation = "ADD"
    aralik = nt.nodes.new("ShaderNodeMapRange")
    aralik.inputs["From Min"].default_value = 0.1
    aralik.inputs["From Max"].default_value = 0.55
    yog = nt.nodes.new("ShaderNodeMath")
    yog.operation = "MULTIPLY"
    nt.links.new(tc.outputs["Object"], gur.inputs["Vector"])
    nt.links.new(tc.outputs["Object"], egim.inputs["Vector"])
    nt.links.new(gur.outputs["Fac"], kay.inputs[0])
    nt.links.new(kay.outputs["Value"], top.inputs[0])
    nt.links.new(egim.outputs["Fac"], top.inputs[1])
    nt.links.new(top.outputs["Value"], aralik.inputs["Value"])
    nt.links.new(aralik.outputs["Result"], yog.inputs[0])
    nt.links.new(yog.outputs["Value"], hv.inputs["Density"])
    nt.links.new(hv.outputs["Volume"], cikis.inputs["Volume"])
    ob.data.materials.append(m)
    gorulen = set()
    t = toz["t0"] - 1.0 / fps
    while t <= toz["t1"] + 1.0 / fps:
        fk = kare(t)
        if fk not in gorulen:
            gorulen.add(fk)
            konum, boy, d = GD.toz_anlik(toz, t)
            ob.location = konum
            ob.scale = (max(boy, 1e-3) / 2.0,) * 3
            ob.keyframe_insert("location", frame=fk)
            ob.keyframe_insert("scale", frame=fk)
            yog.inputs[1].default_value = d
            yog.inputs[1].keyframe_insert("default_value", frame=fk)
            gur.inputs["W"].default_value = float(toz["tohum"]) + 0.35 * (t - toz["t0"])
            gur.inputs["W"].keyframe_insert("default_value", frame=fk)
        t += 1.0 / fps
    return ob


def puf_atlasi(bpy):
    """generic_7 .. generic_0 (poof.json sirasi) yan yana 64 x 8 atlas, bellekte.
    Dokular MCprep'in (Mojang): cizim aninda okunur, depoya girmez."""
    if "puf_atlas" in bpy.data.images:
        return bpy.data.images["puf_atlas"]
    klasor = os.path.join(os.path.dirname(MCPREP_DOKU), "particle")
    at = bpy.data.images.new("puf_atlas", width=8 * OL.PUF_KARE, height=8, alpha=True)
    px = [0.0] * (8 * OL.PUF_KARE * 8 * 4)
    for kare in range(OL.PUF_KARE):
        im = bpy.data.images.load(os.path.join(klasor, "generic_%d.png" % (OL.PUF_KARE - 1 - kare)))
        kp = list(im.pixels)
        for y in range(8):
            for x in range(8):
                for c in range(4):
                    px[((y * 8 * OL.PUF_KARE) + kare * 8 + x) * 4 + c] = kp[(y * 8 + x) * 4 + c]
        bpy.data.images.remove(im)
    at.pixels = px
    at.pack()
    return at


def puf_kur(bpy, efektler, harita, kam):
    """Olen yaratigin puf parcaciklari (olum.puf): oyunun 20 parcacigi, her biri
    kameraya donuk kare (Minecraft'ta da kamera yonunde), boyu kenar, rengi gri,
    kare kare generic_7 -> generic_0. Atlastaki kare nesne renginin R'sinde
    (kare / 8), gri G'de: tek malzeme. Konum ve kare hikaye zamaninda."""
    pufler = [e for e in efektler if e["tur"] == "puf"]
    if not pufler:
        return
    at = puf_atlasi(bpy)
    m = bpy.data.materials.new("puf")
    m.use_nodes = True
    nt = m.node_tree
    for nd in list(nt.nodes):
        if nd.type != "OUTPUT_MATERIAL":
            nt.nodes.remove(nd)
    cikis = [nd for nd in nt.nodes if nd.type == "OUTPUT_MATERIAL"][0]
    uv = nt.nodes.new("ShaderNodeTexCoord")
    oi = nt.nodes.new("ShaderNodeObjectInfo")
    ay = nt.nodes.new("ShaderNodeSeparateXYZ")
    ar = nt.nodes.new("ShaderNodeSeparateColor")
    topla = nt.nodes.new("ShaderNodeMath")
    topla.operation = "ADD"
    bol = nt.nodes.new("ShaderNodeMath")
    bol.operation = "DIVIDE"
    bol.inputs[1].default_value = float(OL.PUF_KARE)
    taban = nt.nodes.new("ShaderNodeMath")
    taban.operation = "MULTIPLY"
    taban.inputs[1].default_value = float(OL.PUF_KARE)
    bir = nt.nodes.new("ShaderNodeCombineXYZ")
    tx = nt.nodes.new("ShaderNodeTexImage")
    tx.image = at
    tx.interpolation = "Closest"
    tx.extension = "CLIP"
    carp = nt.nodes.new("ShaderNodeMix")
    carp.data_type = "RGBA"
    carp.blend_type = "MULTIPLY"
    cs = {x.identifier: x for x in carp.inputs}
    cs["Factor_Float"].default_value = 1.0
    # oyunda parcacik yonlu golgelenmez (yalniz isik seviyesi): kameraya donuk
    # kare isigi arkadan alinca kararmasin diye yayinik + gecirgen yari yariya
    dif = nt.nodes.new("ShaderNodeBsdfDiffuse")
    gec = nt.nodes.new("ShaderNodeBsdfTranslucent")
    ikisi = nt.nodes.new("ShaderNodeMixShader")
    ikisi.inputs["Fac"].default_value = 0.5
    sef = nt.nodes.new("ShaderNodeBsdfTransparent")
    kar = nt.nodes.new("ShaderNodeMixShader")
    # u = (uv.x + kare) / 8; kare = R * 8 (R anahtarli: kare / 8 + 1/16)
    nt.links.new(uv.outputs["UV"], ay.inputs["Vector"])
    nt.links.new(oi.outputs["Color"], ar.inputs["Color"])
    nt.links.new(ar.outputs["Red"], taban.inputs[0])
    flo = nt.nodes.new("ShaderNodeMath")
    flo.operation = "FLOOR"
    nt.links.new(taban.outputs["Value"], flo.inputs[0])
    nt.links.new(ay.outputs["X"], topla.inputs[0])
    nt.links.new(flo.outputs["Value"], topla.inputs[1])
    nt.links.new(topla.outputs["Value"], bol.inputs[0])
    nt.links.new(bol.outputs["Value"], bir.inputs["X"])
    nt.links.new(ay.outputs["Y"], bir.inputs["Y"])
    nt.links.new(bir.outputs["Vector"], tx.inputs["Vector"])
    gri = nt.nodes.new("ShaderNodeCombineColor")
    nt.links.new(ar.outputs["Green"], gri.inputs["Red"])
    nt.links.new(ar.outputs["Green"], gri.inputs["Green"])
    nt.links.new(ar.outputs["Green"], gri.inputs["Blue"])
    nt.links.new(tx.outputs["Color"], cs["A_Color"])
    nt.links.new(gri.outputs["Color"], cs["B_Color"])
    renk_ = [x for x in carp.outputs if x.identifier == "Result_Color"][0]
    nt.links.new(renk_, dif.inputs["Color"])
    nt.links.new(renk_, gec.inputs["Color"])
    nt.links.new(dif.outputs["BSDF"], ikisi.inputs[1])
    nt.links.new(gec.outputs["BSDF"], ikisi.inputs[2])
    nt.links.new(tx.outputs["Alpha"], kar.inputs["Fac"])
    nt.links.new(sef.outputs["BSDF"], kar.inputs[1])
    nt.links.new(ikisi.outputs["Shader"], kar.inputs[2])
    nt.links.new(kar.outputs["Shader"], cikis.inputs["Surface"])
    me = bpy.data.meshes.new("puf_kare")
    me.from_pydata([(-0.5, -0.5, 0), (0.5, -0.5, 0), (0.5, 0.5, 0), (-0.5, 0.5, 0)], [], [(0, 1, 2, 3)])
    lay = me.uv_layers.new()
    for j, (u_, v_) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))):
        lay.data[j].uv = (u_, v_)
    me.materials.append(m)
    for e in pufler:
        for j, p in enumerate(OL.puf(e["nokta"], e["en"], e["boy"], "%s:%s" % (e.get("kim", ""), e["t"]))):
            iz = OL.puf_izi(p)
            ob = bpy.data.objects.new("puf_%s_%d" % (e.get("kim", ""), j), me)
            bpy.context.scene.collection.objects.link(ob)
            ob.scale = (p["kenar"],) * 3
            ob.visible_shadow = False                     # oyunda parcacigin golgesi yok
            dk = ob.constraints.new("COPY_ROTATION")      # kamera yonunde (LOOKAT_XYZ degil)
            dk.target = kam
            ob.hide_render = True
            ob.keyframe_insert("hide_render", frame=0)
            onceki = None
            for f, t in enumerate(harita):
                an = OL.puf_anlik(p, iz, e["t"], t)
                if an is None:
                    if onceki is not None:
                        ob.hide_render = True
                        ob.keyframe_insert("hide_render", frame=f + 1)
                        break
                    continue
                yer, kare = an
                if onceki is None:
                    ob.hide_render = False
                    ob.keyframe_insert("hide_render", frame=f + 1)
                ob.location = yer
                ob.keyframe_insert("location", frame=f + 1)
                # her karede: anahtarlar arasi dogrusal karisim kareyi erken degistirirdi
                ob.color = ((kare + 0.5) / OL.PUF_KARE, p["gri"], 0.0, 1.0)
                ob.keyframe_insert("color", frame=f + 1)
                onceki = kare


def kirilma_kur(bpy, efektler, harita, kam):
    """Kirilan bloklarin oyun parcaciklari (kirilma.py, "blok_kir"): her biri
    kameraya donuk kare (puf gibi), blogun parcacik dokusunun rastgele bir
    ceyregi, rengi dokunun 0,6'si; yere iner, omru bitince kaybolur. Konum
    hikaye zamaninda. Doku MCprep'ten (blok_kur.taban_doku); yoksa HATA."""
    kirlar = [e for e in efektler if e["tur"] == "blok_kir"]
    if not kirlar:
        return
    import blok_kur
    var = {os.path.splitext(f)[0] for f in os.listdir(MCPREP_DOKU) if f.endswith(".png")}
    malz = {}

    def malzeme(blok):
        ad = next((a for a in (blok_kur.taban_doku(blok), blok, blok + "_side", blok + "_top") if a in var), None)
        if ad is None:
            raise ValueError("blok_kir: %s icin parcacik dokusu yok (%s)" % (blok, MCPREP_DOKU))
        if ad in malz:
            return malz[ad]
        m = bpy.data.materials.new("kirilma_" + ad)
        m.use_nodes = True
        nt = m.node_tree
        for nd in list(nt.nodes):
            if nd.type != "OUTPUT_MATERIAL":
                nt.nodes.remove(nd)
        cikis = [nd for nd in nt.nodes if nd.type == "OUTPUT_MATERIAL"][0]
        tx = nt.nodes.new("ShaderNodeTexImage")
        tx.image = bpy.data.images.load(os.path.join(MCPREP_DOKU, ad + ".png"))
        tx.interpolation = "Closest"
        tx.extension = "CLIP"
        carp = nt.nodes.new("ShaderNodeMix")
        carp.data_type = "RGBA"
        carp.blend_type = "MULTIPLY"
        cs = {x.identifier: x for x in carp.inputs}
        cs["Factor_Float"].default_value = 1.0
        cs["B_Color"].default_value = (KR.RENK, KR.RENK, KR.RENK, 1.0)
        nt.links.new(tx.outputs["Color"], cs["A_Color"])
        renk_ = [x for x in carp.outputs if x.identifier == "Result_Color"][0]
        # puf ile ayni: oyunda parcacik yonlu golgelenmez; yayinik + gecirgen
        dif = nt.nodes.new("ShaderNodeBsdfDiffuse")
        gec = nt.nodes.new("ShaderNodeBsdfTranslucent")
        ikisi = nt.nodes.new("ShaderNodeMixShader")
        ikisi.inputs["Fac"].default_value = 0.5
        sef = nt.nodes.new("ShaderNodeBsdfTransparent")
        kar = nt.nodes.new("ShaderNodeMixShader")
        nt.links.new(renk_, dif.inputs["Color"])
        nt.links.new(renk_, gec.inputs["Color"])
        nt.links.new(dif.outputs["BSDF"], ikisi.inputs[1])
        nt.links.new(gec.outputs["BSDF"], ikisi.inputs[2])
        nt.links.new(tx.outputs["Alpha"], kar.inputs["Fac"])
        nt.links.new(sef.outputs["BSDF"], kar.inputs[1])
        nt.links.new(ikisi.outputs["Shader"], kar.inputs[2])
        nt.links.new(kar.outputs["Shader"], cikis.inputs["Surface"])
        malz[ad] = m
        return m
    for n_e, e in enumerate(kirlar):
        m = malzeme(e["blok"])
        for j, pc in enumerate(e["parcaciklar"]):
            me = bpy.data.meshes.new("kirilma_kare")
            me.from_pydata([(-0.5, -0.5, 0), (0.5, -0.5, 0), (0.5, 0.5, 0), (-0.5, 0.5, 0)], [], [(0, 1, 2, 3)])
            # dokunun ceyregi: u uo/4..(uo+1)/4, v vo/4..(vo+1)/4 (oyunda v asagi)
            u0, u1 = pc["uo"] / 4.0, (pc["uo"] + 1.0) / 4.0
            v0, v1 = pc["vo"] / 4.0, (pc["vo"] + 1.0) / 4.0
            lay = me.uv_layers.new()
            for i_, (u_, v_) in enumerate(((u0, 1 - v1), (u1, 1 - v1), (u1, 1 - v0), (u0, 1 - v0))):
                lay.data[i_].uv = (u_, v_)
            me.materials.append(m)
            ob = bpy.data.objects.new("kirilma_%d_%d" % (n_e, j), me)
            bpy.context.scene.collection.objects.link(ob)
            ob.scale = (pc["kenar"],) * 3
            ob.visible_shadow = False                     # oyunda parcacigin golgesi yok
            dk = ob.constraints.new("COPY_ROTATION")      # kamera yonunde (puf gibi)
            dk.target = kam
            ob.hide_render = True
            ob.keyframe_insert("hide_render", frame=0)
            onceki = None
            for f, t in enumerate(harita):
                yer = KR.anlik(pc, pc["iz"], e["t"], t)
                if yer is None:
                    if onceki is not None:
                        ob.hide_render = True
                        ob.keyframe_insert("hide_render", frame=f + 1)
                        break
                    continue
                if onceki is None:
                    ob.hide_render = False
                    ob.keyframe_insert("hide_render", frame=f + 1)
                ob.location = yer
                ob.keyframe_insert("location", frame=f + 1)
                onceki = yer


def kivilcim_kur(bpy, efektler, fps, doku_malzemesi, harita=None, zemin=None, vurgu=None):
    """Temas efektleri. Zamanlar hikaye zamaninda; kareye `harita` cevirir.
      vurus: sari kivilcim (tirpan El-Harkos'tan sekiyor -- "silah islemiyor")
      savun: mavi kivilcim
      isik : isinlanma -- mor flas, kisa nokta isigi, disa sacilan parcalar
             (renk: Karanlik Tirpan'in mor isigi, SERI_SEZON1 varsayilani)
      kan  : ilk delen darbe -- vurus yonunde kisa sicrama, yercekimiyle
             yay cizen damlalar, yere dustugu yerde kalan koyu leke"""
    if not efektler:
        return
    kare = (lambda t: kare_bul(harita, t) + 1) if harita else (lambda t: int(t * fps) + 1)
    sari = _isik_malz(bpy, "kivilcim", (1.0, 0.85, 0.5), 12.0)
    mavi = _isik_malz(bpy, "kivilcim_mavi", (0.6, 0.8, 1.0), 12.0)
    buz_k = _isik_malz(bpy, "buz_kirigi", (0.55, 0.95, 1.0), 9.0)
    mor = _isik_malz(bpy, "isinlanma", (0.78, 0.49, 1.0), 25.0)
    kan_m = bpy.data.materials.new("kan")
    kan_m.use_nodes = True
    kb = kan_m.node_tree.nodes["Principled BSDF"]
    kb.inputs["Base Color"].default_value = KAN_RENK
    kb.inputs["Roughness"].default_value = 0.25
    leke_m = bpy.data.materials.new("kan_leke")
    leke_m.use_nodes = True
    leke_m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.18, 0.0, 0.0, 1)
    toprak_m = bpy.data.materials.new("toprak")
    toprak_m.use_nodes = True
    toprak_m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.12, 0.075, 0.04, 1)
    toprak_m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 1.0
    rnd = random.Random(11)
    for e in efektler:
        f0 = kare(e["t"])
        n = e.get("nokta")          # "parca" noktasiz: yolu "iz"de (dovus v2)
        if e["tur"] in ("vurus", "savun"):
            # darbe vurgusu (vurgu = {aktor: agirlik}): kivilcim agirlikla
            # buyur, agir vurusta temas noktasinda kisa sicak isik (REFERANS §71)
            ag = vurgu.get(e.get("kim"), "orta") if vurgu else None
            for _ in range(DARBE_KIVILCIM[ag] if ag else 10):
                yon = (rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(0, 1.2))
                _parca(bpy, n, 0.07, mavi if e["tur"] == "savun" else sari, f0, f0 + int(0.3 * fps),
                       tuple(n[i] + yon[i] * 0.6 for i in range(3)))
            if ag == "agir" and e["tur"] == "vurus":
                fl = bpy.data.objects.new("darbe_isik", bpy.data.lights.new("darbe_isik", "POINT"))
                fl.data.color = (1.0, 0.82, 0.55)
                fl.data.shadow_soft_size = 0.05
                fl.location = n
                bpy.context.scene.collection.objects.link(fl)
                for fk, g in darbe_isik_anahtarlari(f0):
                    fl.data.energy = g
                    fl.data.keyframe_insert("energy", frame=max(0, fk))
        elif e["tur"] == "buz_kirigi":
            # buz oku saplaninca ya da savusturulunca: camgobegi buz kiriklari
            for _ in range(int(e.get("sayi", 12))):
                yon = (rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-0.2, 1.0))
                _parca(bpy, n, rnd.uniform(0.04, 0.08), buz_k, f0, f0 + int(0.35 * fps),
                       tuple(n[i] + yon[i] * 0.55 for i in range(3)))
        elif e["tur"] == "isik":
            nl = bpy.data.objects.new("flas", bpy.data.lights.new("flas", "POINT"))
            nl.data.color = (0.78, 0.49, 1.0)
            nl.location = n
            bpy.context.scene.collection.objects.link(nl)
            for fk, g in ((f0 - 1, 0), (f0, 900), (f0 + int(0.12 * fps), 250), (f0 + int(0.35 * fps), 0)):
                nl.data.energy = g
                nl.data.keyframe_insert("energy", frame=max(0, fk))
            for _ in range(24):
                yon = (rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-0.6, 1.0))
                bas = tuple(n[i] + yon[i] * 0.15 for i in range(3))
                _parca(bpy, bas, rnd.uniform(0.05, 0.11), mor, f0, f0 + int(rnd.uniform(0.3, 0.55) * fps),
                       tuple(n[i] + yon[i] * rnd.uniform(0.8, 1.4) for i in range(3)))
        elif e["tur"] == "toprak":
            # cukurun acildigi an: disari ve yukari sacilan toprak parcalari.
            # "guc" (dovus v2): yere inen yumruk / kirilan parca -- daha az
            # ve daha yavas parca. Parcalar ARAZIYE iner (cukurun tabani
            # -0,35): eskiden hep z = 0'a iniyor, cukurda havada kaliyordu.
            # Rastgele dizi "guc"suz efektte eskisiyle ayni.
            guc = e.get("guc", 1.0)
            malz = doku_malzemesi(os.path.join(MCPREP_DOKU, "dirt.png")) if e.get("doku") else toprak_m
            for j in range(int(round(22 * min(1.0, 0.25 + guc)))):
                v = [rnd.uniform(-2.6, 2.6) * guc, rnd.uniform(-2.6, 2.6) * guc, rnd.uniform(1.5, 3.6) * (0.5 + guc / 2)]
                ara, yere = [], None
                for k in range(1, 50):
                    tt = k / fps
                    p = (n[0] + v[0] * tt, n[1] + v[1] * tt, n[2] + v[2] * tt - 4.9 * tt * tt)
                    yz = zemin(p[0], p[1], e["t"]) if zemin else 0.0
                    if p[2] <= yz + 0.03 and k > 2:
                        yere = (f0 + k, (p[0], p[1], yz + 0.03))
                        break
                    ara.append((f0 + k, p))
                if yere:
                    # yarisi yerde kalir (ezik zeminin cevresi), gerisi toz olup kaybolur
                    _parca(bpy, n, rnd.uniform(0.06, 0.13) * e.get("parca_boy", 1.0), malz, f0, yere[0], yere[1], ara[:-1],
                           kalici=j % 2 == 0)
        elif e["tur"] == "parca":
            # yerden kopan toprak parcasi: koptugu andan kirildigi ana kadar
            # izi kare kare (hikaye zamani -> kare), yuvarlanarak
            iz = e["iz"]
            ob = _kup_nesne(bpy, doku_malzemesi(os.path.join(MCPREP_DOKU, "dirt.png")), e["boy"], iz[0][1:4])
            ob.name = "parca_" + e["ad"]
            ob.scale = (0, 0, 0)
            ob.keyframe_insert("scale", frame=max(0, f0 - 1))
            ob.scale = (e["boy"],) * 3
            ob.keyframe_insert("scale", frame=f0)
            gorulen = set()
            for tt, x, y, z, don in iz:
                fk = kare(tt)
                if fk in gorulen:
                    continue
                gorulen.add(fk)
                ob.location = (x, y, z)
                ob.keyframe_insert("location", frame=fk)
                ob.rotation_euler = (math.radians(don * 0.4), math.radians(don * 0.25), math.radians(don))
                ob.keyframe_insert("rotation_euler", frame=fk)
            fk = kare(e["kir"])
            ob.keyframe_insert("scale", frame=fk)
            ob.scale = (0, 0, 0)
            ob.keyframe_insert("scale", frame=fk + 1)
        elif e["tur"] in ("isaret", "cam_kir", "patlama"):
            dovus_efekt_kur(bpy, e, kare, doku_malzemesi, zemin)
        elif e["tur"] == "toz":
            toz_kur(bpy, e, kare, fps)
        elif e["tur"] == "kan":
            yon = e.get("yon", [0, 1])
            for j in range(18):
                v = [yon[0] * rnd.uniform(1.0, 2.6) + rnd.uniform(-0.6, 0.6),
                     yon[1] * rnd.uniform(1.0, 2.6) + rnd.uniform(-0.6, 0.6),
                     rnd.uniform(0.4, 2.0)]
                ara, yere = [], None
                for k in range(1, 40):
                    tt = k / fps
                    p = (n[0] + v[0] * tt, n[1] + v[1] * tt, n[2] + v[2] * tt - 4.9 * tt * tt)
                    if p[2] <= 0.02:
                        yere = (f0 + k, (p[0], p[1], 0.01))
                        break
                    ara.append((f0 + k, p))
                if yere is None:
                    continue
                boy = rnd.uniform(0.04, 0.08)        # rnd dizisi AYNI kalir: lekelerin yeri buradan
                if j % KAN_GORUNEN == 0:
                    _parca(bpy, n, boy * KAN_OLCEK, kan_m, f0, yere[0], yere[1], ara[:-1])
                if j % 2 == 0:
                    # yerde kalan leke: duz kare, dusus aninda belirir
                    bl = rnd.uniform(0.06, 0.14)
                    lk = _kup_nesne(bpy, leke_m, (bl, bl, 0.004), yere[1])
                    lk.scale = (0, 0, 0)
                    lk.keyframe_insert("scale", frame=yere[0] - 1)
                    lk.scale = (bl, bl, 0.004)
                    lk.keyframe_insert("scale", frame=yere[0])


# ============================================================
# dovus efektleri (dovus_efekt.py hesaplar, burada Blender'a)
# ============================================================
YENI_EFEKT = ("isaret", "cam_kir", "patlama", "darbe_karesi")
ISARET_ISIMA = 2.0


def _iz_anahtarla(ob, iz, kare, boy=None, kalici=True):
    """iz: [(t, x, y, z, don)] ya da duman [(t, x, y, z, boy)]: kare kare anahtar.
    Ilk karede belirir; kalici degilse son karede kaybolur."""
    gorulen = set()
    f_ilk = kare(iz[0][0])
    ob.scale = (0, 0, 0)
    ob.keyframe_insert("scale", frame=max(0, f_ilk - 1))
    for t, x, y, z, d in iz:
        fk = kare(t)
        if fk in gorulen:
            continue
        gorulen.add(fk)
        ob.location = (x, y, z)
        ob.keyframe_insert("location", frame=fk)
        if boy is None:                       # duman: 5. alan boy
            ob.scale = (d, d, d)
        else:
            ob.scale = boy
            ob.rotation_euler = (math.radians(d * 0.6), math.radians(d * 0.35), ob.rotation_euler[2])
            ob.keyframe_insert("rotation_euler", frame=fk)
        ob.keyframe_insert("scale", frame=fk)
    if not kalici:
        ob.scale = (0, 0, 0)
        ob.keyframe_insert("scale", frame=max(gorulen) + 1)


def dovus_efekt_kur(bpy, e, kare, doku_malzemesi, zemin=None):
    """isaret / cam_kir / patlama (REFERANS_DOVUS_KOREOGRAFI §72, §74)."""
    sc = bpy.context.scene
    n = e["nokta"]
    t0 = e["t"]
    if e["tur"] == "isaret":
        renk = tuple(e.get("renk", [0.55, 0.8, 1.0]))
        sure = float(e.get("sure", DE.ISARET_SURE))
        # isima 2: renk doymadan kalir (20 ve 6da beyaza doyup acik gokte/siste
        # kayboluyordu, deneme karesi 2026-11-08)
        malz = _isik_malz(bpy, "isaret", renk, ISARET_ISIMA)
        boy = float(e.get("boyut", DE.ISARET_BOY))
        ob = _kup_nesne(bpy, malz, boy, n, "isaret")
        isik = bpy.data.objects.new("isaret_isik", bpy.data.lights.new("isaret_isik", "POINT"))
        isik.data.color = renk
        isik.data.shadow_soft_size = 0.1
        isik.location = n
        sc.collection.objects.link(isik)
        gorulen = set()
        for t, g in DE.isaret_ornekleri(t0, sure):
            fk = kare(t)
            if fk in gorulen and g == 0:
                continue
            gorulen.add(fk)
            ob.scale = (boy * g,) * 3
            ob.keyframe_insert("scale", frame=max(0, fk))
            isik.data.energy = DE.ISARET_ISIK * float(e.get("guc", 1.0)) * g
            isik.data.keyframe_insert("energy", frame=max(0, fk))
        if e.get("cizgi"):
            son = kare(t0 + sure + DE.ISARET_SON)
            for i, (x, y, tb, aci) in enumerate(DE.yer_cizgisi(n[:2], e["cizgi"], t0, sure)):
                zz = (zemin(x, y, tb) if zemin else 0.0) + 0.012
                p = _kup_nesne(bpy, malz, (DE.CIZGI_ARALIK * 0.85, 0.07, 0.012), (x, y, zz), "isaret_cizgi")
                p.rotation_euler = (0, 0, math.radians(aci))
                hedef = p.scale[:]
                p.scale = (0, 0, 0)
                p.keyframe_insert("scale", frame=max(0, kare(tb) - 1))
                p.scale = hedef
                p.keyframe_insert("scale", frame=kare(tb))
                p.keyframe_insert("scale", frame=son)
                p.scale = (0, 0, 0)
                p.keyframe_insert("scale", frame=son + 1)
    elif e["tur"] == "cam_kir":
        cam = bpy.data.materials.new("cam")
        cam.use_nodes = True
        b = cam.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = (0.78, 0.92, 0.96, 1)
        b.inputs["Roughness"].default_value = 0.05
        for ad_, v_ in (("Transmission Weight", 0.85), ("Alpha", 0.75)):
            if ad_ in b.inputs:
                b.inputs[ad_].default_value = v_
        gen, yuk = float(e.get("genislik", 1.0)), float(e.get("yukseklik", 1.0))
        normal = e.get("normal", [0.0, 1.0])
        if e.get("parcalar") is not None:
            parcalar = e["parcalar"]               # blok_kir (kirilma.py): kendi zeminine inen parcalar
        else:
            z0 = zemin(n[0], n[1], t0) if zemin else 0.0
            parcalar = DE.cam_parcalari(n, gen, yuk, normal, t0, e.get("tohum", 1), zemin_z=z0)
        f0 = kare(t0)
        if e.get("butun", True):
            lv = _kup_nesne(bpy, cam, (gen, DE.CAM_KALINLIK, yuk), n, "cam_levha")
            lv.rotation_euler = (0, 0, math.radians(parcalar[0]["aci"]))
            lv.keyframe_insert("scale", frame=max(0, f0 - 1))
            lv.scale = (0, 0, 0)
            lv.keyframe_insert("scale", frame=f0)
        for p_ in parcalar:
            ob = _kup_nesne(bpy, cam, p_["boy"], p_["bas"], "cam_parca")
            ob.rotation_euler = (0, 0, math.radians(p_["aci"]))
            _iz_anahtarla(ob, p_["iz"], kare, boy=p_["boy"])
    elif e["tur"] == "patlama":
        guc = float(e.get("guc", 1.0))
        z0 = zemin(n[0], n[1], t0) if zemin else 0.0
        res = DE.patlama(n, t0, e.get("tohum", 1), guc, zemin_z=z0)
        fl = bpy.data.objects.new("patlama_isik", bpy.data.lights.new("patlama_isik", "POINT"))
        fl.data.color = (1.0, 0.85, 0.65)
        fl.data.shadow_soft_size = 0.4
        fl.location = (n[0], n[1], n[2] + 0.5)
        sc.collection.objects.link(fl)
        for t, w in res["isik"]:
            fl.data.energy = w
            fl.data.keyframe_insert("energy", frame=max(0, kare(t)))
        griler = {}
        for d in res["duman"]:
            g = round(d["gri"], 1)
            if g not in griler:
                m_ = bpy.data.materials.new("duman_%g" % g)
                m_.use_nodes = True
                bb = m_.node_tree.nodes["Principled BSDF"]
                bb.inputs["Base Color"].default_value = (g, g, g, 1)
                bb.inputs["Roughness"].default_value = 1.0
                bb.inputs["Emission Color"].default_value = (g, g, g, 1)
                bb.inputs["Emission Strength"].default_value = 0.35
                griler[g] = m_
            ob = _kup_nesne(bpy, griler[g], 0.0, d["iz"][0][1:4], "duman")
            _iz_anahtarla(ob, d["iz"], kare, boy=None, kalici=False)
        doku = os.path.join(MCPREP_DOKU, e.get("doku", "dirt.png"))
        malz = doku_malzemesi(doku)
        for p_ in res["parca"]:
            ob = _kup_nesne(bpy, malz, p_["boy"], p_["iz"][0][1:4], "patlama_parca")
            _iz_anahtarla(ob, p_["iz"], kare, boy=(p_["boy"],) * 3)


def kompozitor_kur(bpy, senaryo, harita, efektler):
    """Sis perdesi (senaryo "atmosfer", §54) ve darbe karesi (§64).
    Ikisi de yoksa hicbir sey yapmaz (eski senaryolar bire bir).
    Oda kotusunun kompozitoru varsa onun cikisina zincirlenir."""
    atm = DE.atmosfer_ayari(senaryo)
    fr = FR.ayar(senaryo)                     # atmosferle birlikte yazilmissa HATA verir
    if fr:
        atm = {"yogunluk": float(fr["sis"]["yogunluk"]), "renk": list(fr["sis"]["renk"]),
               "baslangic": float(fr["sis"]["baslangic"]), "derinlik": float(fr["sis"]["derinlik"]),
               "egri": "LINEAR"}
    dk = DE.darbe_kareleri(efektler, kare_bul, harita)
    if not atm and not dk:
        return None
    sc = bpy.context.scene
    vl = sc.view_layers[0]
    soket = lambda nl, kim: next(s_ for s_ in nl if s_.identifier == kim)
    ng = sc.compositing_node_group
    if ng is None:
        ng = bpy.data.node_groups.new("film_kompozitor", "CompositorNodeTree")
        ng.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
        rl = ng.nodes.new("CompositorNodeRLayers")
        rl.scene = sc
        rl.layer = vl.name
        cikis = ng.nodes.new("NodeGroupOutput")
        kaynak = rl.outputs["Image"]
    else:
        cikis = next(x for x in ng.nodes if x.bl_idname == "NodeGroupOutput")
        kaynak = cikis.inputs[0].links[0].from_socket
        rl = next(x for x in ng.nodes if x.bl_idname == "CompositorNodeRLayers" and x.layer == vl.name)
    if atm:
        vl.use_pass_mist = True
        ms = sc.world.mist_settings
        ms.start = float(atm["baslangic"])
        ms.depth = float(atm["derinlik"])
        ms.falloff = atm["egri"]
        carp = ng.nodes.new("ShaderNodeMath")
        carp.operation = "MULTIPLY"
        ng.links.new(rl.outputs["Mist"], carp.inputs[0])
        carp.inputs[1].default_value = float(atm["yogunluk"])
        if fr:
            # firtina koyulastikca sis de koyulasir (firtina.yogunluk, hikaye zamani)
            adim_ = max(1, len(harita) // 400)
            for f_ in list(range(0, len(harita), adim_)) + [len(harita) - 1]:
                carp.inputs[1].default_value = float(atm["yogunluk"]) * FR.yogunluk(fr, harita[f_])
                carp.inputs[1].keyframe_insert("default_value", frame=f_ + 1)
        mx = ng.nodes.new("ShaderNodeMix")
        mx.data_type = "RGBA"
        ng.links.new(carp.outputs[0], soket(mx.inputs, "Factor_Float"))
        ng.links.new(kaynak, soket(mx.inputs, "A_Color"))
        soket(mx.inputs, "B_Color").default_value = (*atm["renk"], 1.0)
        kaynak = soket(mx.outputs, "Result_Color")
    if dk:
        bw = ng.nodes.new("CompositorNodeRGBToBW")
        ng.links.new(kaynak, bw.inputs[0])
        mr = ng.nodes.new("ShaderNodeMapRange")
        mr.interpolation_type = "SMOOTHSTEP"
        mr.clamp = True
        ng.links.new(bw.outputs[0], soket(mr.inputs, "Value"))
        soket(mr.inputs, "From Min").default_value = 0.08
        soket(mr.inputs, "From Max").default_value = 0.22
        mx2 = ng.nodes.new("ShaderNodeMix")
        mx2.data_type = "RGBA"
        ng.links.new(kaynak, soket(mx2.inputs, "A_Color"))
        ng.links.new(soket(mr.outputs, "Result"), soket(mx2.inputs, "B_Color"))
        fak = soket(mx2.inputs, "Factor_Float")
        to_min, to_max = soket(mr.inputs, "To Min"), soket(mr.inputs, "To Max")
        anahtar = {1: (0.0, False)}
        for f_, ters in sorted(dk.items()):
            anahtar[f_] = (1.0, ters)
            if f_ + 1 not in dk:
                anahtar[f_ + 1] = (0.0, False)
        for f_, (v_, ters) in sorted(anahtar.items()):
            if f_ < 1:
                continue
            fak.default_value = v_
            fak.keyframe_insert("default_value", frame=f_)
            to_min.default_value, to_max.default_value = (1.0, 0.0) if ters else (0.0, 1.0)
            to_min.keyframe_insert("default_value", frame=f_)
            to_max.keyframe_insert("default_value", frame=f_)
        if ng.animation_data and ng.animation_data.action:
            for fc in egriler(ng):
                for kp in fc.keyframe_points:
                    kp.interpolation = "CONSTANT"
        kaynak = soket(mx2.outputs, "Result_Color")
    ng.links.new(kaynak, cikis.inputs[0])
    sc.compositing_node_group = ng
    sc.render.use_compositing = True
    sc.render.compositor_device = "CPU"        # bkz. kotu_karanlik_kur: bulutta EGL yok
    return ng


# ============================================================
# 5. ALTYAZI + VIDEO (Blender disinda da calisir)
# ============================================================
def secili_kareler(klasor, adim=1, toplam=None, bas=1):
    """Videoya girecek kareler: [(film_karesi_no, dosya)], 1'den adim adim.
    Kare ZAMANI dosya numarasindan gelir, sirasindan degil: 3'te bir
    cizilen onizlemede ya da yarim kalmis cizimde i/fps altyaziyi kaydirir.
    Eksik ya da bos (yer tutucu) kare varsa HATA -- yarim film birlestirilmez."""
    d = os.path.join(klasor, "kare")
    var = {int(f[:-4]): f for f in os.listdir(d) if f.endswith(".png") and f[:-4].isdigit()}
    son = toplam or max(var)
    istenen = list(range(bas, son + 1, adim))
    eksik = [n for n in istenen if n not in var or os.path.getsize(os.path.join(d, var[n])) == 0]
    if eksik:
        raise SystemExit("eksik/bos kare: %d tane (ilk %s)" % (len(eksik), eksik[:5]))
    return [(n, var[n]) for n in istenen]


def altyazi_satirlari(isim, metin, olc, genislik):
    """Altyazi satirlari [(isim, metin)]: sigmayan altyazi ortaya en yakin
    bosluktan iki satira bolunur (isim ilk satirda). olc(metin) -> piksel.
    Sigan altyazi tek satir kalir (1. bolumun altyazilari degismez)."""
    if olc(isim + metin) <= genislik or " " not in metin:
        return [(isim, metin)]
    orta = len(metin) / 2.0
    bosluk = [i for i, h in enumerate(metin) if h == " "]
    i = min(bosluk, key=lambda j: abs(j - orta))
    return [(isim, metin[:i]), ("", metin[i + 1:])]


def altyazi_bas(klasor, adim=1, aralik=None, ek=()):
    """aralik [a, b]: yalniz o film kareleri (parca: Part 1 / Part 2).
    Altyazi zamani FILM zamaninda kalir; video a karesinden baslar.
    ek: cizimden SONRA eklenen yazilar (film_birlestir.yazi_ekleri; ic ses,
    anlatici) -- cizimin yazilar.json'una eklenir, kareler degismez."""
    from PIL import Image, ImageDraw, ImageFont
    bilgi = json.load(open(os.path.join(klasor, "yazilar.json"), encoding="utf-8"))
    bilgi["yazilar"] = sorted(bilgi["yazilar"] + [dict(y) for y in ek], key=lambda y: y["t"])
    fps = bilgi["fps"]
    a, b = aralik or (1, bilgi.get("kare"))
    kareler = secili_kareler(klasor, adim, b, a)
    cikti = os.path.join(klasor, "altyazili")
    os.makedirs(cikti, exist_ok=True)
    for f in os.listdir(cikti):
        os.remove(os.path.join(cikti, f))
    # bir konusma altyazisi, sonraki konusma baslayinca biter: Part 1'de
    # askerin uzun cumlesinin suresi Omer'in "Tamam."ina tasiyordu, ikisi
    # ayni satira ust uste basildi (onizleme denetimi, v7.99.16)
    yazilar = bilgi["yazilar"]
    for y in yazilar:
        y["_son"] = y["t"] + y["sure"]
        if y["tur"] != "baslik":
            sonraki = [z["t"] for z in yazilar if z["tur"] != "baslik" and z["t"] > y["t"] + 1e-9]
            if sonraki:
                y["_son"] = min(y["_son"], min(sonraki))
    for i, (no, ad) in enumerate(kareler):
        t = (no - 1) / fps
        im = Image.open(os.path.join(klasor, "kare", ad)).convert("RGB")
        W, H = im.size
        d = ImageDraw.Draw(im, "RGBA")
        for y in yazilar:
            if not (y["t"] <= t < y["_son"]):
                continue
            yerel = t - y["t"]
            alfa = int(255 * min(1.0, yerel / 0.25, (y["_son"] - t) / 0.25))
            if y["tur"] == "baslik" and not BASLIK_SAHNEDE:
                continue                      # ayri kart: film_birlestir.baslik_karti
            if y["tur"] == "baslik":
                f = ImageFont.truetype(YAZI_TIPI, int(H * 0.12))
                g = d.textlength(y["metin"], font=f)
                d.text(((W - g) / 2 + 3, H * 0.38 + 3), y["metin"], font=f, fill=(0, 0, 0, alfa // 2))
                d.text(((W - g) / 2, H * 0.38), y["metin"], font=f, fill=(255, 255, 255, alfa))
                continue
            f = ImageFont.truetype(YAZI_TIPI, int(H * 0.045))
            isim = (y["isim"] + ": ") if y["tur"] == "soyle" and y.get("isim") else ""
            renk_m = (255, 255, 255, alfa) if y["tur"] == "soyle" else (220, 220, 220, alfa)
            satirlar = altyazi_satirlari(isim, y["metin"], lambda m: d.textlength(m, font=f), W * 0.9)
            pad = H * 0.012
            satir_h = H * 0.045 + pad * 1.6
            yy0 = H * 0.86 - (len(satirlar) - 1) * satir_h
            for k_, (isim_, metin_) in enumerate(satirlar):
                parcalar = ([(isim_, (255, 214, 90, alfa))] if isim_ else []) + [(metin_, renk_m)]
                toplam = sum(d.textlength(p, font=f) for p, _ in parcalar)
                x0 = (W - toplam) / 2
                yy = yy0 + k_ * satir_h
                d.rectangle([x0 - pad * 2, yy - pad, x0 + toplam + pad * 2, yy + H * 0.045 + pad * 1.6],
                            fill=(0, 0, 0, int(alfa * 0.55)))
                for p, renk in parcalar:
                    d.text((x0, yy), p, font=f, fill=renk)
                    x0 += d.textlength(p, font=f)
        im.save(os.path.join(cikti, "%04d.png" % (i + 1)))
    # BT.709 matris + etiket (ffmpeg varsayilani BT.601 ve etiketsiz: HD'de
    # yesiller koyu gorunuyordu, v7.99.12 uzun denetim). crf 8: bu bir ARA
    # dosya, son kodlama film_birlestir'de bir kez yapilir.
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "%g" % (fps / adim),
                    "-i", os.path.join(klasor, "altyazili", "%04d.png"),
                    "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "8",
                    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                    "-color_range", "tv", os.path.join(klasor, "film.mp4")], check=True)


if __name__ == "__main__":
    arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    klasor = os.path.abspath(arg[1])
    if "--yazi" in arg:                     # yalniz altyazi + video (Blender'siz)
        altyazi_bas(klasor)
    else:
        tek = None
        if "--kare" in arg:                 # --kare 323  ya da  --kare 323,771,1450
            tek = [int(x) for x in arg[arg.index("--kare") + 1].split(",")]
            tek = tek[0] if len(tek) == 1 else tek
        adim = int(arg[arg.index("--adim") + 1]) if "--adim" in arg else 1
        aralik = [int(x) for x in arg[arg.index("--aralik") + 1].split("-")] if "--aralik" in arg else None
        sen = B.oku(os.path.abspath(arg[0]))
        if "--ayar" in arg:                 # ornek: --ayar '{"ornek": 4, "cozunurluk": [640, 360]}'
            sen.update(json.loads(arg[arg.index("--ayar") + 1]))
        blender_filmi(sen, klasor, "--onizleme" in arg, tek, adim, aralik)
