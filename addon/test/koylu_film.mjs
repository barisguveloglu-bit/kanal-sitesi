/* KOYLU FILMDE -- arac/koylu_film.py + mekan.py (kapi) + blender_film.py   2026-11-29

   Part 2 plani (kullanici onayli), 5. sahne: Pipos koyluleri kurtariyor
   ("Evlere girin!"). Kullanici (2026-11-29): "7. madde ve 8. madde hallet".
   Blender gerekmez.

   1. ayar: varsayilan plains/none/stone; bilinmeyen tip, meslek, seviye
      HATA; tip/meslek koylu olmayan yaratikta HATA
   2. model: Bedrock geometrisinin 66 yuzunun koseleri koylu.kutular'in
      (Java'dan okunan, hanedan onizlemesinde gorulmus model) koseleriyle
      ayni -- kollarin dinlenme donusu (-0,75) dahil, yani x donusunun
      isareti film aracinda dogru
   3. UV: film araci (bedrock_onizleme.kupler) her kubun dokusunu yerinde
      aynalar: Java modelinde her kubun ayna bayragi ters cevrilince 66/66
      ayni, oyunun kendisiyle 0/66. Bu sapma butun aktorlerde var
      (FILM_YETENEK_HARITASI "2. bolumden once acik"); koylu digerleriyle
      ayni kuralda
   4. yurume: VillagerModel.setupAnim -- tam hizda bacaklar +-40,1 derece,
      durunca 0; bas bakis yonunde
   5. doku: PNG okuyucu (paletli 4/8 bit, RGBA) Mojang'in 35 dokusunda
      Pillow ile piksel piksel ayni; birlesik doku 64 x 64
   6. kapi: "blok_kapi" iki yariyi birlikte acip kapatir; alt yari olmayan
      yer, ust yari ve yanlis "ac" HATA
   7. zaman cizelgesi: kat 1'de baslayan koylu acik kapidan eve girer,
      zemini yolda 0,94, esikte ve iceride 1,0 (cati degil)
   8. mutasyon: ayna takasi, kapinin ust yarisi ve bacak katsayisi bozulunca
      ilgili kontrol duser */
import { execFileSync } from "node:child_process";

