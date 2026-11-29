/* ICE-MAN'IN ORDUSU -- arac/ordu.py                               2026-11-29

   Kullanici: "Herseyi onayliyorum ve devam et" -- 5. madde: ovadaki buyuk
   orduyu tek satirla kurmak (dizilim, bekleme, ilerleme). Blender gerekmez.

   1. ayar: bilinmeyen tur, yanlis sayi/asama, dar aralik, zombi olmayana
      'saldirgan', ust uste binen ilerleme, alana sigmayan sayi, adsiz grup,
      ufkun disi (400 blok), yazili aktorle ayni ad: HATA
   3b. ova (2026-11-29, kullanici: "orduyu azicik daha buyut, bayagi buyuk
      olsun"): bloklarin bittigi yerde zemin cizilen ufuk duzlemi (0,9);
      uyenin kat'i kendi zemini; film araci ovadaki aktoru dusurmuyor
   4b. yol: yuruyen uyenin yolu baska grubun uyelerine 1,1 bloktan fazla
      yaklasmiyor (buyuk ordu denemesinde one yuruyen zombiler creeper
      grubunun icine girmis, film araci onlari durdurmustu: 19 ani_kalkis)
   2. dizilim: istenen sayi, ayni tohum ayni ordu, uyeler arasi en az ara
      (gruplar arasi ve yazili aktorle de), alanin icinde, bakis yon +- bakis,
      asamalar listeden, adlar onden arkaya
   3. hanedan: her uye zeminde (kat) ve boyu bos; agac gozu atlaniyor; kat
      yazilmazsa ovanin seviyesi (1.0)
   4. ilerleme: grupta hiz ayni, on sira once kalkar, herkes t'nin sonunda
      varmis; yolda uyeler arasi ara daralmiyor; yuruyuste donme olayi yok
   5. film araci: zaman cizelgesinde uyeler var ve yuruyor, olaylar
      dovus_efekt.tum_olaylar'da, suru ordunun uyesini kullanabiliyor, adim
      sesi grubun kok N'ine bolunuyor, senaryo degismiyor
   6. mutasyon: yer denetimi, sira gecikmesi, gruplar arasi ara ve adim
      sesinin kok N'i bozulunca ilgili kontrol dusuyor */
import { execFileSync } from "node:child_process";

