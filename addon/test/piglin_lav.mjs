/* PIGLIN VE LAV KOYU -- arac/piglin_film.py + lav_koyu.py + blender_film.py   2026-12-05

   Kullanici (2026-12-05): "3. bolumde anlasilacak bir tane sahne: piglinler,
   bir tane capa atiyor; kafasinin ustunde soru isareti var, neye takildigini
   ogrenmeye calisiyor ama tabii lava giremez; lavin altini goruyoruz, lavin
   altinda da Satanachia'nin iskeletinin bazi bolgelerini." Secenekli soruda:
   iri insan iskeleti, capa kemige takiliyor. Sayilar Java 26.3 JAR'indan
   (REFERANS_MOJANG_KILAVUZ.md "Piglin" ve "Nether ve lav"). Blender gerekmez.

   1. piglin modeli: bas 10x8x8, iki kulak +-30 derece, kollar/bacaklar, 64x64;
      aktorun kemik adlari; esya pivotlari aktorle ayni
   2. kulak formulu (AbstractPiglinModel.setupAnim), savurus (WHACK, 6 tik),
      ITEM kolu -18 derece
   3. takilma: vurus aninda durus donar; cekistirmede capanin ucu <= 1,5 px
      kayar; birakinca 0,4 sn'de sifir, sonra ezme yok
   4. soru isareti: glifin her pikseli iki katmanda (on + golge 1 px saga, asagi)
   5. tablolar: can 16, boy 0,6 x 1,95 (goz 1,79), tur listesi, insansi
   6. lav koyu: lavin ustu 14/16, her lav sutununun altinda taban, lavin yani
      hep lav ya da kati blok; Nether sisi ve lav sisi JAR'daki sayilar; ustel
      sisin 2 ve 3 blokta oyunun dogrusal sisine yakinligi
   7. iskelet: orta parmak topragin tam 3 px ustune cikar, takilma noktasi
      kiyida (lavda degil), lava 0,3 blok; lavin ustune yalniz parmaklar cikar,
      havada voksel yok; kafatasi, kaburga, legen lavin icinde gorunur
   8. capanin ucu takilma noktasina oturtulabilir: savurusun ucu parmaklarin
      arasinda (yandaki parmaklardan alcak degil, ortadakinden alcak)
   9. baglanti: mekan kaydi, lav dokusu (20 kare, 2 tik, gidip gelen), Blender
      kurulumlari; Mojang dosyalari depoda yok; yetenek haritasi
  10. mutasyon: cekistirmede kol dengelenmezse uc kayar; takilma lava kayarsa
      kiyi kontrolu duser; sis yogunlugu 1 olunca oyunun sisinden uzaklasir */
import { execFileSync } from "node:child_process";
import { readFileSync } from "node:fs";

