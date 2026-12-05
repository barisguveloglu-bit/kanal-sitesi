/* OKCU -- arac/yay_film.py + ok_film.py (oyuncunun oku) + blender_film.py   2026-11-29

   Part 2 plani (kullanici onayli, 2026-11-24): 3. sahnede okcular (sur
   askerleri) creeper'lari vuruyor. Kurallar oyunun kodundan
   (REFERANS_MOJANG_KILAVUZ.md "Okcu"). Blender gerekmez.

   1. germe: guc (f*f + 2f) / 3, 20 tikte 1; kare esikleri 0,65 ve 0,9 sn;
      yay birakista dinlenme karesine doner, kollar 0,15 sn daha tutar;
      gerilmezken sag kol -18 derece (ITEM)
   2. elde: esyanin merkezi sag elde (elle hesaplanan zincir: genis kolda
      (5, 0, 14,5) px, ince kolda (4,5, 0, 14)); her opak piksel 6 yuzlu kup
   3. atis: oyuncunun oku hedefe giden alcak yaydan (ucus fizigiyle) gider,
      hiz 3 blok/tik; menzil disi HATA
   4. zaman cizelgesi: insan okcunun oku "normal", kritik (6..10 hasar),
      creeper'i vurur, efekti buz kirigi degil; iskeletin oku hala "buz"
   5. normal ok: buz okunun hucreleri, oyunun ok renkleri, isimasiz
   6. Blender baglantisi: yay_kur, kol durusu ezmesi, okun turune gore orgu
   7. mutasyon: esik, birakis, atis kurali ve el zinciri bozulunca ilgili
      kontrol duser */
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
import yay_film as YA
import ok_film as OK
import buz_ordu as BO
import blender_film as BF
import bedrock_onizleme as B
out = {}

# 1. germe
ol = [{"t": 1.2, "aktor": "o1", "ok": "c1"}]
out["germe"] = {"guc": [round(OK.guc(t), 3) for t in (0, 5, 10, 15, 20, 30)],
                "kare": [YA.kare(s) for s in (0.0, 0.64, 0.65, 0.89, 0.9, 1.0)],
                "durum": [YA.durum(t, ol, "o1") for t in (0.1, 0.25, 0.9, 1.15, 1.2, 1.3)],
                "kol": [sorted(YA.kol_durusu(t, ol, "o1")) for t in (0.1, 1.15, 1.3, 1.4)],
                "item": YA.kol_durusu(0.1, ol, "o1")["rightArm"]}

# 2. elde
def merkez(ince):
    p = YA._uygula(YA.el_matrisi(ince), (0.5, 0.5, 0.5))
    return [round(v * 16, 6) for v in YA.java_blender(p)]
alfa = [[u == v for u in range(16)] for v in range(16)]          # capraz cizgi: 16 piksel
kk = YA.kupler(alfa)
pts = [p for f in kk for p in f[0]]
out["el"] = {"genis": merkez(False), "ince": merkez(True), "yuz": len(kk),
             "kutu": [[round(min(p[i] for p in pts) * 16, 2) for i in range(3)],
                      [round(max(p[i] for p in pts) * 16, 2) for i in range(3)]]}

# 3. atis
def iz_yuksekligi(bas, hiz, d):
    p, v, yatay = [0.0, 0.0, 0.0], list(hiz), 0.0
    for _ in range(600):
        p2, v2 = OK.tik_adimi(p, v)
        y2 = math.hypot(p2[0], p2[1])
        if y2 >= d:
            w = (d - yatay) / (y2 - yatay)
            return bas[2] + p[2] + (p2[2] - p[2]) * w
        p, v, yatay = p2, v2, y2
bas, hedef = [0.0, 0.0, 7.52], [0.0, 12.0, 0.57]
v = OK.oyuncu_atis_hizi(bas, hedef)
v2 = OK.oyuncu_atis_hizi([0, 0, 1.52], [0, 30, 1.0])
def hata_mi(f):
    try:
        f()
        return None
    except ValueError as e_:
        return str(e_)
out["atis"] = {"hiz": round(math.sqrt(sum(x * x for x in v)), 6),
               "fark": round(abs(iz_yuksekligi(bas, v, 12.0) - hedef[2]), 4),
               "aci": round(math.degrees(math.atan2(v[2], math.hypot(v[0], v[1]))), 2),
               "uzak_fark": round(abs(iz_yuksekligi([0, 0, 1.52], v2, 30.0) - 1.0), 4),
               "uzak_aci": round(math.degrees(math.atan2(v2[2], math.hypot(v2[0], v2[1]))), 2),
               "menzil": hata_mi(lambda: OK.oyuncu_atis_hizi([0, 0, 1.5], [0, 400, 0]))}

