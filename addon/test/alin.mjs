/* ZISA'NIN BUYU ISARETI -- arac/alin.py + blender_film.alin_kur      2026-11-28

   Kullanici: "4. Maddeyi hallet" (Zisa'nin alnindaki koruma buyusu isareti ve
   dokuyla cizilen agzi). Kararlar SERI_SEZON1.md "Buyu isareti" (2026-10-19).
   Blender gerekmez; cizim onizlemeyle bakildi.

   1. skin: percem sapka katmaninin on yuzunde 1-6. sutun, 2-7. satir; tac
      bandi (0-1. satir) ve yan sutunlar (0, 7) telde degil; silinecek 36 piksel
   2. geometri: teller dinlenmede sapka yuzunun ayni pikselleri (0,5 sisik
      sapka: doku pikseli 1,125 px, mentese y 30,25, z -4,5); icteki cift en
      cok, distaki en az acilir; sembol alnin 6 x 3 pikselinde, yuzun onunde
   3. acilar: buyude kalkma ~21, acilma 26 / 19 / 11 derece (titreme payiyla);
      telin alt ucu one, yukari ve disa gider, mentese yerinde kalir
   4. zaman: buyuden once ve sonra sifir; koruma buyusunde sembol parlar,
      percem kalkar; Armblades'te (percem: false) percem kalkmaz, teller isir
   5. sembol: 48 x 24, iki ayri hilal ")(", sag-sol ayna simetrik, sirtlari
      ortaya bakar; cekirdek, govde, kenar renkleri
   6. hata ve agiz: "alin" baska skinde, alinsiz aktore "buyu", 0 sureli buyu
      HATA; Zisa'nin doku agzi 7. satirda (gozler 6'da)
   7. mutasyon: acilma sirasi, percemin sutunlari ve kalkmanin yonu bozulunca
      ilgili kontrol dusuyor */
import { execFileSync } from "node:child_process";

