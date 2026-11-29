/* KAR ORTUSU -- arac/kar_ortusu.py + blok_kur + blender_film      2026-11-29

   Kullanici: "karlarin yagmasina ragmen yerlerin hala dumduz oldugunu fark
   ettin mi, bunu ayarlamamiz lazim". Kurallar Java 26.3 JAR'indan okundu
   (REFERANS_MOJANG_KILAVUZ.md "Kar ortusu"). Blender gerekmez.

   1. sabitler ve ayar: katman 2 px; buz/bariyer tutmaz, bal/ruh kumu/camur
      tutar; isik siniri 10; fener 15, duvar mesalesi 14; yalniz katman 1
   2. kurallar kucuk dunyada: cimen karlanir ve SNOWY olur; su, buz ve
      fener tutmaz; ust yarim basamak ve yaprak tutar; cicekli sutuna kar
      yok; fenerin 5 blok icinde kar yok, 6. blokta var; duvar isigi keser.
      FILMIN KURALI (kullanici: "Yollar, Catilar"): basamak, alt yarim
      basamak ve yol da karlanir, kar acik ust yuzlere oturur (basamakta
      alt basamak 0,5'te, ust basamak 1'de; yol 15/16; havada kar yok)
   3. hanedan: cimenin cogu karli; yollar ve cati basamaklari karli, su
      ustu karsiz; fener cevresi karsiz
   4. blok_kur: kar katmani 2 px kutu; karli cimenin yani grass_block_snow
   5. cizim: kar katmani altindaki blokla ayni gruba giriyor (patlamada o
      blok kalkinca kar da kalkiyor); yanlis ayar zaman cizelgesinde HATA
   6. mutasyon: isik siniri, tam yuz denetimi, carpismasiz sutun denetimi
      ve akiskan denetimi bozulunca ilgili kontrol dusuyor */
import { execFileSync } from "node:child_process";

