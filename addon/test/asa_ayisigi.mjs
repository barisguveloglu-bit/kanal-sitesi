/* ICE-MAN'IN AY ISIGI ASASI -- arac/asa_ayisigi.py + film_poz       2026-11-29

   Kullanici: "Herseyi onayliyorum ve devam et" -- 5. madde: Ice-man'in
   elinde Ay Isigi Asasi ve firtinayi koyulastiran hareket. Blender gerekmez.

   (Ilk yazimda iki beklenti yanlisti: zarfin ortasi 5,3 sn, kaldirilan el
   bas hizasinda. Ucuncusu gercek eksikti: sure 0 zaman cizelgesinde HATA
   vermiyordu, duzeltildi.)
   1. cizim oyundakinin aynisi: 285 opak piksel, her biri oyundaki asanin
      bir kupu (ayni yer, ayni doku pikseli)
   2. dik asa: sap ekseni cizimden olculuyor (~39 derece, ~42 px); film
      geometrisinde sap z ekseninde (x -6, y 13.3), bas -Z ucunda; donus
      KUPLERDE ve film aracinin cizim yolu (kemik_kupleri) onu uyguluyor
      (kemik donusu sifirlanir); iki donus yolu ayni koseleri veriyor
   3. isima: buz mavisi pikseller (23) isir, lacivert govde ve gri metal
      isimaz; kure 3 x 3, merkezi asanin bas ucunda; parlama zarfi
   4. pozlar: bekle, kaldir, indir her 0,01 sn'de el sapta, asa dik, dibi
      yerden yukarida; kaldirin sonunda el ve pence basin ustunde; indirin
      sonu bekleme; tirpan pozlari degismedi (genellestirilmis cozucu)
   5. film araci: asali, setsiz aktorun taban durusu asa_bekle (ilk
      onizleme: poz bitince asa kalcada ileri donuyordu); kaldir 'tut' ile
      tutuluyor, her anda etkin katmanlar asa pozu; asa_parla asasiz aktorde
      HATA; silah uretecli
   6. mutasyon: donus isareti, isima esigi, LM inceltmesi ve varsayilan
      durus bozulunca ilgili kontrol dusuyor */
import { execFileSync } from "node:child_process";