let hata = false;
const kontrol = (ad, gecti, detay = "") => {
  if (!gecti) hata = true;
  console.log("  " + (gecti ? "✓" : "✗") + " " + ad + (detay ? "  ::  " + detay : ""));
};
const KOK = new URL("..", import.meta.url).pathname;
const py = `
import json, sys, os, math, copy
sys.dont_write_bytecode = True
sys.path.insert(0, ${JSON.stringify(KOK + "arac")})
os.chdir(${JSON.stringify(KOK)})
from PIL import Image
import alin as AL
import agiz as AGZ
import bedrock_onizleme as B
import blender_film as BF
out = {}
im = Image.open("kaynak_doku/aktor/zisa.png").convert("RGBA")

def skin_ozet():
    sx, sy = AL.SAPKA_ON
    tel = set(AL.sapkadan_silinecek())
    dolu = {(sx + c, sy + r) for c in range(8) for r in range(8) if im.getpixel((sx + c, sy + r))[3] > 0}
    sutunlar = {(x, y) for (x, y) in dolu if 1 <= x - sx <= 6 and r_ok(y - sy)}
    return {"sayi": len(tel), "kapsar": sutunlar <= tel,
            "tac": not any(y - sy in (0, 1) for (x, y) in tel),
            "yan": not any(x - sx in (0, 7) for (x, y) in tel),
            "kayip": sorted([(x - sx, y - sy) for (x, y) in dolu if 1 <= x - sx <= 6 and y - sy >= 2 and (x, y) not in tel])}
def r_ok(r):
    return r >= 2
out["skin"] = skin_ozet()

m = B.Model(BF.dis_katman_ayir(B.oku(BF.GEO_AKTOR_INCE)))
def geo_ozet():
    tl = AL.teller(m.kemik["hat"])
    ok = True
    for t in tl:
        c = t["sutun"]
        x0, x1 = -4.5 + c * 1.125, -4.5 + (c + 1) * 1.125
        xs = sorted({round(p[0], 9) for p in t["koseler"]})
        ys = sorted({round(p[1], 9) for p in t["koseler"]})
        zs = {round(p[2], 9) for p in t["koseler"]}
        ok &= xs == [round(x0, 9), round(x1, 9)] and ys == [23.5, 30.25] and zs == {-4.5}
    sira = {t["sutun"]: t["sira"] for t in tl}
    dis = {t["sutun"]: t["dis"] for t in tl}
    s = AL.sembol_dortgeni(m.kemik["head"])
    return {"yer": ok, "mentese": sorted({round(t["mentese"][1], 6) for t in tl}), "sira": sira, "dis": dis,
            "acilma": {c: AL.ACILMA[sira[c]] for c in sira},
            "sembol": [sorted({round(p[0], 6) for p in s}), sorted({round(p[1], 6) for p in s}),
                       sorted({round(p[2], 6) for p in s})]}
out["geo"] = geo_ozet()

def aci_ozet():
    tl = AL.teller(m.kemik["hat"])
    sonuc = {"dinlenme": [AL.tel_acisi(t, 0.0, 1.0) for t in tl][0]}
    kalk, acil = [], []
    yon = True
    for t in tl:
        for tt in [i / 50.0 for i in range(100)]:
            k, a = AL.tel_acisi(t, 1.0, tt)
            kalk.append(k)
            acil.append((t["sira"], a))
        alt = [p for p in t["koseler"] if p[1] < t["mentese"][1] - 1][0]
        q = AL.tel_noktasi(t, alt, 21.0, AL.ACILMA[t["sira"]])
        mq = AL.tel_noktasi(t, t["mentese"], 21.0, AL.ACILMA[t["sira"]])
        yon &= q[2] < alt[2] - 1.0 and q[1] > alt[1] and (q[0] - alt[0]) * t["dis"] > 0.3
        yon &= max(abs(mq[i] - t["mentese"][i]) for i in range(3)) < 1e-9
    sonuc.update({"kalk": [round(min(kalk), 2), round(max(kalk), 2)],
                  "acil": {s: [round(min(a for s_, a in acil if s_ == s), 2), round(max(a for s_, a in acil if s_ == s), 2)]
                           for s in (0, 1, 2)}, "yon": yon})
    return sonuc
out["aci"] = aci_ozet()

ol = [{"t": 1.0, "aktor": "z", "buyu": 2.0}, {"t": 5.0, "aktor": "z", "buyu": 1.0, "percem": False}]
out["zaman"] = {t: [round(v, 3) for v in AL.durum(ol, "z", t)] for t in (0.9, 1.1, 1.25, 2.0, 3.0, 3.2, 3.4, 5.5, 6.5)}

d = AL.sembol_deseni()
G, Y = len(d[0]), len(d)
dolu = [[c[3] > 0 for c in r] for r in d]
simetrik = all(d[y][x] == d[y][G - 1 - x] for y in range(Y) for x in range(G))
orta_bos = all(not dolu[y][x] for y in range(Y) for x in (G // 2 - 1, G // 2))
def parca(x0, x1):
    return [(x, y) for y in range(Y) for x in range(x0, x1) if dolu[y][x]]
sol = parca(0, G // 2)
y_orta = Y // 2
sol_orta = max(x for x, y in sol if y == y_orta)
sol_uc = max(x for x, y in sol if y == min(y_ for _, y_ in sol))
renkler = sorted({c[:3] for r in d for c in r if c[3]})
out["sembol"] = {"boyut": [G, Y], "simetrik": simetrik, "orta_bos": orta_bos, "sirt": sol_orta > sol_uc,
                 "renk": len(renkler), "dolu": sum(len(x) for x in [sol])}

def hata_mi(f):
    try:
        f()
        return False
    except ValueError:
        return True
setler = B.oku(BF.HAREKET)["setler"]
def kos(sen):
    return BF.zaman_cizelgesi(sen, setler, {})
SEN = {"fps": 24, "sure": 2.0, "akici": True, "aktorler": {
    "z": {"skin": "kaynak_doku/aktor/zisa.png", "konum": [0, 0], "alin": True},
    "b": {"skin": "kaynak_doku/film_aktor/baris_iyilesmis.png", "konum": [3, 0]}},
    "olaylar": [{"t": 0.5, "aktor": "z", "buyu": 1.0}],
    "kamera": [{"t": 0.0, "aci": "genis", "a": "z", "b": "b"}]}
def baska_skin():
    s = copy.deepcopy(SEN); s["aktorler"]["b"]["alin"] = True; kos(s)
def alinsiz_buyu():
    s = copy.deepcopy(SEN); s["olaylar"].append({"t": 0.6, "aktor": "b", "buyu": 1.0}); kos(s)
def sifir_sure():
    AL.buyuler([{"t": 0.5, "aktor": "z", "buyu": 0}], "z")
kos(SEN)
out["hata"] = [hata_mi(baska_skin), hata_mi(alinsiz_buyu), hata_mi(sifir_sure)]
out["agiz"] = {"zisa": AGZ.agiz_satiri("kaynak_doku/aktor/zisa.png"), "varsayilan": AGZ.agiz_satiri("x.png"),
               "goz_satiri_kirmizi": im.getpixel((8 + 2, 8 + 6))[:3] == (0x70, 0x00, 0x07)}

mut = {}
eski = AL.ACILMA
AL.ACILMA = (11.0, 19.0, 26.0)
try:
    mut["acilma"] = geo_ozet()["acilma"]
finally:
    AL.ACILMA = eski
eski = AL.PERCEM_SUTUN
AL.PERCEM_SUTUN = (1, 2, 3, 4, 5)
try:
    mut["sutun"] = skin_ozet()["kapsar"]
finally:
    AL.PERCEM_SUTUN = eski
eski = AL.tel_noktasi
kaynak = open(os.path.join("arac", "alin.py"), encoding="utf-8").read()
bozuk = kaynak.replace("    y, z = y * math.cos(k) - z * math.sin(k), y * math.sin(k) + z * math.cos(k)",
                       "    y, z = y * math.cos(k) + z * math.sin(k), -y * math.sin(k) + z * math.cos(k)", 1)
assert bozuk != kaynak
exec(compile(bozuk, "alin_bozuk", "exec"), AL.__dict__)
try:
    mut["yon"] = aci_ozet()["yon"]
finally:
    exec(compile(kaynak, "alin", "exec"), AL.__dict__)
out["mut"] = mut
print(json.dumps(out))
`;
const r = JSON.parse(execFileSync("python3", ["-B", "-c", py], { encoding: "utf8", maxBuffer: 1 << 24 }));

