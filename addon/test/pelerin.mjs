/* PELERIN -- arac/pelerin.py + blender_film.py (Omer'in zirhi)       2026-11-30

   Kullanici (2026-11-29): "Her seyi onayliyorum" (zirh taslak 3; pelerinin
   oyunun formuluyle sallanmasi). Kural Java 26.3 JAR'indan okundu
   (REFERANS_MOJANG_KILAVUZ.md "Pelerin"). Blender gerekmez.

   1. sabitler oyununkiler (moveCloak, extractCapeState, setupAnim, updateBob,
      LocalPlayer.move)
   2. duran aktorde pelerin dinlenmede: X 6 derece, baska donus yok
   3. yuruyen aktor: gecikme 4 tik (0,25'lik yaklasmanin denge noktasi), lean
      = 400 x hiz (blok/tik), ilk karede de (film oncesi uzatma); adim
      cirpmasi genligi 32 x 0,1 = 3,2 derece
   4. yon: ileri yuruyende pelerinin ucu ARKAYA, sola kayanda SAGA gider; geri
      yuruyende one gelmez (lean 0'da kirpilir)
   5. dikey: yukselirken flap -6, duserken artar
   6. atlama: 10 bloktan buyuk sicramada pelerin konuma atlar (savrulmaz);
      5 blokta savrulur (esik)
   7. gorunur olan aktor yeni varlik: gizliyken baska yerde duruyor olsa da
      pelerin savrulmaz
   8. Euler: donus() ZYX ayristirmasi matrisi bire bir kurar; film aracinin
      cevirisi (bb_mat) Java donusunun ic uzaydaki karsiligi (T R T^-1)
   9. film araci: zirhli aktorun kaydinda "yerde" var (zirhsizde yok),
      pelerin bos nesnesi govdeye bagli, kare kare donus yaziliyor;
      omer_zirh'te pelerin body'nin alt kemigi ve pivotu pelerinin ust kenari
  10. mutasyon: yaklasma 0,5, isaret, atlama, yeni varlik, film oncesi
      uzatma ve cizilen konum (tik ara degeri yerine) bozulunca ilgili
      kontrol dusuyor */
import { execFileSync } from "node:child_process";

