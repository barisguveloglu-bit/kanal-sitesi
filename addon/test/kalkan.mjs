/* KALKAN -- arac/kalkan_film.py + ok_film.py + blender_film.py          2026-11-29

   Part 2 plani (kullanici onayli), 4. sahne: "kalkanli sur askerleri duvar
   gibi duruyor, zombiler gecemiyor; iskeletler molozun ustunden ok
   yagdiriyor". Kullanici (2026-11-29): "7. madde ve 8. madde hallet".
   Kurallar oyunun kodundan (REFERANS_MOJANG_KILAVUZ.md "Kalkan"). Blender gerekmez.

   1. sabitler: gecikme 0,25 sn, 90 derece, ok sekmesi hiz * -0,1, sendeleme
      yolu 0,6, menzil sqrt(2,04) - 0,6, zombi hasari 3
   2. aci: onden, 89 derecede karsilar; 91 derece ve arkadan karsilamaz;
      basin donusu sayilir
   3. kol: kaldirikken sol kol (-54, 30); bas egimi -80..25, donusu +-30
      derecede kesilir; kaldirmazken -18 (ITEM)
   4. sendeleme (kullanici, 2026-11-30: "zombi ziplar ya, o mekanik olmasin;
      onun yerine sendelesin"; olculer Claude'un onerisi): 0,55 sn'de 0,6 blok
      geri, durarak baslar (ivme <= 18 blok/sn^2), bel/bas/kollar 0,06 sn'de
      tepe (1. bolumun "sendele" pozunun acilari), 0,8 sn'de yumusakca sifir
   5. elde: kalkanin merkezi tasirken sol kolun dis kenarinda (-8, 0, 16) px
      (elle hesaplanan zincir)
   6. zaman cizelgesi: onden vuran zombi yerden kesilmeden sendeler, arkadan vuran askere
      isler; ok kalkandan seker, onunde yere saplanir; kalkan 0,25 sn
      dolmadan karsilamaz; menzil disi vurus, kalkansiz kaldirma HATA
   7. kurulum: arac_kur.sh kalkan dokusunu resmi JAR'dan tek dosya olarak
      kurar, depoda Mojang dosyasi yok; Blender baglantisi ve ses
   8. mutasyon: gecikme, aci, sendelemenin yumusak baslangici ve sol el
      isaretleri bozulunca ilgili kontrol duser */
import { execFileSync } from "node:child_process";
import { readFileSync } from "node:fs";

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
import kalkan_film as KF, yay_film as Y, blender_film as BF, bedrock_onizleme as B
out = {}

def hata_mi(f):
    try:
        f()
        return None
    except ValueError as e_:
        return str(e_)

# 1. sabitler
out["sabit"] = [KF.GECIKME, KF.ACI, round(KF.SEKME, 6), KF.SENDELE_YOL, round(KF.MENZIL, 6), KF.ZOMBI_HASAR]

# 2. aci (asker 0,0'da +y'ye bakiyor)
def yon(d):
    a = math.radians(d)
    return (math.sin(a) * 5, math.cos(a) * 5)
out["aci"] = {"on": KF.bloklar(0, 0, (0, 0), (0, 5)), "89": KF.bloklar(0, 0, (0, 0), yon(89)),
              "91": KF.bloklar(0, 0, (0, 0), yon(91)), "arka": KF.bloklar(0, 0, (0, 0), (0, -5)),
              "bas": KF.bloklar(0, 60, (0, 0), yon(-140))}

# 3. kol
out["kol"] = {"kalkik": [round(v, 3) for v in KF.kol_durusu(1.0, [(0.5, 2.0)])["leftArm"]],
              "kesik": [round(v, 3) for v in KF.kol_durusu(1.0, [(0.5, 2.0)], (90.0, 120.0))["leftArm"]],
              "item": KF.kol_durusu(3.0, [(0.5, 2.0)])["leftArm"]}