let hata = false;
const kontrol = (ad, gecti, detay = "") => {
  if (!gecti) hata = true;
  console.log("  " + (gecti ? "✓" : "✗") + " " + ad + (detay ? "  ::  " + detay : ""));
};
const KOK = new URL("..", import.meta.url).pathname;
const py = `
import json, sys, os, math
sys.dont_write_bytecode = True
sys.path.insert(0, ${JSON.stringify(KOK + "arac")})
os.chdir(${JSON.stringify(KOK)})
import piglin_film as P, lav_koyu as L, olum, ok_film, yaratik_film as YF, mekan as MK, blok_kur as BK
out = {}

# 1. model
g = P.geo()["minecraft:geometry"][0]
kem = {b["name"]: b for b in g["bones"]}
bas = kem["head"]["cubes"][0]
out["model"] = {"doku": [g["description"]["texture_width"], g["description"]["texture_height"]],
                "bas": bas["size"],
                "kulak": [kem["rightEar"].get("rotation"), kem["leftEar"].get("rotation"),
                          kem["rightEar"]["parent"], kem["leftEar"]["parent"]],
                "kemikler": sorted(kem)}

# 2. kulak ve savurus
k0 = P.kulaklar(0.0)
k1 = P.kulaklar(0.5, 3.0, 0.6)
a1, g1 = 0.5 * 20 * 0.1 + 3.0 * 0.5, 0.08 + 0.6 * 0.4
out["kulak"] = [round(k0["rightEar"][2] - (30 + math.degrees(0.08)), 6),
                round(k0["leftEar"][2] - (-30 - math.degrees(0.08)), 6),
                round(k1["rightEar"][2] - math.degrees(math.radians(30) + math.cos(a1) * g1), 6),
                round(k1["leftEar"][2] - math.degrees(-math.radians(30) - math.cos(a1 * 1.2) * g1), 6)]
s = 0.5
gy = math.sin(math.sqrt(s) * 2 * math.pi) * 0.2
sv = P.savurus(s, 0.0)
out["savurus"] = [P.SAVURUS, round(sv["body"][1] - math.degrees(gy), 6), round(P.ITEM_KOL_X, 6),
                  round(sv["rightArm"][2] - math.degrees(-0.4 * math.sin(s * math.pi)), 6)]

# 3. takilma, cekistirme, birakma
ol = [{"t": 1.0, "aktor": "p", "capa": True, "takil": 3.0}, {"t": 1.6, "aktor": "p", "cek": True},
      {"t": 3.0, "aktor": "p", "birak": True}]
tv = 1.0 + P.VURUS_S * P.SAVURUS
uc0 = P.capa_ucu(P.kol_durusu(tv + 0.01, ol, "p"))
kayma = 0.0
for i in range(51):
    u = P.capa_ucu(P.kol_durusu(1.6 + 0.5 * i / 50, ol, "p"))
    kayma = max(kayma, math.dist(u, uc0) * 16)
yarim = P.kol_durusu(3.0 + P.BIRAK_SURE / 2, ol, "p")
once = P.kol_durusu(3.0 - 1e-6, ol, "p")
out["takil"] = {"don": P.kol_durusu(tv + 0.01, ol, "p") == P.kol_durusu(tv + 0.4, ol, "p"),
                "kayma_px": round(kayma, 3),
                "yarim": round(yarim["rightArm"][0] / once["rightArm"][0], 4),
                "sonra": P.kol_durusu(3.0 + P.BIRAK_SURE + 0.01, ol, "p"),
                "item": P.kol_durusu(0.5, ol, "p")}

# 4. soru isareti
kup = P.soru_kupleri()
dolu = sum(r.count("#") for r in P.SORU_GLIF)
on = sorted((round(x, 4), round(z, 4)) for x, z, y, e, k in kup if k == 0)
gl = sorted((round(x - P.SORU_PIKSEL, 4), round(z + P.SORU_PIKSEL, 4)) for x, z, y, e, k in kup if k == 1)
out["soru"] = [len(kup) == 2 * dolu, on == gl, P.SORU_GOLGE == (0.25, 0.25, 0.25)]

# 5. tablolar
out["tablo"] = [olum.CAN.get("piglin"), list(ok_film.BOYUT.get("piglin", ())), "piglin" in YF.TURLER,
                "piglin" in YF.INSANSI, list(P.BOY)]

# 6. lav koyu
bl, bilgi = L.koy()
H = {tuple(q["p"]): q["t"] for q in bl}
lavlar = [p for p, t in H.items() if t == "lava"]
taban = all(H.get((x, y - 1, z)) in ("lava", "magma", "netherrack") for x, y, z in lavlar)
yan_acik = [p for p in lavlar for d in ((1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1))
            if H.get((p[0] + d[0], p[1], p[2] + d[2])) is None and abs(p[0] + d[0]) <= L.YARICAP
            and abs(p[2] + d[2]) <= L.YARICAP]
ust_acik = [p for p in lavlar if p[1] == -1 and H.get((p[0], 0, p[2])) is not None]
out["koy"] = {"yuzey": L.LAV_YUZEY, "ys": sorted({p[1] for p in lavlar}), "taban": taban,
              "yan_acik": len(yan_acik), "ust_acik": len(ust_acik), "sayi": len(lavlar),
              "sis": [list(L.LAV_SIS_RENK), L.NETHER_SIS, list(L.NETHER_SIS_ARALIK)],
              "boyut": bilgi["boyut"]}
def sis_farki(sg):
    return max(abs(math.exp(-sg * d) - (1 - d / 5.0)) for d in (2.0, 3.0))
out["sis_farki"] = round(sis_farki(L.LAV_SIS_YOGUNLUK), 4)
kt = bilgi["lav_kutusu"]
out["kutu"] = all(kt["min"][0] <= x and x + 1 <= kt["max"][0] and kt["min"][1] <= -z - 1 and -z <= kt["max"][1]
                  for x, z in bilgi["lav_sutunlari"]) and kt["max"][2] < L.LAV_YUZEY and kt["min"][2] <= -L.DERIN_ORTA

# 7. iskelet
def iskelet_olc(parcalar):
    tk = None
    hava, ustte, lavda = [], set(), set()
    for p in parcalar:
        for vx in p["vokseller"]:
            ks = L.voksel_koseleri(p, vx)
            m = [sum(c[i] for c in ks) / 8 for i in range(3)]
            bx, by, bz = math.floor(m[0]), math.floor(m[2]), math.floor(-m[1])
            t = H.get((bx, by, bz))
            if m[2] > L.LAV_YUZEY:
                ustte.add(p["ad"])
                if t is None and p["ad"] != "sag_el":
                    hava.append(p["ad"])
            if t == "lava":
                lavda.add(p["ad"])
            if t is None and m[2] < 0:
                hava.append(p["ad"])
    return hava, ustte, lavda
hava, ustte, lavda = iskelet_olc(bilgi["iskelet"])
tn = L.takilma_noktasi()
alt = H.get((math.floor(tn[0]), -1, math.floor(-tn[1])))
kenar = min(abs(tn[0] - x) for x, z in bilgi["lav_sutunlari"] if z == math.floor(-tn[1]))
out["iskelet"] = {"takilma": list(tn), "cikis": round(tn[2] / L.PX, 6), "alt": alt, "kenar": round(kenar, 4),
                  "hava": sorted(set(hava)), "ustte": sorted(ustte), "lavda": sorted(lavda)}

# 8. capanin ucu parmaklarin arasinda (savurusun en alt noktasi)
uc = P.capa_ucu(P.savurus(P.VURUS_S, math.radians(45)))
el = next(p for p in bilgi["iskelet"] if p["ad"] == "sag_el")
yan_ust = min(max(c[2] for c in L.voksel_koseleri(el, vx)) for vx in el["vokseller"] if vx[0] in (0, 4) and vx[1] >= 2
              and not any(w[0] == vx[0] and w[1] > vx[1] for w in el["vokseller"]))
out["uc"] = [round(uc[2], 4), round(yan_ust, 4), round(tn[2], 4)]

# 9. baglanti
bf = open("arac/blender_film.py", encoding="utf-8").read()
out["baglanti"] = {"mekan": "lav_koyu" in MK.MEKANLAR,
                   "kareli": BK.KARELI.get("lava_still") == 20 and BK.LAV_KARE_TIK == 2
                             and BK.LAV_SIRA == list(range(20)) + list(range(18, 0, -1)),
                   "sivi": BK.sekil("lava") == "su",
                   "nether": "def nether_kur(" in bf and 'get("boyut") == "nether"' in bf,
                   "hacim": "def lav_hacmi_kur(" in bf and "ShaderNodeVolumeAbsorption" in bf,
                   "iskelet": "def iskelet_kur(" in bf and "iskelet_orgusu" in bf,
                   "lav_akis": "def lav_canlandir(" in bf and "lav_canlandir(bpy, harita)" in bf,
                   "capa": "def capa_kur(" in bf and "def capa_birak_kur(" in bf,
                   "soru": "def soru_kur(" in bf and "def soru_kameraya(" in bf}

# 10. mutasyon
eski = P.cekis_pozu
P.cekis_pozu = lambda poz, geri: dict(poz, waist=[poz["waist"][0] - geri, 0.0, 0.0])
k2 = 0.0
for i in range(51):
    u = P.capa_ucu(P.kol_durusu(1.6 + 0.5 * i / 50, ol, "p"))
    k2 = max(k2, math.dist(u, uc0) * 16)
P.cekis_pozu = eski
P.CEK_BEL = 10.0
k3 = 0.0
for i in range(51):
    u = P.capa_ucu(P.kol_durusu(1.6 + 0.5 * i / 50, ol, "p"))
    k3 = max(k3, math.dist(u, uc0) * 16)
P.CEK_BEL = 4.0
L.TAKILMA = (0.4, -0.5)
tn2 = L.takilma_noktasi()
out["mut"] = {"kayma": round(k2, 3), "bel10": round(k3, 3),
              "kiyi": H.get((math.floor(tn2[0]), -1, math.floor(-tn2[1]))),
              "sis": round(sis_farki(1.0), 4)}
print(json.dumps(out))
`;
const r = JSON.parse(execFileSync("python3", ["-B", "-c", py], { encoding: "utf8", maxBuffer: 1 << 26 }));