# 4. zaman cizelgesi
setler = B.oku(BF.HAREKET)["setler"]
anims = {}
anims.update(B.oku(BF.ANIM_WOM)["animations"]); anims.update(B.oku(BF.ANIM_AKTOR)["animations"])
POZ = dict(anims, **BF.film_pozlari(True))
def kos(ok_mod=None):
    sen = {"fps": 20, "sure": 2.6, "akici": True, "aktorler": {
        "o1": {"skin": "kaynak_doku/aktor/sur_askeri_gri.png", "konum": [0, 0], "silah": "yay", "bak": "c1"},
        "c1": {"yaratik": "creeper", "konum": [0, 12], "aci": 180},
        "i1": {"yaratik": "iskelet", "konum": [6, 12], "aci": 180}},
        "olaylar": [{"t": 1.2, "aktor": "o1", "ok": "c1", "ad": "a1"},
                    {"t": 1.2, "aktor": "i1", "ok": [6, 2, 0], "ad": "b1"}],
        "kamera": [{"t": 0.0, "aci": "genis", "a": "o1", "b": "c1"}]}
    oklar = []
    eski = BF.OK
    if ok_mod:
        BF.OK = ok_mod
    try:
        a, e, _y, _s = BF.zaman_cizelgesi(sen, setler, POZ, oklar=oklar)
    finally:
        BF.OK = eski
    return a, e, oklar
akt, ef, oklar = kos()
ok_ = {o["ad"]: o for o in oklar}
out["cizelge"] = {"tur": [ok_["a1"]["tur"], ok_["b1"]["tur"]], "durum": ok_["a1"]["durum"],
                  "hasar": [r[1] for r in akt["c1"].can.kayit],
                  "efekt": sorted({e["tur"] for e in ef if e["tur"] in ("ok_isabet", "buz_kirigi")})}

# 5. normal ok
pal = YA.normal_ok_paleti()
out["ok_rengi"] = {"hucre": all(pal[BO.OK_HUCRE[a][1]][BO.OK_HUCRE[a][0]] == YA.NORMAL_OK_RENK[a] + (255,)
                                for a, _r, _e in BO.OK_RENK),
                   "govde": YA.NORMAL_OK_RENK["sap"], "uc": YA.NORMAL_OK_RENK["uc2"]}

# 6. Blender baglantisi
k_ = open("arac/blender_film.py", encoding="utf-8").read()
out["baglanti"] = {"kur": "yay_kur(bpy, senaryo, aktorler, kemik_nesne, aktor_ince, kam_iz)" in k_,
                   "kol": "ezme = YA.kol_durusu(k[\\"t\\"], senaryo.get(\\"olaylar\\", []), ad, k.get(\\"bas\\", (0.0, 0.0)))" in k_,
                   "orgu": "ok_orgu[ok.get(\\"tur\\", \\"buz\\")]" in k_,
                   "efekt": '"buz_kirigi" if ok.tur == "buz" else "ok_isabet"' in k_}

# 7. mutasyon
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
m = mutant("arac/yay_film.py", "y_esik", [("KARE_ESIK = (0.65, 0.9)", "KARE_ESIK = (0.5, 0.9)")])
mut["esik"] = m.kare(0.6)
m = mutant("arac/yay_film.py", "y_bir", [("            if bas <= t < o[\\"t\\"]:", "            if bas <= t <= o[\\"t\\"] + 0.15:")])
mut["birakis"] = m.durum(1.2, ol, "o1")
m = mutant("arac/yay_film.py", "y_el", [("                _olcek(gorunum[\\"olcek\\"]), _otele(-0.5, -0.5, -0.5)):",
                                         "                _olcek(gorunum[\\"olcek\\"])):")])
mut["el"] = [round(v * 16, 3) for v in m.java_blender(m._uygula(m.el_matrisi(False), (0.5, 0.5, 0.5)))]
okm = mutant("arac/ok_film.py", "ok_kural", [
    ("                ok = Ok(ad, a.ad, bas, oyuncu_atis_hizi(bas, hedef, g_ * OYUNCU_HIZ), o[\\"t\\"], o)",
     "                ok = Ok(ad, a.ad, bas, atis_hizi(bas, hedef, g_ * OYUNCU_HIZ), o[\\"t\\"], o)")])