let hata = false;
const kontrol = (ad, gecti, detay = "") => {
  if (!gecti) hata = true;
  console.log("  " + (gecti ? "✓" : "✗") + " " + ad + (detay ? "  ::  " + detay : ""));
};
const KOK = new URL("..", import.meta.url).pathname;
const py = `
import json, sys, os, math, types, random
sys.dont_write_bytecode = True
sys.path.insert(0, ${JSON.stringify(KOK + "arac")})
os.chdir(${JSON.stringify(KOK)})
import pelerin as PL
out = {}

def kayit(fn, sure=3.0, fps=24, aci=0.0, gor=None):
    r = []
    for f in range(int(round(sure * fps)) + 1):
        t = f / fps
        x, y, z = fn(t)
        r.append({"t": t, "x": x, "y": y, "z": z, "aci": aci, "yerde": z <= 1e-9,
                  "gorunur": True if gor is None else gor(t)})
    return r

def olc(M):
    o = {}
    # 1. sabitler
    o["sabit"] = [M.YAKLASMA, M.ATLAMA, M.BOB_SINIR, M.BOB_YAKLASMA, M.YER_SURTUNME, M.HAVA_SURTUNME,
                  M.YURUME_KAT, M.DINLENME, list(M.FLAP), list(M.LEAN), list(M.LEAN2),
                  M.CIRPMA_FREKANS, M.CIRPMA_GENLIK, M.TIK]
    # 2. duran
    iz = M.iz(kayit(lambda t: (0.0, 0.0, 0.0)))
    o["duran"] = max(max(abs(v) for v in i) for i in iz)
    o["duran_euler"] = [round(v, 9) + 0.0 for v in M.donus(*iz[-1])]
    # 3. yuruyen: 4,3 blok/sn ileri (+y, aci 0)
    v = 4.3
    iz = M.iz(kayit(lambda t: (0.0, v * t, 0.0)))
    o["yuru_ilk"] = iz[0][1]
    o["yuru_lean"] = [min(i[1] for i in iz), max(i[1] for i in iz)]
    o["yuru_bek"] = 400.0 * v / 20.0
    fl = [i[0] for i in iz[24:]]
    o["cirpma"] = [min(fl), max(fl)]
    # 4. yon
    def uc(i):
        m = M.matris(*i)
        return [m[r][1] * 20.5 for r in range(3)]   # pelerinin alt ucu (Java: y asagi, +z arka, +x sol)
    o["ileri_uc"] = uc(iz[-1])
    iz_s = M.iz(kayit(lambda t: (-v * t, 0.0, 0.0)))      # film: sol = -x (aci 0)
    o["sol"] = [iz_s[-1][2], uc(iz_s[-1])]
    iz_r = M.iz(kayit(lambda t: (v * t, 0.0, 0.0)))
    o["sag"] = [iz_r[-1][2], uc(iz_r[-1])]
    iz_g = M.iz(kayit(lambda t: (0.0, -v * t, 0.0)))
    o["geri"] = max(i[1] for i in iz_g)
    # aci 90: ileri -x; ileri yuruyen yine arkaya
    iz_d = M.iz(kayit(lambda t: (-v * t, 0.0, 0.0), aci=90.0))
    o["donuk"] = [iz_d[-1][1], iz_d[-1][2]]
    # 5. dikey: oyunun ziplamasi (0,42; (v - 0,08) * 0,98)
    def zip_(t):
        z, vz = 0.0, 0.42
        for _ in range(int(t * 20)):
            z += vz
            vz = (vz - 0.08) * 0.98
            if z < 0:
                z, vz = 0.0, 0.0
        return (0.0, 0.0, max(0.0, z))
    iz_z = M.iz(kayit(zip_, sure=1.5))
    o["zip"] = [min(i[0] for i in iz_z[:8]), max(i[0] for i in iz_z[8:16])]
    # 6. atlama: 1. sn'de 12 ve 5 blok ileri sicrama, sonra durur
    for ad, mes in (("atla12", 12.0), ("atla5", 5.0)):
        iz_a = M.iz(kayit(lambda t, m_=mes: (0.0, m_ if t >= 1.0 else 0.0, 0.0)))
        o[ad] = max(i[1] for i in iz_a)
    # 7. gorunur: 1. sn'ye kadar gizli ve 5 blok geride, sonra gorunur ve duruyor
    iz_v = M.iz(kayit(lambda t: (0.0, 0.0 if t >= 1.0 else -5.0, 0.0), gor=lambda t: t >= 1.0))
    o["gorunur"] = max(i[1] for i, t in zip(iz_v, [f / 24 for f in range(len(iz_v))]) if t >= 1.0)
    return o

out["asil"] = olc(PL)

# 8. Euler ve film cevirisi
import bedrock_onizleme as B
rnd = random.Random(7)
hata_m, hata_bb = 0.0, 0.0
def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
T = [[-1, 0, 0], [0, -1, 0], [0, 0, 1]]                 # Java -> ic uzay (x ve y ters)
for _ in range(400):
    fl, le, l2 = rnd.uniform(-6, 35), rnd.uniform(0, 150), rnd.uniform(-20, 20)
    m = PL.matris(fl, le, l2)
    x, y, z = [math.radians(a) for a in PL.donus(fl, le, l2)]
    r = mm(mm(PL._rz(z), PL._ry(y)), PL._rx(x))
    hata_m = max(hata_m, max(abs(r[i][j] - m[i][j]) for i in range(3) for j in range(3)))
    bb = B.bb_mat(PL.donus(fl, le, l2))
    ic = mm(mm(T, m), T)
    hata_bb = max(hata_bb, max(abs(bb[i][j] - ic[i][j]) for i in range(3) for j in range(3)))
out["euler"] = [hata_m, hata_bb]

# 9. film araci
import blender_film as BF, omer_zirh as OZ
src = open("arac/blender_film.py", encoding="utf-8").read()
out["kaynak"] = {
    "bos": 'pe = bpy.data.objects.new("%s_%s" % (ad, PL.KEMIK), None)' in src and "pe.parent = kn[hedef]" in src,
    "bagla": "if sira == zirh_sira and kem == PL.KEMIK:" in src and "ob.parent = pelerin_nesne[ad][0]" in src,
    "iz": "pel_iz = PL.iz(a.kayit) if ad in pelerin_nesne else None" in src,
    "kare": "PL.donus(*pel_iz[f])" in src and 'tampona(pe, "rotation_quaternion", f + 1, q_pe)' in src,
}
_a, geo = OZ.atlas_ve_geometri()
kem = {b["name"]: b for b in geo["minecraft:geometry"][0]["bones"]}
pk = kem.get("pelerin", {})
kup = pk.get("cubes", [{}])[0]
out["kemik"] = {"ebeveyn": pk.get("parent"), "pivot": pk.get("pivot"),
                "ust": [kup["origin"][1] + kup["size"][1], kup["origin"][2]] if kup else None}
setler = B.oku(BF.HAREKET)["setler"]
anims = {}
anims.update(B.oku(BF.ANIM_WOM)["animations"]); anims.update(B.oku(BF.ANIM_AKTOR)["animations"])
sen = {"fps": 24, "sure": 4.0, "akici": True,
       "aktorler": {"o": {"skin": "kaynak_doku/aktor/omer.png", "zirh": "omer", "konum": [0, 0], "aci": 0},
                    "b": {"skin": "kaynak_doku/aktor/omer.png", "konum": [3, 0], "aci": 0}},
       "olaylar": [{"t": 0.5, "aktor": "o", "git": [0, 8]}],
       "kamera": [{"t": 0.0, "aci": "genis", "a": "o", "b": "o"}]}
akt, _e, _y, _s = BF.zaman_cizelgesi(sen, setler, dict(anims, **BF.film_pozlari(True)))
k = akt["o"].kayit
iz = PL.iz(k)
out["cizelge"] = {"yerde": all("yerde" in r for r in k), "zirhsiz": any("yerde" in r for r in akt["b"].kayit),
                  "ilk": PL.donus(*iz[0])[0], "en_buyuk": max(PL.donus(*i)[0] for i in iz),
                  "son": PL.donus(*iz[-1])[0]}

# 10. mutasyon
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
mut["yaklasma"] = olc(mutant("arac/pelerin.py", "p_yak", [("YAKLASMA = 0.25", "YAKLASMA = 0.5")]))["yuru_lean"]
mut["isaret"] = olc(mutant("arac/pelerin.py", "p_isaret",
                          [("lean = _sinir(-(d[0] * ileri[0] + d[1] * ileri[1]) * 100.0, LEAN)",
                            "lean = _sinir((d[0] * ileri[0] + d[1] * ileri[1]) * 100.0, LEAN)")]))["yuru_lean"]
mut["atlama"] = olc(mutant("arac/pelerin.py", "p_atla", [("if d > ATLAMA or d < -ATLAMA:", "if False:")]))["atla12"]
mut["yeni"] = olc(mutant("arac/pelerin.py", "p_yeni", [("        if not gor or not onceki_gor:", "        if not gor:")]))["gorunur"]
mut["uzatma"] = olc(mutant("arac/pelerin.py", "p_uzat", [("ON_TIK = 40 ", "ON_TIK = 0 ")]))["yuru_ilk"]
mut["konum"] = olc(mutant("arac/pelerin.py", "p_konum",
                         [("    _p, _pon, C, CO, B, BO, W, WO = tik[k]\\n",
                           "    _p, _pon, C, CO, B, BO, W, WO = tik[k]\\n"
                           "    konum = [_pon[i] + (_p[i] - _pon[i]) * pt for i in range(3)]\\n")]))["atla12"]
out["mut"] = mut
print(json.dumps(out))
`;
const r = JSON.parse(execFileSync("python3", ["-B", "-c", py], { encoding: "utf8", maxBuffer: 1 << 26 }));
const a = r.asil;
const yakin = (x, y, e = 1e-6) => Math.abs(x - y) <= e;