let hata = false;
const kontrol = (ad, gecti, detay = "") => {
  if (!gecti) hata = true;
  console.log("  " + (gecti ? "✓" : "✗") + " " + ad + (detay ? "  ::  " + detay : ""));
};
const KOK = new URL("..", import.meta.url).pathname;
const py = `
import json, sys, os, math, copy, types
sys.dont_write_bytecode = True
sys.path.insert(0, ${JSON.stringify(KOK + "arac")})
os.chdir(${JSON.stringify(KOK)})
import ordu as OR
import mekan as MK
out = {}

def hata_mi(sen):
    try:
        OR.uret(sen)
        return False
    except ValueError:
        return True

def grup(**k):
    g = {"ad": "oz", "tur": "zombi", "sayi": 12, "merkez": [0.0, 0.0], "en": 10.0, "derinlik": 6.0, "yon": 90.0}
    g.update(k)
    return g

def sen(*gruplar, **k):
    s = {"sure": 8.0, "aktorler": {}, "olaylar": [], "ordu": list(gruplar)}
    s.update(k)
    return s

# 1. ayar
out["hata"] = [hata_mi(sen(g)) for g in (
    grup(tur="golem"), grup(sayi=0), grup(sayi=True), grup(asama=4), grup(asama=[1, 0]),
    grup(aralik=1.5), grup(tur="iskelet", saldirgan=2.0),
    grup(ilerle=[{"t": [1.0, 4.0], "yol": 3.0}, {"t": [3.0, 6.0], "yol": 3.0}]),
    grup(sayi=40, en=4.0, derinlik=4.0), grup(ad=""),
    grup(ilerle=[{"t": [1.0, 1.4], "yol": 3.0}]))]
out["zeminsiz"] = hata_mi(sen(grup(merkez=[450.0, 0.0]), mekan="hanedan"))
s_ = sen(grup())
s_["aktorler"]["oz000"] = {"skin": "x.png", "konum": [40.0, 40.0]}
out["ayni_ad"] = hata_mi(s_)

# 2. dizilim (mekansiz)
def ara_ok(akt, uyeler, ek=()):
    pts = [(v["konum"], OR.EN_AZ_ARA[v["yaratik"]]) for v in uyeler] + list(ek)
    en = 9e9
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            d = math.dist(pts[i][0], pts[j][0]) - max(pts[i][1], pts[j][1])
            en = min(en, d)
    return en
g1 = grup(sayi=30, en=16.0, derinlik=8.0, asama=[1, 3], tohum=4)
g2 = grup(ad="oi", tur="iskelet", sayi=10, merkez=[0.0, 13.0], en=10.0, derinlik=4.0, tohum=5)   # kenari g1'e degiyor
s = sen(g1, g2)
s["aktorler"]["i"] = {"skin": "x.png", "konum": [-3.0, 0.0]}
u = OR.uret(s)
u2 = OR.uret(copy.deepcopy(s))
s3 = copy.deepcopy(s); s3["ordu"][0]["tohum"] = 9
u3 = OR.uret(s3)
uy = [v for k, v in u["aktorler"].items()]
oz = [(k, v) for k, v in u["aktorler"].items() if k.startswith("oz")]
on, sg = OR.on_yon(90.0), OR.sag_yon(90.0)
alan = all(abs(v["konum"][0] * sg[0] + v["konum"][1] * sg[1]) <= 8.0 + 0.45 + 1e-6 and
           abs(v["konum"][0] * on[0] + v["konum"][1] * on[1]) <= 4.0 + 0.45 + 1e-6 for _, v in oz)
v_on = [v["konum"][0] * on[0] + v["konum"][1] * on[1] for _, v in sorted(oz)]
out["dizilim"] = {"sayi": [len(oz), sum(1 for k in u["aktorler"] if k.startswith("oi"))],
                  "ayni": u == u2, "farkli": u["aktorler"] != u3["aktorler"],
                  "ara": round(ara_ok(None, uy, [([-3.0, 0.0], OR.INSAN_ARA)]), 4),
                  "alan": alan,
                  "bakis": all(abs(v["bak"] - 90.0) <= 12.0 + 1e-6 for _, v in oz),
                  "asama": sorted({v["asama"] for _, v in oz}),
                  "onden_arkaya": all(v_on[i] >= v_on[i + 1] - 2 * 0.45 - 1e-6 for i in range(len(v_on) - 1)),
                  "yazili_ayni": list(s["aktorler"]) == ["i"],
                  "isaret": all(v["_ordu"] == {"grup": "oz", "sayi": 30} for _, v in oz)}

# 3. hanedan: birch_log (100.5, 0.5) dogu ovasinda
M = MK.yukle({"mekan": "hanedan"})
def kutukte(v):
    x, y = v["konum"]
    for dx in (-0.3, 0.3):
        for dy in (-0.3, 0.3):
            q = M.harita.get((math.floor(x + dx), 1, math.floor(-(y + dy))))
            if q and q["t"].endswith("_log"):
                return True
    return False
def zeminde(v):
    return abs(M.zemin(v["konum"][0], v["konum"][1], v["kat"], 0.3) - v["kat"]) < 1e-6 and not any(
        M.kati_mi((v["konum"][0], v["konum"][1], v["kat"] + h), saydam_gecer=False) for h in (0.3, 1.0, 1.85))
gh = grup(sayi=18, merkez=[100.0, 0.0], en=8.0, derinlik=8.0, tohum=2)
uh = OR.uret(sen(gh, mekan="hanedan"))
out["hanedan"] = {"zeminde": all(zeminde(v) for v in uh["aktorler"].values()),
                  "kutukte": sum(kutukte(v) for v in uh["aktorler"].values()),
                  "kat": sorted({v["kat"] for v in uh["aktorler"].values()}),
                  "dolu_alan": hata_mi(sen(grup(sayi=25, merkez=[100.0, 0.0], en=8.0, derinlik=8.0), mekan="hanedan"))}

# 3b. ova: surun 66 blok disi, blok yok, ufuk duzlemi
uo = OR.uret(sen(grup(sayi=20, merkez=[150.0, 0.0], en=10.0, derinlik=6.0, tohum=7), mekan="hanedan"))
import blender_film as BF0
so = {"fps": 24, "sure": 0.6, "akici": True, "mekan": "hanedan",
      "aktorler": {"o": {"yaratik": "zombi", "konum": [150.0, 0.0], "kat": 0.9}}, "olaylar": [],
      "kamera": [{"t": 0.0, "aci": "elle", "kam": [140.0, 0.0, 3.0], "bak": [150.0, 0.0, 1.0], "lens": 30}]}
import bedrock_onizleme as B0
ako, _1, _2, _3 = BF0.zaman_cizelgesi(so, B0.oku(BF0.HAREKET)["setler"], {})
out["ova"] = {"kat": sorted({v["kat"] for v in uo["aktorler"].values()}),
              "zemin": BF0.zemin_yuksekligi(so, 150.0, 0.0, 0.0),
              "durdu": round(ako["o"].kayit[-1]["z"], 3)}

# 4b. yol: zombiler 4 blok bati, onlerinde duran creeper grubu
# gruplar yazildigi sirayla yerlesir: once duran creeperlar, sonra yuruyen zombiler.
# 9 x 4 = 36 goz; on iki sira (x 7, 9) yolda creeperlara degiyor, arka iki sira (18 goz) kaliyor
yz = grup(sayi=16, merkez=[10.0, 0.0], en=16.0, derinlik=6.0, tohum=8, ilerle=[{"t": [1.0, 7.0], "yol": 4.0}])
yc = grup(ad="oc", tur="creeper", sayi=20, merkez=[3.0, 0.0], en=16.0, derinlik=4.0, tohum=9)
def yol_ara(u_):
    a_ = u_["aktorler"]
    git_ = {o["aktor"]: o["git"] for o in u_["olaylar"] if "git" in o}
    en_ = 9e9
    for k, g in git_.items():
        for c, v in a_.items():
            if c.startswith("oc"):
                en_ = min(en_, OR._parca_uzakligi(a_[k]["konum"], g, v["konum"], v["konum"]))
    return round(en_, 4)
out["yol"] = yol_ara(OR.uret(sen(yc, yz)))

# 4. ilerleme
gi = grup(sayi=24, en=12.0, derinlik=8.0, tohum=3, ilerle=[{"t": [2.0, 7.0], "yol": 6.0}], bekle=30.0)
si = sen(gi)
ui = OR.uret(si)
git = {o["aktor"]: o for o in ui["olaylar"] if "git" in o}
akt = ui["aktorler"]
hizlar = sorted({o["adim"] for o in git.values()})
def sira(k):
    v = akt[k]["konum"]
    return round(-(v[0] * on[0] + v[1] * on[1]) / 2.0)        # arkaya dogru buyur (yaklasik sira)
siralar = {}
for k, o in git.items():
    siralar.setdefault(sira(k), []).append(o["t"])
sirali = sorted(siralar)
kalkis_sirasi = all(max(siralar[a]) < min(siralar[b]) for a, b in zip(sirali, sirali[1:]))
varis = max(o["t"] + 6.0 / o["adim"] for o in git.values())
def konum(k, t):
    o = git[k]; p0 = akt[k]["konum"]; p1 = o["git"]
    u_ = 0.0 if t <= o["t"] else min(1.0, (t - o["t"]) * o["adim"] / 6.0)
    return [p0[0] + (p1[0] - p0[0]) * u_, p0[1] + (p1[1] - p0[1]) * u_]
en_ara = 9e9
for i in range(0, 161):
    t = 1.5 + i * 0.04
    ks = list(git)
    for a in range(len(ks)):
        for b in range(a + 1, len(ks)):
            en_ara = min(en_ara, math.dist(konum(ks[a], t), konum(ks[b], t)))
yuruyuste_don = sum(1 for o in ui["olaylar"] if "bak" in o and any(
    g["aktor"] == o["aktor"] and g["t"] - 0.4 <= o["t"] <= 7.6 for g in git.values()))
out["ilerleme"] = {"hiz": hizlar, "kalkis_sirasi": kalkis_sirasi, "varis": round(varis, 3),
                   "en_ara": round(en_ara, 3), "yuruyuste_don": yuruyuste_don,
                   "bekleme": sum(1 for o in ui["olaylar"] if "bak" in o), "yol": [round(math.dist(akt[k]["konum"], o["git"]), 4) for k, o in list(git.items())[:3]]}

# 5. film araci
import blender_film as BF
import bedrock_onizleme as B
import dovus_efekt as DE
import film_ses as FS
sf = {"fps": 24, "sure": 3.0, "akici": True,
      "aktorler": {"b": {"skin": "Simsek_Kol_Kaynak/textures/entity/aktor/uzak_akraba.png", "konum": [-6.0, 0.0]}},
      "ordu": [grup(sayi=8, en=6.0, derinlik=4.0, tohum=6, ilerle=[{"t": [0.5, 2.8], "yol": 2.0}])],
      "suru": {"hedef": "b", "uyeler": ["oz000", "oz001"], "t": [0.2, 2.8], "tohum": 1},
      "olaylar": [], "kamera": [{"t": 0.0, "aci": "genis", "a": "b", "b": "oz000"}]}
once = json.dumps(sf, sort_keys=True)
setler = B.oku(BF.HAREKET)["setler"]
anims = {}
anims.update(B.oku(BF.ANIM_WOM)["animations"]); anims.update(B.oku(BF.ANIM_AKTOR)["animations"])
suru_olay = DE.suru_olaylari(sf)
sf_ = copy.deepcopy(sf); sf_.pop("suru")          # yaratigin dovus seti yok: suru 'vur' yaptiramaz (eski sinir)
ak, _e, _y, _s = BF.zaman_cizelgesi(sf_, setler, anims)
out["film"] = {"aktor": sorted(ak), "yaratik": sorted({(a.yaratik or {}).get("tur") for k, a in ak.items() if k != "b"}),
               "yurudu": round(max(math.dist((ak[k].kayit[0]["x"], ak[k].kayit[0]["y"]), (ak[k].kayit[-1]["x"], ak[k].kayit[-1]["y"]))
                                   for k in ak if k.startswith("oz0")), 2),
               "olay": sum(1 for o in DE.tum_olaylar(sf) if o.get("_ordu")),
               "suru": sum(1 for o in suru_olay if o["aktor"] in ("oz000", "oz001")),
               "ses": [round(OR.adim_sesi(ak["oz000"].v), 4), OR.adim_sesi(ak["b"].v)],
               "ses_film": "F.OR.adim_sesi(a.v)" in open("arac/film_ses.py", encoding="utf-8").read(),
               "senaryo_ayni": json.dumps(sf, sort_keys=True) == once}

# 6. mutasyon
mut = {}
def kaynaktan(eski, yeni):
    k = open("arac/ordu.py", encoding="utf-8").read()
    assert k.count(eski) == 1, eski
    m = types.ModuleType("ordu_mut")
    m.__file__ = os.path.abspath("arac/ordu.py")
    exec(compile(k.replace(eski, yeni), "ordu_mut", "exec"), m.__dict__)
    return m
m = kaynaktan("                if M.kati_mi((x + dx, y + dy, z + h), saydam_gecer=False):\\n                    return None\\n",
              "                pass\\n")
try:
    um = m.uret(sen(grup(sayi=25, merkez=[100.0, 0.0], en=8.0, derinlik=8.0), mekan="hanedan"))
    mut["yer"] = sum(kutukte(v) for v in um["aktorler"].values())
except ValueError:
    mut["yer"] = -1
m = kaynaktan("SIRA_GECIKME = 0.2 ", "SIRA_GECIKME = -0.2 ")
um = m.uret(si)
gm = {o["aktor"]: o for o in um["olaylar"] if "git" in o}
sm = {}
for k, o in gm.items():
    sm.setdefault(sira(k), []).append(o["t"])
ss = sorted(sm)
mut["sira"] = all(max(sm[a]) < min(sm[b]) for a, b in zip(ss, ss[1:]))
m = kaynaktan("if g == ad else _parca_uzakligi((x, y), son_, p0, p1))\\n                   < max(ara, r)",
              "if g == ad else 99.0)\\n                   < max(ara, r)")
um = m.uret(sen(grup(sayi=12, en=6.0, derinlik=4.0, tohum=1), grup(ad="oi", tur="iskelet", sayi=12, en=6.0, derinlik=4.0, tohum=2)))
mut["ara"] = round(ara_ok(None, list(um["aktorler"].values())), 4)
m = kaynaktan("return taban / math.sqrt(o[\\"sayi\\"]) if o else taban", "return taban if o else taban")
mut["ses"] = m.adim_sesi({"_ordu": {"grup": "oz", "sayi": 64}})
m = kaynaktan("            if any((math.hypot(x - p0[0], y - p0[1]) if g == ad else _parca_uzakligi((x, y), son_, p0, p1))",
              "            if any((math.hypot(x - p0[0], y - p0[1]) if True else _parca_uzakligi((x, y), son_, p0, p1))")
mut["yol"] = yol_ara(m.uret(sen(yc, yz)))
eski_u = MK.Mekan.ufuk_yuksekligi
MK.Mekan.ufuk_yuksekligi = lambda self, x, y: None
OR._onbellek.clear()                       # 3b'nin sonucu onbellekte duruyor
try:
    mut["ova_zemin"] = BF0.zemin_yuksekligi(so, 150.0, 0.0, 0.0)
    mut["ova_ordu"] = hata_mi(sen(grup(sayi=20, merkez=[150.0, 0.0], en=10.0, derinlik=6.0, tohum=7), mekan="hanedan"))
finally:
    MK.Mekan.ufuk_yuksekligi = eski_u
    OR._onbellek.clear()
out["mut"] = mut
print(json.dumps(out))
`;
const r = JSON.parse(execFileSync("python3", ["-B", "-c", py], { encoding: "utf8", maxBuffer: 1 << 24 }));