console.log("1. piglin modeli (AdultPiglinModel.createBodyLayer)");
const m = r.model;
kontrol("doku 64x64, bas 10x8x8", JSON.stringify(m.doku) === "[64,64]" && JSON.stringify(m.bas) === "[10,8,8]",
        JSON.stringify([m.doku, m.bas]));
kontrol("kulaklar basin cocugu, +-30 derece", m.kulak[2] === "head" && m.kulak[3] === "head"
        && Math.abs(Math.abs(m.kulak[0][2]) - 30) < 1e-6 && Math.abs(Math.abs(m.kulak[1][2]) - 30) < 1e-6
        && Math.sign(m.kulak[0][2]) !== Math.sign(m.kulak[1][2]), JSON.stringify(m.kulak));
kontrol("aktorun kemik adlari (kollar, bacaklar, govde, bel, esya)",
        ["root", "waist", "body", "head", "rightArm", "leftArm", "rightLeg", "leftLeg", "rightItem", "leftItem"]
          .every(k => m.kemikler.includes(k)), m.kemikler.join(","));

console.log("2. kulak formulu ve savurus");
kontrol("kulak: 30 der + cos(a) g, -30 der - cos(1,2 a) g (dururken ve yururken)",
        r.kulak.every(x => Math.abs(x) < 1e-6), JSON.stringify(r.kulak));