let hata = false;
const kontrol = (ad, gecti, detay = "") => {
  if (!gecti) hata = true;
  console.log("  " + (gecti ? "✓" : "✗") + " " + ad + (detay ? "  ::  " + detay : ""));
};
const KOK = new URL("..", import.meta.url).pathname;
const py = `
import json, sys, os, math, types
sys.dont_write_bytecode = True
sys.path.insert(0, ${JSON.stringify(KOK + "arac")})
os.chdir(${JSON.stringify(KOK)})
import koylu, koylu_film as KY, mekan as MK, bedrock_onizleme as B, yaratik_film as YF
out = {}

def hata_mi(f):
    try:
        f()
        return None
    except ValueError as e_:
        return str(e_)

# 1. ayar
out["ayar"] = {"varsayilan": KY.ayar({}),
               "tip": hata_mi(lambda: KY.ayar({"tip": "mars"})),
               "meslek": hata_mi(lambda: KY.ayar({"meslek": "astronot"})),
               "seviye": hata_mi(lambda: KY.ayar({"seviye": "netherite"})),
               "baskasi": hata_mi(lambda: YF.yaratik_ayari({"yaratik": "zombi", "meslek": "farmer"})),
               "yaratik": YF.yaratik_ayari({"yaratik": "koylu", "meslek": "librarian"})["koylu"]}

# 2-3. model ve UV
def ciftler(koseler, uv):
    return frozenset((tuple(round(c, 4) + 0.0 for c in p), (round(u, 4), round(v, 4))) for p, (u, v) in zip(koseler, uv))
def koseler(k):
    return frozenset(tuple(round(c, 4) + 0.0 for c in p) for p in k)
def film(geo):
    return [([(-p[0] / 16.0, p[1] / 16.0, -p[2] / 16.0) for p in pts], uv) for pts, uv in B.kupler(B.Model(geo))]
def java(ters=False):
    eski = koylu.PARCALAR
    if ters:
        koylu.PARCALAR = [(a, e, p, x, [(k, b, uv, s, not ay) for (k, b, uv, s, ay) in kut]) for (a, e, p, x, kut) in eski]
    try:
        return [(k, uv) for _a, _y, k, uv in koylu.kutular()]
    finally:
        koylu.PARCALAR = eski
def olc(km):
    f = film(km.geo())
    j, jt = java(), java(True)
    return {"yuz": len(f), "kose": sum(1 for k, _ in f if koseler(k) in {koseler(x) for x, _ in j}),
            "ters": sum(1 for k, u in f if ciftler(k, u) in {ciftler(x, v) for x, v in jt}),
            "oyun": sum(1 for k, u in f if ciftler(k, u) in {ciftler(x, v) for x, v in j})}
out["model"] = olc(KY)

# 4. yurume
out["poz"] = {"tam": {k: [round(x, 2) for x in v] for k, v in KY.poz(0.0, 1.0, (20.0, -10.0)).items()},
              "dur": {k: [round(x, 2) for x in v] for k, v in KY.poz(3.0, 0.0).items()}}

# 5. doku
K = KY.doku_klasoru()
pil = None
try:
    from PIL import Image
    farkli, sayi = 0, 0
    for kok, _, fs in os.walk(K):
        for f_ in fs:
            if f_.endswith(".png"):
                p = os.path.join(kok, f_)
                w, h, sat = KY.png_oku(p)
                im = Image.open(p).convert("RGBA")
                sayi += 1
                for v in range(h):
                    for u in range(w):
                        a, b_ = sat[v][u], im.getpixel((u, v))
                        if a[3] != b_[3] or (a[3] > 0 and a[:3] != b_[:3]):
                            farkli += 1
    pil = [sayi, farkli]
except ImportError:
    pil = None
import tempfile
gecici = tempfile.mkdtemp()
yol = KY.doku({"tip": "plains", "meslek": "farmer", "seviye": "stone"}, gecici)
w, h, sat = KY.png_oku(yol)
out["doku"] = {"klasor": os.path.isdir(K), "pil": pil, "boyut": [w, h],
               "opak": sum(1 for r in sat for p in r if p[3] > 0)}

# 6. kapi
p = [-72, 1, -15]
sen = {"mekan": "hanedan", "olaylar": [{"t": 1.0, "blok_kapi": p, "ac": True}, {"t": 2.5, "blok_kapi": p, "ac": False}]}
Z = MK.yukle(sen)
def acik(Z_, q, t):
    b = Z_._blok(tuple(q), t)
    return None if b is None else bool(b.get("s", {}).get("open_bit", False))
out["kapi"] = {"alt": [acik(Z, p, t) for t in (0.5, 1.0, 2.0, 2.5, 3.0)],
               "ust": [acik(Z, (p[0], p[1] + 1, p[2]), t) for t in (0.5, 2.0, 3.0)],
               "grup": [(None if math.isinf(a) else a, None if math.isinf(b) else b, len(g))
                        for a, b, g in Z.cizim_gruplari()[1]],
               "kapi_degil": hata_mi(lambda: MK.yukle({"mekan": "hanedan", "olaylar": [{"t": 1, "blok_kapi": [-71, 0, -15], "ac": True}]})),
               "ust_yari": hata_mi(lambda: MK.yukle({"mekan": "hanedan", "olaylar": [{"t": 1, "blok_kapi": [-72, 2, -15], "ac": True}]})),
               "ac_yanlis": hata_mi(lambda: MK.yukle({"mekan": "hanedan", "olaylar": [{"t": 1, "blok_kapi": p, "ac": "evet"}]}))}

# 7. zaman cizelgesi
import blender_film as BF
setler = B.oku(BF.HAREKET)["setler"]
anims = {}
anims.update(B.oku(BF.ANIM_WOM)["animations"]); anims.update(B.oku(BF.ANIM_AKTOR)["animations"])
sen = {"fps": 20, "sure": 2.4, "akici": True, "mekan": "hanedan",
       "aktorler": {"k1": {"yaratik": "koylu", "meslek": "farmer", "konum": [-66.5, 14.5], "aci": 90, "kat": 1}},
       "olaylar": [{"t": 0.0, "aktor": "k1", "git": [-72.5, 14.5], "kos": True},
                   {"t": 0.6, "blok_kapi": [-72, 1, -15], "ac": True},
                   {"t": 2.2, "blok_kapi": [-72, 1, -15], "ac": False}],
       "kamera": [{"t": 0.0, "aci": "genis", "a": "k1", "b": "k1"}]}
akt, ef, _y, _s = BF.zaman_cizelgesi(sen, setler, dict(anims, **BF.film_pozlari(True)))
k = akt["k1"].kayit
# ayak izi (+-0,3) yolun ve esigin sinirini gecince zemin en yuksek blok (esik 1,0)
out["cizelge"] = {"yol": sorted({round(r["z"], 4) for r in k if r["x"] > -70.69}),
                  "esik": sorted({round(r["z"], 4) for r in k if -72.6 < r["x"] <= -71.0}),
                  "son_x": round(k[-1]["x"], 2), "ses": any("blok_kapi" in o for o in sen["olaylar"])}
src = open("arac/film_ses.py", encoding="utf-8").read()
out["ses"] = '"doorOpen_1.ogg" if o.get("ac") else "doorClose_1.ogg"' in src

# 8. mutasyon
def mutant(yol, ad, degisimler):
    s = open(yol, encoding="utf-8").read()
    for e_, y_ in degisimler:
        assert s.count(e_) == 1, e_
        s = s.replace(e_, y_)
    m = types.ModuleType(ad)
    m.__file__ = os.path.abspath(yol)
    exec(compile(s, ad, "exec"), m.__dict__)
    return m
mut = {}
m = mutant("arac/koylu_film.py", "k_ayna", [('        r["east"], r["west"] = r["west"], r["east"]\\n', "")])
mut["ayna"] = olc(m)["ters"]
m = mutant("arac/koylu_film.py", "k_bacak", [("math.cos(f) * 1.4 * hiz * 0.5", "math.cos(f) * 1.4 * hiz")])
mut["bacak"] = round(m.poz(0.0, 1.0)["right_leg"][0], 2)
mm = mutant("arac/mekan.py", "m_kapi", [("            for q_p, q in ((p, alt), (ust_p, ust)):\\n                self.kalkis[q_p] = degisim[0][0]",
                                         "            for q_p, q in ((p, alt),):\\n                self.kalkis[q_p] = degisim[0][0]")])
mm._onbellek.clear()
mm._hizli.clear()
Zm = mm.yukle(sen)
mut["ust"] = [acik(Zm, (-72, 2, -15), t) for t in (0.5, 1.0)]
out["mut"] = mut
print(json.dumps(out))
`;
const r = JSON.parse(execFileSync("python3", ["-B", "-c", py], { encoding: "utf8", maxBuffer: 1 << 26 }));