console.log("1. ayar");
kontrol("bilinmeyen tur, yanlis sayi/asama, dar aralik, iskelete saldirgan, ust uste ilerleme, sigmayan sayi, adsiz grup, kisa ilerleme: HATA",
        r.hata.every(Boolean), JSON.stringify(r.hata));
kontrol("ufkun disinda (450 blok) uye: HATA", r.zeminsiz);
kontrol("yazili aktorle ayni ad: HATA", r.ayni_ad);

console.log("2. dizilim");
const d = r.dizilim;
kontrol("istenen sayi (30 zombi, 10 iskelet)", d.sayi[0] === 30 && d.sayi[1] === 10, JSON.stringify(d.sayi));
kontrol("ayni tohum ayni ordu, baska tohum baska dizilim", d.ayni && d.farkli);
kontrol("uyeler arasi en az ara korunuyor (gruplar arasi ve yazili aktorle)", d.ara >= -1e-9, String(d.ara));
kontrol("uyeler alanin icinde (en x derinlik + sapma)", d.alan);
kontrol("ilk bakis yon +- bakis, asamalar listeden", d.bakis && JSON.stringify(d.asama) === "[1,3]",
        JSON.stringify(d.asama));
kontrol("adlar onden arkaya", d.onden_arkaya);
kontrol("yazili aktorler degismedi, uyeler isaretli (_ordu)", d.yazili_ayni && d.isaret);