let hata = false;
const kontrol = (ad, gecti, detay = "") => {
  if (!gecti) hata = true;
  console.log("  " + (gecti ? "✓" : "✗") + " " + ad + (detay ? "  ::  " + detay : ""));
};
const KOK = new URL("..", import.meta.url).pathname;
const py = `
import json, sys, os, copy, types
sys.dont_write_bytecode = True
sys.path.insert(0, ${JSON.stringify(KOK + "arac")})
os.chdir(${JSON.stringify(KOK)})
import kar_ortusu as KO
import blok_kur
out = {}

# 1. sabitler ve ayar
def hata_mi(f):
    try:
        f()
        return False
    except ValueError:
        return True
out["sabit"] = {"px": KO.KATMAN_PX, "destek": list(KO.DESTEKLEMEZ), "her": list(KO.HER_ZAMAN),
                "isik": KO.ISIK_SINIRI, "kaynak": KO.ISIK,
                "ayar": [KO.ayar({}), KO.ayar({"kar_ortusu": {"katman": 1}}), KO.ayar({"kar_ortusu": {}})],
                "ayar_hata": [hata_mi(lambda: KO.ayar({"kar_ortusu": {"katman": 2}})),
                              hata_mi(lambda: KO.ayar({"kar_ortusu": 1})),
                              hata_mi(lambda: KO.ayar({"kar_ortusu": {"katman": True}}))]}

# 2. kucuk dunya: tas zemin (y 0), ustunde bloklar (y 1)
def dunya(ek):
    h = {}
    for x in range(-12, 13):
        for z in range(-3, 4):
            h[(x, 0, z)] = {"p": [x, 0, z], "t": "stone"}
    for p, q in ek.items():
        h[p] = dict(q, p=list(p))
    return h
ek = {(-10, 1, 0): {"t": "grass_block"},
      (-9, 1, 0): {"t": "oak_stairs", "s": {"weirdo_direction": 0, "upside_down_bit": False}},
      (-8, 1, 0): {"t": "oak_slab", "s": {"top_slot_bit": False}},
      (-7, 1, 0): {"t": "oak_slab", "s": {"top_slot_bit": True}},
      (-6, 1, 0): {"t": "oak_leaves"},
      (-5, 1, 0): {"t": "dirt_path"},
      (-4, 1, 0): {"t": "water"},
      (-3, 1, 0): {"t": "ice"},
      (-2, 1, 0): {"t": "honey_block"},
      (-10, 1, 2): {"t": "grass_block"}, (-10, 2, 2): {"t": "poppy"}}
h = dunya(ek)
def kar_var(kar, p):
    return any(tuple(k["_alt"]) == p for k in kar)
kar, karli, bilgi = KO.ortu(h, 1)
def kutu(p):
    for k in kar:
        if tuple(k["_alt"]) == p:
            return blok_kur.kutular("snow_layer", k["s"])
    return None
out["film"] = {"basamak": kutu((-9, 1, 0)), "alt_yarim": kutu((-8, 1, 0)), "yol": kutu((-5, 1, 0)),
               "cimen": kutu((-10, 1, 0))}
out["kural"] = {k: kar_var(kar, p) for k, p in (("cimen", (-10, 1, 0)), ("basamak", (-9, 1, 0)), ("alt_yarim", (-8, 1, 0)),
                                                ("ust_yarim", (-7, 1, 0)), ("yaprak", (-6, 1, 0)), ("yol", (-5, 1, 0)),
                                                ("su", (-4, 1, 0)), ("buz", (-3, 1, 0)), ("bal", (-2, 1, 0)),
                                                ("cicekli", (-10, 1, 2)))}
out["karli"] = sorted(list(p) for p in karli)
out["katman"] = [k["s"]["height"] for k in kar[:1]] + [k["p"] for k in kar if tuple(k["_alt"]) == (-10, 1, 0)]
# fener (0, 1, 0) tas zeminde: isik (x, 1, 0) = 15 - |x|; kar (x, 0, 0) ustune -> goz (x, 1, 0)
hf = dunya({(0, 1, 0): {"t": "lantern"}})
karf, _, bf = KO.ortu(hf, 1)
out["fener"] = {x: kar_var(karf, (x, 0, 0)) for x in (3, 4, 5, 6, 7)}
# duvar: fenerin dogusunda (1..1, y 1..3, z -3..3) tas duvar -> doguda isik yok
hd = dunya({(0, 1, 0): {"t": "lantern"}, **{(1, y, z): {"t": "stone"} for y in (1, 2, 3) for z in range(-3, 4)}})
hd.update({(0, 2, 0): {"p": [0, 2, 0], "t": "stone"}})   # fenerin ustu kapali
kard, _, _ = KO.ortu(hd, 1)
out["duvar"] = {"bati_3": kar_var(kard, (-3, 0, 0)), "dogu_3": kar_var(kard, (3, 0, 0))}

# 3. hanedan
import mekan as MK
M = MK.yukle({"mekan": "hanedan"})
kh, karlih, bh = KO.ortu(M.harita, 1)
alt_t = {}
for k in kh:
    t = M.harita[tuple(k["_alt"])]["t"]
    alt_t[t] = alt_t.get(t, 0) + 1
cimen = sum(1 for q in M.harita.values() if q["t"] == "grass_block")
fener = [tuple(p) for p, q in M.harita.items() if q["t"] == "lantern"]
fener_yani = 0
kar_p = {tuple(k["p"]) for k in kh}
for (x, y, z) in fener[:40]:
    for dx in (-1, 1):
        if (x + dx, y, z) in kar_p:
            fener_yani += 1
out["hanedan"] = {"bilgi": bh, "cimen_orani": round(alt_t.get("grass_block", 0) / float(cimen), 3),
                  "yol_toplam": sum(1 for q in M.harita.values() if q["t"] == "dirt_path"),
                  "yol": alt_t.get("dirt_path", 0), "basamak": sum(v for t, v in alt_t.items() if t.endswith("_stairs")),
                  "su": alt_t.get("water", 0), "fener_yani": fener_yani, "karli": len(karlih)}

# 4. blok_kur
dk = blok_kur.Dokular({"grass_block_snow", "grass_block_side", "grass_block_top", "snow", "dirt"})
out["blok"] = {"sekil": blok_kur.sekil("snow_layer"), "kutu": blok_kur.kutular("snow_layer", {"height": 0}),
               "karli_yan": dk.yuz("grass_block", "yan", {"snowy": True})[0],
               "duz_yan": dk.yuz("grass_block", "yan", {})[0]}

# 5. cizim gruplari ve zaman cizelgesi
bl = [{"p": [-10, 1, 0], "t": "grass_block"}, {"p": [-5, 1, 0], "t": "dirt_path"}]
ekli = KO.cizime_ekle(bl, kar, karli)
out["cizim"] = {"say": len(ekli), "kar_ayni_listede": any(q["t"] == "snow_layer" and q["p"] == [-10, 2, 0] for q in ekli),
                "yol_kari": any(q["t"] == "snow_layer" and q["p"] == [-5, 2, 0] for q in ekli),
                "karli_kopya": [q.get("s", {}).get("snowy", False) for q in ekli if q["t"] == "grass_block"],
                "asil_degismedi": "snowy" not in bl[0].get("s", {})}
import blender_film as BF
import bedrock_onizleme as B
sen = {"fps": 24, "sure": 0.3, "aktorler": {"o": {"skin": "kaynak_doku/aktor/omer.png", "konum": [0, 0]}},
       "olaylar": [], "kar_ortusu": {"katman": 3}, "kamera": [{"t": 0.0, "aci": "genis", "a": "o", "b": "o"}]}
out["cizelge_hata"] = hata_mi(lambda: BF.zaman_cizelgesi(sen, B.oku(BF.HAREKET)["setler"], {}))
k_ = open("arac/blender_film.py", encoding="utf-8").read()
out["baglanti"] = ("kar=KO.ayar(senaryo)" in k_ and "KO.cizime_ekle(bl, kar_bl, karli)" in k_
                   and "KO.KAR_RENK if kar else" in k_)

# 6. mutasyon
mut = {}
eski = KO.ISIK_SINIRI
KO.ISIK_SINIRI = 99
try:
    mut["isik"] = kar_var(KO.ortu(hf, 1)[0], (3, 0, 0))
finally:
    KO.ISIK_SINIRI = eski
eski = KO.FILM_KARLANAN
KO.FILM_KARLANAN = ()
try:
    mut["film"] = kar_var(KO.ortu(h, 1)[0], (-9, 1, 0))
finally:
    KO.FILM_KARLANAN = eski
eski = KO.acik_ustler
KO.acik_ustler = lambda t, s: [(0.0, 0.0, 1.0, 1.0, 1.0)]
try:
    kk = KO.ortu(h, 1)[0]
    mut["havada"] = [b for k in kk if tuple(k["_alt"]) == (-9, 1, 0) for b in blok_kur.kutular("snow_layer", k["s"])]
finally:
    KO.acik_ustler = eski
eski = KO.CARPISMASIZ
KO.CARPISMASIZ = ()
try:
    kk = KO.ortu(h, 1)[0]
    mut["cicek"] = any(tuple(k["_alt"]) == (-10, 2, 2) for k in kk)
finally:
    KO.CARPISMASIZ = eski
k = open("arac/kar_ortusu.py", encoding="utf-8").read()
e = '    if blok_kur.sekil(t) == "su" or t in ("lava", "flowing_lava"):\\n        return False'
assert k.count(e) == 1
m = types.ModuleType("ko_mut")
m.__file__ = os.path.abspath("arac/kar_ortusu.py")
exec(compile(k.replace(e, "    pass"), "ko_mut", "exec"), m.__dict__)
mut["su"] = kar_var(m.ortu(h, 1)[0], (-4, 1, 0))
out["mut"] = mut
print(json.dumps(out))
`;
const r = JSON.parse(execFileSync("python3", ["-B", "-c", py], { encoding: "utf8", maxBuffer: 1 << 24 }));

