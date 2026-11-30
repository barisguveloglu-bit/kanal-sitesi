/* PENCEREDEN ATLAYIS -- mekan.py (blok_kir, tavan) + hareket.py + kirilma.py
   + dovus_efekt.py + blender_film.py                                2026-11-30

   Part 2'nin 7. sahnesi (kullanici onayli): "Baris silahini cikariyor, cami
   kirip asagi atliyor." Zisa'nin ust kati 2,94 blok: oyunun ziplamasi (1,25)
   basi tavana sokardi. Kurallar Java 26.3'ten (REFERANS_MOJANG_KILAVUZ.md
   "Tavana carpma", "Blok kirilmasi"). Blender gerekmez.

   1. blok_kir: bloklar olay aninda kalkar; yanlis bicim, bos yer, kapi ve
      ayni blogu iki kez kirmak HATA
   2. tavan: Zisa'nin odasi 8, lento 8, sacak 9, sokak yok; kutunun kenarina
      tam degmek carpmak degil
   3. tavansiz hesap bire bir eskisi (yorunge, ucus_suresi); tavanla bas
      durur, dusey hiz sifirlanir, sonra -0,0784
   4. ziplama_tavani: acikta None (eski T), odada liste
   5. Part 1'in iki ziplamali senaryosunda hicbir ziplama tavana degmiyor
      (yorungeleri eski hesapla)
   6. oyunun kirilma parcaciklari: tam blok 64, saksi 8; omur 4-40 tik, kenar
      0,1-0,2; hiz siniri; tohumlu; yere iner ve durur; omur + 1 tik gorunur
   7. cam levhasi: Zisa'nin penceresi (2 x 2, normal disari), yon tersine,
      duzlem disi ve paralel yon HATA
   8. pencere sahnesi (kosarak): 2 saksi x 8 parcacik + 64 cam parcasi;
      hicbir cam parcasi bir blogun icinde bitmiyor; Baris hicbir bloga
      girmiyor, basi odada 8'i asmiyor; hareket denetimi temiz; ses
   9. mutasyon: tavan kirpmasi, blogun kalkmasi, en az 2 bolme, levha
      normali, pervaz ve kenar degmesi bozulunca ilgili kontrol dusuyor

   Ilk kosuda test gercek bir sahne hatasi buldu: baslangic (-59,3) arka
   duvardaki kitapligin 0,28 blok icindeydi; bos zemin -59'dan basliyor. */
import { execFileSync } from "node:child_process";