console.log("1. skin (zisa.png)");
const s = r.skin;
kontrol("percem 6 sutun x 6 satir = 36 piksel; 1-6. sutunun 2. satirdan asagi butun dolu pikselleri telde",
        s.sayi === 36 && s.kapsar && s.kayip.length === 0, JSON.stringify(s));
kontrol("tac bandi (0-1. satir) ve yan sutunlar (0, 7) telde degil", s.tac && s.yan);

console.log("2. geometri");
const g = r.geo;
kontrol("teller dinlenmede sapka yuzunun ayni piksellerinde (1,125 px, z -4,5), mentese y 30,25",
        g.yer && JSON.stringify(g.mentese) === "[30.25]", JSON.stringify(g.mentese));
kontrol("icteki cift (3, 4) 26, sonraki (2, 5) 19, distaki (1, 6) 11 derece; sol teller sola, sag teller saga",
        g.acilma[3] === 26 && g.acilma[4] === 26 && g.acilma[2] === 19 && g.acilma[5] === 19 &&
        g.acilma[1] === 11 && g.acilma[6] === 11 && g.dis[1] === -1 && g.dis[6] === 1, JSON.stringify([g.acilma, g.dis]));
kontrol("sembol alnin 6 x 3 pikselinde (x -3..3, y 27..30), yuzun 0,03 px onunde",
        JSON.stringify(g.sembol) === "[[-3,3],[27,30],[-4.03]]", JSON.stringify(g.sembol));