let hata = false;
const kontrol = (ad, gecti, detay = "") => {
  if (!gecti) hata = true;
  console.log("  " + (gecti ? "✓" : "✗") + " " + ad + (detay ? "  ::  " + detay : ""));
};
const KOK = new URL("..", import.meta.url).pathname;
const py = `
import json, sys, os, math, copy, types, tempfile
sys.dont_write_bytecode = True
sys.path.insert(0, ${JSON.stringify(KOK + "arac")})
os.chdir(${JSON.stringify(KOK)})
import asa_ayisigi as A
import bedrock_onizleme as B
out = {}

# 1. oyundaki cizim
px = A.pikseller()
oyun = json.load(open(A.OYUN_GEO))["minecraft:geometry"][0]["bones"]
kup = [c for b in oyun for c in b.get("cubes", [])]
oyun_px = sorted((int(round(c["uv"]["east"]["uv"][0] * 2)), int(round(c["uv"]["east"]["uv"][1] * 2))) for c in kup)
yer = all(abs(c["origin"][0] - (21.5 - int(round(c["uv"]["east"]["uv"][0] * 2)))) < 1e-6 and
          abs(c["origin"][1] - (32 - int(round(c["uv"]["east"]["uv"][1] * 2)))) < 1e-6 for c in kup)
out["cizim"] = {"sayi": [len(px), len(kup)], "ayni": sorted((c, r) for c, r, _ in px) == oyun_px, "yer": yer}

# 2. dik asa
o = A.olculer(px)
g = A.geometri(px)
n = A.sap_noktalari(px)
import blender_film as BF
cizim = sorted(set(tuple(round(v, 3) for v in p) for pts, _ in BF.kemik_kupleri(B.Model(g), A.KEMIK) for p in pts))
kose = sorted(set(tuple(round(v, 3) for v in p) for p in A.koseler(px)))
kemik_don = [b.get("rotation") for b in g["minecraft:geometry"][0]["bones"]]
out["dik"] = {"aci": round(o["aci"], 2), "uzunluk": n["uzunluk"], "bas": n["bas"], "dip": n["dip"],
              "cizim_ayni": cizim == kose, "kose": len(kose), "kemik_donusu_yok": kemik_don == [None, None],
              "kup_donusu": sorted({tuple(c["rotation"]) for b in g["minecraft:geometry"][0]["bones"] for c in b.get("cubes", [])})}

# 3. isima
isi = [(c, r, p) for c, r, p in px if A.isiyor_mu(p)]
lacivert = [p for c, r, p in px if p[2] < 150]
gri = [p for c, r, p in px if p[0] == p[1] == p[2]]
km = A.kure_merkezi(px)
ol = [{"t": 2.0, "aktor": "i", "asa_parla": 3.0}]
out["isima"] = {"sayi": len(isi), "buz_mavisi": all(p[0] < p[1] and p[1] >= 150 and p[2] >= 190 for _, _, p in isi),
                "lacivert": [len(lacivert), sum(A.isiyor_mu(p) for p in lacivert)],
                "gri": [len(gri), sum(A.isiyor_mu(p) for p in gri)],
                "kure": A.kure_pikselleri(px), "kure_merkezi": km,
                "zarf": [round(A.parlama(ol, "i", t), 3) for t in (1.9, 2.0, 2.2, 2.35, 4.0, 5.0, 5.3, 5.7)],
                "harita": sum(1 for sat in A.isima() for p in sat if p[:3] != (0, 0, 0))}

# 4. pozlar
import film_poz as F
geo = F._geo()
a = F.asa()
tm = B.Model(a["geo"])
def seg(p, u, v):
    ab = [v[i] - u[i] for i in range(3)]; ap = [p[i] - u[i] for i in range(3)]
    L = sum(x * x for x in ab); t = sum(ap[i] * ab[i] for i in range(3)) / L
    q = [u[i] + ab[i] * max(0, min(1, t)) for i in range(3)]
    return math.dist(p, q)
def olc(an):
    el, dik, alt = 0.0, 0.0, 99.0
    for i in range(int(an["animation_length"] * 100) + 1):
        m = B.Model(geo, an, i / 100.0)
        u = tm.nokta(a["kemik"], B.ic(a["bas"]), m); v = tm.nokta(a["kemik"], B.ic(a["dip"]), m)
        el = max(el, seg(m.nokta("rightArm", B.ic(F.EL_PIVOT)[:]), u, v))
        y = [v[k] - u[k] for k in range(3)]
        dik = max(dik, math.degrees(math.acos(max(-1, min(1, -y[1] / math.sqrt(sum(x * x for x in y)))))))
        alt = min(alt, min(tm.nokta(a["kemik"], p[:], m)[1] for p in a["noktalar"][::8]))
    return [round(el, 3), round(dik, 3), round(alt, 2)]
poz = {}
PP = {False: F.pozlar(akici=False), True: F.pozlar(akici=True)}     # pozlar ~40 sn: yalniz iki kez
BF._POZLAR = dict(PP)                                                # film araci ayni pozlari kullansin
for akici in (False, True):
    for ad in ("asa_bekle", "asa_kaldir", "asa_indir"):
        poz["%s_%s" % (ad, akici)] = olc(PP[akici]["animation.film." + ad])
P = PP[True]
kal = P["animation.film.asa_kaldir"]
m = B.Model(geo, kal, kal["animation_length"])
el_y = m.nokta("rightArm", B.ic(F.EL_PIVOT)[:])[1]
bas_y = tm.nokta(a["kemik"], B.ic(a["bas"]), m)[1]
son = lambda an, k: B.deger(an["bones"]["rightItem"][k], an["animation_length"])
ind = P["animation.film.asa_indir"]; bek = P["animation.film.asa_bekle"]
P0 = PP[False]
out["poz"] = {"olcum": poz, "el_y": round(el_y, 2), "bas_y": round(bas_y, 2),
              "indir_bekleme": [[round(x, 1) for x in son(ind, "rotation")], [round(x, 2) for x in son(ind, "position")],
                                bek["bones"]["rightItem"]["rotation"], bek["bones"]["rightItem"]["position"]],
              "tirpan": [P0["animation.film.tirpan_bekle"]["bones"]["rightItem"], P0["animation.film.dus"]["bones"]["rightItem"]]}

# 5. film araci
import yaratik_film as YF
setler = B.oku(BF.HAREKET)["setler"]
anims = {}
anims.update(B.oku(BF.ANIM_WOM)["animations"]); anims.update(B.oku(BF.ANIM_AKTOR)["animations"])
sen = {"fps": 24, "sure": 6.0, "akici": True,
       "aktorler": {"i": {"skin": "kaynak_doku/aktor/iceman.png", "silah": "ay_isigi_asasi", "konum": [0, 0], "bak": 90.0},
                    "b": {"skin": "Simsek_Kol_Kaynak/textures/entity/aktor/uzak_akraba.png", "silah": "karanlik_tirpan_hilal",
                          "set": "antitheus", "konum": [4, 0]},
                    "d": {"skin": "kaynak_doku/aktor/omer.png", "silah": "ay_isigi_asasi", "durus": "animation.wom.balta.durus", "konum": [8, 0]}},
       "olaylar": [{"t": 1.0, "aktor": "i", "poz": "asa_kaldir", "tut": True},
                   {"t": 1.4, "aktor": "i", "asa_parla": 2.0},
                   {"t": 3.5, "aktor": "i", "poz": "asa_indir", "poz_bitir": True}],
       "kamera": [{"t": 0.0, "aci": "genis", "a": "i", "b": "b"}]}
ak, _e, _y, _s = BF.zaman_cizelgesi(sen, setler, anims)
anims_p = dict(anims); anims_p.update(PP[True])
kemikler = list(B.Model(B.oku(BF.GEO)).kemik) if hasattr(BF, "GEO") else ["rightArm", "leftArm", "head", "rightItem"]
durum = []
for k in ak["i"].kayit[::3]:
    temel = BF.durus_animi(ak["i"], setler, k)
    _p, katman = BF.kare_pozu(ak["i"], k, ["rightArm", "rightItem"], anims_p, setler)
    etkin = sorted({an.split(".")[-1] for an, _t, w in katman if w > 1e-6})
    durum.append([round(k["t"], 3), temel.split(".")[-1] if temel else None, etkin,
                  round(max([w for an, _t, w in katman if an.endswith("asa_kaldir")] or [0.0]), 3)])
def hata_mi(s):
    try:
        BF.zaman_cizelgesi(s, setler, anims)
        return False
    except ValueError:
        return True
s2 = copy.deepcopy(sen); s2["olaylar"].append({"t": 2.0, "aktor": "b", "asa_parla": 1.0})
s3 = copy.deepcopy(sen); s3["olaylar"].append({"t": 2.0, "aktor": "i", "asa_parla": 0.0})
gecici = tempfile.mkdtemp()
yol = YF.silah_varliklari("ay_isigi_asasi", gecici)
out["film"] = {"durus": [ak["i"].durus, ak["b"].durus, ak["d"].durus],
               "taban_hep_bekle": all(d[1] == "asa_bekle" for d in durum),
               "katman_asa": all(all(e.startswith("asa_") for e in d[2]) for d in durum),
               "kaldir_tam": [d for d in durum if 1.8 <= d[0] <= 3.4 and d[3] < 0.999],
               "hata": [hata_mi(s2), hata_mi(s3)],
               "uretecli": "ay_isigi_asasi" in YF.URETECLI_SILAH and all(os.path.isfile(p) for p in yol),
               "doku_ayni": open(yol[1], "rb").read() == open(A.DOKU, "rb").read()}

# 6. mutasyon
mut = {}
def kaynaktan(yol_, eski, yeni, ad):
    k = open(yol_, encoding="utf-8").read()
    assert k.count(eski) == 1, eski
    m = types.ModuleType(ad)
    m.__file__ = os.path.abspath(yol_)
    exec(compile(k.replace(eski, yeni), ad, "exec"), m.__dict__)
    return m
m = kaynaktan("arac/asa_ayisigi.py", "return -math.degrees(math.atan2(-d[1], d[0]))", "return math.degrees(math.atan2(-d[1], d[0]))", "asa_mut")
nm = m.sap_noktalari(m.pikseller())
mut["donus"] = [nm["bas"][1], nm["dip"][1]]
m = kaynaktan("arac/asa_ayisigi.py", "ISIMA_YESIL, ISIMA_MAVI = 150, 190", "ISIMA_YESIL, ISIMA_MAVI = 20, 40", "asa_mut2")
mut["esik"] = sum(m.isiyor_mu(p) for c, r, p in m.pikseller() if p[2] < 150)
m = kaynaktan("arac/film_poz.py", "        en = (0.0, tuple(_lm(", "        en = (0.0, tuple((lambda f_, r_: r_)(", "poz_mut")
r_, p_, rap = m.asa_tutus(m._geo(), {"rightArm": {"rotation": m.ASA_UST_KOL}}, [0, -1, 0], [1, 0, 0], m.asa()["z_dip"] - m.ASA_UST_EL)
mut["lm"] = rap["yon_hatasi_derece"]
k_ = open("arac/blender_film.py", encoding="utf-8").read()
mut["durus_satiri"] = k_.count('self.durus = film_poz.ONEK + "asa_bekle"')
eski_init = BF.Aktor.__init__
def init_mut(self, ad, v, setler_):
    eski_init(self, ad, v, setler_)
    if self.durus == "animation.film.asa_bekle" and v.get("durus") is None:
        self.durus = None
BF.Aktor.__init__ = init_mut
try:
    akm, _1, _2, _3 = BF.zaman_cizelgesi(sen, setler, anims)
    k = akm["i"].kayit[-1]
    mut["durus"] = BF.durus_animi(akm["i"], setler, k)
finally:
    BF.Aktor.__init__ = eski_init
out["mut"] = mut
print(json.dumps(out))
`;
const r = JSON.parse(execFileSync("python3", ["-B", "-c", py], { encoding: "utf8", maxBuffer: 1 << 24 }));