let hata = false;
const kontrol = (ad, gecti, detay = "") => {
  if (!gecti) hata = true;
  console.log("  " + (gecti ? "✓" : "✗") + " " + ad + (detay ? "  ::  " + detay : ""));
};
const KOK = new URL("..", import.meta.url).pathname;
const py = `
import json, sys, os, math, types, tempfile
sys.dont_write_bytecode = True
sys.path.insert(0, ${JSON.stringify(KOK + "arac")})
os.chdir(${JSON.stringify(KOK)})
import mekan as MK, hareket as H, kirilma as KR, dovus_efekt as DE, blok_kur
import blender_film as BF, bedrock_onizleme as B, hareket_denetim as HD
out = {}

def hata_mi(f):
    try:
        f()
        return None
    except ValueError as e_:
        return str(e_)

PENCERE = [(-54, 6, -2), (-54, 7, -2), (-54, 6, -1), (-54, 7, -1)]
SAKSI = [(-53, 6, -2), (-53, 6, -1)]

# 1. blok_kir
def kalkis_olc(mk):
    M = mk.yukle({"mekan": "hanedan", "olaylar": [{"t": 0.4, "aktor": "b", "blok_kir": [list(p) for p in PENCERE + SAKSI]}]})
    return [[M._blok(p, 0.39) is not None, M._blok(p, 0.41) is None] for p in PENCERE + SAKSI]
out["kalkis"] = kalkis_olc(MK)
T0 = MK.yukle({"mekan": "hanedan", "olaylar": []})
kapi = next(p for p, q in T0.harita.items() if q["t"].endswith("_door") and abs(p[0] + 55) <= 2 and abs(p[2]) <= 4)
out["hata"] = {
    "bicim": hata_mi(lambda: MK.kir_olaylari({"olaylar": [{"t": 1, "blok_kir": [1, 2]}]})),
    "yon": hata_mi(lambda: MK.kir_olaylari({"olaylar": [{"t": 1, "blok_kir": [1, 2, 3], "yon": [0, 0]}]})),
    "bos": hata_mi(lambda: MK.ZamanliMekan(T0, [], [], MK.kir_olaylari({"olaylar": [{"t": 1, "blok_kir": [-54, 40, -2]}]}))),
    "kapi": hata_mi(lambda: MK.ZamanliMekan(T0, [], [], MK.kir_olaylari({"olaylar": [{"t": 1, "blok_kir": list(kapi)}]}))),
    "iki_kez": hata_mi(lambda: MK.ZamanliMekan(T0, [], [], MK.kir_olaylari({"olaylar": [
        {"t": 1, "blok_kir": [-54, 6, -2]}, {"t": 2, "blok_kir": [-54, 6, -2]}]}))),
    "tek": hata_mi(lambda: MK.kir_olaylari({"olaylar": [{"t": 1, "blok_kir": [-54, 6, -2]}]})),
}

# 2. tavan
def kucuk_mekan(mk):
    m = mk.Mekan.__new__(mk.Mekan)
    m.harita = {(0, 3, 0): {"p": [0, 3, 0], "t": "stone", "s": {}}}
    m.sutun = {(0, 0): [3]}
    m._kutu = {}
    return m
def tavan_olc(mk):
    m = kucuk_mekan(mk)
    # blok (0, 3, 0): film x 0..1, y -1..0, alti 3. Ayak izi +-0,3
    return {"ortada": m.tavan(0.5, -0.5, 2.0), "degen": m.tavan(1.3, -0.5, 2.0), "biraz": m.tavan(1.29, -0.5, 2.0),
            "ustunde": m.tavan(0.5, -0.5, 3.5), "icinde": m.tavan(0.5, -0.5, 3.2)}
out["tavan_kucuk"] = tavan_olc(MK)
out["tavan_zisa"] = {"oda": T0.tavan(-56.5, 1.0, 5.0625 + 1.8), "lento": T0.tavan(-53.5, 1.0, 6.0 + 1.8),
                     "sacak": T0.tavan(-52.5, 1.0, 6.0 + 1.8), "sokak": T0.tavan(-50.0, 1.0, 1.0 + 1.8)}

# 3. tavansiz hesap bire bir eskisi
def _tikler(z0, v0, n):
    p, v = z0, v0
    for _ in range(n):
        p += v
        v = (v - 0.08) * 0.98
    return p, v
def yorunge_eski(z0, v0, u):
    n = int(max(0.0, u) * 20.0)
    kesir = max(0.0, u) * 20.0 - n
    p, v = _tikler(z0, v0, n)
    return p + v * kesir, v * 20.0
def ucus_eski(z0, zh, v0):
    p, v = z0, v0
    for k in range(400):
        q = p + v
        if v < 0 and q <= zh:
            return (k + (p - zh) / (p - q)) / 20.0
        p, v = q, (v - 0.08) * 0.98
    return 400.0 / 20.0
ayni = True
for z0 in (0.0, 1.0, 5.0625, 6.0):
    for v0 in (0.0, 0.21, 0.42):
        for zh in (z0 - 5.0, z0 - 1.0, z0, z0 + 0.9):
            ayni &= H.ucus_suresi(z0, zh, v0) == ucus_eski(z0, zh, v0)
        for i in range(60):
            u = i * 0.0173
            ayni &= H.yorunge(z0, v0, u) == yorunge_eski(z0, v0, u)
out["eski_ayni"] = ayni
tv = [6.2] * 40
out["tavanli"] = [round(H.yorunge(5.0625, 0.42, k / 20.0, tv)[0], 6) for k in range(7)]
out["tavanli_hiz"] = round(H.yorunge(5.0625, 0.42, 4 / 20.0, tv)[1] / 20.0, 6)
out["ucus"] = [H.ucus_suresi(5.0625, 6.0, 0.42), H.ucus_suresi(5.0625, 6.0, 0.42, tv)]

# 4. ziplama_tavani
acik = BF.ziplama_tavani(T0, [-50.0, 1.0], (-48.5, 1.0), 1.0, 0.42, 1.0, 0.0, 1.8)
oda = BF.ziplama_tavani(T0, [-55.28, 1.0], (-53.5, 1.0), 5.0625, 0.42, 6.0, 1.3, 1.8)
out["zt"] = {"acik": [acik[0] is None, acik[1] == H.ucus_suresi(1.0, 1.0, 0.42)],
             "oda": [oda[0] is not None, oda[1] < H.ucus_suresi(5.0625, 6.0, 0.42)]}

# 5. Part 1: hicbir ziplama tavana degmiyor
setler = B.oku(BF.HAREKET)["setler"]
anims = {}
anims.update(B.oku(BF.ANIM_WOM)["animations"]); anims.update(B.oku(BF.ANIM_AKTOR)["animations"])
asil_zt = BF.ziplama_tavani
kayit_zt = []
def izle_zt(*a, **k):
    r_ = asil_zt(*a, **k)
    kayit_zt.append(r_[0] is None)
    return r_
BF.ziplama_tavani = izle_zt
for ad in ("bolum2_p1_2_ruh.json", "bolum2_p1_3_kulube.json"):
    s_ = B.oku(os.path.join("film", ad))
    BF.zaman_cizelgesi(s_, setler, dict(anims, **BF.film_pozlari(bool(s_.get("akici")))))
BF.ziplama_tavani = asil_zt
out["part1"] = kayit_zt

# 6. oyunun kirilma parcaciklari
tam = KR.parcaciklar((0, 0, 0), [(0, 0, 0, 1, 1, 1)], 1)
saksi = KR.parcaciklar((0, 0, 0), blok_kur.kutular("flower_pot", {}), 1)
HALI = [(0, 0, 0, 1, 1 / 16.0, 1)]
out["parcacik"] = {"tam": len(tam), "saksi": len(saksi), "hali": len(KR.parcaciklar((0, 0, 0), HALI, 1)),
                   "omur": [min(p["omur"] for p in tam), max(p["omur"] for p in tam)],
                   "kenar": [min(p["kenar"] for p in tam), max(p["kenar"] for p in tam)],
                   "yatay": max(math.hypot(p["v0"][0], p["v0"][1]) for p in tam),
                   "dusey": [min(p["v0"][2] for p in tam), max(p["v0"][2] for p in tam)],
                   "tohum": [KR.parcaciklar((0, 0, 0), [(0, 0, 0, 1, 1, 1)], 1) == tam,
                             KR.parcaciklar((0, 0, 0), [(0, 0, 0, 1, 1, 1)], 2) != tam]}
pc = {"p0": [0.5, -0.5, 0.6], "v0": [0.05, 0.0, 0.1], "omur": 30, "kenar": 0.15, "uo": 0, "vo": 0}
iz_ = KR.iz(pc, lambda x, y, z: 0.0)
dur = next(i for i in range(1, len(iz_)) if iz_[i][2] == 0.0)
out["iz"] = {"en_alt": min(q[2] for q in iz_), "durdu": all(iz_[j] == iz_[dur + 1] for j in range(dur + 1, len(iz_))),
             "gorunur": [KR.anlik(pc, iz_, 1.0, 1.0 + 30 / 20.0) is not None, KR.anlik(pc, iz_, 1.0, 1.0 + 31.01 / 20.0) is None,
                         KR.anlik(pc, iz_, 1.0, 0.99) is None]}

# 7. cam levhasi
def levha_olc(kr):
    return {"disari": kr.cam_levhasi(PENCERE, [1, 0]), "iceri": kr.cam_levhasi(PENCERE, [-1, 0])["normal"],
            "duzlem": hata_mi(lambda: kr.cam_levhasi([(-54, 6, -2), (-53, 6, -1)], [1, 0])),
            "paralel": hata_mi(lambda: kr.cam_levhasi(PENCERE, [0, 1]))}
out["levha"] = levha_olc(KR)

# 8. pencere sahnesi
SAHNE = {"fps": 24, "sure": 3.6, "akici": True, "mekan": "hanedan",
         "aktorler": {"b": {"skin": "kaynak_doku/film_aktor/baris_iyilesmis.png", "konum": [-58.6, 1.0], "aci": 270, "kat": 5}},
         "olaylar": [{"t": 0.2, "aktor": "b", "blok_kir": [list(p) for p in PENCERE + SAKSI]},
                     {"t": 0.3, "aktor": "b", "git": [-52.0, 1.0], "kos": True},
                     {"t": 1.16, "aktor": "b", "zipla": [-53.5, 1.0]},
                     {"t": 1.75, "aktor": "b", "git": [-48.0, 1.0], "kos": True}],
         "kamera": [{"t": 0.0, "aci": "elle", "kam": [-46.5, -5.0, 4.5], "bak": [-53.0, 1.0, 5.0], "lens": 30}]}
def sahne_olc():
    s = json.loads(json.dumps(SAHNE))
    akt, ef, _y, _s = BF.zaman_cizelgesi(s, setler, dict(anims, **BF.film_pozlari(True)))
    M = MK.yukle(s)
    k = akt["b"].kayit
    giris, bas_en = [], 0.0
    for r in k:
        for dx in (-0.28, 0.0, 0.28):
            for dy in (-0.28, 0.0, 0.28):
                for dz in (0.02, 0.45, 0.9, 1.35, 1.78):
                    if M.kati_mi([r["x"] + dx, r["y"] + dy, r["z"] + dz], saydam_gecer=False, t=r["t"]):
                        giris.append(round(r["t"], 3))
        if r["x"] < -53.3:
            bas_en = max(bas_en, r["z"] + 1.8)
    cam = [e for e in ef if e["tur"] == "cam_kir"]
    kir = [e for e in ef if e["tur"] == "blok_kir"]
    gomulu = 0
    inis = set()
    for e in cam:
        for p in e["parcalar"]:
            q = p["iz"][-1]
            inis.add(round(q[3], 2))
            if M.kati_mi([q[1], q[2], q[3] + 0.01], saydam_gecer=False, t=3.0):
                gomulu += 1
    return {"cam": [(len(e["parcalar"]), e["butun"], e["normal"]) for e in cam],
            "kir": [(e["blok"], len(e["parcaciklar"])) for e in kir], "gomulu": gomulu, "inis": sorted(inis),
            "giris": sorted(set(giris)), "bas_en": round(bas_en, 4), "son_z": k[-1]["z"]}
out["sahne"] = sahne_olc()
d_ = tempfile.mkdtemp()
yol_ = os.path.join(d_, "pencere.json")
json.dump(SAHNE, open(yol_, "w"))
den = HD.senaryo_denetle(yol_)
out["denetim"] = sum(len(v) for o in den["oyuncular"].values() for v in o["bulgu"].values())
src = open("arac/film_ses.py", encoding="utf-8").read()
out["ses"] = ('if o.get("efekt") == "cam_kir" or kir_cam:' in src and "if kir_diger:" in src
              and 'F.KR.cam_mi(M_._blok(tuple(p), t - 1e-6)["t"])' in src)
bf = open("arac/blender_film.py", encoding="utf-8").read()
out["kaynak"] = {"cizim": "kirilma_kur(bpy, efektler, harita, kam)" in bf,
                 "parcalar": 'parcalar = e["parcalar"]' in bf,
                 "zipla": 'a.havada = {"t0": t_k, "z0": z0, "v0": v0, "tavan": tv}' in bf
                          and 'a.havada.get("tavan"))' in bf}

# 9. mutasyon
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
Hm = mutant("arac/hareket.py", "h_tavan", [("    if c is not None and v > 0 and q > c:\\n", "    if False:\\n")])
BF.H = Hm
mut["tavan"] = sahne_olc()["bas_en"]
BF.H = H
mm = mutant("arac/mekan.py", "m_kalk", [("                    self.kalkis[p] = t\\n                self.kirilanlar", "                    pass\\n                self.kirilanlar")])
mut["kalkis"] = kalkis_olc(mm)
mk = mutant("arac/kirilma.py", "k_bol", [("EN_AZ_BOLME = 2\\n", "EN_AZ_BOLME = 1\\n")])
mut["bolme"] = len(mk.parcaciklar((0, 0, 0), HALI, 1))
ml = mutant("arac/kirilma.py", "k_norm", [("        n = (1.0 if yon[0] >= 0 else -1.0, 0.0)", "        n = (-1.0 if yon[0] >= 0 else 1.0, 0.0)")])
mut["normal"] = levha_olc(ml)["disari"]["normal"]
DEm = mutant("arac/dovus_efekt.py", "d_dolu", [("                if dolu_f is not None and yan_k is None and dolu_f(x, y, z):", "                if False:")])
BF.DE = DEm
mut["pervaz"] = sahne_olc()["gomulu"]
BF.DE = DE
mk2 = mutant("arac/mekan.py", "m_kenar", [("        y_ = yari - 1e-6\\n", "        y_ = yari + 1e-6\\n")])
mut["kenar"] = tavan_olc(mk2)["degen"]
out["mut"] = mut
print(json.dumps(out))
`;
const r = JSON.parse(execFileSync("python3", ["-B", "-c", py], { encoding: "utf8", maxBuffer: 1 << 26 }));
const yakin = (x, y, e = 1e-6) => Math.abs(x - y) <= e;

