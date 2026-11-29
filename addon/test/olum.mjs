/* OLUM -- arac/olum.py + ok_film.py + blender_film.py              2026-11-29

   Part 2 plani (kullanici onayli, 2026-11-24): okcular creeper'lari vuruyor;
   Pipos buz oklarini iskeletlere geri savusturuyor. Kurallar oyunun kodundan
   (REFERANS_MOJANG_KILAVUZ.md "Olum ve yaralanma"). Blender gerekmez.

   1. hasar: ceil(hiz * 2); tam gerilmis yay (3 blok/tik) 6, kritikte 6..10,
      ayni tohum ayni hasar; iskelet oku (1,6) 4; zombinin zirhi 6'yi 5,904'e
      indirir; canlar 20/20/20/16
   2. koruma: 10 tik icinde gelen kucuk hasar islenmez, buyuk olan farki
      kadar ve kirmiziyi yeniden yakmaz; 10 tikten sonra tam hasar; kirmizi
      10 tik; olmekte olan yaratik hasar almaz
   3. devrilme: deathTime 1'e kadar 0, 5'te 50,9 derece, 13,5'ten sonra 90;
      orumcek 180; 20 tikte kaldirilir
   4. puf: 20 parcacik; kenar 0,2..1,4, omur 18..82 tik, gri 0,7..1;
      yukselir; ilk kare generic_7, son kare generic_0, omur + 1 tik gorunur;
      ayni tohum ayni parcaciklar
   5. zaman cizelgesi: geri savusturulan ok iskeleti oldurur (can 3) --
      kirmizi, yan yatis, 1 sn sonra gorunmez ve puf; yururken vurulan creeper
      durur; olumden sonraki "git" sessizce duser; cesede atilan ok icinden
      gecip yere saplanir; creeper ve orumcek kendi kutulariyla vurulur
   6. hata: olunun eylemi, olmus hedefe atis, insanda "can"
   7. Blender baglantisi: kok donusu (0, -aci, yon), kirmizi karisim yalniz
      govdede, puf_kur kamera kurulduktan sonra
   8. mutasyon: karekok, koruma, dondurma ve icinden gecme bozulunca ilgili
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
import olum as OL
import ok_film as OK
import blender_film as BF
import bedrock_onizleme as B
out = {}

# 1. hasar
out["hasar"] = {"tam": OL.ok_hasari(3.0), "iskelet": OL.ok_hasari(1.6),
                "vektor": OL.ok_hasari([0.0, 1.2, -0.9]),
                "kritik": sorted({OL.ok_hasari(3.0, True, "ok%d" % i) for i in range(200)}),
                "ayni": OL.ok_hasari(3.0, True, "x") == OL.ok_hasari(3.0, True, "x"),
                "zombi": round(OL.zirhtan_sonra(6.0, OL.ZIRH["zombi"]), 4),
                "can": [OL.CAN[t] for t in ("creeper", "iskelet", "zombi", "orumcek")]}

# 2. koruma
c = OL.Can("creeper")
r1 = c.vur(1.0, 6)
r2 = c.vur(1.2, 4)
r3 = c.vur(1.3, 8)
r4 = c.vur(1.6, 6)
out["koruma"] = {"islenen": [r1, r2, r3, r4], "can": c.can, "yaralar": c.yaralar,
                 "kirmizi": [c.kirmizi_mi(t) for t in (0.99, 1.0, 1.45, 1.55, 1.6, 2.05, 2.15)]}
c = OL.Can("iskelet", 5)
c.vur(0.0, 6)
out["olu_hasar"] = {"olum": c.olum, "sonra": c.vur(1.0, 9), "kayit": len(c.kayit)}

# 3. devrilme
out["devrilme"] = {"once": [OL.devrilme(t, 1.0, "creeper") for t in (0.5, 1.0, 1.04)],
                   "bes": round(OL.devrilme(1.25, 1.0, "creeper"), 3),
                   "tam": [round(OL.devrilme(t, 1.0, "creeper"), 3) for t in (1.675, 1.9)],
                   "orumcek": round(OL.devrilme(1.9, 1.0, "orumcek"), 3)}
c = OL.Can("zombi", 1)
c.vur(2.0, 6)
out["kaldirilma"] = c.kaldirilma()

# 4. puf
pp = OL.puf([0.0, 0.0, 0.0], 0.6, 1.7, "c1:2.3")
izler = [OL.puf_izi(p) for p in pp]
p0 = pp[0]
an = [OL.puf_anlik(p0, izler[0], 2.0, 2.0 + yas / 20.0) for yas in range(p0["omur"] + 2)]
out["puf"] = {"say": len(pp), "kenar": [min(p["kenar"] for p in pp), max(p["kenar"] for p in pp)],
              "omur": [min(p["omur"] for p in pp), max(p["omur"] for p in pp)],
              "gri": [min(p["gri"] for p in pp), max(p["gri"] for p in pp)],
              "yukselir": sum(1 for p, iz in zip(pp, izler) if iz[-1][2] > iz[0][2]),
              "ilk": an[0][1], "son": an[-2][1] if an[-2] else None, "sonra": an[-1],
              "gorunen": sum(1 for a in an if a), "omur0": p0["omur"],
              "ayni": OL.puf([0.0, 0.0, 0.0], 0.6, 1.7, "c1:2.3") == pp,
              "farkli": OL.puf([0.0, 0.0, 0.0], 0.6, 1.7, "c2:2.3") != pp,
              "kutu": OK.BOYUT["creeper"] == (0.6, 1.7, 1.445) and OK.BOYUT["orumcek"] == (1.4, 0.9, 0.65)}

# 5. zaman cizelgesi
setler = B.oku(BF.HAREKET)["setler"]
anims = {}
anims.update(B.oku(BF.ANIM_WOM)["animations"]); anims.update(B.oku(BF.ANIM_AKTOR)["animations"])
POZ = dict(anims, **BF.film_pozlari(True))
OLAYLAR = [{"t": 0.5, "aktor": "pipos", "savustur": 3.0},
           {"t": 1.5, "aktor": "i1", "ok": "pipos", "ad": "ok1"},
           {"t": 0.5, "aktor": "c1", "git": [6, 13]},
           {"t": 1.5, "aktor": "i2", "ok": "c1", "ad": "ok2"},
           {"t": 2.6, "aktor": "i1", "git": [3, 14]},
           {"t": 3.0, "aktor": "i2", "ok": [0.0, 14.3, 0.5], "ad": "ok3"}]
def kos(bf=None, olaylar=None, aktor_ek=None, sure=4.0):
    bf = bf or BF
    akt = {"pipos": {"skin": "kaynak_doku/film_aktor/pipos.png", "konum": [0, 0], "bak": "i1"},
           "i1": {"yaratik": "iskelet", "konum": [0, 14], "bak": "pipos", "can": 3},
           "i2": {"yaratik": "iskelet", "konum": [6, 14], "bak": 180},
           "c1": {"yaratik": "creeper", "konum": [6, 4], "aci": 0, "can": 3}}
    akt.update(aktor_ek or {})
    sen = {"fps": 20, "sure": sure, "akici": True, "aktorler": akt,
           "olaylar": OLAYLAR if olaylar is None else olaylar,
           "kamera": [{"t": 0.0, "aci": "genis", "a": "pipos", "b": "i1"}]}
    oklar = []
    a, e, _y, _s = bf.zaman_cizelgesi(sen, setler, POZ, oklar=oklar)
    return a, e, oklar
def ozet(akt, ef, oklar):
    i1, c1 = akt["i1"], akt["c1"]
    ol = i1.can.olum
    k = i1.kayit
    once = [r for r in k if r["t"] < ol - 1e-9]
    sonra = [r for r in k if r["t"] > ol + 1e-9]
    acilar = [r["olum"] for r in sonra]
    cy_olum = [r["y"] for r in c1.kayit if c1.can.olum is not None and r["t"] <= c1.can.olum + 1e-9]
    puf = [e for e in ef if e["tur"] == "puf" and e.get("kim") == "i1"]
    ok3 = [o for o in oklar if o["ad"] == "ok3"]
    return {"olum": ol, "hasar": i1.can.kayit, "kirmizi_once": any(r["kirmizi"] for r in once),
            "kirmizi_sonra": all(r["kirmizi"] for r in sonra),
            "aci_once": max(r["olum"] for r in once), "artan": all(b >= a - 1e-9 for a, b in zip(acilar, acilar[1:])),
            "aci_07": min(r["olum"] for r in sonra if r["t"] >= ol + 0.7) if any(r["t"] >= ol + 0.7 for r in sonra) else None,
            "gorunur": [(round(r["t"], 2), r["gorunur"]) for r in sonra if abs(r["t"] - (ol + 1.0)) < 0.12],
            "puf": [round(puf[0]["t"] - ol, 3), round(math.dist(puf[0]["nokta"][:2], (k[-1]["x"], k[-1]["y"])), 3),
                    puf[0]["en"], puf[0]["boy"]] if puf else None,
            "i1_x": round(max(abs(r["x"]) for r in sonra), 3),
            "c1_olum": c1.can.olum, "c1_y_olum": round(cy_olum[-1], 3) if cy_olum else None,
            "c1_y_son": round(c1.kayit[-1]["y"], 3),
            "ok3": (ok3[0]["durum"] if ok3 else None),
            "ok3_isabet": any(e["tur"] == "buz_kirigi" and e.get("hedef") == "i1" and e["t"] > 3.0 for e in ef)}
out["cizelge"] = ozet(*kos())

# 6. hata
def hata_mi(f):
    try:
        f()
        return None
    except ValueError as e_:
        return str(e_)
out["hata"] = {"olu_eylem": hata_mi(lambda: kos(olaylar=OLAYLAR + [{"t": 3.6, "aktor": "i1", "ok": "pipos", "ad": "x"}])),
               "olu_hedef": hata_mi(lambda: kos(olaylar=OLAYLAR[:5] + [{"t": 3.6, "aktor": "i2", "ok": "i1", "ad": "y"}])),
               "insan_can": hata_mi(lambda: kos(aktor_ek={"pipos": {"skin": "kaynak_doku/film_aktor/pipos.png",
                                                                      "konum": [0, 0], "can": 5}}, sure=0.3)),
               "sifir_can": hata_mi(lambda: kos(aktor_ek={"c1": {"yaratik": "creeper", "konum": [6, 4], "can": 0}}, sure=0.3))}

# 7. Blender baglantisi
k_ = open("arac/blender_film.py", encoding="utf-8").read()
kam_ = k_.find("sc.camera = kam")
out["baglanti"] = {"kok": 'tampona(kok, "rotation_euler", f + 1, (0, -math.radians(k["olum"]), z_))' in k_,
                   "kirmizi": "kirmizi_ = sira != silah_sira and ad in kirmizi_aktor" in k_ and "OL.KIRMIZI_PAYI" in k_,
                   "puf": kam_ > 0 and k_.find("puf_kur(bpy, efektler, harita, kam)") > kam_,
                   "pay": round(OL.KIRMIZI_PAYI, 4)}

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
m = mutant("arac/olum.py", "ol_kok", [("math.sqrt((dT - 1.0) / 20.0 * 1.6)", "((dT - 1.0) / 20.0 * 1.6)")])
mut["karekok"] = round(m.devrilme(1.25, 1.0, "creeper"), 3)
m = mutant("arac/olum.py", "ol_kor", [("        if self.koruma_mi(t):", "        if False:")])
c = m.Can("creeper")
c.vur(1.0, 6)
mut["koruma"] = c.vur(1.2, 4)
bfm = mutant("arac/blender_film.py", "bf_don", [
    ("                h.yuru, h.eylem, h.zipla = None, None, None\\n                h.yuru_v, h.hedef_aci = 0.0, None\\n",
     "                pass\\n"),
    ("                a.yuru, a.eylem, a.zipla, a.hedef_aci = None, None, None, None\\n", "                pass\\n")])
z = ozet(*kos(bf=bfm))
mut["dondurma"] = [z["c1_y_olum"], z["c1_y_son"]]
okm = mutant("arac/ok_film.py", "ok_gec", [("                continue                    # olmekte olan yaratiga ok carpmaz (oyunda isAlive)",
                                             "                pass")])
eski = BF.OK
BF.OK = okm
try:
    z = ozet(*kos())
finally:
    BF.OK = eski
mut["icinden"] = [z["ok3"], z["ok3_isabet"]]
out["mut"] = mut
print(json.dumps(out))
`;
const r = JSON.parse(execFileSync("python3", ["-B", "-c", py], { encoding: "utf8", maxBuffer: 1 << 26 }));

console.log("1. hasar (AbstractArrow.onHitEntity, CombatRules, canlar)");
const h = r.hasar;
kontrol("tam gerilmis yay 3 blok/tik: 6; iskelet oku 1,6: 4; (0, 1,2, -0,9) = 1,5: 3",
        h.tam === 6 && h.iskelet === 4 && h.vektor === 3, JSON.stringify([h.tam, h.iskelet, h.vektor]));
kontrol("kritik 6..10, hepsi gorulur; ayni tohum ayni hasar",
        JSON.stringify(h.kritik) === "[6,7,8,9,10]" && h.ayni, JSON.stringify(h.kritik));
kontrol("zombinin zirhi (2) 6 hasari 5,904'e indirir", h.zombi === 5.904, String(h.zombi));
kontrol("canlar: creeper, iskelet, zombi 20; orumcek 16", JSON.stringify(h.can) === "[20,20,20,16]", JSON.stringify(h.can));

console.log("2. koruma (hurtServer: damageCooldownTime > 10)");
const k = r.koruma;
kontrol("6 tam; 10 tik icinde 4 islenmez; 8 farki (2) kadar; 10 tikten sonra 6 tam",
        JSON.stringify(k.islenen) === "[6,0,2,6]" && k.can === 6, JSON.stringify(k));
kontrol("kirmizi yalniz tam isabetlerde ve 10 tik (1,0-1,5 ve 1,6-2,1)",
        JSON.stringify(k.yaralar) === "[1,1.6]" && JSON.stringify(k.kirmizi) === "[false,true,true,false,true,true,false]",
        JSON.stringify([k.yaralar, k.kirmizi]));
kontrol("olmekte olan yaratik hasar almaz", r.olu_hasar.olum === 0 && r.olu_hasar.sonra === 0 && r.olu_hasar.kayit === 1,
        JSON.stringify(r.olu_hasar));

console.log("3. devrilme (setupRotations, tickDeath)");
const d = r.devrilme;
kontrol("olumden once ve deathTime 1'e kadar 0", JSON.stringify(d.once) === "[0,0,0]", JSON.stringify(d.once));
kontrol("deathTime 5'te 50,9 derece (karekok); 13,5'ten sonra 90", d.bes === 50.912 && JSON.stringify(d.tam) === "[90,90]",
        JSON.stringify([d.bes, d.tam]));
kontrol("orumcek sirtustu 180", d.orumcek === 180, String(d.orumcek));
kontrol("20 tikte kaldirilir (olum + 1 sn)", r.kaldirilma === 3, String(r.kaldirilma));

console.log("4. puf (makePoofParticles, ExplodeParticle)");
const p = r.puf;
kontrol("20 parcacik; kenar 0,2..1,4; omur 18..82 tik; gri 0,7..1",
        p.say === 20 && p.kenar[0] >= 0.2 && p.kenar[1] <= 1.4 && p.omur[0] >= 18 && p.omur[1] <= 82
        && p.gri[0] >= 0.7 && p.gri[1] <= 1.0, JSON.stringify(p));
kontrol("hepsi yukselir (yercekimi -0,1)", p.yukselir === 20, String(p.yukselir));
kontrol("ilk kare generic_7 (0), son kare generic_0 (7); omur + 1 tik gorunur",
        p.ilk === 0 && p.son === 7 && p.sonra === null && p.gorunen === p.omur0 + 1, JSON.stringify([p.ilk, p.son, p.gorunen, p.omur0]));
kontrol("ayni tohum ayni parcaciklar, baska tohum baska", p.ayni && p.farkli);
kontrol("creeper 0,6 x 1,7, orumcek 1,4 x 0,9 kendi kutusuyla vurulur", p.kutu);

console.log("5. zaman cizelgesi");
const c = r.cizelge;
kontrol("geri savusturulan ok iskeleti oldurur (can 3)", c.olum !== null && c.olum > 2.0 && c.olum < 2.8 && c.hasar.length === 1,
        JSON.stringify([c.olum, c.hasar]));
kontrol("olumden once kirmizi yok ve dik; sonra hep kirmizi, aci artar, 0,7 sn'de 90",
        !c.kirmizi_once && c.aci_once === 0 && c.kirmizi_sonra && c.artan && c.aci_07 === 90,
        JSON.stringify([c.kirmizi_once, c.aci_once, c.kirmizi_sonra, c.artan, c.aci_07]));
kontrol("1 sn sonra gorunmez; puf o anda, cesedin yerinde, iskeletin kutusuyla",
        c.gorunur.length >= 2 && c.gorunur[0][1] === true && c.gorunur[c.gorunur.length - 1][1] === false
        && c.puf && c.puf[0] === 1 && c.puf[1] < 0.01 && c.puf[2] === 0.6 && c.puf[3] === 1.99,
        JSON.stringify([c.gorunur, c.puf]));
kontrol("olumden sonraki git sessizce duser (ceset yerinde)", c.i1_x < 0.05, String(c.i1_x));
kontrol("yururken vurulan creeper durur (hedefi 13'tu)", c.c1_olum !== null && c.c1_y_son <= c.c1_y_olum + 0.01,
        JSON.stringify([c.c1_olum, c.c1_y_olum, c.c1_y_son]));
kontrol("cesede atilan ok icinden gecip yere saplanir", c.ok3 === "saplandi" && !c.ok3_isabet,
        JSON.stringify([c.ok3, c.ok3_isabet]));

console.log("6. hata (cizimden once)");
const e = r.hata;
kontrol("olu iskelet ok atamaz", e.olu_eylem && e.olu_eylem.includes("yapamaz"), String(e.olu_eylem));
kontrol("olmus hedefe ok atilamaz", e.olu_hedef && e.olu_hedef.includes("atamaz"), String(e.olu_hedef));
kontrol("insanda can yazilmaz; can 0 yazilmaz", e.insan_can && e.insan_can.includes("yalniz yaratik")
        && e.sifir_can && e.sifir_can.includes("pozitif"), JSON.stringify([e.insan_can, e.sifir_can]));

console.log("7. Blender baglantisi");
const b = r.baglanti;
kontrol("kok sol yana doner (0, -aci, yon); kirmizi yalniz govdede, payi 77/255",
        b.kok && b.kirmizi && b.pay === 0.302, JSON.stringify(b));
kontrol("puf kamera kurulduktan sonra (kameraya donuk)", b.puf);

console.log("8. mutasyon: test isiriyor");
kontrol("karekok kalkinca deathTime 5'te 28,8 (50,9 yerine)", r.mut.karekok === 28.8, String(r.mut.karekok));
kontrol("koruma kalkinca 10 tik icindeki kucuk ok da hasar verir", r.mut.koruma === 4, String(r.mut.koruma));
kontrol("dondurma kalkinca olen creeper hedefine yurumeye devam eder",
        r.mut.dondurma[1] > r.mut.dondurma[0] + 1, JSON.stringify(r.mut.dondurma));
kontrol("icinden gecme kalkinca ok cesede saplanir", r.mut.icinden[1] === true, JSON.stringify(r.mut.icinden));

console.log(hata ? "\n>>> SORUN VAR" : "\n>>> Olum: oyunun hasari, kirmizisi, devrilmesi ve pufu; olu yaratik durur");
process.exit(hata ? 1 : 0);