kontrol("savurus 6 tik; govde sin(sqrt(s) 2pi) 0,2; kol zRot -0,4 sin(s pi); ITEM -18",
        Math.abs(r.savurus[0] - 0.3) < 1e-9 && Math.abs(r.savurus[1]) < 1e-6 && Math.abs(r.savurus[2] + 18) < 1e-6
        && Math.abs(r.savurus[3]) < 1e-6, JSON.stringify(r.savurus));

console.log("3. takilma, cekistirme, birakma");
const t = r.takil;
kontrol("takiliyken durus donuk", t.don === true);
kontrol("cekistirmede capanin ucu <= 1,5 px kayar", t.kayma_px <= 1.5 && t.kayma_px > 0, String(t.kayma_px));
kontrol("birakinca yarida yarisi (yumusak), 0,4 sn sonra ezme yok", Math.abs(t.yarim - 0.5) < 1e-3
        && JSON.stringify(t.sonra) === "{}", JSON.stringify([t.yarim, t.sonra]));
kontrol("savurustan once ITEM kolu", Math.abs(t.item.rightArm[0] + 18) < 1e-6, JSON.stringify(t.item));

console.log("4. soru isareti (Font: golge 1 px saga ve asagi, renk / 4)");
kontrol("her piksel iki katmanda, golge 1 px kayik, renk 0,25", r.soru.every(x => x), JSON.stringify(r.soru));

console.log("5. tablolar");
kontrol("can 16, boy 0,6 x 1,95 (goz 1,79), turlerde ve insansida",
        r.tablo[0] === 16 && JSON.stringify(r.tablo[1]) === "[0.6,1.95,1.79]" && r.tablo[2] && r.tablo[3]
        && JSON.stringify(r.tablo[4]) === "[0.6,1.95,1.79]", JSON.stringify(r.tablo));

console.log("6. lav koyu");
const k = r.koy;
kontrol("Nether mekani, lavin ustu kiyidan 2 px asagida (14/16)", k.boyut === "nether" && Math.abs(k.yuzey + 0.125) < 1e-9,
        String(k.yuzey));