# 4. sendeleme
def sendele_olc(kf):
    h = 0.001
    ivme = max(abs(kf.sendeleme_yolu(u + h) - 2 * kf.sendeleme_yolu(u) + kf.sendeleme_yolu(u - h)) / (h * h)
               for u in [i * 0.005 for i in range(1, 140)])
    return {"yol": [round(kf.sendeleme_yolu(u), 4) for u in (0.0, kf.SENDELE_SURE / 2, kf.SENDELE_SURE, 1.0)],
            "ilk_hiz": round(kf.sendeleme_yolu(0.05) / 0.05, 3), "ivme": round(ivme, 2),
            "tepe": {k_: [round(x, 3) for x in v] for k_, v in kf.sendeleme_pozu(kf.SENDELE_TEPE).items()},
            "son": [round(abs(kf.sendeleme_pozu(kf.SENDELE_BITIS - 0.005)["head"][0]), 4), kf.sendeleme_pozu(kf.SENDELE_BITIS)],
            "sure": [kf.SENDELE_SURE, kf.SENDELE_TEPE, kf.SENDELE_BITIS],
            "film_pozu": all([float(x) for x in FP_["bones"][k_]["rotation"]["0.2"]] == v
                             for k_, v in kf.SENDELE_ACI.items())}
import film_poz
FP_ = film_poz.pozlar()[film_poz.ONEK + "sendele"]
out["sendele"] = sendele_olc(KF)

# 5. elde
p = Y.java_blender(Y._uygula(KF.el_matrisi(False, False), (0.0, 0.0, 0.0)))
out["el"] = [round(v * 16, 6) + 0.0 for v in p]

# 6. zaman cizelgesi
setler = B.oku(BF.HAREKET)["setler"]
anims = {}
anims.update(B.oku(BF.ANIM_WOM)["animations"]); anims.update(B.oku(BF.ANIM_AKTOR)["animations"])
POZ = dict(anims, **BF.film_pozlari(True))
def kos(olaylar, ek=None, sure=3.2, bf=None):
    bf = bf or BF
    akt = {"s1": {"skin": "kaynak_doku/aktor/sur_askeri_gri.png", "konum": [0.0, 0.0], "aci": 0, "kalkan": True},
           "z1": {"yaratik": "zombi", "konum": [0.0, 1.3], "aci": 180},
           "z2": {"yaratik": "zombi", "konum": [0.0, -1.3], "aci": 0},
           "i1": {"yaratik": "iskelet", "konum": [-6.0, 12.0], "aci": 180}}
    # iskelet yanda (-6, 12): oku kalkana gider; sendeleyen zombi (1,9'da kalir)
    # onun yolunda degil (eskiden 3,5'teydi, zombi 2,6 blok uctugu icin yol bostu)
    akt.update(ek or {})
    sen = {"fps": 20, "sure": sure, "akici": True, "aktorler": akt, "olaylar": olaylar,
           "kamera": [{"t": 0.0, "aci": "genis", "a": "s1", "b": "z1"}]}
    oklar = []
    a, e, _y, _s = bf.zaman_cizelgesi(sen, setler, POZ, oklar=oklar)
    return a, e, oklar
OL = [{"t": 0.2, "aktor": "s1", "kalkan_kaldir": 3.0},
      {"t": 1.0, "aktor": "z1", "saldir": "s1"},
      {"t": 1.2, "aktor": "z2", "saldir": "s1"},
      {"t": 1.6, "aktor": "i1", "ok": "s1", "ad": "ok1"}]