console.log("1. sabitler oyununkiler");
kontrol("0,25 yaklasma, 10 blok atlama, bob 0,1 / 0,4, surtunme 0,546 / 0,91, yurume 0,6",
        JSON.stringify(a.sabit.slice(0, 7)) === JSON.stringify([0.25, 10, 0.1, 0.4, 0.546, 0.91, 0.6]), JSON.stringify(a.sabit));
kontrol("dinlenme 6, flap -6..32, lean 0..150, lean2 -20..20, cirpma sin(6 w) x 32, 20 tik/sn",
        JSON.stringify(a.sabit.slice(7)) === JSON.stringify([6, [-6, 32], [0, 150], [-20, 20], 6, 32, 20]),
        JSON.stringify(a.sabit.slice(7)));

console.log("2. duran aktor");
kontrol("flap, lean, lean2 hep 0", a.duran === 0, String(a.duran));
kontrol("donus yalniz X 6 derece", JSON.stringify(a.duran_euler) === JSON.stringify([6, 0, 0]), JSON.stringify(a.duran_euler));

console.log("3. yuruyen aktor (4,3 blok/sn)");
kontrol("lean = 400 x hiz (4 tik gecikme), ilk karede de", yakin(a.yuru_ilk, a.yuru_bek, 0.05),
        a.yuru_ilk.toFixed(3) + " / " + a.yuru_bek);
kontrol("yururken lean sabit", yakin(a.yuru_lean[0], a.yuru_bek, 0.05) && yakin(a.yuru_lean[1], a.yuru_bek, 0.05),
        JSON.stringify(a.yuru_lean));
kontrol("adim cirpmasi +-3,2 derece (32 x 0,1)", yakin(a.cirpma[0], -3.2, 0.05) && yakin(a.cirpma[1], 3.2, 0.05),
        JSON.stringify(a.cirpma.map(x => +x.toFixed(3))));