console.log("1. oyundaki cizim");
kontrol("285 opak piksel = oyundaki asanin 285 kupu", r.cizim.sayi[0] === 285 && r.cizim.sayi[1] === 285,
        JSON.stringify(r.cizim.sayi));
kontrol("her piksel oyundaki bir kup (ayni doku pikseli, ayni yer)", r.cizim.ayni && r.cizim.yer);

console.log("2. dik asa");
const d = r.dik;
kontrol("sap ekseni cizimden olculuyor (~39 derece, ~42 px)", Math.abs(d.aci - 39.44) < 0.05 && Math.abs(d.uzunluk - 41.866) < 0.01,
        JSON.stringify([d.aci, d.uzunluk]));
kontrol("sap z ekseninde (x -6, y 13.3), bas -Z ucunda",
        d.bas[0] === -6 && d.dip[0] === -6 && Math.abs(d.bas[1] - 13.3) < 1e-3 && Math.abs(d.dip[1] - 13.3) < 1e-3 && d.bas[2] < -25 && d.dip[2] > 14,
        JSON.stringify([d.bas, d.dip]));
kontrol("donus kuplerde, kemikte degil (film araci kemik donusunu sifirliyor)",
        d.kemik_donusu_yok && d.kup_donusu.length === 1 && Math.abs(d.kup_donusu[0][0] - 39.435) < 1e-3,
        JSON.stringify(d.kup_donusu));