def ozet(akt, ef, oklar):
    z1 = akt["z1"].kayit
    o = oklar[0]
    son = [k for k in o["kareler"] if k][-1]
    hiz = [(z1[i]["y"] - z1[i - 1]["y"]) * 20.0 for i in range(1, len(z1))]
    return {"z1_y": round(z1[-1]["y"], 2), "z1_tepe": round(max(r["z"] for r in z1), 2),
            "z1_ivme": round(max(abs(hiz[i] - hiz[i - 1]) * 20.0 for i in range(1, len(hiz))), 2),
            "z1_sendele": sorted({round(r["sendele"], 2) for r in z1 if r.get("sendele") is not None}),
            "z1_aralik": [round(min(r["t"] for r in z1 if r.get("sendele") is not None), 2),
                          round(max(r["t"] for r in z1 if r.get("sendele") is not None), 2)],
            "efekt": [(e["tur"], round(e["t"], 2)) for e in ef if e["tur"] in ("kalkan_blok", "zombi_vurus")],
            "s1": sorted({(r["anim"].split(".")[-1], round(r["bas"], 2)) for k in akt["s1"].kayit for r in k["tepki"]}),
            "ok": [o["durum"], round(son[0], 2), round(son[1], 2), round(son[2], 2)]}
out["cizelge"] = ozet(*kos(OL))
# yalniz zombi: geri itilmeyen zombi atis cizgisinde kalir ve iskeletin oku ona saplanir
erken = [{"t": 0.9, "aktor": "s1", "kalkan_kaldir": 2.0}, {"t": 1.0, "aktor": "z1", "saldir": "s1"}]
a_, e_, _o = kos(erken, sure=1.6)
out["erken"] = {"z1_y": round(a_["z1"].kayit[-1]["y"], 2),
                "efekt": [(e["tur"], round(e["t"], 2)) for e in e_ if e["tur"] in ("kalkan_blok", "zombi_vurus")],
                "s1": sorted({r["anim"].split(".")[-1] for k in a_["s1"].kayit for r in k["tepki"]})}
out["hata"] = {"menzil": hata_mi(lambda: kos([{"t": 1.0, "aktor": "z1", "saldir": "s1"}],
                                             {"z1": {"yaratik": "zombi", "konum": [0.0, 1.5], "aci": 180}}, sure=1.2)),
               "kalkansiz": hata_mi(lambda: kos([{"t": 0.5, "aktor": "z1", "kalkan_kaldir": 1.0}], sure=1.0)),
               "yaratikta": hata_mi(lambda: kos([], {"z1": {"yaratik": "zombi", "konum": [0, 2], "kalkan": True}}, sure=0.2))}

# 7. kurulum ve baglanti
kur = open("arac/arac_kur.sh", encoding="utf-8").read()
out["kurulum"] = {"ici": "KALKAN_ICI=assets/minecraft/textures/entity/shield/shield_base_nopattern.png" in kur,
                  "tek": 'unzip -q -o "$gecici/client.jar" "$KALKAN_ICI" -d "$gecici/kalkan_ac"' in kur,
                  "ozet": '[ "$s1" != "$KOYLU_SHA1" ] || [ "$s256" != "$KOYLU_SHA256" ]' in kur.split("Kalkan dokusu")[1],
                  "ortam": 'export KALKAN_DOKU="$PAKET/kalkan"' in kur}