console.log("1. sabitler ve ayar");
const s = r.sabit;
kontrol("katman 2 px; buz, sikistirilmis buz, bariyer tutmaz; bal, ruh kumu, camur tutar",
        s.px === 2 && JSON.stringify(s.destek) === '["ice","packed_ice","barrier"]' && JSON.stringify(s.her) === '["honey_block","soul_sand","mud"]',
        JSON.stringify([s.px, s.destek, s.her]));
kontrol("isik siniri 10; fener 15, duvar mesalesi 14", s.isik === 10 && s.kaynak.lantern === 15 && s.kaynak.wall_torch === 14,
        JSON.stringify([s.isik, s.kaynak]));
kontrol("ayar: yazilmazsa yok, katman 1 (varsayilan 1)", s.ayar[0] === null && s.ayar[1] === 1 && s.ayar[2] === 1, JSON.stringify(s.ayar));
kontrol("katman 2, sozluk olmayan ayar ve mantiksal katman HATA", s.ayar_hata.every(Boolean), JSON.stringify(s.ayar_hata));

console.log("2. kurallar");
const k = r.kural;
kontrol("cimen, ust yarim basamak, yaprak ve bal blogu kar tutar", k.cimen && k.ust_yarim && k.yaprak && k.bal, JSON.stringify(k));
kontrol("su ve buz tutmaz", !k.su && !k.buz);
kontrol("filmin kurali: basamak, alt yarim basamak ve yol da karli", k.basamak && k.alt_yarim && k.yol);
const f = r.film;
kontrol("basamakta kar acik ust yuzlerde: alt basamak 0,5'te, ust basamak 1'de (ustteki gozde -0,5 ve 0)",
        JSON.stringify(f.basamak) === "[[0,-0.5,0,0.5,-0.375,1],[0.5,0,0,1,0.125,1]]", JSON.stringify(f.basamak));