console.log("3. hanedan");
const h = r.hanedan;
kontrol("her uye zeminde ve boyu bos", h.zeminde);
kontrol("agac gozu atlaniyor: kutugun icinde uye yok", h.kutukte === 0, String(h.kutukte));
kontrol("kat yazilmazsa ovanin seviyesi (1.0)", JSON.stringify(h.kat) === "[1]", JSON.stringify(h.kat));
kontrol("agacli alana 25 goz sigmiyor: HATA", h.dolu_alan);

console.log("3b. ova");
kontrol("bloklarin bittigi yerde uyeler ufuk duzleminde (kat 0,9)", JSON.stringify(r.ova.kat) === "[0.9]",
        JSON.stringify(r.ova.kat));
kontrol("film aracinin zemini ovada 0,9, aktor dusmuyor", r.ova.zemin === 0.9 && r.ova.durdu === 0.9,
        JSON.stringify([r.ova.zemin, r.ova.durdu]));
console.log("4b. yol");
kontrol("yuruyen zombilerin yolu duran creeperlara >= 1,1 blok", r.yol >= 1.1 - 1e-6, String(r.yol));

console.log("4. ilerleme");
const i = r.ilerleme;
kontrol("grupta hiz ayni", i.hiz.length === 1, JSON.stringify(i.hiz));
kontrol("on sira once kalkiyor", i.kalkis_sirasi);
kontrol("herkes t'nin sonunda varmis (7.0)", i.varis <= 7.0 + 1e-6, String(i.varis));
kontrol("yolda uyeler arasi ara daralmiyor (>= 1,1)", i.en_ara >= 1.1 - 1e-6, String(i.en_ara));
kontrol("yuruyuste donme olayi yok, beklerken var", i.yuruyuste_don === 0 && i.bekleme > 0,
        JSON.stringify([i.yuruyuste_don, i.bekleme]));