console.log("1. blok_kir");
kontrol("alti blok (4 cam, 2 saksi) olaydan once var, sonra yok", r.kalkis.every(([o, s]) => o && s), JSON.stringify(r.kalkis));
kontrol("yanlis bicim ve sifir yon HATA, tek blok kabul", r.hata.bicim && r.hata.yon && r.hata.tek === null,
        JSON.stringify([r.hata.bicim, r.hata.yon, r.hata.tek]));
kontrol("bos yer, kapi ve ayni blogu iki kez kirmak HATA", r.hata.bos && r.hata.kapi && r.hata.iki_kez,
        JSON.stringify([r.hata.bos, r.hata.kapi, r.hata.iki_kez]));

console.log("2. tavan");
kontrol("blogun altinda tavan 3, ustunde ve icindeyken sayilmiyor",
        r.tavan_kucuk.ortada === 3 && r.tavan_kucuk.ustunde === null && r.tavan_kucuk.icinde === null,
        JSON.stringify(r.tavan_kucuk));
kontrol("kutunun kenarina tam degmek carpmak degil, 0,01 kesisim carpar",
        r.tavan_kucuk.degen === null && r.tavan_kucuk.biraz === 3, JSON.stringify([r.tavan_kucuk.degen, r.tavan_kucuk.biraz]));