console.log("4. yon");
kontrol("ileri yuruyende ucu arkada (Java +z) ve asagida", a.ileri_uc[2] > 10 && a.ileri_uc[1] > 5,
        JSON.stringify(a.ileri_uc.map(x => +x.toFixed(2))));
kontrol("sola kayanda lean2 +20, ucu modelin SAGINDA (Java -x)", yakin(a.sol[0], 20) && a.sol[1][0] < -1,
        JSON.stringify([a.sol[0], a.sol[1].map(x => +x.toFixed(2))]));
kontrol("saga kayanda lean2 -20, ucu modelin SOLUNDA (Java +x)", yakin(a.sag[0], -20) && a.sag[1][0] > 1,
        JSON.stringify([a.sag[0], a.sag[1].map(x => +x.toFixed(2))]));
kontrol("geri yuruyende one gelmiyor (lean 0)", a.geri === 0, String(a.geri));
kontrol("govde 90 derece donukken de ileri yuruyen arkaya", yakin(a.donuk[0], a.yuru_bek, 0.05) && yakin(a.donuk[1], 0, 1e-6),
        JSON.stringify(a.donuk));

console.log("5. dikey");
kontrol("yukselirken flap -6, duserken artiyor", yakin(a.zip[0], -6) && a.zip[1] > 3, JSON.stringify(a.zip));

console.log("6. atlama");
kontrol("12 blokluk sicramada savrulmuyor (konuma atliyor)", a.atla12 < 1, String(a.atla12));
kontrol("5 blokluk sicramada savruluyor (esik 10 blok)", a.atla5 > 100, String(a.atla5));

console.log("7. gorunur olan aktor yeni varlik");
kontrol("gizliyken 5 blok geride duran aktor gorununce pelerin savrulmuyor", a.gorunur < 1, String(a.gorunur));

console.log("8. Euler ve film cevirisi");
kontrol("ZYX ayristirmasi matrisi kuruyor", r.euler[0] < 1e-9, String(r.euler[0]));
kontrol("bb_mat(donus) = T R T^-1 (Java isareti film aracinda dogru)", r.euler[1] < 1e-9, String(r.euler[1]));

console.log("9. film araci");
kontrol("pelerin bos nesnesi govdeye bagli", r.kaynak.bos);
kontrol("pelerin parcasi o nesneye bagli (yalniz zirhin pelerin kemigi)", r.kaynak.bagla);
kontrol("iz aktor kaydindan, kare kare donus yaziliyor", r.kaynak.iz && r.kaynak.kare, JSON.stringify(r.kaynak));
kontrol("omer_zirh: pelerin body'nin alt kemigi, pivot pelerinin ust on kenari",
        r.kemik.ebeveyn === "body" && r.kemik.ust && r.kemik.pivot[1] === r.kemik.ust[0] && r.kemik.pivot[2] === r.kemik.ust[1],
        JSON.stringify(r.kemik));
kontrol("zirhli aktorun kaydinda yerde var, zirhsizde yok", r.cizelge.yerde && !r.cizelge.zirhsiz,
        JSON.stringify([r.cizelge.yerde, r.cizelge.zirhsiz]));
kontrol("filmde: duruyor 6, yururken ~50, durunca 6", yakin(r.cizelge.ilk, 6, 1e-6) && r.cizelge.en_buyuk > 45
        && r.cizelge.en_buyuk < 56 && yakin(r.cizelge.son, 6, 0.1),
        JSON.stringify([r.cizelge.ilk, r.cizelge.en_buyuk, r.cizelge.son].map(x => +x.toFixed(2))));

console.log("10. mutasyon: test isiriyor");
kontrol("yaklasma 0,5 olunca lean 400 x hiz degil", !yakin(r.mut.yaklasma[1], a.yuru_bek, 0.05), JSON.stringify(r.mut.yaklasma));
kontrol("isaret ters olunca ileri yuruyende lean 0", r.mut.isaret[1] === 0, JSON.stringify(r.mut.isaret));
kontrol("atlama kaldirilinca 12 blokta savruluyor", r.mut.atlama > 100, String(r.mut.atlama));
kontrol("yeni varlik kurali kaldirilinca gorununce savruluyor", r.mut.yeni > 1, String(r.mut.yeni));
kontrol("film oncesi uzatma kaldirilinca ilk karede lean dusuk", r.mut.uzatma < a.yuru_bek - 10, String(r.mut.uzatma));
kontrol("konum tik ara degerinden alininca 12 blokta savruluyor", r.mut.konum > 100, String(r.mut.konum));

console.log(hata ? "\n>>> SORUN VAR" : "\n>>> Pelerin oyunun formuluyle sallaniyor: gecikme, yon, dikey, atlama, yeni varlik, film baglantisi");
process.exit(hata ? 1 : 0);