bf_ = open("arac/blender_film.py", encoding="utf-8").read()
ses = open("arac/film_ses.py", encoding="utf-8").read()
out["baglanti"] = {"kur": "kalkan_kur(bpy, aktorler, kemik_nesne, aktor_ince, kam_iz)" in bf_,
                   "kol": "ezme = dict(ezme, **KF.kol_durusu(" in bf_,
                   "sendele": ('KF.sendeleme_pozu(k["t"] - k["sendele"])' in bf_
                               and "ez_ = [ez_[i] + sd_ek[kem][i] for i in range(3)]" in bf_
                               and "geri_itme_izi" not in bf_),
                   "ses": 'e["tur"] == "kalkan_blok"' in ses and 'e["tur"] == "zombi_vurus"' in ses}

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
m = mutant("arac/kalkan_film.py", "k_gec", [("GECIKME = 0.25 ", "GECIKME = 0.0 ")])
mut["gecikme"] = m.etkin(1.0, [(0.9, 3.0)])
m = mutant("arac/kalkan_film.py", "k_aci", [("ACI = 90.0 ", "ACI = 180.0 ")])
mut["aci"] = m.bloklar(0, 0, (0, 0), (0, -5))
m = mutant("arac/kalkan_film.py", "k_yumusak", [("    return SENDELE_YOL * s * s * (3.0 - 2.0 * s)", "    return SENDELE_YOL * s")])
mut["yumusak"] = sendele_olc(m)["ilk_hiz"]
m = mutant("arac/kalkan_film.py", "k_sol", [("Y._otele(-tx / 16.0, ty / 16.0, tz / 16.0),", "Y._otele(tx / 16.0, ty / 16.0, tz / 16.0),")])
mut["sol"] = [round(v * 16, 3) for v in Y.java_blender(Y._uygula(m.el_matrisi(False, False), (0.0, 0.0, 0.0)))]
out["mut"] = mut
print(json.dumps(out))
`;
const r = JSON.parse(execFileSync("python3", ["-B", "-c", py], { encoding: "utf8", maxBuffer: 1 << 26 }));

console.log("1. sabitler (BlocksAttacks, ProjectileDeflection, blockedByItem, Mob)");
kontrol("0,25 sn, 90 derece, ok hiz * -0,1, sendeleme 0,6, menzil 0,828286, zombi 3",
        JSON.stringify(r.sabit) === "[0.25,90,-0.1,0.6,0.828286,3]", JSON.stringify(r.sabit));

console.log("2. aci (applyItemBlocking)");
const a = r.aci;
kontrol("onden ve 89 derecede karsilar; 91 derece ve arkadan karsilamaz",
        a.on && a["89"] && !a["91"] && !a.arka, JSON.stringify(a));
kontrol("basin donusu sayilir (bas 60 derece yanda: arkadan sayilan yon karsilanir)", a.bas, JSON.stringify(a));

console.log("3. kol (poseBlockingArm, ITEM)");
const k = r.kol;
kontrol("kaldirikken sol kol (-54, 30, 0)", JSON.stringify(k.kalkik) === "[-54,30,0]", JSON.stringify(k.kalkik));
kontrol("bas egimi 25'te, donusu 30'da kesilir", JSON.stringify(k.kesik) === "[-29,60,0]", JSON.stringify(k.kesik));
kontrol("kaldirmazken sag kolun ITEM durusu gibi -18", Math.abs(k.item[0] + 18) < 1e-9, JSON.stringify(k.item));

console.log("4. sendeleme (oyunun geri itmesi yerine; kullanici 2026-11-30)");
const g = r.sendele;
kontrol("0,55 sn'de 0,6 blok geri, yarida 0,3, sonra durur", JSON.stringify(g.yol) === "[0,0.3,0.6,0.6]", JSON.stringify(g.yol));
kontrol("durarak baslar (ilk 0,05 sn'de < 0,5 blok/sn), ivme <= 18 blok/sn^2", g.ilk_hiz < 0.5 && g.ivme <= 18,
        JSON.stringify([g.ilk_hiz, g.ivme]));
kontrol("0,06 sn'de tepe: bel -18 geri (4 yana), bas -15; kollar -20, +-45 dengeye (1. bolumun sendele pozu)",
        JSON.stringify(g.tepe) === '{"waist":[-18,0,4],"head":[-15,0,0],"rightArm":[-20,0,45],"leftArm":[-20,0,-45]}',
        JSON.stringify(g.tepe));
kontrol("acilar film_poz.py'deki sendele pozunun tepesiyle ayni", g.film_pozu, JSON.stringify(g.film_pozu));
kontrol("0,8 sn'de yumusakca sifir (bitmeden hemen once < 0,01 derece)", g.son[0] < 0.01 && JSON.stringify(g.son[1]) === "{}",
        JSON.stringify(g.son));

console.log("5. elde (translateToHand, ItemInHandLayer, ItemTransform, ozel model)");
kontrol("tasirken kalkanin merkezi (-8, 0, 16) px: sol kolun dis kenari, elle omuz arasi",
        JSON.stringify(r.el) === "[-8,0,16]", JSON.stringify(r.el));

console.log("6. zaman cizelgesi");
const c = r.cizelge;
kontrol("onden vuran zombi karsilanir ve sendeler: 1,3 -> 1,9, yerden hic kesilmez",
        c.z1_y === 1.9 && c.z1_tepe === 0 && c.efekt.some(e => e[0] === "kalkan_blok" && e[1] === 1),
        JSON.stringify([c.z1_y, c.z1_tepe, c.efekt]));
kontrol("sendeleme pozu 1,0-1,8 sn kayitta, yolun ivmesi <= 18 blok/sn^2",
        JSON.stringify(c.z1_sendele) === "[1]" && c.z1_aralik[0] === 1 && c.z1_aralik[1] < 1.8 + 1e-9
        && c.z1_aralik[1] > 1.7 && c.z1_ivme <= 18, JSON.stringify([c.z1_sendele, c.z1_aralik, c.z1_ivme]));
kontrol("arkadan vuran zombi askere isler (darbe)", JSON.stringify(c.s1) === '[["darbe",1.2]]' &&
        c.efekt.some(e => e[0] === "zombi_vurus" && e[1] === 1.2), JSON.stringify(c.s1));
kontrol("ok kalkandan seker (kalkan sesi), kalkanin onunde yere saplanir",
        c.ok[0] === "saplandi" && c.ok[3] === 0 && c.ok[2] > 0.5 && c.ok[2] < 3 &&
        c.efekt.filter(e => e[0] === "kalkan_blok").length === 2, JSON.stringify(c.ok));
kontrol("kalkan kaldirildiktan 0,25 sn dolmadan karsilamaz (0,1 sn sonra vurus isler, zombi sendelemez)",
        r.erken.z1_y === 1.3 && JSON.stringify(r.erken.efekt) === '[["zombi_vurus",1]]'
        && JSON.stringify(r.erken.s1) === '["darbe"]', JSON.stringify(r.erken));
const h = r.hata;
kontrol("menzil disi vurus, kalkansiz kaldirma, yaratikta kalkan HATA",
        h.menzil && h.menzil.includes("menzilde degil") && h.kalkansiz && h.kalkansiz.includes("kalkan yok")
        && h.yaratikta && h.yaratikta.includes("insan"), JSON.stringify(h));

console.log("7. kurulum ve baglanti");
kontrol("arac_kur.sh kalkan dokusunu ayni resmi JAR'dan, iki ozetle, tek dosya olarak kurar",
        Object.values(r.kurulum).every(x => x), JSON.stringify(r.kurulum));
const izli = execFileSync("git", ["ls-files"], { cwd: KOK, encoding: "utf8" }).split("\n")
  .filter(f => /shield_base|client\.jar/.test(f));
kontrol("Mojang kalkan dokusu ve JAR depoda yok", izli.length === 0, izli.join(", "));
kontrol("Blender: kalkan_kur, sol kol ezmesi, sendeleme pozu (zombinin kollarina da), kalkan ve zombi sesi; eski geri itme yok",
        Object.values(r.baglanti).every(x => x),
        JSON.stringify(r.baglanti));
const harita = readFileSync(KOK + "FILM_YETENEK_HARITASI.md", "utf8");
kontrol("yetenek haritasinda kalkan kaydi", harita.includes("kalkan_film.py"));

console.log("8. mutasyon: test isiriyor");
kontrol("gecikme 0 olunca kaldirilir kaldirilmaz karsilar", r.mut.gecikme === true, String(r.mut.gecikme));
kontrol("aci 180 olunca arkadan gelen de karsilanir", r.mut.aci === true, String(r.mut.aci));
kontrol("yumusak baslangic kaldirilinca ilk hiz 0,5 blok/sn'yi asiyor", r.mut.yumusak > 0.5, String(r.mut.yumusak));
kontrol("sol elin x isareti kalkinca kalkan baska yerde", JSON.stringify(r.mut.sol) !== "[-8,0,16]", JSON.stringify(r.mut.sol));

console.log(hata ? "\n>>> SORUN VAR" : "\n>>> Kalkan: oyunun kalkani, blok durusu, ok sekmesi ve sendeleme");
process.exit(hata ? 1 : 0);