kontrol("Zisa'nin evi: oda 8, lento 8, sacak 9, sokakta yok",
        r.tavan_zisa.oda === 8 && r.tavan_zisa.lento === 8 && r.tavan_zisa.sacak === 9 && r.tavan_zisa.sokak === null,
        JSON.stringify(r.tavan_zisa));

console.log("3. hareket");
kontrol("tavansiz yorunge ve ucus suresi eski hesapla bire bir ayni", r.eski_ayni);
kontrol("tavanla: 5,4825 5,8157 6,0638, 6,2'de durur, sonra 6,1216",
        JSON.stringify(r.tavanli.slice(1, 6)) === JSON.stringify([5.4825, 5.8157, 6.063836, 6.2, 6.1216]), JSON.stringify(r.tavanli));
kontrol("tavana degdikten sonraki hiz -0,0784 blok/tik (dusey hiz sifir, yercekimi)", yakin(r.tavanli_hiz, -0.0784), String(r.tavanli_hiz));
kontrol("tavanla ucus kisaliyor", r.ucus[1] < r.ucus[0], JSON.stringify(r.ucus));

console.log("4. ziplama_tavani");
kontrol("acikta tavan yok, ucus suresi eskisi", r.zt.acik[0] && r.zt.acik[1], JSON.stringify(r.zt.acik));
kontrol("Zisa'nin odasinda tavan listesi, ucus kisa", r.zt.oda[0] && r.zt.oda[1], JSON.stringify(r.zt.oda));

