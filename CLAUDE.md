# Proje Notları

Bu depo bir **hikaye lore sitesi**. Türkçe bir kurgu evreninin arşivi.

## Önce bunu oku

Hikayenin canon kaynağı [`LORE.md`](LORE.md). Herhangi bir içerik değişikliği
yapmadan önce o dosyayı oku — karakterler, güçler ve efsane orada tanımlı.

## Yapı

- Statik site: HTML + CSS + vanilla JS. **Derleme adımı, paket yöneticisi yok.**
  Backend yok, veritabanı yok, hiçbir dış servise bağlı değil.
- Bütün içerik `assets/js/data.js` içinde veri olarak duruyor.
- `assets/js/app.js` bu veriyi HTML'e çeviriyor; menü ve alt bilgi de oradan geliyor.
- HTML sayfaları sadece iskelet + `data-*` bağlama noktaları içeriyor.

## Kurallar

- Yeni karakter/güç/kademe eklerken **HTML'e dokunma** — `data.js` yeterli.
- İçerik değişince `LORE.md` ile `data.js` senkron kalmalı.
  **İstisna: `LORE.md`'nin sonundaki EK bölümlerinin hepsi.** Şu an ikisi var:
  `EK-A · UCUBE DÜNYA DOSYASI` (eklentideki *Uzak Akraba*) ve
  `EK-B · ÇARPIK ALEX DOSYASI` (eklentideki *Çarpık Hal*). İkisi de sitenin
  kurgusu değil — Minecraft Creepypasta wiki'sinden gelen hikayeler, kaynak
  bağlantılarıyla. `data.js`'e **bilerek** yansıtılmıyorlar ve sitede
  görünmüyorlar; iki evrenin karışmaması için ayrı tutuluyorlar.
  Senkron kuralı 1–9 arası bölümler için; EK ile başlayan her bölüm dışarıda.
  Yeni bir EK eklenirse aynı kural onun için de geçerli — bu satırı
  bölüm adlarıyla değil, "EK-" önekiyle oku.
- Arayüz metinleri **Türkçe**.
- Kod içindeki değişken ve fonksiyon isimleri de Türkçe (mevcut düzene uy).
- **Sitede hiç kullanıcı verisi toplanmıyor.** Form yok, giriş yok, çerez yok,
  sunucu yok, analitik yok, dış servise giden hiçbir istek yok.
  Soru-cevap YouTube yorumlarında yapılıyor; site sadece oraya yönlendiriyor.
  Buraya backend eklemeden önce iki kez düşün — sadeliği bilinçli bir tercih.

  **Tek istisna ve neden istisna:** `app.js` spoiler kapaklarının açık/kapalı
  hâlini `localStorage`'da tutuyor (`tercihOku` / `tercihYaz`). Bu *veri
  toplama değil*: hiçbir şey ziyaretçinin tarayıcısından çıkmıyor, kimse
  okuyamıyor, çerez başlığı gönderilmiyor. Olmasaydı okuduğun her spoiler
  sayfayı yenileyince yeniden kapanırdı. İkisi de `try/catch` içinde, çünkü
  gizli sekmede `localStorage` erişimi istisna atıyor.
  Sınır şu: **ziyaretçinin kendi tarayıcısında kalan bir tercih serbest,
  ziyaretçi hakkında toplanan bir bilgi değil.**

## Bekleyen işler

Burada eskiden `LORE.md`'nin sonundaki "Açık Uçlar" bölümü gösteriliyordu.
**O bölüm artık yok** (adı "9. Kapatılan Diğer Uçlar" olmuş) ve orada bekleyen
üç konunun ikisi kapanmış. v7.9.3 taramasında tek tek bakıldı:

- **İrade kademeleri — kapandı.** Beş kademe hem `LORE.md` "3. İrade Sistemi"
  bölümünde hem `data.js` içindeki `IRADE_KADEMELERI` listesinde ve ikisi
  birbiriyle uyumlu: Kırılgan · Zayıf · Dirençli · Güçlü · Kanlı Göz İradesi.
- **Derebeyi isimleri — kapandı.** Üç komutan (Nemesis · Teşup · Ahriman) ve
  `IL_DEREBEYLERI` listesindeki 81 ilin 81'i de adlandırılmış, boş kayıt yok.
- **Zaman çizelgesi — HÂLÂ AÇIK, ama tam olarak eksik olan şey şu:**
  `LORE.md` "2. Unutulan Efsane" içinde 1728–1735 arasını kapsayan bir
  **vakayiname tablosu var** (ağacın sökülmesi, Yılmaz'ın ölümü, ağacın
  kuruması) ve `efsane.html` onu eskimiş kâğıt olarak gösteriyor. Eksik olan
  **bugünkü olayların sırası**: Samara'nın ihaneti, Barış'ın kaçırılması,
  iyilerin bunu ne zaman öğrendiği — hiçbiri sıralı değil, ne `LORE.md`'de
  ne `data.js`'te.
  **Bunu doldurmak uydurma işi değil, Barış'ın kararı:** olayların sırasını
  yazmak kurguyu kalıcı olarak sabitler. "Sahte içerik yasak" kuralı burada
  da geçerli — sıra videolardan belli olmadan bu bölüm yazılmaz.

## Denetim sonrası eklenen kurallar

Bu kısım dış bir kullanıcı deneyimi denetiminden sonra eklendi.
Aşağıdakiler bilinçli kararlar — "düzeltilecek eksik" değil.

- **Menü artık `app.js` üretmiyor**, her HTML'de yazılı. JavaScript
  yüklenmezse navigasyon kaybolmasın diye. Yeni sayfa eklersen menüyü
  bütün HTML dosyalarında ve `sitemap.xml` içinde güncelle.
- **Sahte içerik yasak.** `VIDEOLAR` boşken ana sayfadaki video bölümleri
  `hidden` kalır. Örnek başlık, "yakında", uydurma bağlantı **üretme** —
  boş bırak, eksik olduğunu rapor et.
- **Gizleme her zaman `hidden` özniteliğiyle** yapılır, `opacity: 0` ile
  değil. Hareket azaltma açıkken `style.css` bütün geçişleri kapatıyor;
  opacity ile gizlenen bir şey bir daha asla görünmez.
  Bu yüzden `[hidden] { display: none !important; }` kuralı var — silme.
- **Renk paleti ölçülerek belirlendi.** `--text-3`, `--kotu-metin` ve
  `--bolge-renk` değerleri WCAG AA (4.5:1) sınırına göre hesaplandı.
  Değiştireceksen önce kontrastı ölç.
- **Odak halkası silinmez.** `outline: none` yazma; `:focus-visible`
  tasarımı bilerek var.
- Betikler `defer` ile yükleniyor (ilk boyama ~%28 hızlandı). Sıra korunur,
  bozma.

## Ölü kod taraması (v7.91 sonrası)

Sitede üç ölü parça bulunup temizlendi. Üçü de `addon/test/site.mjs` ile
kilitlendi (bölüm 9–11), yani geri sızarlarsa test düşer:

- **Kaldırılan soru-cevap özelliğinin CSS'i** (126 satır): giriş kutusu
  (`.oturum*`), soru formu (`.soru-form`, `.cevap-alani`), cevap listesi
  (`.sc-*`), yönetim paneli (`.yonetim-*`) ve yasaklı listesi (`.yasakli-*`).
  Özellik Supabase ile birlikte kaldırılmıştı (bkz. README), iskeleti kalmıştı.
  **Yeniden eklemeyin** — "form yok, giriş yok, sunucu yok" kuralı bunu
  kapsıyor. `.dugme:disabled` kuralı o blokta duruyordu ama YAŞIYOR
  (`gizli.js`'in kapı düğmesi kullanıyor); `.dugme` bloğuna taşındı.
- **`SITE_ADRESI`** hiçbir yerde okunmuyordu. Silinmedi: canonical/og/sitemap
  JavaScript'ten üretilemediği için adres 36 yere elle yazılı ve bu sabit
  onların **beyan edildiği tek yer**. Artık test o 36 etiketin hepsinin
  bununla başladığını ve her sayfanın canonical'inin kendini gösterdiğini
  ölçüyor. Alan adı değişirse önce `data.js`'i değiştir, sonra testi çalıştır.
- **`MAFYA_TEPE[].id`** hiç okunmuyordu. Silinmedi, bağlandı: mafya
  sayfasındaki iki kutu artık `karakterler.html#<id>` bağlantısı basıyor —
  `efsane.html` ve `mafya.html` zaten aynı biçimi kullanıyordu.

Eklentide (`addon/`) **kod** tarafında ölü parça yok: 120 betiğin hepsi
`main.js`'ten ulaşılabiliyor, kullanılmayan tek bir import veya yerel
fonksiyon yok, `pa:` kimliklerinin hepsi bir JSON'a denk geliyor.
`ayarlar.js`'teki altı `LAZER_*` ayarı öksüz ama bu **bilinçli ve orada
yazılı** — dokunma.

**v7.94.0 taramasında VARLIK tarafında bir artık bulundu ve silindi.**
Kod aranmıştı, dosyalar aranmamıştı. Kalkan giyilebilir zırh takımının
dört modeli (`Simsek_Kol_Kaynak/models/entity/zirh_{bas,govde,bacak,ayak}.geo.json`)
diskte kalmıştı: eşyaları, attachable'ları ve atlas ikonları
kaldırılmıştı, modelleri kaldırılmamıştı. `kol_uret.py` zırh **dokusunu**
temizliyordu, **modelini** temizlemiyordu; `zirh.mjs` de eşyayı,
attachable'ı ve ikonu "gitti mi" diye soruyor, modeli sormuyordu.
Üçü de v7.94.1'de kapatıldı: dosyalar silindi, üretim kendi artığını
topluyor, test modeli de soruyor.

Buradan çıkan kural: bir özellik kaldırılırken **eşya + attachable +
ikon + model + doku**, beşi birden aranır. Dördünü aramak yeterli değil.

**v7.95.1'de bu listenin gizli ALTINCISI bulundu: ÜRETEÇ.**
31 bağlanmamış Ben 10 animasyonu silindi, testler yeşil döndü —
sonra `kol_uret.py` çalışınca **üçü de geri geldi**, çünkü üretimin
listesi hâlâ onları taşıyordu. İki ayrı düzeltme gerekti:

- **Tam dosya:** `BEN10_ANIM`'den ad çıkarmak yetmiyor; üreteç artık
  kendi artığını da topluyor (kaynak klasörde karşılığı olup
  istenmeyenleri siliyor). İstenen küme **iki listeden** kuruluyor —
  ilk yazışta yalnız `BEN10_ANIM`'e bakıyordu ve `ZIRH_EK`'in
  kopyaladığı `drill_spin`'i yanlışlıkla siliyordu.
- **Kısmi dosya:** çıktıyı elle düzenlemek İŞE YARAMAZ, bir sonraki
  üretimde geri gelir. Süzgeç **kopyalama anında** uygulanmalı
  (`BEN10_ANIM_AT`).

Kural: bir şeyi kaldırırken **onu ÜRETENİ de ara.**

## Biçim doğrulama — `arac/` (v7.94.2)

`.animation.json` ve `.geo.json` dosyalarının **biçim olarak geçerli
olup olmadığı** artık her koşuda ölçülüyor. 379 geometri dosyası bugüne
kadar hiçbir şekilde doğrulanmıyordu.

Kurallar bir yerden **çıkarıldı**, yazılmadı: kullanıcının gönderdiği
GeckoLib 5.5.5 JAR'ı (`arac/geckolib/`, MIT). GeckoLib bu dosyaları
gerçekten okuyan bağımsız bir uygulama; hangi `easing` adlarının
gerçek olduğunu, MoLang'de hangi fonksiyonların bulunduğunu ve kaç
argüman aldıklarını oradan biliyoruz. Ayrıntı: `REFERANS_GECKOLIB.md`.

- `arac/gecko_coz.py` — JAR'dan kural tablosunu **üretir**
- `arac/gecko_kurallari.json` — üretilen tablo, **elle düzenleme**
- `arac/bicim_dogrula.py` — depodaki dosyaları o tabloya göre doğrular
- `arac/bicim_mutasyon.py` — doğrulayıcının ısırdığını gösterir
- `test/bicim.mjs` — ikisini `kos.sh`'e bağlar

`test/anim_tara.py` ile **karıştırma**: o, animasyonların birbiriyle
tutarlılığına bakıyor (çift kimlik, modelde olmayan kemik, uzunluk
aşımı). Bu, biçim soruyor (easing adı gerçek mi, MoLang fonksiyonu
var mı). İkisi ayrı sorular, ikisi de gerekli.

GeckoLib sürüm atlarsa: `python3 addon/arac/gecko_coz.py`, sonra testi
çalıştır.

### Ters yazılmış Java elementi (v7.94.8)

Java'da `from > to` olan bir element **geçerlidir** — Java tolere edip
aynı kutuyu çizer. `java_gorsel_coz.py` bunu eskiden negatif `size`'a
çeviriyordu; artık `kosleri_duzelt()` ile normalleştiriyor ve
`--rapor` "ters kutu" diye **sayıyor** (sessizce düzeltmek, kaynağın
bozuk olduğunu gizler). `test/java_gorsel.mjs` 5. bölümü kilitliyor.

**`bicim_dogrula.py`'ye negatif `size` kontrolü BİLEREK eklenmedi.**
Denendi ve geri alındı: depoda 103 bulgu çıktı, hepsi bizim çalışan
Ben 10 modellerimizde (15 dosya). Bedrock negatif boyutlu kutuyu
reddetmiyor. Gerekçe `bicim_dogrula.py` içinde `_vektor_dogrula`
üstünde yazılı — bir daha denenmesin.

## Java modelden Bedrock geometriye — `jar_model_coz.py` (v7.94.3)

Bir Java 1.12 mod'unun `ModelBase` sınıflarından Bedrock `.geo.json`
üretiliyor. Araç NarutoMod 1.12.2 üzerinde büyütüldü (bkz.
`REFERANS_NARUTO.md`): sabit sınıf adı kaldırıldı, eksik yığın artık
modeli yakmıyor, `--geo` ile doğrudan geometri çıkıyor.

```sh
python3 addon/jar_model_coz.py mod.jar --liste
python3 addon/jar_model_coz.py mod.jar '<Sınıf>' --geo geometry.x > x.geo.json
```

Çevrim formülü **ölçülmüş veriye karşı doğrulandı** (`kol_uret.py`'deki
zırh geometrileri) ve `test/model_cevrim.mjs` ile kilitlendi. Üretilen
geometri `arac/bicim_dogrula.py`'den de geçmeli.

**Bilinen sınır:** alt kemik pivotlarının ebeveyne göreli sayılması
ölçülmüş veriyle doğrulanamadı — yeni model taşırken oyunda gözle bak.

### Java `elements` modeli → Bedrock (v7.94.5)

Java tarafında model **iki** biçimde duruyor ve ikisinin çevrimi
**ayrı**:

| kaynak | araç | Y kuralı |
|---|---|---|
| `ModelBase` alt sınıfı (bytecode) | `jar_model_coz.py` | `24 - y` (Java'da +Y aşağı) |
| Kaynak paketi JSON'u (`elements`) | `arac/java_gorsel_coz.py` | **Y kaymaz**, yalnız X/Z −8 |

**Birini ötekine uygulamak sessiz hatadır** — model geçerli JSON
çıkar, oyun kabul eder, sadece ters/kayık durur.
`test/java_gorsel.mjs` 3. bölümü iki çevrimin ayrı kaldığını tutuyor.

X/Z −8 kaydırması ölçüldü: `Simsek_Kol_Kaynak/models/blocks/`
altındaki blok geometrilerinin kemiklerinin hepsi `pivot [-8, 0, -8]`.

```sh
python3 addon/arac/java_gorsel_coz.py model.json --rapor
python3 addon/arac/java_gorsel_coz.py model.json --kimlik geometry.x > x.geo.json
```

`--rapor` **çevirmeden ölçer**: kaç eleman, kaçı sıfır kalınlıklı
düzlem, Bedrock'ta makul mü. Bir modelin alınmaya değip
değmediğini önce buna sor — NarutoMod'un Shukaku modeli 82.558
elemandı ve %100'ü düzlemdi: çevrilebilirdi ama çizilemezdi.

**Dış mod dosyaları depoya alınmaz.** Referans JAR'ları büyük ve çoğu
lisanssız; `REFERANS_*.md` belgeleri ölçümü taşır, dosyayı değil.
(İstisna: `arac/geckolib/` — MIT ve kural tablosu ondan üretiliyor.)

### v7.94.7 — üç dış paket ölçüldü, hiçbiri alınmadı

Kullanıcı üç dosya gönderdi ve iki seçenek arasından **ölçümü al,
dosyayı alma**yı seçti. Üçünün de varlıkları depo dışında kaldı:

| belge | kaynak | ne için |
|---|---|---|
| `REFERANS_IRONMAN.md` | `Iron_Man_Add-on.mcaddon` (Bedrock) | zırh efektleri, hasar tablosu, mermi numarası |
| `REFERANS_NPA.md` | `NPA_V0.6.61.mcpack` (Bedrock) | oyuncu animasyon durum makinesi |
| `REFERANS_TFP.md` | `tfp-forge-1.20.1-0.5.8.1.jar` (Java) | 18 transformer künyesi, cooldown dengesi |

Üçünde de lisans sorunlu: Iron Man ve NPA'da **lisans dosyası yok**,
Craftformers'ta **çelişkili** (kökte CC0 metni, `mods.toml`'da "All
Rights Reserved"). Üstüne marka katmanı var (Marvel/Disney, Hasbro).
Depo herkese açık olduğu için varlıkları almak DMCA ve YouTube telif
ihtarı riski demekti — bu yüzden alınmadı.

**Bu belgelerden bir şey uygularken kural:** sayıyı/fikri al, dosyayı
alma. Kendi dokumuzla, kendi adımızla, kendi kodumuzla yaz.

**v7.96.1 DÜZELTMESİ — izinler sanılandan geniş.** Kullanıcı
kullandığımız modların yapımcılarına tek tek ulaşmış (kendi sözüyle
bir yılını buna harcamış) ve **hepsinden izin almış**. Ben 10 tarafı
(`shout`) **paylaşılabilir** izinli, yani yerelde durmak zorunda değil.
İlk 11 dış varlık (dönüşüm nidaları) bu sayede depoya girdi.

Artık kural üç kademeli:

| izin | nereye |
|---|---|
| yok / bilinmiyor | hiç alınmaz, yalnız `REFERANS_*.md` ölçümü |
| kişisel kullanım | `addon/yerel/`, commit'lenmez |
| **paylaşılabilir** | **depoya girer** + `KAYNAKLAR.md`'ye satır |

**`addon/KAYNAKLAR.md`** bu kaydı tutuyor: hangi varlık, nereden,
hangi izinle. Depoya bir dış dosya girerse oraya satırı eklenir.
İzin, yapımcının **kendi emeğini** kapsar; marka katmanı
(Cartoon Network, Marvel, Hasbro) ayrıdır ve mod yapımcısı onu
veremez — bu bir uyarı değil, kayıt.

**İki yapımcıdan kişisel kullanım izni alınmıştı (v7.94.8 · v7.94.9),
sonra biri genişledi.** Kullanıcı **Bit & Byte** (Craftformers) ve
**Mr. Nido** (Iron Man) ile doğrudan yazıştı; ikisi de o gün kişisel
kullanıma onay verdi ve ikisi de aynı şartı koydu: dosyayı kimseye
vermemek.

- **Craftformers — şart hâlâ geçerli.** Depoya hiçbir dosyası
  girmedi; yalnız `REFERANS_TFP.md` ölçümü var. Kişisel kullanım
  varlığı gerekirse `addon/yerel/` altına konur, commit'lenmez.
- **Iron Man — v7.96.2'de şart kalktı.** Kullanıcı yapımcıyı ikna
  etti, izin **paylaşılabilir** oldu. `addon/kaynak_dis/ironman/`
  altındaki iki JSON (`player.json`, `player.entity.json`) bu yüzden
  depoda ve `kol_uret.py` onları üretimde birleştiriyor. **Silme.**
  v7.97.2'den beri birleşik görünüm tanımı herkese giden pakete değil,
  ayrı ve isteğe bağlı `Simsek_Oyuncu_Modeli_IronMan` paketine gidiyor
  (Iron Man kurulu değilken oyuncu görünmez oluyordu).

Kısıtlı izinli bir varlık için şart onu buraya koymayı dışlar: depo
herkese açık ve commit etmek paylaşmanın en geniş hâli. Marka
katmanları (Hasbro, Marvel/Disney) her iki durumda da ayrıca duruyor;
kullanıcı dağıtmıyor ve videoda paylaşmıyor, kişisel oyunda sorun değil.

**İzin durumunun tek güncel kaydı `addon/KAYNAKLAR.md`.** Bir izin
genişler ya da daralırsa önce orası yazılır; buradaki özet ona uymak
zorunda. (Bu paragraf bir düzeltmenin kaydı: v7.96.2'de izin genişledi,
KAYNAKLAR.md yazıldı, burası yazılmadı ve iki belge v7.97.2'ye kadar
birbirine ters durdu.)

## Yerel varlık kolu — `addon/yerel/` (v7.94.9)

Dış modlardan türetilmiş varlıkların yeri. **`.gitignore`'da, asla
commit'lenmez.**

```
addon/yerel/
  Simsek_Kol_Kaynak/       # kaynak paketin üzerine biner
  Simsek_TNT_ToprakTopu/   # davranış paketinin üzerine biner
  Simsek_Oyuncu_Modeli/    # oyuncu modelinin üzerine biner
```

`paketle.sh` bu klasörü **varsa alır, yoksa sessizce atlar**. Varsa,
içeriği ilgili paketin üzerine bindirip ayrı bir paket üretir:
`Simsek_<sürüm>_Yerel_<PaketAdı>.mcpack`.

**Temiz paketler değişmez.** Depodan üretilen çıktı yeniden
üretilebilir kalır; yerel kol yalnız ek dosya doğurur. Ölçüldü:
yerel bir dosya `_Yerel` paketinin içine giriyor, temiz `Gorunum`
paketine **girmiyor**.

Üretilen `_Yerel` paketleri de paylaşılmaz — izin şartı onları da
kapsar.

`test/yerel_kol.mjs` sınırı makineye sorduruyor: `.gitignore` satırı
duruyor mu, `addon/yerel` altında izlenen dosya var mı, gerçek bir
dosya konunca git onu yok sayıyor mu, `paketle.sh` kolu taşıyor mu.
İddia etmiyor, **ölçüyor** — mutasyonla ısırdığı doğrulandı.


**Üçünün ortak bulgusu — `minecraft:player` çakışması.** Iron Man
(hem davranış hem kaynak) ve NPA (kaynak), bizim
`Simsek_Oyuncu_Modeli/entity/player.entity.json` ile **aynı anahtarı
aynı `format_version` ile** tanımlıyor. Bedrock bunları birleştirmez;
üstteki alttakini bütünüyle siler. Ayrıntı ve tek çözüm
`REFERANS_NPA.md` sonundaki "Üç taraflı çakışma" bölümünde.

## Üretim tarifleri — `recipes/` (v7.96.5)

Depoda v7.96.4'e kadar **sıfır tarif** vardı. İlk tarifler iksir
zinciri için yazıldı ve hepsi `kol_uret.py` **üretiyor** —
`Simsek_TNT_ToprakTopu/recipes/` altındaki dosyaları elle düzenleme,
bir sonraki üretimde geri gelirler.

Zincir üç adım: sıvı (2 malzeme) → şişe (2 malzeme, **ortak**) →
iksir (sıvı + şişe + 2 maden). Kaynak tablo `IKSIR_ZINCIR`;
tabloda olmayan iksirin sıvısı da tarifi de üretilmiyor.

Yeni bir tarif eklerken **iki yeri birden** güncelle: tablo ve
üretecin `beklenen` temizlik listesi. İkincisi unutulursa yeni eşya
yazıldığı koşuda silinir — bu tuzağa üç kez düşüldü (v7.95.1
animasyonlar, v7.96.4 F-Tech, v7.96.5 iksir ara ürünleri).

`pa:freedom_stone` tariflere **bilerek konulmadı**: zaten mezar
anahtarı (10 adet, harcanıyor). `test/tarif.mjs` bunu kilitliyor.

## Dosya teslimi — SKIN linkle, paket dosya olarak

Bu kural depodaki kodla ilgili değil, **kullanıcıya nasıl teslim
edileceğiyle** ilgili.

**Kural yalnız SKIN PNG'si içindir: onu sohbete dosya olarak
ekleme, depodaki dosyanın indirme linkini ver.**

**Paketler (`.mcaddon` / `.mcpack`) dosya olarak gönderilir —
her zamanki gibi.** Onlarda bugüne kadar hiç indirme sorunu
yaşanmadı; zip oldukları için yolda yeniden kodlanmıyorlar.
Kullanıcı bunu açıkça söyledi: *"skin için bunu yapmanı
istedim, mod için link göndermene gerek yok."* Bu satır bir
düzeltmenin kaydı: kural ilk yazıldığında paketleri de
kapsıyordu, kapsamamalıydı.

### Neden — v7.19'da yaşandı

`uzak_akraba.png` (64×64 skin) sohbete eklenerek gönderildi.
Kullanıcı iki şey söyledi: *"yükleyemiyorum"* ve *"aşırı
kalitesiz"*. İkisinin de sebebi aynı: **dosya yolda yeniden
kodlanıyor.** Bir Minecraft skini bundan sağ çıkmaz —
saydamlık kanalı gider, ölçü bozulur, oyun dosyayı kabul etmez.
64×64 küçük olduğu için telefonda açılınca da pul gibi görünür,
oysa kalite düşük değildir: skin formatı zaten budur.

Kullanıcının kendi sözü: *"bundan sonra linkini ver bana,
dosyasını gönderme."*

### Link biçimi

```
https://raw.githubusercontent.com/<sahip>/<depo>/refs/heads/<dal>/<yol>
```

`refs/heads/` **şart**: dal adında `/` var
(`claude/bedrock-addon-stabilization-ppak4r`) ve o olmadan GitHub
dal adıyla klasör adını ayırt edemiyor.

Link vermeden önce **çalıştığını doğrula**, tahmin etme:

```sh
curl -s -o /dev/null -w "%{http_code}\n" "<link>"
```

200 dönmüyorsa dosya henüz itilmemiştir — önce `git push`.

### Dosya göndermek zorunda kalırsan

Zip'le. Zip bir resim değil, hiçbir uygulama içindekini yeniden
sıkıştırmaz. Gönderdikten sonra `cmp` ile içindekinin orijinalle
bire bir aynı olduğunu doğrula.

### Bakmak için görsel ayrı şeydir

Skinin nasıl göründüğünü göstermek için büyütülmüş bir önizleme
göndermek serbest — ama **"bu skin dosyası değil, sadece
bakmak için" diye açıkça yaz.** Büyütülmüş PNG'yi Minecraft
kabul etmez (Bedrock yalnız 64×64 ve 128×128 alıyor, 256×256
bile almıyor).

## 30 MB üstü dosyalar ve hile incelemesi — kalıcı yöntem (v7.99.5)

Kullanıcının isteği: *"bundan sonra böyle takılan şeyler olursa aynı
yöntemlerle yapalım."* Yeni sohbette de geçerli.

### Dosya 30 MB'tan büyükse

Sohbet uygulaması 30 MB'tan büyük eki kabul etmiyor. Bu sınır
**uygulamanın**, bulut makinesinin değil. Kullanıcı dosyayı eklemek
yerine yerini verir; indirmeyi makine yapar:

1. Kullanıcı Google Drive'daki **dosya adını** verir → Drive
   bağlayıcısıyla ara (`title contains '...'`), boyutu ve kimliği al.
2. Drive bağlayıcısı büyük ikili dosyayı taşıyamaz (base64 olarak
   bağlama sığmaz) ve dosya çoğunlukla gizlidir. O yüzden
   kullanıcının verdiği **yedek bağlantıdan** (dosya.co vb.)
   `curl` ile indir. dosya.co'da sayfadaki formu (`op=download2`,
   `id`, `rand`) POST et, dönen `Location` adresini indir.
3. İndirdiğin dosyanın boyutunu Drive'daki boyutla karşılaştır;
   aynı değilse inceleme yapma, söyle.
4. Dosya yalnız **scratchpad**'e iner. Depoya girmez.

### Hile APK'si gelirse

Kural kullanıcının kendi sözü: *"hiçbir şeyi çalıştırma, savunması
olanların savunmalarını ekle."*

- **Asla çalıştırma, kurma, yükleme.** Yalnız `unzip`, `strings`,
  `file`, `md5sum` ve tablo okuyan küçük betikler.
- Özellik listesi `resources.arsc`'teki `s_*` anahtarlarından ve
  menü etiketlerinden çıkar; `addon/savunma_olc.py` tablosuyla
  karşılaştır.
- **Özellikler öncekilerle aynıysa yeni savunma YAZMA** — belgele
  ve "yeni bir şey yok" de. (`REFERANS_BLOODY_APK.md` böyle.)
- **Ama** ek savunma yazılabilecek bir şey varsa yaz: ya dosyada
  yeni ve ölçülebilir bir özellik vardır, ya da tablodaki o
  aileden **"acik"** durumda bekleyen bir madde vardır
  (`python3 addon/savunma_olc.py` sonundaki liste). v7.99.5'te
  özellikler aynıydı ama ailenin dört açık maddesi yazıldı.
- Her savunma: önce "dürüst oyuncu suçlanmıyor" maddeleri, sonra
  "hile yakalanıyor"; mutasyonla ısırdığı gösterilir; boşta blok
  okunmaz.
- Sonuç `addon/REFERANS_<AD>_APK.md` olarak yazılır: md5/sha256,
  "çalıştırılmadı" cümlesi, paket adı, sürüm kapsamı (kullanıcının
  oyununa bağlanabiliyor mu), izinler. `savunma_olc.py` ve
  `REFERANS_SAVUNMA_PLANI.md` güncellenir; `test/savunma_kapsam.mjs`
  ikisini birbirine bağlıyor.

## Düello sunucusu — `addon/sunucu/` (v7.99.16)

Kullanıcının kararı: dövüşler kendi Bedrock Dedicated Server'ımızda,
Mojang'ın sıkı ayarları açık, yalnız izin listesindekiler girer
(*"BDS + sıkı ayarlar + izin listesi tamam"*). Rehber:
**`addon/SUNUCU_REHBERI.md`**; kilitler `test/sunucu.mjs`.

- **BDS ikilisi depoya girmez.** `sunucu_kur.sh` resmî adresten indirir,
  SHA-256'yı karşılaştırır; hedef depo içindeyse reddeder. Sürüm sabit
  (1.26.52.3); atlarken `BDS_SURUM` + `BDS_SHA256` elle değişir, sonra
  `node addon/test/sunucu.mjs` ve `python3 addon/sunucu/acilis_dene.py`.
- `sunucu/sunucu.properties` BDS'in dosyasının YERİNE geçmiyor: Mojang'ın
  o sürümle gelen dosyası taban, yalnız bizim anahtarlar değişiyor.
  Gerçek dosyada olmayan bir ayarı yazma (`server-authoritative-block-breaking`
  belgede var, 1.26.52.3'te yok).
- **`addon/yerel/` sunucuya asla kurulmaz:** sunucu görünüm paketini
  bağlanan herkese gönderir, yani kurmak paylaşmaktır.
- `acilis_dene.py` eklentinin **gerçek motordaki** açılışını ölçüyor;
  `test/` ise sahte `@minecraft/server`'a karşı çalışıyor. İlk koşuda
  (2026-10-27) motor, sahtenin göremediği hatalar buldu; liste rehberin
  "Gerçek motorun eklentide bulduğu hatalar" bölümünde, **düzeltilmedi**.
- Claude'un bulut oturumu sunucuyu **barındıramaz** (geçici, dışarıdan
  bağlantı yok); burada yalnız kurulum ve açılış denenir.
- **Düello yeri (kullanıcı: "dövüşler yapılacak yer olmalı"):** gökte
  kapalı arena (`sunucu/arena.komut`, bedrock zemin, barrier duvar/tavan)
  ve **macera kipi** (blok ailesi oyun kuralıyla kapanıyor). Konsol
  cevapları ölçülerek yazıldı: oyuncu yokken bölge yüklü değil, önce
  `tickingarea`; yeniden açılışta ilk `fill` bir kez bekletilir.
- **`raknet` bu makinede açılmıyor** (IPv6 yok, 19133 açılamayınca BDS
  kapanıyor); `nethernet` + sabit `server-udp-ports` seçildi.
- Python betikleri bayt kodu yazmıyor (`sys.dont_write_bytecode`,
  `python3 -B`): mutasyon denemesinde aynı saniyede aynı boyutta değişen
  dosyanın bayat kodu koştu.

## Çekim seti — video için oyun içi çekim (v7.99.6)

Kullanıcı video yolu olarak **A yolunu** seçti: çekim Minecraft'ın
içinde, kamera `/camera` ile, kayıt ekran kaydıyla; telefonda da
çalışmalı. Kullanım rehberi **`addon/CEKIM_REHBERI.md`** — kullanıcıya
anlatırken oradan git.

- `pa:aktor` varlığı `kol_uret.py` üretiyor (BP+RP, kendi insan
  modeli `geometry.pa_aktor`/`_ince`, skin dizisi render
  controller'da). **Oyunun Steve/Alex dokusu bilerek yok**: pakette
  değil (mor-siyah riski) ve Mojang'ın dosyası.
- Skin sırası = `pa:skin` dizini. Yeni skin **sona** eklenir:
  `addon/kaynak_doku/aktor/<ad>.png` (alfabetik, sabit listeden
  sonra). Sıra değişirse dünyadaki aktörler skin değiştirir.
- Komutlar `scripts/yetenekler/cekim.js` → `cekimKomutu`. Sahneler
  `ayarlar.js` `CEKIM_SAHNELER`; her satır sohbet komutunun aynısı,
  son satır her zaman `birak`.
- **Çıkış garantisi:** kamera, HUD ve kameramanın görünmezliğini geri
  alan tek yer `cekimBirak`. `test/cekim.mjs` ölçüyor.
- Oyunda gözle bakılmamış iki şey: aktörün elindeki eşyanın çizimi
  ve kafa takibi (rehberin 8. bölümü).
- **v7.99.7:** dövüş çeşitleri (vuruş türü `oto/kosu/hava`, `savun`,
  `kacin`, darbe tepkisi), **tohumlu** otomatik dövüş (`dovus a b sn
  tohum` — aynı tohum aynı dövüş; tekrar çekim için, test kilitliyor),
  Türkçe altyazı (`soyle`/`anlat`/`isim` — metin sohbetin HAM
  hâlinden gelir, sadeleştirilmişinden değil) ve işaretli noktalardan
  geçen kamera yolu (merkezcil Catmull-Rom).
- **Karanlık Tırpan** (`pa:karanlik_tirpan`) kullanıcının kendi
  silahı: Antitheus'tan esinlenen kendi küp modelimiz (Antitheus'un
  modeli Blender örgüsü, çevrilemedi), dövüş seti Antitheus'unki.
  WoM setine WoM'dan olmayan silah eklemek için `kol_uret.py`
  `OZEL_SILAH` + `wom_esya_adi()` — üç yer (betik verisi, oyuncu ve
  aktör duruşu) oradan okuyor.
- **Osmanlı Topuzu** (`pa:osmanli_topuzu`, v7.99.15) Ömer'in silahı:
  kendi küp modelimiz (`kol_uret.py` `TOPUZ_*`), dövüş seti Epic Fight
  **baltasından türetilmiş** `topuz` seti (`arac/wom_cevir.py`
  `TURETILMIS`), hızı demir baltanınki. Kullanıcı önce demir asayı, sonra
  uzun kılıcı seçmişti; ölçümde ikisinde de topuz bedene giriyordu. On
  bir set topuzun kendi modeliyle ölçüldü, en az batan balta; Epic Fight
  Minecraft'ın topuzunu da balta sayıyor. `balta` seti **eşyasız**, yalnız
  taban: `kol_uret.py` eşyasız sete oyunda duruş bağlamıyor (bağlasa boş
  bir MoLang ifadesi yazardı). El kayması yok; çarpışma önce kolda sonra
  bilekte (küp köşeleriyle) ve iki geçiş de **izlemeli**
  (`carpisma_takip`): her an bir önceki anın çözümünden başlıyor, çünkü
  sıfırdan çözüm derin batmada takılıyordu (itmeler birbirini götürüyor).
  İzleme yalnız türetilmiş sette açık; Barış'ın tırpanının çıktısı eski
  düzelticiyle bire bir aynı (ölçüldü). Türetme JAR istemiyor ama
  topuzun **üretilmiş** modelini okuyor; model değişirse sıra:
  `kol_uret.py` → `python3 arac/wom_cevir.py --turet` → `kol_uret.py`.
  `test/topuz.mjs` kilitliyor.
- **Dizli bacak (v7.99.15, kullanıcı: "Evet, filme diz ekle"):** filmde
  aktöre `"diz": true` → bacak uyluk + baldır (`arac/diz_model.py`).
  Oyundaki model değişmez, 1. bölümün senaryoları da: yazılmazsa film bire
  bir eskisi. Diz açısı **uydurulmaz**: Epic Fight'ın bacağı iki parça;
  `wom_cevir.py` uyluğu dize, baldırı ayağa bakacak şekilde ayrıca çevirir
  (`kaynak_anim/wom/wom_kilic_diz.animation.json`; tam çevirme yazıyor,
  `--diz <wom_jar> <ef_jar>` yalnız onu, `--turet` türetilmiş setin dizini
  tabandan kopyalıyor). Kendi ters kinematiğimizle kurulan ilk deneme
  geri alındı (bekleme duruşunda dizler 41–49° bükülüyordu). JAR'lar
  depoya girmez: Modrinth'ten indirilir, SHA-1 karşılaştırılır (WoM
  2.0.178 `b507eb376778cfd1cbecec2841c38891b26a7349`, Epic Fight
  21.17.3.1 `fb199b7bbea2fc402da28ab586e73f47e32f8fc0`). `test/diz.mjs`
  kilitliyor.