kontrol("alt yarim basamakta 0,5'te, yolda 15/16'da; cimende tam goz", JSON.stringify(f.alt_yarim) === "[[0,-0.5,0,1,-0.375,1]]" &&
        JSON.stringify(f.yol) === "[[0,-0.0625,0,1,0.0625,1]]" && JSON.stringify(f.cimen) === "[[0,0,0,1,0.125,1]]",
        JSON.stringify([f.alt_yarim, f.yol, f.cimen]));
kontrol("cicekli sutuna kar yok", !k.cicekli);
kontrol("karlanan cimen SNOWY, cicekli sutunun cimeni degil", JSON.stringify(r.karli) === "[[-10,1,0]]", JSON.stringify(r.karli));
kontrol("kar tek katman, blogun hemen ustunde", r.katman[0] === 0 && JSON.stringify(r.katman[1]) === "[-10,2,0]", JSON.stringify(r.katman));
kontrol("fenerin 5 blok icinde kar yok, 6. ve 7. blokta var (isik 15 - uzaklik < 10)",
        !r.fener[3] && !r.fener[4] && !r.fener[5] && r.fener[6] && r.fener[7], JSON.stringify(r.fener));
kontrol("opak duvar isigi kesiyor: duvarin otesinde kar, berisinde yok", r.duvar.dogu_3 && !r.duvar.bati_3, JSON.stringify(r.duvar));

console.log("3. hanedan");
const h = r.hanedan;
kontrol("cimenin cogu karli (>= %70)", h.cimen_orani >= 0.7, String(h.cimen_orani));
kontrol("yollar ve cati basamaklari karli (filmin kurali), su ustu karsiz", h.yol > 0.6 * h.yol_toplam && h.basamak > 1000 && h.su === 0,
        JSON.stringify([h.yol, h.yol_toplam, h.basamak, h.su]));
kontrol("fenerlerin hemen yaninda kar yok", h.fener_yani === 0, String(h.fener_yani));
kontrol("isikli, carpismasiz ve tutmayan sutunlar sayiliyor", h.bilgi.isikli > 0 && h.bilgi.carpismasiz > 0 && h.bilgi.tutmaz > 0,
        JSON.stringify(h.bilgi));

console.log("4. blok_kur");
const b = r.blok;
kontrol("kar katmani 2 px kutu", b.sekil === "kar" && JSON.stringify(b.kutu) === "[[0,0,0,1,0.125,1]]", JSON.stringify(b));
kontrol("karli cimenin yani grass_block_snow, karsizinki grass_block_side",
        b.karli_yan === "grass_block_snow" && b.duz_yan === "grass_block_side", JSON.stringify([b.karli_yan, b.duz_yan]));

console.log("5. cizim");
const c = r.cizim;
kontrol("kar katmani altindaki blokla ayni listeye giriyor (patlamada birlikte kalkar); yolun kari da",
        c.kar_ayni_listede && c.yol_kari && c.say === 4,
        JSON.stringify(c));
kontrol("cimen karli kopya, asil blok degismedi", JSON.stringify(c.karli_kopya) === "[true]" && c.asil_degismedi);
kontrol("yanlis ayar zaman cizelgesinde HATA (cizimden once)", r.cizelge_hata);
kontrol("film araci kar ortusunu mekan_kur'a veriyor, ova karin renginde", r.baglanti);

console.log("6. mutasyon: test isiriyor");
kontrol("isik siniri kalkinca fenerin dibinde kar", r.mut.isik === true, String(r.mut.isik));
kontrol("filmin kurali kalkinca basamakta kar yok (oyundaki gibi)", r.mut.film === false, String(r.mut.film));
kontrol("acik ust yuz hesabi kalkinca basamagin alt basamaginda kar havada (0'da, 0,5 yerine)",
        JSON.stringify(r.mut.havada) === "[[0,0,0,1,0.125,1]]", JSON.stringify(r.mut.havada));
kontrol("carpismasiz sutun denetimi kalkinca cicegin ustune kar", r.mut.cicek === true, String(r.mut.cicek));
kontrol("akiskan denetimi kalkinca suyun ustune kar", r.mut.su === true, String(r.mut.su));

console.log(hata ? "\n>>> SORUN VAR" : "\n>>> Kar ortusu: oyunun kar kurali + filmde catilar ve yollar; fener cevresi karsiz");
process.exit(hata ? 1 : 0);