console.log("1. ayar");
const a = r.ayar;
kontrol("varsayilan plains, none, stone", JSON.stringify(a.varsayilan) === '{"tip":"plains","meslek":"none","seviye":"stone"}',
        JSON.stringify(a.varsayilan));
kontrol("bilinmeyen tip, meslek, seviye HATA; meslek zombide HATA",
        a.tip && a.meslek && a.seviye && a.baskasi && a.baskasi.includes("yalniz koylunun"), JSON.stringify(a));
kontrol("yaratik ayari koylunun ayarini tasiyor", a.yaratik.meslek === "librarian", JSON.stringify(a.yaratik));

console.log("2-3. model ve UV (koylu.kutular'a karsi)");
const m = r.model;
kontrol("66 yuzun koseleri Java modeliyle ayni (kollarin -0,75 dinlenme donusu dahil)", m.yuz === 66 && m.kose === 66,
        JSON.stringify(m));
kontrol("UV: her kubun ayna bayragi ters Java modeli 66/66; oyunun kendisi 0/66 (filmin bilinen yerinde aynasi)",
        m.ters === 66 && m.oyun === 0, JSON.stringify(m));

console.log("4. yurume (VillagerModel.setupAnim)");
const p = r.poz;
kontrol("tam hizda bacaklar +-40,1 derece; bas bakista (egim, yaw)",
        JSON.stringify(p.tam) === '{"head":[-10,20,0],"right_leg":[40.11,0,0],"left_leg":[-40.11,0,0]}', JSON.stringify(p.tam));
kontrol("durunca bacaklar 0", p.dur.right_leg[0] === 0 && p.dur.left_leg[0] === 0, JSON.stringify(p.dur));

console.log("5. doku");
const d = r.doku;
kontrol("koylu dokulari kurulu ($KOYLU_DOKU, arac_kur.sh)", d.klasor);
kontrol("PNG okuyucu 35 dokuda Pillow ile piksel piksel ayni", d.pil === null || (d.pil[0] === 35 && d.pil[1] === 0),
        JSON.stringify(d.pil));
kontrol("birlesik doku 64 x 64, opak", JSON.stringify(d.boyut) === "[64,64]" && d.opak > 2000, JSON.stringify(d));

console.log("6. kapi (mekan.kapi_olaylari)");
const k = r.kapi;
kontrol("alt yari 1,0'da acilir, 2,5'te kapanir", JSON.stringify(k.alt) === "[false,true,true,false,false]", JSON.stringify(k.alt));
kontrol("ust yari birlikte", JSON.stringify(k.ust) === "[false,true,false]", JSON.stringify(k.ust));
kontrol("cizim: kapali, acik, kapali gruplari (ikiser blok)",
        JSON.stringify(k.grup) === '[[null,1,2],[1,2.5,2],[2.5,null,2]]', JSON.stringify(k.grup));
kontrol("kapi olmayan yer, ust yari ve yanlis ac HATA", k.kapi_degil && k.ust_yari && k.ac_yanlis,
        JSON.stringify([k.kapi_degil, k.ust_yari, k.ac_yanlis]));

console.log("7. zaman cizelgesi");
const c = r.cizelge;
kontrol("kat 1'de baslayan koylu yolda 0,94'te, esikte ve iceride 1,0'da (cati degil)",
        JSON.stringify(c.yol) === "[0.9375]" && JSON.stringify(c.esik) === "[1]" && c.son_x < -72.3, JSON.stringify(c));
kontrol("kapi sesi (doorOpen/doorClose)", r.ses);

console.log("8. mutasyon: test isiriyor");
kontrol("ayna takasi kalkinca aynali parcalar tutmaz", r.mut.ayna < 66, String(r.mut.ayna));
kontrol("bacak katsayisi 0,5 kalkinca 80,2 derece", r.mut.bacak === 80.21, String(r.mut.bacak));
kontrol("kapinin ust yarisi degismeyince ust yari kapali kalir", JSON.stringify(r.mut.ust) === "[false,false]",
        JSON.stringify(r.mut.ust));

console.log(hata ? "\n>>> SORUN VAR" : "\n>>> Koylu filmde: oyunun modeli, yurumesi ve kapisi; kapi acilinca eve girer");
process.exit(hata ? 1 : 0);