a2, e2, o2 = kos(okm)
mut["kural"] = [o["durum"] for o in o2 if o["ad"] == "a1"]
out["mut"] = mut
print(json.dumps(out))
`;
const r = JSON.parse(execFileSync("python3", ["-B", "-c", py], { encoding: "utf8", maxBuffer: 1 << 26 }));

console.log("1. germe (BowItem, items/bow.json, HumanoidModel)");
const g = r.germe;
kontrol("guc (f*f + 2f) / 3: 0, 0,188, 0,417, 0,688, 1, 1", JSON.stringify(g.guc) === "[0,0.188,0.417,0.688,1,1]",
        JSON.stringify(g.guc));
kontrol("kare esikleri 0,65 ve 0,9 sn", JSON.stringify(g.kare) === "[0,0,1,1,2,2]", JSON.stringify(g.kare));
kontrol("yay 1 sn gerilir, birakista dinlenme karesine doner",
        JSON.stringify(g.durum) === "[null,0,1,2,null,null]", JSON.stringify(g.durum));
kontrol("kollar germede ikisi de ileri, birakistan sonra 0,15 sn tutar, sonra yalniz sag kol",
        JSON.stringify(g.kol) === JSON.stringify([["rightArm"], ["leftArm", "rightArm"], ["leftArm", "rightArm"], ["rightArm"]]),
        JSON.stringify(g.kol));
kontrol("gerilmezken sag kol -18 derece (ITEM: -pi/10)", Math.abs(g.item[0] + 18) < 1e-9 && g.item[1] === 0,
        JSON.stringify(g.item));

console.log("2. elde (translateToHand, ItemInHandLayer, ItemTransform)");
const e = r.el;
kontrol("esyanin merkezi sag elde: genis kolda (5, 0, 14,5) px, ince kolda (4,5, 0, 14)",
        JSON.stringify(e.genis) === "[5,0,14.5]" && JSON.stringify(e.ince) === "[4.5,0,14]",
        JSON.stringify([e.genis, e.ince]));
kontrol("her opak piksel 6 yuzlu kup (16 piksel, 96 yuz), govdenin sag yaninda",
        e.yuz === 96 && e.kutu[0][0] > 2 && e.kutu[1][0] < 8, JSON.stringify(e));

console.log("3. atis (BowItem.releaseUsing; nisan filmin kurali)");
const a = r.atis;
kontrol("hiz 3 blok/tik; ok hedefin yuksekligine 0,01 icinde varir (asagiya -28,5 derece)",
        a.hiz === 3 && a.fark < 0.01 && a.aci < -20 && a.aci > -35, JSON.stringify(a));
kontrol("30 blok oteye alcak yay (yukari, 10 dereceden az)", a.uzak_fark < 0.01 && a.uzak_aci > 0 && a.uzak_aci < 10,
        JSON.stringify([a.uzak_fark, a.uzak_aci]));
kontrol("menzil disi HATA", a.menzil && a.menzil.includes("menzil"), String(a.menzil));

console.log("4. zaman cizelgesi");
const c = r.cizelge;
kontrol("insan okcunun oku normal, iskeletinki buz", JSON.stringify(c.tur) === '["normal","buz"]', JSON.stringify(c.tur));
kontrol("normal ok creeper'i vurur; kritik hasar 6..10", c.durum === "isabet" && c.hasar.length === 1
        && c.hasar[0] >= 6 && c.hasar[0] <= 10, JSON.stringify([c.durum, c.hasar]));
kontrol("normal okun efekti buz kirigi degil", JSON.stringify(c.efekt) === '["ok_isabet"]', JSON.stringify(c.efekt));

console.log("5. normal ok");
kontrol("buz okunun hucreleri, oyunun ok renkleri (govde 180,144,90; uc 158,158,158)",
        r.ok_rengi.hucre && JSON.stringify(r.ok_rengi.govde) === "[180,144,90]" && JSON.stringify(r.ok_rengi.uc) === "[158,158,158]",
        JSON.stringify(r.ok_rengi));

console.log("6. Blender baglantisi");
kontrol("yay_kur, kol durusu ezmesi, okun turune gore orgu ve efekt", Object.values(r.baglanti).every(x => x),
        JSON.stringify(r.baglanti));

console.log("7. mutasyon: test isiriyor");
kontrol("esik 0,5 olunca 0,6 sn'de 1. kare (0 yerine)", r.mut.esik === 1, String(r.mut.esik));
kontrol("birakista bitmeyince yay bırakista gerili kalir", r.mut.birakis === 2, String(r.mut.birakis));
kontrol("el zincirinin son -0,5'i kalkinca merkez elden kayar", JSON.stringify(r.mut.el) !== "[5,0,14.5]",
        JSON.stringify(r.mut.el));
kontrol("iskeletin nisan kurali verilince 3 blok/tikteki ok creeper'i iskalar",
        JSON.stringify(r.mut.kural) === '["saplandi"]', JSON.stringify(r.mut.kural));

console.log(hata ? "\n>>> SORUN VAR" : "\n>>> Okcu: oyuncunun yayi, germesi ve oku; ok hedefe alcak yaydan gider");
process.exit(hata ? 1 : 0);