console.log("5. Part 1");
kontrol("ruh ve kulube sahnelerinin ziplamalari tavana degmiyor (eski hesap)",
        r.part1.length >= 2 && r.part1.every(Boolean), JSON.stringify(r.part1));

console.log("6. oyunun kirilma parcaciklari");
kontrol("tam blok 4 x 4 x 4 = 64, saksi 2 x 2 x 2 = 8, hali dikeyde de en az 2: 4 x 2 x 4 = 32",
        r.parcacik.tam === 64 && r.parcacik.saksi === 8 && r.parcacik.hali === 32,
        JSON.stringify([r.parcacik.tam, r.parcacik.saksi, r.parcacik.hali]));
kontrol("omur 4..40 tik, kenar 0,1..0,2 blok", r.parcacik.omur[0] >= 4 && r.parcacik.omur[1] <= 40
        && r.parcacik.kenar[0] >= 0.1 - 1e-9 && r.parcacik.kenar[1] <= 0.2 + 1e-9,
        JSON.stringify([r.parcacik.omur, r.parcacik.kenar]));
kontrol("hiz: yatay <= 0,18, dusey 0,1 +- 0,18 blok/tik", r.parcacik.yatay <= 0.18 + 1e-9
        && r.parcacik.dusey[0] >= 0.1 - 0.18 - 1e-9 && r.parcacik.dusey[1] <= 0.1 + 0.18 + 1e-9,
        JSON.stringify([r.parcacik.yatay, r.parcacik.dusey]));