console.log("3. acilar");
const a = r.aci;
kontrol("dinlenmede donus yok", JSON.stringify(a.dinlenme) === "[0,0]", JSON.stringify(a.dinlenme));
kontrol("buyude kalkma 21 +- 2,5; acilma 26 / 19 / 11 +- 2 (titreme)",
        a.kalk[0] >= 18.4 && a.kalk[1] <= 23.6 && a.acil[0][0] >= 23.9 && a.acil[0][1] <= 28.1 &&
        a.acil[1][0] >= 16.9 && a.acil[1][1] <= 21.1 && a.acil[2][0] >= 8.9 && a.acil[2][1] <= 13.1,
        JSON.stringify([a.kalk, a.acil]));
kontrol("telin alt ucu one, yukari ve disa gidiyor; mentese yerinde", a.yon);

console.log("4. zaman");
const z = r.zaman;
kontrol("buyuden once sifir, girisin ortasinda yarim, ortada tam (parlama ve kalkma)",
        JSON.stringify(z["0.9"]) === "[0,0,0]" && z["1.1"][0] > 0.1 && z["1.1"][0] < 0.5 &&
        JSON.stringify(z["2.0"]) === "[1,1,0]", JSON.stringify([z["0.9"], z["1.1"], z["2.0"]]));
kontrol("bitiste 0,35 sn'de iniyor, sonra sifir", z["3.2"][0] > 0 && z["3.2"][0] < 1 && JSON.stringify(z["3.4"]) === "[0,0,0]",
        JSON.stringify([z["3.0"], z["3.2"], z["3.4"]]));
kontrol("Armblades (percem: false): sembol parlar, teller isir, percem kalkmaz",
        JSON.stringify(z["5.5"]) === "[1,0,1]" && JSON.stringify(z["6.5"]) === "[0,0,0]", JSON.stringify([z["5.5"], z["6.5"]]));

console.log("5. sembol");
const y = r.sembol;
kontrol("48 x 24, sag-sol ayna simetrik, ortada bosluk (iki ayri hilal)",
        JSON.stringify(y.boyut) === "[48,24]" && y.simetrik && y.orta_bos, JSON.stringify(y));
kontrol("sirt sirta: sol hilalin ortasi uclarindan daha ortada ( ')(' )", y.sirt);
kontrol("uc renk: cekirdek, govde, kenar", y.renk === 3, String(y.renk));

console.log("6. hata ve agiz");
kontrol("alin baska skinde, alinsiz aktore buyu, 0 sureli buyu: HATA", r.hata.every(Boolean), JSON.stringify(r.hata));
kontrol("Zisa'nin doku agzi 7. satirda (gozleri 6. satirda, koyu kirmizi); varsayilan 6", r.agiz.zisa === 7 &&
        r.agiz.varsayilan === 6 && r.agiz.goz_satiri_kirmizi, JSON.stringify(r.agiz));

console.log("7. mutasyon: test isiriyor");
kontrol("acilma sirasi ters olunca 'icteki cift 26' dusuyor", r.mut.acilma[3] !== 26, JSON.stringify(r.mut.acilma));
kontrol("percemden bir sutun cikinca 'butun dolu pikseller telde' dusuyor", r.mut.sutun === false, String(r.mut.sutun));
kontrol("kalkmanin yonu ters olunca 'alt uc one gidiyor' dusuyor", r.mut.yon === false, String(r.mut.yon));

console.log(hata ? "\n>>> SORUN VAR" : "\n>>> Zisa'nin alin isareti: percem skinin aynisi, buyude kalkiyor, sembol parliyor");
process.exit(hata ? 1 : 0);