kontrol("film aracinin cizim yolu (kemik_kupleri) dondurulmus koseleri veriyor", d.cizim_ayni && d.kose > 700,
        String(d.kose));

console.log("3. isima");
const s = r.isima;
kontrol("23 piksel isir, hepsi buz mavisi", s.sayi === 23 && s.buz_mavisi && s.harita === 23, JSON.stringify([s.sayi, s.harita]));
kontrol("lacivert govde ve gri metal isimaz", s.lacivert[0] > 100 && s.lacivert[1] === 0 && s.gri[0] > 10 && s.gri[1] === 0,
        JSON.stringify([s.lacivert, s.gri]));
kontrol("kure 3 x 3 (sutun 6-8, satir 6-8), merkezi asanin bas ucunda",
        s.kure.length === 9 && JSON.stringify(s.kure[0]) === "[6,6]" && JSON.stringify(s.kure[8]) === "[8,8]" && s.kure_merkezi[2] < -15,
        JSON.stringify([s.kure.length, s.kure_merkezi]));
kontrol("parlama zarfi: 0 -> yumusak giris (0,35 sn) -> 1 -> yumusak cikis (0,6 sn) -> 0",
        JSON.stringify(s.zarf) === "[0,0,0.606,1,1,1,0.5,0]", JSON.stringify(s.zarf));