kontrol("tohumlu: ayni tohum ayni, baska tohum baska", r.parcacik.tohum[0] && r.parcacik.tohum[1]);
kontrol("yere iner, altina gecmez, durunca yerinde kalir", r.iz.en_alt === 0 && r.iz.durdu, JSON.stringify(r.iz));
kontrol("omur + 1 tik gorunur, oncesinde ve sonrasinda yok", r.iz.gorunur.every(Boolean), JSON.stringify(r.iz.gorunur));

console.log("7. cam levhasi");
const lv = r.levha.disari;
kontrol("Zisa'nin penceresi: orta (-53,5, 1, 7), 2 x 2, normal disari (+x)",
        JSON.stringify(lv.nokta) === JSON.stringify([-53.5, 1, 7]) && lv.genislik === 2 && lv.yukseklik === 2
        && JSON.stringify(lv.normal) === JSON.stringify([1, 0]), JSON.stringify(lv));
kontrol("yon tersine: normal iceri", JSON.stringify(r.levha.iceri) === JSON.stringify([-1, 0]), JSON.stringify(r.levha.iceri));
kontrol("duzlem disi camlar ve levhaya paralel yon HATA", r.levha.duzlem && r.levha.paralel,
        JSON.stringify([r.levha.duzlem, r.levha.paralel]));

console.log("8. pencere sahnesi (kosarak)");
kontrol("64 cam parcasi tek levhada (butun yok, normal disari), 2 saksi x 8 parcacik",
        JSON.stringify(r.sahne.cam) === JSON.stringify([[64, false, [1, 0]]])
        && JSON.stringify(r.sahne.kir) === JSON.stringify([["flower_pot", 8], ["flower_pot", 8]]),
        JSON.stringify([r.sahne.cam, r.sahne.kir]));
kontrol("hicbir cam parcasi bir blogun icinde bitmiyor; sokaga, yola ya da cicek kutusuna iniyor",
        r.sahne.gomulu === 0 && r.sahne.inis.every(z => [0.96, 1.02, 6.02].includes(z)), JSON.stringify([r.sahne.gomulu, r.sahne.inis]));
kontrol("Baris hicbir bloga girmiyor", r.sahne.giris.length === 0, JSON.stringify(r.sahne.giris.slice(0, 8)));
kontrol("odada ve lentonun altinda bas 8'i asmiyor", r.sahne.bas_en <= 8.0 + 1e-6 && r.sahne.bas_en > 7.9, String(r.sahne.bas_en));
kontrol("sokaga iniyor (toprak yol 0,9375)", yakin(r.sahne.son_z, 0.9375), String(r.sahne.son_z));
kontrol("hareket denetimi temiz", r.denetim === 0, String(r.denetim));
kontrol("ses: kirilan cam cam sesi, saksi tas kirilmasi", r.ses);
kontrol("film araci: parcaciklar ciziliyor, cam parcalari hazir iz, zipla tavanla", Object.values(r.kaynak).every(Boolean),
        JSON.stringify(r.kaynak));

console.log("9. mutasyon: test isiriyor");
kontrol("tavan kirpmasi kaldirilinca bas 8'i asiyor", r.mut.tavan > 8.0 + 0.05, String(r.mut.tavan));
kontrol("blogun kalkmasi kaldirilinca cam yerinde kaliyor", !r.mut.kalkis.every(([o, s]) => o && s), JSON.stringify(r.mut.kalkis));
kontrol("en az 2 bolme 1 olunca hali 16 parcacik", r.mut.bolme === 16, String(r.mut.bolme));
kontrol("levha normali ters olunca parcalar iceri", JSON.stringify(r.mut.normal) === JSON.stringify([-1, 0]), JSON.stringify(r.mut.normal));
kontrol("pervaz kaldirilinca parcalar duvara gomuluyor", r.mut.pervaz > 0, String(r.mut.pervaz));
kontrol("kenar degmesi carpma sayilinca tavan bulunuyor", r.mut.kenar === 3, String(r.mut.kenar));

console.log(hata ? "\n>>> SORUN VAR" : "\n>>> Pencereden atlayis: cam ve saksi kiriliyor, bas tavana carpiyor, Baris bloga girmiyor");
process.exit(hata ? 1 : 0);