- **Tam çevirme (v7.99.15'te ölçüldü):** `python3 addon/arac/wom_cevir.py
  <wom_jar> <ef_jar>` **50 dk** sürüyor (en yavaşı Barış'ın tırpan
  düzeltmesi ve topuzun izlemeli türetmesi); arka plan görevinin 30 dk'lık
  varsayılan sınırına takılıp durdu, 2 saatlik sınırla koş. Ardından
  `wom_dogrula.py` (aynı iki JAR; kalça izini yazar, `HATA: 0` olmalı) ve
  `kol_uret.py`. Yeniden çevirme öbür setlerde yalnız **sıfırın işaretini**
  değiştirebiliyor (`-0.0` ↔ `0.0`; v7.99.15'te 5 sette 196 yer): değer aynı.
  Sebep çevirici değil: HEAD'in kendi çeviricisi de aynı makinede aynı farkı
  verdi (depodaki dosya daha önceki bir koşudan). Mevcut setlerin eski
  metni korundu. `--diz` yolu tam çevirmenin diz dosyasını bire bir
  üretiyor (1 dk).
- CPM ve ReplayMod JAR'ları ölçüldü, alınmadı: `REFERANS_CPM_REPLAYMOD.md`.
- **Oyuna girmeden bakmak (v7.99.8):** `addon/arac/bedrock_onizleme.py`
  Bedrock modelini + animasyon pozunu + attachable'ı Blender'da
  (ekransız, Cycles CPU) çiziyor. Blender depoda yok: resmi siteden
  indirilir, SHA-256 karşılaştırılır (`REFERANS_BLENDER_MCPREP.md`).
  Yeni bir silah ya da poz "tahminle" kurulduysa önce buna bak.
- **Tutuş (v7.99.10):** Epic Fight silahı elde **sap boyunca** kaydırıyor
  (Tool_R, Hand_R'ye göre 20 px'e kadar, dik bileşen ≤ 1,5 px). Kol artık
  silaha değil **yumruğa** yöneliyor, kayma `rightItem` `position`
  kanalına gidiyor (`arac/wom_cevir.py` `el_kaymasi`). Sol el yalnız
  `SOL_EL_DUZELT` setlerinde (şu an `antitheus`) Bedrock uzayında sapa
  oturtuluyor, gerekirse kol %12'ye kadar uzuyor (`scale`). Yeni bir
  set eklemeden önce o silahın kendi geometrisiyle ölç.
  `test/tutus.mjs` yumrukların sapta olduğunu ölçüyor; mutasyonla ısırdığı
  gösterildi.
- **B yolu da açık (v7.99.9):** kullanıcı dövüş fikrini anlatır,
  `addon/arac/blender_film.py` senaryodan altyazılı film çizer
  (Blender + MCprep dokuları, sanal makinede). Kurallar oyunla aynı
  (vuruş, hamle, temas, kamera açıları). Ayrıntı ve süre ölçümü:
  `REFERANS_BLENDER_MCPREP.md` son bölüm.
- **Zemin ve yatış (v7.99.14, kullanıcı: "yerde yatarken havada
  yatıyormuş gibi"):** filmde aktör ayak izinin (0,6×0,6) altındaki en
  yüksek bloğa basar (`blender_film.zemin_yuksekligi`); çukuru çizen
  `zemin_kur` aynı `cukur_derinligi`'ni kullanır — ikisini ayırma, aktör
  görünen zeminden kopar. Yere yatan bir poz yazarken ya da yatış yeri
  seçerken `arac/zemin_denetim.py`'ye sor: baş/gövde/bacakların alt
  yüzünün ≥ %90'ı zeminde, ayaktaki aktöre ≥ 0,45 blok (`test/zemin.mjs`).
  Elle yükseklik (`"z"` olayı) yalnız sahne isterse; `null` zemine döndürür.
- **Karanlık kötü (v7.99.14):** oda sahnesinde `oda.kotu` aktörüne hiçbir
  ışık ulaşmaz ve kompozitörde bedeninin kapladığı piksellerde yalnız kendi
  gözlerinin ışık grubu kalır (`kotu_karanlik_kur`). Işık bağlaması yetmedi:
  kapı açıkken kamerayla kötü arasındaki aydınlık sis onu griye çeviriyordu.
  Kompozitör **CPU'da** çalışır (`compositor_device = "CPU"`): Blender
  5.2'nin varsayılanı GPU ve EGL bağlamı açıyor; bulut işçisinde `libEGL.so.1`
  yok, oda işçisi o01 bu yüzden durdu. İşçiye paket kurdurmak yerine EGL'siz
  yol seçildi (ölçüldü: CPU aygıtında hiç EGL yüklenmiyor).
- **Dövüş v2 (v7.99.14):** yere vuran, blok kaldırıp atan, düşüp kalkan
  dövüş `zaman_cizelgesi` içinde fizikle kurulur (`toprak_parcalari`, kaçışta
  dokunulmazlık, `itme`). Elle çekim (`"aci": "elle"`) `a`/`b` taşırsa
  kamera denetimi ikisini de konu sayar — hızlı eksen dönüşlü an (kaçış,
  fırlatma) için sabit kamerayı böyle yaz. Kalıp açılar (`yan`, `dusuk`,
  `omuz`) ayakta duran aktöre göre kurulu: diz çöken, yatan ya da birbirine
  giren aktörde denetim temiz dese de kadraj bozulabiliyor. Yeni dövüş
  çekimini çizime vermeden önce **her çekimden bir önizleme karesi çiz**
  (v7.99.14'te yedi çekim ve çizimi çökerten bir hata böyle bulundu).
- **Yetenek haritası (v7.99.14):** film aracının bugün neyi yapıp neyi
  yapamadığı (hamle, poz, efekt, kamera, sahne), geçmiş hatalar ve onları
  yakalayan katman, çizim maliyeti `addon/FILM_YETENEK_HARITASI.md`'de;
  yeni bir dövüş ya da sahne konuşulurken önce oraya bak. **Kural:** film
  aracına yeni bir hamle, efekt, kamera ya da sahne eklenince harita
  **aynı commit'te** güncellenir.
- **Hazır paketler (v7.99.15):** `arac_kur.sh` efekt (Pooka'nın Minecraft
  efektleri, Kenney parçacık/duman), animasyon (Quaternius UAL 1–2: yumruk,
  yuvarlanma, kalkan, fırlatma, yerden kalkış, büyü atma) ve ses paketlerini
  `$FILM_PAKETLER`'e (`/opt/araclar/paketler`) kurar; gerçekçi VDB patlamaları
  yalnız `--vdb` ile. Pooka ve Quaternius gizli `already-exists` deposunun
  `araclar` dalından iner: oturumda o depoya erişim yoksa önce `add_repo`.
  **Hiçbiri film aracına bağlı değil**; ölçüm, izin ve Mojang dokusu
  temizliği `addon/REFERANS_HAZIR_PAKETLER.md`'de, 2. bölümde hangisinin
  nerede kullanılacağı `addon/SERI_SEZON1.md`'de ("4 part kesimi"). Bağlamadan
  önce her efektten bir önizleme karesi çiz. Pooka sahnesi EEVEE; seçilen
  efektler Cycles'ta tek tek çizildi. **Tuzak:** Pooka dosyasındaki 92
  koleksiyonun 82'si görünüm katmanından dışlanmış. İçlerindeki nesne
  `hide_render` kapalıyken de boş çıkar; önce koleksiyonu ve üstlerini aç
  (bu, dört efekti yanlışlıkla "çalışmıyor" diye yazdırdı).

## Sahnede hata bulununca: önce teşhis, cila turu yok (2026-11-03)

Kullanıcının kesin kuralı: *"sahnede hata keşfettiğimizde hatanın nasıl
olduğunu yaz, hangi sorunlardan kaynaklandığını yaz; ondan sonra gerisi
zaten kolay. Sahnenin daha düzgün hâlini yapmaya çalışma, o zaman limit
tükeniyor."* Yeni oturumda da geçerli.

1. **Teşhis yazılır:** hata ne (hangi sahne, hangi saniye/kare), nasıl
   oluştu, hangi sebepten (kod mu, senaryo mu, ölçü mü), neden hiçbir test
   yakalamadı. Yeri `addon/FILM_YETENEK_HARITASI.md`'nin geçmiş hatalar
   bölümü; kullanıcıya da aynı özet.
2. **Düzeltme en küçüğüdür:** hatanın kendisi kodda ya da senaryoda
   giderilir ve testle kilitlenir. Fazlası yok.
3. **"Daha düzgün hâli" turu YOK:** düzeltilen sahneyi kendiliğinden yeniden
   çizip denemek, kadraj cilalamak, aynı sahneden peş peşe deneme kareleri
   almak yok. Limiti asıl bunlar tüketiyor. Yeniden çizim ve görsel deneme
   yalnız kullanıcı isterse yapılır, o da en az kareyle.

Neden: 2026-11-03'te yedi günlük limit uyarı seviyesindeydi. Yalnız hanedan
girişi sahnesi için yedi ayrı deneme çizimi yapılmıştı (kamera, poz,
kadraj).

## Animasyon serisi — LORE'dan ayrı evren (1. sezon)

Kullanıcının Minecraft animasyon serisi **sitenin evreninden ayrı bir
evren** (kullanıcının kararı: *"bu iki evren farklı evrenler"*). Seride
Barış güç açıyor; `LORE.md` "Barış güçsüz kalacak" diyor — çelişki
değil. Seriye ait hiçbir şey `LORE.md`'ye ya da `data.js`'e yazılmaz.

**Animasyon oyundan da ayrı (kullanıcı, 2026-11-04):** *"animasyon yapıyoruz ya,
bu benim telefonumdaki veya tabletimdeki Minecraft'taki Bedrock ile alakası yok;
bir şey benim bununla alakalı bir bilgime bağlıysa bunu sil — biri animasyon,
diğeri oyun."* Film kararı oyunun kuralına ya da kullanıcının oyunu hakkındaki
bir bilgiye dayandırılmaz (ör. sancağın "oyunda 6 desen katmanı" sınırı ve
oyundaki tarifi bu yüzden silindi). Film aracının model ve hareket dosyalarını
eklentinin klasörlerinden okuması yalnız ortak veri; kural değil.

**Film araçları yeni oturumda hazır gelir (v7.99.10).** `addon/arac/arac_kur.sh`
Blender 5.2.2 + MCprep 3.6.3 dokularını **resmî kaynaktan** indirip SHA-256 /
md5 ile doğrular, `/opt/araclar`'a kurar (`BLENDER`, `MCPREP_DOKU`); kuruluysa
hiçbir şey indirmez. Bulut ortamının **Setup script** alanında tek satırla
çağrılır (satır betiğin başında). İkili dosyalar depoya girmez; sürüm sabit,
atlanacaksa betikte elle değişir. `test/arac_kur.mjs` kilitliyor.

**DaVinci Resolve bu düzene alınmadı (kullanıcı istedi, ölçüldü):** Linux'ta
ayrı ekran kartı (≥4 GB VRAM) ve 32 GB bellek istiyor, bulut makinesinde
ekran kartı yok; ücretsiz sürümde betik/ekransız çizim yok (Studio'ya özel);
indirme kayıt formunun arkasında ve lisansı yeniden dağıtmayı yasaklıyor.
Resolve'dan istenen ses işi (kompresör, limiter, −14 LUFS) ffmpeg ile
`film_birlestir.py`'de yapılıyor; müzik/efekt/ortam ayrıca stem olarak
veriliyor, kullanıcı son miksajı kendi Resolve'unda yapabilir.

**Tam kalite çizim birden çok bulut oturumuna dağıtılır.** Bir makine kare
başına 6–25 dk; hız yalnız paralellikten gelir. `addon/arac/cizim_dagit.py
istem --isci 12` her oturuma verilecek tam metni üretir; oturum
`cizim_isci.py --isci k/12 --arka` çalıştırır, `--bekle` ile ayakta tutar.
Bloklar 3 kare (v7.99.10'da 10'du; limit dolunca yarım kalan 4,7 saatlik bloklar kayboldu), **serpiştirilmiş** (k. blok → k mod N; ağır sahne yayılır),
herkes önce Part 1'i çizer. Her blok **kayıpsız** paketlenir (x264rgb crf 0
ya da FFV1, ikisi de denenir, geri açılıp piksel md5'i tutan en küçüğü
kalır) ve hemen **gizli** `barisguveloglu-bit/already-exists` deposuna
itilir (`film/<senaryo>/<aaaa>-<bbbb>.mkv` + `.json` künye). Neden gizli:
film yayından önce bu depoda **görünmemeli** — buraya kare/video koyma.
Makine geri alınırsa aynı komut kaldığı yerden sürer (depodaki blok
çizilmez, Blender'ın 0 baytlık yer tutucusu silinir). `durum` ilerleme ve
tahmini bitişi, `eksik --yeni M` yeniden dağıtımı verir; `cizim_topla.py
--hedef <depo dışı>` kareleri doğrulayarak açar ve `film_birlestir.py`
komutlarını yazar. İşçiye **`--ayar` verilmez** (kalite kilidi; yanlış
boyutlu kare depoya giremez).
**Yeniden çizim (v7.99.14):** senaryoya `"cizim_surum": n` (n ≥ 2) yazılır;
bloklar gizli depoda ayrı klasöre (`film/<ad>_s<n>/`) gider. Eski bloklar
silinmez — silen commit otomatik izin sisteminde reddedildi, ekleme yolu
seçildi. Yeni sürüm kendi klasöründe TAM çizilir, eskiye geri düşülmez
(yarım kalan çizimde eksik kare sessizce eski sürümden gelmesin).
`test/cizim_dagit.mjs` 6. bölüm.

**Hesap limiti asıl darboğaz (v7.99.10, ölçüldü).** Çizim token harcamaz ama
her işçi oturumu ~100 dk'da bir bekleme döngüsünü yenilemek için bir model
turu ister (~100k bağlam; önbellek 1 saatte düştüğü için her tur baştan
yazılır). Bir günde 54 Opus işçi oturumu açılınca kullanıcının 5 saatlik
limiti doldu; işçiler döngüyü yenileyemedi, makineler geri alındı, 10
karelik bloklar bitmeden hepsi durdu ve gizli depoya tek paket girmedi.
Kurallar: **işçi oturumları `claude-haiku-5-5` ile açılır** (iş yalnız komut
çalıştırıp döngü yenilemek; çizim kalitesi Blender'da, modelle ilgisi yok),
blok 3 kare, ana oturum seyrek denetler. Limit dolarsa sıfırlanınca
`eksik --yeni` ile kalan iş yeniden dağıtılır. `test/cizim_dagit.mjs` Blender'sız ölçüyor.

**v7.99.11 dersleri (10 Ekim, ölçüldü):** limit aynı gün iki kez daha doldu
(14:19 ve 17:45 UTC) ve her seferinde BÜTÜN bulut işçileri öldü. İkincisinde
~2 saatte doldu: o pencerede ~87 oturum açılıp kapanmıştı (yeniden
dağıtımlar) ve ana oturum çok adım atmıştı. **Oturum açıp kapatmak pahalı;
plan bir kez kurulur, oynanmaz.** Ayrıca hesapta **aynı anda ~48 oturum**
çalışabiliyor: fazlası PENDING bekliyor ve kullanıcının kendi oturumunu da
bekletiyor — işçi sayısı kullanıcıya yer bırakacak kadar tutulur.
**v7.99.12'de ölçüldü: sırada (PENDING) kalan oturum, yer boşalınca
KENDİLİĞİNDEN BAŞLAMIYOR** — 33 işçi böyle 45 dk boşa bekledi, sonradan
açılanlar ise hemen başladı. Kural: işçiyi açtıktan ~1 dk sonra
`get_session`'a bak; `PENDING` + `disconnected` ise arşivle, yer açılınca
aynı işle yeniden aç. Bitmiş oturum yer tutmuyor; arşivlenen bağlı
oturumun yeri gecikmeyle boşalıyor. Sığ
klonda (`clone_depth 1`) sabit commit bulunamıyordu: `source_revision`'a
commit'in kendisi verilir. Limitten sonra temiz yeniden dağıtım:
`scratchpad/plan/plan9.py N` (kalan bloklar, Part 1 önce, eşit).

**v7.99.12 — kare bitince anında depoya.** Kullanıcının önerisi: limit
%90'a gelince uyarı al, işçilerin işini yedekle, limit dolunca oradan
sürdür. Yüzde görünmüyor: `get_session` çıktısındaki
`external_metadata.rate_limit_info` yalnız pencereyi (`five_hour`),
durumu (`status`, ölçüldüğünde `allowed`) ve sıfırlanma anını
(`resetsAt`, epoch sn) veriyor — denetimde ilk bakılan yer o. Limit
dolunca ana oturum da durduğu için "uyarı gelince yedekle" güvenilmez;
amaç uyarısız karşılandı: `cizim_isci.py` artık blok sonunu beklemiyor, Blender bir
sonraki kareyi çizerken biten kareyi paketleyip itiyor (yoklama 30 sn).
Oturum ölünce kaybolan en fazla o an çizilen kare; yeniden başlayan işçi
depodaki her kareyi atlıyor (`biten_kareler` zaten kare düzeyinde).
`test/cizim_dagit.mjs` 4c işçiyi ve Blender'ı SIGKILL ile öldürüp ölçüyor;
yoklamadaki itme kaldırılınca düştüğü gösterildi. Çalışan işçiler eski
commit'te kalır (yarıdaki bloklarını kaybetmesinler diye); yenisi yalnız
yeniden açılan işçilere verilir.

**v7.99.12 — ses seviyesi ölçülerek.** `film_birlestir.py`'nin tek
geçişli `loudnorm`'u hedefi tutturmuyordu: 38 sn'lik gerçek Part 1
denemesinde −14 yerine **−11,3 LUFS** ölçüldü. Artık film önce kayıpsız
sesle (FLAC) ara dosyaya yazılıyor, yükseklik ölçülüyor, fark doğrusal
kazançla kapatılıyor (`ses_ayarla`; video kopyalanır, AAC yalnız bir
kez). Tek seferlik kazanç da yetmiyor (mutlak −70 LUFS kapısı yüzünden
−2,7 dB → −13,5), kazanç yalnız sesle ölçülerek yineleniyor.
`test/ses_seviye.mjs` gerçek Part 1 sesiyle ölçüyor; kazanç kapatılınca
ve yineleme kaldırılınca düştüğü gösterildi.

Yayın kuralları (Mojang kullanım kılavuzu, her videodan önce): **`addon/REFERANS_MOJANG_KILAVUZ.md`**.

Kararların tek kaydı **`addon/SERI_SEZON1.md`**: karakterler (El-Harkos,
Ice-man / Deney 081, sezonun ana kötüsü), 1. bölümün sahne sırası,
1080p30 kararı ve açık sorular. Orada olmayanı uydurma; sor.

**Gemini işçi (2026-10-26).** Kullanıcı Astra'dan (ChatGPT) vazgeçti;
yerine Gemini 4 Argon (Google AI Pro, Gemini uygulaması) Claude'un
**işçisi**, takım arkadaşı değil. GitHub'a bağlı değil, **asla kod
yazmaz**; iş kullanıcının üzerinden yürür (Claude görev metnini yazar,
kullanıcı Gemini'ye verir, cevabı getirir, Claude doğrular). Üç görevi
var: denetim, kaynak ve lisans araştırması, görsel taslak ve kapak.
Kurallar, Gem talimatları ve Argon'u kullanma dersleri:
**`addon/GEMINI_ISCI.md`**. Gemini videoyu saniyede bir kare görüyor; tek
kare için `addon/arac/denetim_pafta.py` (`test/denetim_pafta.mjs`).

**Zisa'nın büyü işareti — `addon/arac/alin.py` (2026-11-28, 4. madde).** Aktörde
`"alin": true` (yalnız `zisa.png`): perçem şapka katmanının 1–6. sütunundan altı
ayrı tel, alında Tanrıça sembolü `)(` (mor, 8 kat çözünürlük). `"buyu": sn` olayı
sembolü parlatır, telleri kaldırıp açar (`"percem": false`: Ender bıçakları, teller
kalkmaz). Dinlenmede görünüş skinle bire bir (gövdeye perçemi silinmiş kopya
giydirilir, kullanıcının dosyası değişmez). Sayılar SERI_SEZON1.md "Büyü işareti"
kaydından; kilit `test/alin.mjs`.

**Ordu ve Ice-man'in asası (2026-11-29, 5. madde).**
- `addon/arac/ordu.py`: senaryoda `"ordu"` yüzlerce yaratığı tek satırla kurar
  (dizilim, bekleme, önden arkaya ilerleme). Üyeler senaryoya **yazılmaz**: film
  aracı, sürü ve ses `ordu.aktorler` / `ordu.olaylar`'dan okur. `senaryo["aktorler"]`'i
  doğrudan okuyan yeni kod yazma, `OR.aktorler(senaryo)` kullan. Blok mekânda her
  gözün ve yolun zemini denetlenir. Bloklar bittiği yerde zemin çizilen ufuk
  düzlemi (kullanıcı: *"orduyu azıcık daha büyüt, bayağı büyük olsun"*; ordu 26
  blokluk çimen şeridine sığmıyordu): `mekan.ufuk_yuksekligi`, yalnız aktörün
  zemini için (`blender_film.zemin_yuksekligi`); patlama, görüş ve kamera
  denetimi bloklara bakmaya devam ediyor. Yürüyen üyenin yolu başka grupların
  üyelerine karşı da denetlenir (gruplar yazıldığı sırayla yerleşir: önce duran
  grup). Kilit `test/ordu.mjs`.
- `addon/arac/asa_ayisigi.py`: Ay Işığı Asası oyundaki 32×32 çizimin aynısı, filmde
  sapı dik. **Dönüş küplerde, kemikte değil:** film aracı silahın kendi kemiğinin
  dönüşünü sıfırlıyor (`kemik_kupleri`). Asalı, setsiz aktörün taban duruşu
  kendiliğinden `asa_bekle`; `asa_kaldir` `"tut": true` ile tutulur, `asa_indir`
  `"poz_bitir": true` ile biter; `asa_parla: sn` küreyi parlatır. Tutuş
  `film_poz.silah_tutus` (tırpanınkiyle aynı çözücü). Kilit `test/asa_ayisigi.mjs`.

**Barış'ın formu — `addon/arac/form_model.py` (v7.99.14).** Senaryoda
aktöre `"form": "alt"` (ya da `"omuz"`): ana aktör modeli + iki ek kol,
bütün beden 1,5 kat. Ek kollar ana kolun **alt kemiği** (depodaki Ben 10
Dört Kol modelinin düzeni) — kendi omzu etrafında dönen ek kol, yürüyüşte
geri sallanan ana kolla çarpışıyordu (ölçüldü). Ölçek kökte DEĞİL ayrı
bir boşta: kök ölçeği görünürlük için 0/1 anahtarlanıyor. Kamera ve adım
ölçekle çarpılıyor; ölçek 1 iken sonuç birebir eski
(`test/form_model.mjs` 14.000'den fazla çekimde karşılaştırıyor).
Yerleşim kararı kullanıcının.

**Hanedan ve köylüler — `addon/arac/hanedan.py` (v7.99.16).** 2. bölümün
mekânı blok blok üretiliyor; Blender yalnız önizlemede
(`arac/hanedan_onizle.py`). Parçalar:
- `blok_kur.py`: blok listesinden doku başına örgü (Minecraft adları, yüz
  ayıklama, döndürme). Fener dokusu küçük bir atlas (`FENER_BOLGE`), yatık
  kütüğün halkası ekseninin iki ucunda: ikisi de önizlemede yanlış çıktı,
  test kilitliyor.
- `hanedan.py`: sur, tepe, merdiven, kale, üç ev halkası, tarlalar,
  azıcık ağaç ve çiçek, az sayıda köylü (`bilgi["koyluler"]`, blok değil).
  Evler sıkı diziliyor (`halka_diz`: her ev bir öncekinin gerçek ucundan
  başlıyor, sabit adımla dizilince halkada boşluk kalıyordu); ev
  merkeze bakan en yakın ana yöne döndüğü için çapraz açılarda halka
  bandına yalnız küçük evler sığıyor.
  **Ölçülerin ve biçimin hepsi Claude'un önerisiydi; kullanıcı 2026-11-02'de
  onayladı** (ölçüler SERI_SEZON1.md, "Hanedanın tasarımı ONAYLANDI").
- `koylu.py`: köylü modeli ve doku katmanları. Kutular Java 26.3 JAR'ından
  `javap` ile okundu, uydurulmadı (REFERANS_MOJANG_KILAVUZ.md "Köylü
  dokuları"). Dokular Mojang'ın: `arac_kur.sh` resmî JAR'dan
  `$KOYLU_DOKU`'ya kurar, **depoya girmez**.
- `yapi_olc.py` + `koy_evleri.py`: yapıları gerçek oyundan (BDS) ölçer.
  Cadı kulübesi ölçüldü (`yapilar/cadi_kulubesi.json`); köy taraması betik
  bekçisine takılıp bitmedi, evler şimdilik `ev_tipi` ile elle kurulu.
  `koy_evleri.json` oluşursa hanedan onu kullanır.
- `test/hanedan.mjs`: sur, kapı, merdiven, evlerin bandı ve araları,
  yolların açıklığı, köylülerin durduğu yer, köylü modeli ve şapka kuralı.
  Film aracına (`blender_film.py`) henüz bağlı değil; bağlanınca
  FILM_YETENEK_HARITASI.md aynı commit'te güncellenir.

**Bataklık ve cadının kulübesi — `addon/arac/kulube.py` (v7.99.16).**
2. bölüm Part 1'in mekânı. Kulübe ölçülenin aynısı + kullanıcının iki
eklemesi (kırmızı yatak, kitaplık); yatağın başı **kuzeyde**, çünkü yatak
dokusunun yastığı kuzeye çiziliyor. Bataklığın renkleri ve meşesi Java
26.3 JAR'ından okundu (sayılar, dosya değil); havuzların, ağaçların ve
geçidin yeri Claude'un önerisi. Önizleme `arac/kulube_onizle.py`, kilit
`test/kulube.mjs`. İki tuzak:
- **Blender 5.2'de `NISHITA` gökyüzü yok.** Türü ayarlayan satır hata verip
  aynı `try`'daki güneş yüksekliğini de atlıyor; yüksekliği ayrı yaz.
  `blender_film.py`'de bu satır duruyor, bilerek düzeltilmedi
  (FILM_YETENEK_HARITASI.md "2. bölümden önce açık").
- **Ufuk düzlemi suyu örtmesin:** suyun üstü bloğun 14/16'sında; ufuk
  yapının dışında başlamalı (kulübede ortası boş çerçeve, hanedanda
  surdan başlayan halka).

**Buz ordusu — `addon/arac/buz_ordu.py` (2026-11-24).** Ice-man'in ordusu:
- **Yaratıklar:** zombi (3 aşama), iskelet ve buz yayı, creeper, örümcek
  (ikişer aşama).
- **Ölçüler:** kutular, pivotlar ve dönüşler Java 26.3 JAR'ından `javap`
  ile okundu (köylüdeki JAR). Sayılar alınır, JAR depoya girmez; kaynak
  REFERANS_MOJANG_KILAVUZ.md "Buz ordusu modelleri".
- **Deriler:** kodla çiziliyor, Mojang dokusu yok. Her doku pikseli film
  aracının UV kuralıyla (`bedrock_onizleme.kupler`) modeldeki 3B yerine
  çevrilip boyanıyor; buz, virüs damarları ve çatlaklar kutu kenarlarından
  kesintisiz geçiyor.
- **Ayna:** Java'da aynalı olan parçalar ayrı UV alıyor, çünkü film aracı
  "mirror"u uygulamıyor.
- **Buz kabuğu:** yarı saydam bir üst katman (`buz_*` kemikleri, zombinin
  şapkası). Kalınlığı oyunun zırh katmanından: iç zırh 0,5, dış zırh 1,0.
  Üstüne buz düşmeyen kabuk küpü üretimde budanıyor.
- **İskeletin göğsü:** kaburga araları bilerek boş, içte buz kalbi var.
- **Kemikler:** zombi ve iskelet aktörün kemik adlarını taşıyor.
- **Durum:** görünüş onaylandı (kullanıcı, 2026-11-24); kilit `test/buz_ordu.mjs`.
- **Filmde (2026-11-24, kullanıcı: "1. maddeyle başlayalım"):** `arac/yaratik_film.py`.
  Aktörde `"yaratik"` + `"asama"`; olaylar `saldirgan`, `saldir`, `nisan`, `tisla`.
  Silah `karanlik_tirpan_hilal` (Hilal Ay) ve `buz_yay` üreteçten, ışıması
  piksel piksel. Yürüme sayacı, zombi kolu, yay duruşu, creeper ve örümcek
  bacakları, creeper şişmesi oyunun kodundan; kilit `test/yaratik_film.mjs`.
  Ayrıntı FILM_YETENEK_HARITASI.md "Karakter".
- **Oklar (2026-11-25, kullanıcı: "ikisini de yap"):** `arac/ok_film.py`. İskelet
  `ok` olayıyla atar; savuşturan `savustur` aralığında oku atanına geri yollar.
  Fizik, atış ve okun ölçüsü oyunun kodundan (REFERANS_MOJANG_KILAVUZ.md "Buz
  okları"); savuşturma filmin kuralı. Kilit `test/ok_film.mjs`; ayrıntı
  FILM_YETENEK_HARITASI.md "Hamle".
- **Patlama ve gedik (2026-11-25, 3. madde):** `arac/gedik.py`. Creeper `patla: [x, y]`
  ile patlar (önce `tisla`); bloklar oyunun ışınlarıyla kırılır, mekân zamana göre
  değişir (`mekan.ZamanliMekan`: zemin, görüş, kamera denetimi ve çizim o anın
  bloklarına bakar). Moloz ve toz filmin kuralı. Kilit `test/gedik.mjs`.
- **Kar fırtınası ve yıldırım (2026-11-25, 3. madde):** `arac/firtina.py`. Senaryo düzeyinde
  `"firtina"` (yoğunluk, geliş yönü, kar, duvar, gök, sis, yıldırım); kar geometri düğümleriyle
  kamerayla giden kutuda. Yıldırımın biçimi ve ömrü oyunun kodundan, gök gürültüsü uzaklık / 343
  sn sonra (filmin kuralı). `atmosfer` ile birlikte yazılmaz. Kilit `test/firtina.mjs`.
- **Kar örtüsü (2026-11-29, kullanıcı: "yerler hâlâ dümdüz"):** `arac/kar_ortusu.py`. Senaryoda
  `"kar_ortusu": {"katman": 1}`: Java'nın kar kuralı (2 px katman, üstü tam yüzlü bloğa, ışık < 10;
  karlı çimen). Oyunda kar tutmayan çatılar (merdiven, alt yarım basamak) ve toprak yollar filmde de
  karlı (kullanıcı: "Yollar, Çatılar"; `FILM_KARLANAN`): kar bloğun üstü açık yüzlerine iner, havada
  kar yok. Fenerlerin çevresi oyundaki gibi karsız. Yalnız çizim: kar zemin sayılmaz (oyunda da tek
  katman ayağı tutmuyor). Kar katmanı altındaki bloğun patlama grubuna girer. Kilit `test/kar_ortusu.mjs`.
- **Can ve ölüm (2026-11-29, 6. madde):** `arac/olum.py`. Oka vurulan yaratık oyunun canı, ok hasarı,
  zırhı ve koruma süresiyle can kaybeder, 10 tik kırmızı yanar; can bitince durur, sol yanına devrilir,
  1 sn sonra "puf" diye kaybolur (sayılar Java 26.3 JAR'ından, REFERANS_MOJANG_KILAVUZ.md "Ölüm ve
  yaralanma"). Ölen yaratığın yürüyüş, bakış ve üreteç olayları sessizce düşer; elle yazılmış eylemi
  HATA. Ok ölmekte olanın içinden geçer. `"can"` yalnız yaratıkta. Kilit `test/olum.mjs`.
- **İnsan okçu (2026-11-29, 6. madde):** `arac/yay_film.py`. Aktörde `"silah": "yay"`: elde oyuncunun
  yayı (MCprep dokusu, germe kareleri, oyunun el zinciri), gererken iki kol ileri, boşta sağ kol −18°.
  Ok 3 blok/tik, kritik, hedefe giden alçak yaydan (nişan filmin kuralı); "normal" ok, buz kırığı yok.
  Sayılar REFERANS_MOJANG_KILAVUZ.md "Okçu". Kilit `test/okcu.mjs`.
- **Kalkan (2026-11-29, 7. madde):** `arac/kalkan_film.py`. İnsan aktörde `"kalkan": true` (sol elde oyunun
  kalkanı), `"kalkan_kaldir": sn` blok duruşu; 0,25 sn sonra 90° içinden geleni karşılar: ok hızının −0,1'iyle
  seker, `"saldir": "<hedef>"` ile vuran zombi **sendeler** (kullanıcı, 2026-11-30: oyunun geri sıçraması "gerçekçi
  değil"; yerden kesilmez, 0,6 blok geri, açılar 1. bölümün `sendele` pozundan; `sendeleme_yolu`/`_pozu`). Doku `arac_kur.sh` ile resmî
  JAR'dan (`$KALKAN_DOKU`), depoya girmez. Kilit `test/kalkan.mjs`.
- **Köylü ve kapı (2026-11-29, 8. madde):** `arac/koylu_film.py`. `"yaratik": "koylu"` (+ `tip`, `meslek`,
  `seviye`), dokusu `$KOYLU_DOKU`'dan çizim anında; blok mekânda `"kat": 1`. Kapı: `{"t", "blok_kapi": [x, y, z]
  (alt yarı), "ac": bool}` (`mekan.kapi_olaylari`). Kilit `test/koylu_film.mjs`.
- **Ömer'in pelerini (2026-11-30):** `arac/pelerin.py`. `"zirh": "omer"` taşıyan aktörün pelerini oyunun formülüyle
  sallanır (pelerin noktası aktörü tik başına 0,25 izler; açı gövde yönünden; Java 26.3, REFERANS_MOJANG_KILAVUZ.md
  "Pelerin"). Senaryoda ayar yok. Fark aktörün o karede **çizildiği** konumla alınır: tik konumlarının ara değeri
  alınınca karedeki bir sıçrama pelerini yarım tik önce savuruyordu (test bunu da ısırıyor). Kilit `test/pelerin.mjs`.
- **Pencereden atlayış (2026-11-30, 9. madde):** blok mekânda `{"t", "blok_kir": [[x, y, z], ...], "aktor" ya da "yon"}`
  blokları o anda kaldırır (`mekan.ZamanliMekan`); camlar `cam_kir` levhası (her parça kendi zeminine iner, pervaza
  çarpar), öteki bloklar oyunun kırılma parçacıkları (`arac/kirilma.py`). `zipla` tavana çarpar (baş bloğa değince
  düşey hız 0; Java 26.3): hiç değmeyen zıplamada hesap bire bir eskisi, Part 1 değişmez. Zisa'nın odası 2,94 blok,
  denizliğe ancak koşarak zıplanır (duran zıplayış `ani_kalkis`). Kilit `test/pencere.mjs`.
- **Bilinen (2026-11-29, ölçüldü, karar kullanıcının):** film aracı kutu UV'li her küpün dokusunu kendi yerinde
  aynalı çiziyor (bütün aktörler). Ayrıntı FILM_YETENEK_HARITASI.md "Dokular küp küp aynalı".

**Piglin ve lav koyu — `addon/arac/piglin_film.py`, `addon/arac/lav_koyu.py` (2026-12-05).**
3. bölümde anlaşılacak sahne (kullanıcı: piglin çapa atıyor, "?", lava giremiyor,
lavın altında Satanachia'nın iskeleti). `"yaratik": "piglin"` (model, kulak, savuruş
JAR'dan; olaylar `capa`, `takil`, `cek`, `birak`, `soru`), `"mekan": "lav_koyu"` (Nether:
gök yok, lav akar, lav altı sisi, iskelet). Sayılar REFERANS_MOJANG_KILAVUZ.md "Piglin" ve
"Nether ve lav"; kilit `test/piglin_lav.mjs`. Sahne taslağı onay bekliyor (SERI_SEZON1.md);
onaylanmadan `addon/film`'e girmez.

**Akıcı hareket — `addon/arac/hareket.py` (v7.99.16).** Kullanıcı:
*"robotik dövüşlerden ya da hareketlerden memnun değilim."* Senaryoda
`"akici": true`: yaylı dönüş, ivmeli yürüme, ayak temasına inen gövde,
başın hedefe bakması, yumuşak geçişler, eğrili film pozları, yöne göre
ırkilme. **Yazılmazsa eski hareket**; 1. bölümün senaryoları bilerek
değiştirilmedi (dosya özeti çizilmiş blokların künyesinde). Yeni her
senaryo `"akici": true` taşır, `test/hareket.mjs` kilitliyor. Ayrıntı ve
ölçüler FILM_YETENEK_HARITASI.md "Akıcı hareket".
Ayar açık diye güvenilmez (kullanıcı: *"bunları ayrıca denetle"*): yeni
ya da değişen her senaryo `python3 addon/arac/hareket_denetim.py <senaryo>`
ile ölçülür, bulgu sıfır olmalı (`test/hareket_denetim.mjs`). Bulgu
çıkarsa önce sebep film aracında mı senaryoda mı, ona bakılır.

**Dövüş hissi ve efektleri (2026-11-08).** Kullanıcı: *"daha fazla araştırma
yap, hepsini de ekle."* Yeni her dövüş senaryosu `"vurus_donmasi": true` ve
`"darbe_vurgusu": true` taşır (vuruş donması, travma sarsıntısı, savrulma
sesi, sıralı ırkilme; yazılmazsa film bire bir eskisi). Olay efektleri
(`isaret`, `cam_kir`, `patlama`, `darbe_karesi`), sürü düzeni (`"suru"`) ve sis
perdesi (`"atmosfer"`) `arac/dovus_efekt.py`'de; ayrıntı ve açık maddeler
FILM_YETENEK_HARITASI.md "Dövüş hissi ve efektleri". **Bilinen:** hareket
denetimi her dövüşte hamle atılmasını ve darbe itmesini `ani_kalkis` sayıyor;
ilk dövüş sahnesi yazılırken karar verilecek.

**Beğen / abone animasyonu her videoda 3 kez (kullanıcı, 2026-11-08).**
*"Bundan sonraki her videoda bunu ekleyelim, 3 tane olsun, farklı yerlerde."*
`film_birlestir.py` `--cagri` verilmezse `arac/cagri_animasyon.py`'nin
katmanını videonun %15, %50 ve %85'ine kendiliğinden ekler (`test/cagri.mjs`).
Yayına giden bir videoda `--cagri yok` kullanılmaz.
**Animasyon gelince film durur (kullanıcı, 2026-11-22):** *"abone ol beğen
geldiği an animasyon dursun, bu abone ol beğen şeyi sonlandıktan sonra
başlasın."* O andan önceki son kare 6 sn donar, film sesi susar (yalnız
çağrının kendi sesi), sonra film kaldığı yerden sürer; hiçbir kare atlanmaz,
her çağrı videoyu 6 sn uzatır (`film_birlestir.durdurma_filtre`). Varsayılan
an bir altyazının ortasına düşerse en yakın altyazısız ana kayar (cümle
yarıda donup 6 sn ekranda kalmasın; `cagri_zamanlari(..., yazilar=)`). Test
kayıpsız sahte filmde kare dizisini bire bir ölçüyor; ffmpeg 6.1'de `loop`
filtresinin `start`'ı bir önceki kareyi donduruyor, kod buna göre yazıldı.

**Çizimden sonra yazı ekleme (kullanıcı, 2026-11-22).** Çizilmiş bir parta
konuşma istenirse iki yol var: senaryoya `soyle` yazmak ağız ve konuşma
hareketi çizdirir, yani o sahne baştan sona yeniden çizilir; iç ses, anlatıcı
ya da ağzı görünmeyen birinin sözü ise `film/yazi_ekleri/*.json`'a yazılır,
birleştirmede altyazıya girer, kare değişmez (`film_birlestir.yazi_ekleri`,
`test/yazi_eki.mjs`). Satırları Claude taslak yazar, **kullanıcı onaylamadan
dosyaya girmez**; onaylanan satırlar `SERI_SEZON1.md`'ye de yazılır.