console.log("4. pozlar");
const p = r.poz;
const olcum = Object.entries(p.olcum);
kontrol("bekle/kaldir/indir (dogrusal ve akici): her 0,01 sn'de el sapta (<= 0,5 px), asa dik (<= 0,5 derece), dibi yerden >= 1 px",
        olcum.every(([, v]) => v[0] <= 0.5 && v[1] <= 0.5 && v[2] >= 1.0), JSON.stringify(p.olcum));
// el pivotu omuz pivotundan yalniz 8,7 px uzakta: kaldirilan el bas hizasina (~30 px) cikar
kontrol("kaldirin sonunda el bas hizasinda (> 28 px), pence boyun 1,6 katinin ustunde (> 52 px)",
        p.el_y > 28 && p.bas_y > 52, JSON.stringify([p.el_y, p.bas_y]));
kontrol("indirin sonu bekleme durusu", JSON.stringify(p.indir_bekleme[0]) === JSON.stringify(p.indir_bekleme[2].map((x) => Math.round(x * 10) / 10)) &&
        p.indir_bekleme[1].every((v, i) => Math.abs(v - p.indir_bekleme[3][i]) < 0.02), JSON.stringify(p.indir_bekleme));
kontrol("tirpan pozlari degismedi (genellestirilmis cozucu)",
        JSON.stringify(p.tirpan[0]) === '{"rotation":[75,-2,170],"position":[-4.9,26.33,-7.17]}' &&
        JSON.stringify(p.tirpan[1]) === '{"rotation":[-41,80,-125],"position":[-3.28,-29.06,-3.87]}', JSON.stringify(p.tirpan));

console.log("5. film araci");
const f = r.film;
kontrol("asali setsiz aktorun taban durusu asa_bekle; setli ve durusu yazili olanlar degismiyor",
        f.durus[0] === "animation.film.asa_bekle" && f.durus[1] === null && f.durus[2] === "animation.wom.balta.durus",
        JSON.stringify(f.durus));
kontrol("her anda taban asa_bekle, etkin katmanlar yalniz asa pozu (poz bitince asa donmuyor)", f.taban_hep_bekle && f.katman_asa);
kontrol("kaldir 'tut' ile indirene dek tam agirlikta", f.kaldir_tam.length === 0, JSON.stringify(f.kaldir_tam));
kontrol("asa_parla asasiz aktorde ve sure 0'da HATA", f.hata.every(Boolean), JSON.stringify(f.hata));
kontrol("asa uretecli silah, doku oyundakinin bire bir kopyasi", f.uretecli && f.doku_ayni);

console.log("6. mutasyon: test isiriyor");
kontrol("donus isareti tersine donunce sap z ekseninden cikiyor", Math.abs(r.mut.donus[0] - 13.3) > 5 || Math.abs(r.mut.donus[1] - 13.3) > 5,
        JSON.stringify(r.mut.donus));
kontrol("isima esigi dusunce lacivert govde isiyor", r.mut.esik > 0, String(r.mut.esik));
kontrol("LM inceltmesi kalkinca kaldirista yon hatasi buyuk", r.mut.lm > 20, String(r.mut.lm));
kontrol("varsayilan durus kalkinca taban asa_bekle degil", r.mut.durus_satiri === 1 && r.mut.durus !== "animation.film.asa_bekle",
        JSON.stringify([r.mut.durus_satiri, r.mut.durus]));

console.log(hata ? "\n>>> SORUN VAR" : "\n>>> Ay Isigi Asasi: oyundaki cizim, sapi dik, el sapta, kure isiyor; asa hicbir anda donmuyor");
process.exit(hata ? 1 : 0);