kontrol("lav 3-4 blok derin, her sutunun altinda taban", JSON.stringify(k.ys) === "[-4,-3,-2,-1]" && k.taban && k.sayi > 300,
        JSON.stringify([k.ys, k.sayi]));
kontrol("lavin yaninda bosluk yok, ustunde blok yok", k.yan_acik === 0 && k.ust_acik === 0,
        JSON.stringify([k.yan_acik, k.ust_acik]));
kontrol("sis: lav 0,6/0,1/0, Nether #330808, 10 -> 96 blok (JAR)",
        JSON.stringify(k.sis) === '[[0.6,0.1,0],"#330808",[10,96]]', JSON.stringify(k.sis));
kontrol("ustel sis 2 ve 3 blokta oyunun dogrusal sisinden <= 0,06 uzak", r.sis_farki <= 0.06, String(r.sis_farki));
kontrol("sis kutusu butun lav sutunlarini kapliyor, ustu lavin altinda", r.kutu === true);

console.log("7. Satanachia'nin iskeleti");
const i = r.iskelet;
kontrol("orta parmak topragin tam 3 px ustune cikiyor", Math.abs(i.cikis - 3) < 1e-6, String(i.cikis));
kontrol("takilma noktasi kiyida (altinda netherrack), lavin kenarina 0,3 blok",
        i.alt === "netherrack" && Math.abs(i.kenar - 0.3) < 1e-6, JSON.stringify([i.alt, i.kenar]));
kontrol("lavin ustune yalniz el cikiyor, havada voksel yok",
        JSON.stringify(i.ustte) === '["sag_el"]' && i.hava.length === 0, JSON.stringify([i.ustte, i.hava]));
kontrol("kafatasi, kaburga, legen ve kol lavin icinde (lav altindan gorunur)",
        ["kafatasi", "kaburga", "legen", "sag_pazu"].every(x => i.lavda.includes(x)), i.lavda.join(","));

console.log("8. capa kemige takilir");
kontrol("savurusun ucu parmaklarin arasinda: yerin ustunde, orta parmaktan alcak",
        r.uc[0] > 0 && r.uc[0] < r.uc[2], JSON.stringify(r.uc));

console.log("9. baglanti");
kontrol("mekan, lav dokusu (20 kare, 2 tik, gidip gelen), Blender kurulumlari",
        Object.values(r.baglanti).every(x => x), JSON.stringify(r.baglanti));
const izli = execFileSync("git", ["ls-files"], { cwd: KOK, encoding: "utf8" }).split("\n")
  .filter(f => /piglin\.png|golden_hoe|lava_still|client\.jar|ascii\.png/.test(f));
kontrol("Mojang dosyalari (piglin, capa, lav, yazi tipi, JAR) depoda yok", izli.length === 0, izli.join(", "));
const harita = readFileSync(KOK + "FILM_YETENEK_HARITASI.md", "utf8");
kontrol("yetenek haritasinda piglin ve lav koyu kaydi", harita.includes("piglin_film.py") && harita.includes("lav_koyu.py"));

console.log("10. mutasyon: test isiriyor");
kontrol("cekistirmede kol dengelenmezse uc en az 0,25 px daha cok kayar", r.mut.kayma >= r.takil.kayma_px + 0.25,
        JSON.stringify([r.mut.kayma, r.takil.kayma_px]));
kontrol("bel 10 derece geri cekilince uc 1,5 px'ten fazla kayar (sinir isiriyor)", r.mut.bel10 > 1.5, String(r.mut.bel10));
kontrol("takilma lava kayinca altinda netherrack yok", r.mut.kiyi !== "netherrack", String(r.mut.kiyi));
kontrol("sis yogunlugu 1 olunca oyunun sisinden 0,06'dan fazla uzak", r.mut.sis > 0.06, String(r.mut.sis));

console.log(hata ? "\n>>> SORUN VAR" : "\n>>> Piglin ve lav koyu: oyunun modeli, savurusu, Nether ve lavin sisi; iskelet kiyida");
process.exit(hata ? 1 : 0);
