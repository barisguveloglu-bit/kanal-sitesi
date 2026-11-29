/* KOMUTAN OMER'IN ZIRHI (TASLAK) -- arac/omer_zirh.py              2026-11-29

   Kullanici: "guzel duranlarin parcalarini birlestirip oyle bir zirh
   yaratalim; zirhsiz Ice-man'e bir komutan olarak saldirmak mantiksiz".
   Tasarim onay bekliyor; bu test tasarim degisse de korunacak KURALLARI
   kilitliyor. Blender gerekmez.

   1. yuz ve sac degismiyor: zirhli skinin bas bolgeleri (taban + sapka
      katmani) Omer'in skininin bire bir aynisi
   2. kask gozleri ortmuyor: yuzun onundeki hicbir kup goz piksellerinin
      (5. satir, sutun 1-2 ve 5-6) onune gelmiyor
   3. parcalar aktorun kemiklerine biniyor (head, body, rightArm, leftArm;
      pelerin body'nin alt kemigi), atlas tasmiyor
   4. film araci: zirh parcalari silahla gizlenmiyor (silah_sira);
      bilinmeyen zirh ve yaratiga zirh cizimden once HATA
   5. mutasyon: yanak korumasi iceri kayinca goz kontrolu dusuyor */
import { execFileSync } from "node:child_process";

let hata = false;
const kontrol = (ad, gecti, detay = "") => {
  if (!gecti) hata = true;
  console.log("  " + (gecti ? "✓" : "✗") + " " + ad + (detay ? "  ::  " + detay : ""));
};
const KOK = new URL("..", import.meta.url).pathname;
const py = `
import json, sys, os, copy
sys.dont_write_bytecode = True
sys.path.insert(0, ${JSON.stringify(KOK + "arac")})
os.chdir(${JSON.stringify(KOK)})
import omer_zirh as OZ
out = {}

# 1. yuz ve sac
asil = OZ.png_oku(OZ.SKIN)[2]
z = OZ.zirhli_skin(asil)
out["bas_ayni"] = all(z[y][x] == asil[y][x] for y in range(0, 16) for x in range(0, 64))
out["govde_degisti"] = any(z[y][x] != asil[y][x] for y in range(20, 32) for x in range(20, 28))

# 2. gozler: yuz on z = -4; sutun c -> dosya x [-4 + c, -3 + c]; satir 5 -> y [26, 27]
gozler = [(-4 + c, -3 + c, 26.0, 27.0) for c in (1, 2, 5, 6)]
def ortuyor(kupler):
    bul = []
    for kem, ad, o, s, malz, ayar in kupler:
        if kem != "head" or o[2] >= -4.0:
            continue
        for x0, x1, y0, y1 in gozler:
            if o[0] < x1 - 1e-6 and o[0] + s[0] > x0 + 1e-6 and o[1] < y1 - 1e-6 and o[1] + s[1] > y0 + 1e-6:
                bul.append(ad)
    return sorted(set(bul))
out["goz"] = ortuyor(OZ.kupler())

# 3. parcalar
atlas, geo = OZ.atlas_ve_geometri()
b = {k["name"]: k.get("parent") for k in geo["minecraft:geometry"][0]["bones"]}
out["kemik"] = b
out["atlas"] = [len(atlas), len(atlas[0]), sum(1 for r in atlas for p in r if p[3])]

# 4. film araci
import blender_film as BF
import bedrock_onizleme as B
k = open("arac/blender_film.py", encoding="utf-8").read()
out["silah_sira"] = ("if sira == silah_sira:" in k and "silah_nesneleri[ad].append(ob)" in k
                     and "if sira > 0:\\n                    silah_nesneleri" not in k)
setler = B.oku(BF.HAREKET)["setler"]
def hata_mi(v):
    s = {"fps": 24, "sure": 0.5, "aktorler": {"o": v}, "olaylar": [],
         "kamera": [{"t": 0.0, "aci": "genis", "a": "o", "b": "o"}]}
    try:
        BF.zaman_cizelgesi(s, setler, {})
        return False
    except ValueError:
        return True
out["hata"] = [hata_mi({"skin": "kaynak_doku/aktor/omer.png", "zirh": "baska", "konum": [0, 0]}),
               hata_mi({"yaratik": "zombi", "zirh": "omer", "konum": [0, 0]}),
               hata_mi({"skin": "kaynak_doku/aktor/omer.png", "zirh": "omer", "konum": [0, 0]})]

# 5. mutasyon: yanak korumasi iceri (x -4.75..-2.5)
eski = OZ.kupler
def kayik():
    return [(kem, ad, o, ([2.25, s[1], s[2]] if ad == "yanak_sag" else s), m, a) for kem, ad, o, s, m, a in eski()]
out["mut"] = ortuyor(kayik())
print(json.dumps(out))
`;
const r = JSON.parse(execFileSync("python3", ["-B", "-c", py], { encoding: "utf8", maxBuffer: 1 << 24 }));

console.log("1. yuz ve sac");
kontrol("zirhli skinin bas bolgeleri Omer'in skininin aynisi", r.bas_ayni);
kontrol("govde zirhla degisti", r.govde_degisti);
console.log("2. kask gozleri ortmuyor");
kontrol("yuzun onundeki hicbir kup goz piksellerinin onunde degil", r.goz.length === 0, JSON.stringify(r.goz));
console.log("3. parcalar");
kontrol("parcalar aktorun kemiklerinde, pelerin body'nin alt kemigi",
        r.kemik.head === "body" && r.kemik.rightArm === "body" && r.kemik.leftArm === "body" && r.kemik.pelerin === "body" && "body" in r.kemik,
        JSON.stringify(r.kemik));
kontrol("atlas 128 x 128, dolu", r.atlas[0] === 128 && r.atlas[1] === 128 && r.atlas[2] > 1000, JSON.stringify(r.atlas));
console.log("4. film araci");
kontrol("zirh parcalari silahla gizlenmiyor (yalniz silah_sira silah)", r.silah_sira);
kontrol("bilinmeyen zirh ve yaratiga zirh HATA, Omer'in zirhi gecer", r.hata[0] && r.hata[1] && !r.hata[2],
        JSON.stringify(r.hata));
console.log("5. mutasyon: test isiriyor");
kontrol("yanak korumasi iceri kayinca goz kontrolu dusuyor", r.mut.length > 0, JSON.stringify(r.mut));

console.log(hata ? "\n>>> SORUN VAR" : "\n>>> Omer'in zirhi (taslak): yuz ayni, gozler acik, parcalar kemiklerde");
process.exit(hata ? 1 : 0);