kontrol("yol yon boyunca 6 blok", i.yol.every((v) => Math.abs(v - 6.0) < 1e-3), JSON.stringify(i.yol));

console.log("5. film araci");
const f = r.film;
kontrol("zaman cizelgesinde yazili aktor + 8 uye", f.aktor.length === 9 && f.aktor.includes("oz007"),
        JSON.stringify(f.aktor));
kontrol("uyeler yaratik (zombi) ve yuruyor", JSON.stringify(f.yaratik) === '["zombi"]' && f.yurudu > 1.5,
        JSON.stringify([f.yaratik, f.yurudu]));
kontrol("uretilen olaylar dovus_efekt.tum_olaylar'da", f.olay > 0, String(f.olay));
kontrol("suru ordunun uyelerini kullanabiliyor", f.suru > 0, String(f.suru));
kontrol("adim sesi grubun kok N'ine bolunuyor (8 uye: 0,5 / 2,83), yazili aktorde 0,5; film_ses kullaniyor",
        f.ses[0] === 0.1768 && f.ses[1] === 0.5 && f.ses_film, JSON.stringify(f.ses));
kontrol("senaryo degismiyor (uyeler senaryoya yazilmiyor)", f.senaryo_ayni);

console.log("6. mutasyon: test isiriyor");
kontrol("yer denetimi kalkinca agacli alana 25 goz siginiyor ve uye kutuge giriyor", r.mut.yer > 0, String(r.mut.yer));
kontrol("sira gecikmesi tersine donunce on sira once kalkmiyor", r.mut.sira === false, String(r.mut.sira));
kontrol("gruplar arasi ara denetimi kalkinca uyeler ic ice", r.mut.ara < 0, String(r.mut.ara));
kontrol("adim sesinde kok N kalkinca ses bolunmuyor", r.mut.ses === 0.5, String(r.mut.ses));
kontrol("yol denetimi kalkinca zombiler creeperlarin icinden geciyor", r.mut.yol < 1.1, String(r.mut.yol));
kontrol("ufuk zemini kalkinca ovadaki aktor dusuyor ve ordu HATA veriyor",
        r.mut.ova_zemin < -60 && r.mut.ova_ordu === true, JSON.stringify([r.mut.ova_zemin, r.mut.ova_ordu]));

console.log(hata ? "\n>>> SORUN VAR" : "\n>>> Ordu: tek satirla kuruluyor, zeminde ve aralikli, onden arkaya yuruyor, film araci uyeleri goruyor");
process.exit(hata ? 1 : 0);
