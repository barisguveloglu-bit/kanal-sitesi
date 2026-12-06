# Minecraft animasyon serisi — 1. Sezon

Bu dosya kullanıcının (Barış) videoları için verdiği kararların kaydı.
Yeni karar geldikçe burası güncellenir; **burada olmayan bir şey
uydurulmaz** ("sahte içerik yasak" kuralı burada da geçerli).
Açık kalan her şey en altta "Açık" diye duruyor.

## Evren kuralı — LORE'dan AYRI

Seri, sitenin evreninden (`LORE.md`) **ayrı bir evren.** Kullanıcının
kararı: *"bu iki evren farklı evrenler."*

- Seride Barış'ın gizemli güçleri açılıyor. `LORE.md` "Barış güçsüz
  kalacak" diyor; çelişki değil, çünkü ayrı evren.
- Seriye ait hiçbir şey `LORE.md`'ye ya da `data.js`'e yazılmaz,
  sitede görünmez. (`LORE.md`'deki EK bölümleriyle aynı mantık.)
- El-Harkos, Ice-man / Deney 081 ve sezonun ana kötüsü yalnız bu
  dosyada yaşar.

## Teknik kararlar

| konu | karar |
|---|---|
| yol | B — Blender + MCprep (`arac/blender_film.py`) |
| görüntü | **1920×1080, 30 kare/sn** |
| neden | gönderilen deneme filmi 640×360 · 24 kare/sn · 6 örnekti (önizleme ayarı) ve "çamur gibi" göründü |
| örnek sayısı | 32–64; asıl çizimden önce tek kare ölçülerek seçilecek |
| süre tahmini | kare başına ~25–50 sn → video dakikası başına 12–25 saat (ölçülmedi, tahmin) |
| **dizli bacak** (v7.99.15) | Kullanıcı topuz önizlemesinde *"ayakları karakterin yerden kesiliyor"* dedi, sonra *"Evet, filme diz ekle"* (2026-10-18). Yalnız film: senaryoda aktöre `"diz": true`, bacak uyluk + baldır, diz açısı Epic Fight'ın kendisi (`arac/diz_model.py`, `wom_cevir.py --diz`). Oyundaki model ve 1. bölümün senaryoları değişmez. |
| **tutuş — tamam** (v7.99.10; aşağıdaki not tarihçe) | Kullanıcı deneme filminde tırpan tutuşunu garip buldu ve *"tekrar tekrar kontrol et"* dedi. Pivot ve bel kemiği düzeltildi (duruş ve 1. vuruşta sapma ~1 px); Antitheus'un 2–4. vuruşu, agression ve guillotine'de sağ el hâlâ 10–18 px kayık (Epic Fight Tool_R'nin el içi ötelemesi çevrilmiyor, `arac/wom_cevir.py`). **Asıl çizimden önce bitirilecek.** |

## Karakterler

| kim | bölüm | ne biliniyor |
|---|---|---|
| **Barış** | 1– | **21 yaşında** (kullanıcı, 2026-10-19). İlk dövüş deneyimi; zorlanıyor. Silahı Karanlık Tırpan (kullanıcının dilinde "mızrak"). Skin: **`Simsek_Skin/uzak_akraba.png`** (aktör listesinde `uzak_akraba`) — kullanıcının seçimi. |
| **El-Harkos** | 1 | Ödül avcısı. Silahsız, yumrukla dövüşüyor. Avladıkları her silahla vücudunu delmeye çalışmış, hiçbiri işlememiş. Barış'ın ödülünü tamamladığını sanıyor; Barış'ın güçlerini açtığını fark etmiyor. **1. bölümde ölüyor.** Skin: **`kaynak_doku/ilkel_harkos.png`** ("İlkel Suikastçı El-Harkos", aktör listesinde `harkos`) — kullanıcının seçimi. |
| **Ana kötü** | sezon | **Tek karakter, iki beyaz göz** (v7.99.10 düzeltmesi; ilk yazım "iki çift" idi). Karanlık odada oturuyor. Askerleri var. Bedeni, yüzü, yapısı **hiç görünmüyor** — yalnız gözler. Kullanıcının gerekçesi: klasik kötü karakter imajı ve gizem. **Düzeltme (kullanıcı, 2026-10-12, Part 2'yi izleyince):** bedeni VAR ama karanlıkta — *"karanlık gözükmesi lazımdı yani ışığın gelmemesi lazımdı fakat ışık geliyor ve yani bedeni yok sadece gözü var"*. İlk çizimde beden hiç yoktu, duvarın ışığı gözlerin arasından görünüyordu. Beden **kullanıcının yaptığı skin**: `kaynak_doku/aktor/zifiri_kotu.png`. İlk gönderilen (taçlı, md5 `2415e5d9…`) önizlemede görülünce kullanıcı ikincisini seçti: *"onun yerine bunu kullansana, bunu da ben yaptım; sadece ışık gelmeyecek şekilde ayarla veya onun olduğu alana karaltı ekle"* — elmas miğferli, kırmızı-gri ceketli skin, 64×64 RGBA, geniş kol, temel katman tam opak, gelen dosya bire bir (md5 `f40137a84c07b6cfc176dbd99d5e7f7b`). Hiçbir ışık bedene ulaşmaz (kapı ışığı da gözlerin parıltısı da): simsiyah siluet + iki beyaz göz. Skinin renkleri karanlıkta görünmez; görünen, siluetidir (miğferin ve ceketin dış çizgisi). |
| **Ice-man** | 2 | Gerçek adı Ice-man, kod adı **Deney 081**. 2. bölümün düşmanı. Silahı **Ay Işığı Asası** (`pa:kns_asa_ayisigi`, Konsey eşyası): lacivert gövde, pençe biçimli baş, içinde buz mavisi küre. Kullanıcının gönderdiği görselle model karşılaştırılıp eşleştirildi. Modda dövüş seti yok; film için bir asa seti bağlanacak (Karanlık Tırpan'daki `OZEL_SILAH` yolu). Skin kullanıcıdan geldi (aşağıda). |
| **Komutan Ömer** | 2 | İnsanlara ait hanedanın askerî bir bölgesindeki komutan; ışıklı, harita masalı savaş odasında. Skin: **`kaynak_doku/aktor/omer.png`** — kullanıcının kendi yaptığı skin (2026-10-10), aktör listesinde `omer` (10. sıra, `pa:skin` = 9), 64×64 RGBA, geniş kol, md5 `35bfb612ddac5cce9ea74c59e106a33d`. |
| **Ana kötü — 3. bölüm** | 3 | **İlk kez arka planda görünecek** (kullanıcı, 2026-11-30: *"ayrıca ilk defa ama kötümüzü arka planda göreceğiz"*). Bölümde Nether'ın hikâyesi Satanachia üzerinden anlatılıyor. Nasıl görüneceği (siluet mi, ışıkta mı) açık. |
| **Asker** | 1 | Ana kötünün askerlerinden; El-Harkos'un öldüğü haberini patronuna getiren görevli. |
| **Pipos** (Barış'ın akıl hocası) | ? | Adı **Pipos** (kullanıcı, 2026-11-01). Barış'ın akıl hocası; Barış'ta bir potansiyel gördüğü için onu seçti, Barış için **manevi baba gibi**. Silahsız: *"akıl hocası için sadece yumruk düşündüm"*. **Dövüş sanatının adı: Kaplan sanatı** (kullanıcı). Üslup (kullanıcı): *"yumruk seti disiplinli olsun, dövüş stili akıllıca, bilgelik içeren dövüş stili olsun; savunması daha baskın, saldırısı geri planda olan"* — ve düzeltmesi: *"savunma önde olsun dedik de o kadar da abartılı önde olmasın; son saldırı hiç olmazsa ne olacak, o zaman dövüş bitmez, sürekli savunma yapar"*. Yani savunma önde ama ölçülü, **her dövüş bir bitiriş saldırısıyla biter**. El-Harkos'un saldırgan `yumruk` setinden ayrı, kendi seti. Ayrıntılı taslak (onay bekliyor): `DOVUS_KAPLAN_SANATI.md`. Kullanıcının bir arkadaşı animasyonda yer almak istedi; skini kullanıcı yaptı, **sarı renkler ağırlıklı** (altın-siyah, beyaz başlık, göğüste altın amblem). `kaynak_doku/film_aktor/pipos.png`, 64×64, geniş kol, md5 `ace916170b14a953f954880b3a06336d`. Oyunun aktör listesine **girmedi**: oraya alfabetik eklenir ve mevcut aktörlerin `pa:skin` sırasını kaydırabilirdi; şimdilik yalnız film. |
| **Mikami** (Barış'ın çocukluk arkadaşı) | ? | **Adı Mikami** (kullanıcı, 2026-11-08: *"çocukluk arkadaşının adı bundan sonra Mikami, bundan sonra öyle diyeceğiz"*). Barış'ın çocukluk arkadaşı (kullanıcı, 2026-11-01). Kraliyet büyüsü ama asa yok: *"büyücülerin genelde bir asası olur ya onda farklı onun silahları var"*. Silahları iki tabanca, **Ebony & Ivory** (arkadaşının seçimi): sağ elde siyah, sol elde beyaz. Skini kullanıcı yaptı, arkadaşının isteğiyle **Dante'ye benzetildi**: gümüş-beyaz saç, mavi göz, koyu bordo uzun ceket, lacivert gömlek. `kaynak_doku/film_aktor/cocukluk_arkadasi.png`, 64×64, geniş kol, md5 `aad31c91f2c7e7485e5cfda3e4d94142`; aktör listesine girmedi (aynı sebep). Tabanca modeli **kendi küp modelimiz** (`arac/ikiz_tabanca.py`, Capcom'un modeli ya da dokusu alınmadı); biçimi ve boyu Claude'un taslağı, onay bekliyor. Silahlı dövüş film aracında henüz yok. |
| **Wither iskeleti** (adı açık) | 3 | **Yeni karakter (kullanıcı, 2026-11-30):** *"wither iskelet, fakat normal iskeletlerden farkı şu: 2000 yıldır turnuvalarda savaşıyor Nether'da; ve 1. sezon ana kötümüz Nether krallığı ile iyi olduğu için bazı adamlar istemiş ve bunu seçmiş; yanında da kılıcı var."* Yüzündeki izler: *"kapıştı arenada, lavlı bir yer; iri yarı bir zoglin boğazından tutup lava doğru itmeye çalışmış fakat başarılı olamamış — tam başarılı değil ama yarım başarılı."* ("yarım başarılı": yüzünün bir yarısı lava değip yandı diye okundu, doğrulanmadı.) Görünüş: kullanıcının gönderdiği görsel (6 yönden skin ve kılıç). **Skin ve kılıç kullanıcının kendi yaptığı** (seçenekli soruda *"Ben yaptım"*); skinin 64×64 PNG'si ve kılıcın dokusu bekleniyor (görsel yalnız çizim, skin dosyası değil). Koyu gri-siyah taş dokulu beden, kırmızı gözler, yüzün bir yarısı ve göğsün ortasına inen şerit beyaz (iz), yanında alev biçimli kırmızı kılıç (kabzada kırmızı taş). **Beden görseldeki gibi** (kullanıcı: *"gönderdiğim görseli dikkatlice incele"*): oyuncu bedeni, Steve tipi geniş kol (kollar bacaklar kadar, 4 piksel), Barış ve Ömer'le aynı film gövdesi. **3. bölümde çıkıyor** (kullanıcı): *"3. bölümde Nether'ın genel olarak hikayesini göreceğimiz için, Satanachia tarafından, onu da göreceğiz."* **Açık:** adı. |
| **Tuakann** | 3 (geçmiş) | **Nether'ın imparatoru** (kullanıcı, 2026-12-01); kendini Nether Kralı ilan etti. Nether milliyetçiliğini faşizmle birleştiren karizmatik lider; meşru tanımayanlara karşı haçlı seferleri. Bir sefere giderken öldü, krallık oğluna kaldı. Satanachia onun komutanıydı. Döneminde Nether'daki bütün moblar tek çatı altında: Nether'ın altın çağlarından biri. **15.000 yıl önce** yaşadı. Ayrıntı: "Nether'ın geçmişi — Tuakann". **Görünüş (kullanıcı, 2026-12-01):** kullanıcının gönderdiği görsel (10 görünüş: üst sıra taçlı ve pelerinli, alt sıra taçsız ve pelerinsiz; yanında balta). Kullanıcının sözü: *"Tuakann görünümü taçlı ve taçsız; hep pelerini var"* — iki hâl var (taçlı, taçsız), **pelerin her ikisinde de**; görseldeki pelerinsiz sıra yalnız skini göstermek için okundu. Pelerin: *"Nether krallığındaki sadece krallara vermek için tasarlanan bir pelerin"*. Görselden okunan (Claude'un tarifi, kullanıcı doğrulamadı): piglin yüzü (çıkıntılı pembe burun, alt çeneden yukarı kıvrılan krem dişler), bir göz beyaz-koyu yeşil, öbürü kırmızı-siyah; başın bir yarısı (karakterin solu) kemik renginde, yeşil lekeli, zombileşmiş piglin gibi; altın taç (önde büyük, yanlarda küçük zümrüt; mazgallı üst kenar; iki yanda koyu kızıl-kahve boynuz; boynuzlar tacın parçası, taçsız sırada yok); koyu kızıl zırh, altın desenler, gri (netherite rengi) omuzluk ve göğüslük, altın çizmeler; siyah pelerin, koyu kızıl kenar, üstte ve altta turuncu üçgen süs, ortada kızıl-altın bir arma (sarı gözlü, sarı çerçeveli ağızlı bir yüz, iki yanında kızıl alev/boynuz biçimleri); altın balta (iki yanda altın ağız, sapı kızıl-altın baklava desenli). Beden oyuncu bedeni, geniş kol; görseldeki dış katman Wither iskeletindeki gibi 3B kabartma. **Açık:** görseli kimin yaptığı, baltanın adı, filme nasıl alınacağı. |
| **Tuakann'ın oğlu** (adı açık) | 3 (geçmiş) | Babasından krallığı devraldı (kullanıcı, 2026-12-01). Satanachia onu zayıf buldu, öldürmeye kalkıştı; Satanachia'nın kini ona. Satanachia haklı çıktı: oğul savaşlardan kaçtı, babasının ideolojisini sürdürmedi; komutanlar onu korkak saydı, dağıldı, iç savaşlar başladı (**batış çağı**). Bugün Nether'da birden fazla krallık var. **Babasından 4 yıl sonra öldü:** içerideki askerler ve komutanlar isyan edip onu kraliyet odasında öldürdü (kullanıcı, 2026-12-01). Krallık onun oğluna geçti. |
| **Bugünkü Nether kralı** (adı açık) | 3 | **Tuakann'ın uzak torunu**, aradan birçok kuşak geçti ("büyük büyük" kullanıcının kısaltması; ömür ortalama 1.500 yıl). Kullanıcı, 2026-12-01: *"şu anki dönemimizdeki kral Tuakann['ın] büyük büyük torunu; sadece ömürleri birazcık uzun"*). Tuakann soyunun bugünkü kralı; eski krallıktan kalanların başı. Görünüşü ve ana kötüyle ilişkisi açık. |
| **End Kraliçesi** (adı açık) | ? | **"İlk Ejderha Terbiyecisi"** (kullanıcı, 2026-12-01): bir Ender Ejderhası'nı evcilleştiren ilk kişi; bununla End'in savaş lordlarına üstün gelip otoritesini kabul ettirdi. Ayrıntı: "End — ejderha, kraliçe ve kahin". **End Krallıkları Savaşı**'nda öne çıktı, **Ender Gözcüleri**'ni kurdu; gücü kahinin onayına değil kendi düzenine, liderliğine ve ejderhalarla tarihsel bağına dayanıyor (kullanıcı, 2026-12-02). Bugün yaşıyor mu, ırkı, görünüşü: açık. |
| **Kurdos** | ? | **Dragonseer (Ejderha Kahini)** (kullanıcı, 2026-12-01): ejderhanın gözlerinden dünyayı görebilir, kimin ejderha terbiyecisi olacağına karar verir. Savaşta ruhani/hayalet ejderhalar çağırabilir; gücü daha çok ejderhalarla manevi bağına dayanıyor (kullanıcı, 2026-12-02). Irkı, görünüşü, bugün yaşıyor mu: açık. |
| **End Dansçısı, Ender Lordu** (adı açık) | ? | **Kadim bir Enderman** (kullanıcı, 2026-12-02): devasa, kemik yapılı, zırhlı, dört ayak üzerinde hızlı, büyük bir kılıçla dövüşüyor; lanetleri temizleyebiliyor. Endstone Deltaları'ndaki End Dansçısı medeniyetini yönetti; savaşta Ender Gözcüleri'yle Boşluk Krallığı'na karşı müttefik. Ayrıntı: "End — ejderha, kraliçe ve kahin". Bugün yaşıyor mu: açık. |

**Ice-man skini:** kullanıcının kendi yaptığı skin (*"üzerinde biraz
çalıştım ve yaptım"*) — dış varlık değil, depoya girdi:
`kaynak_doku/aktor/iceman.png` → aktör skin listesinde `iceman`
(9. sıra, `pa:skin` = 8). 64×64 RGBA, temel katman tam opak, geniş kol
(Steve tipi), md5 `ce66e9c2f13e8435500c68ca03e66344`.

**Komutan Ömer'in zırhı (kullanıcı, 2026-11-29):** *"komutan Ömer'in zırhını
tasarlayalım ... Ice-man için bu zırhı giymiş olsun, geleceğe hazırlık
yapalım"*; referans istedi (*"anime oyun dahil, gerçek hayat olmasın"*).
Claude altı referans sundu (Arslan Senki: Daryun; Saint Seiya: Aslan altın
zırhı; Elden Ring: Veteran's Set / Komutan Niall; Skyrim: Nordic Carved;
Monster Hunter: Teostra; Witcher 3: Ofieri). Kullanıcı: *"güzel duranların
parçalarını birleştirip öyle bir zırh yaratalım; zırhsız Ice-man'e bir
komutan olarak saldırmak mantıksız"*. **Karar:** Ömer Ice-man'e karşı
zırhlı; zırh tek bir zırhın kopyası değil, referansların parçalarından
bizim tasarımımız.
- Taslak 2'den sonra kullanıcı: *"Önerdiğin o tüm zırhlar var ya, onların
  parçalarını birleştirip"*: altı referansın HEPSİNDEN parça.
- **Taslak 3 — ONAYLANDI (kullanıcı, 2026-11-29: *"Her şeyi onaylıyorum,
  geriye neler kaldı"*; bir önceki raporda zırhın taslak 3'ü "senin
  görüşünü bekliyor" diye yazılmıştı):** `arac/omer_zirh.py`, aktörde
  `"zirh": "omer"`. Arslan Senki (Daryun): kara çelik gövde, dışı siyah içi
  bordo pelerin. Elden Ring (Veteran): katlı ağır omuzluklar, kalın eldiven
  yakaları. Skyrim (Nordic Carved) + Monster Hunter (Teostra): kürk, aslan
  yelesi biçiminde omuzlara taşan, sivri tutamlı. Saint Seiya (Leo):
  omuzluklarda altın aslan başı madalyonu, kaskın önünde altın aslan alın
  tepeliği. Witcher 3 (Ofieri): pullu uyluk ve belin iki yanında pullu
  etek. Ortak: altın kenar ve perçin (topuzun altın bileziği), göğüste
  Ömer'in skinindeki bordo arma altın çerçevede, yüzü açık kask (ağız
  sistemi), burun koruması, arkada bordo sorguç. Yüz ve saç değişmiyor.
  Ateş motifi bilerek yok (ateş Barış'ın gücü).

## 1. Bölüm — sahne sırası

**Mekan:** dövüş ormanlık bir alanda geçiyor.

**Saat:** başta sabah, sonradan gece (kullanıcının sözü: *"ilk başta sabah sonradan gece"*). Geçiş (kullanıcı öneriyi kabul etti): 1–4 sabah; gece dövüş (5) boyunca kesmeler arasında yavaş yavaş çöküyor; 6 ve 7 gece.

| # | sahne | kamera / efekt |
|---|---|---|
| 1 | Barış **zaten çukurda yatıyor**, El-Harkos başında | **Yenilgi gösterilmiyor** (kullanıcının kararı, v7.99.10: *"barış'ın yenilmesi gösterilmeyecek yani yerde yatacak ama onun öncesi gösterilmeyecek"*). Film geniş planda açılır ("1. BÖLÜM" yazısı), tepeden çukurdaki Barış, sonra kâğıt. |
| 2 | El-Harkos sırtını dönüp gidiyor | Barış'ın yattığı yer **zeminden ezik** (çökmüş bloklar, çatlak, saçılmış toprak). Kamera El-Harkos'a odaklı, Barış arkada bulanık ama görünür. Uzun, sessiz plan. |
| 3 | Geri bakıyor — Barış yok | Ezik **hâlâ orada ama boş.** El-Harkos'un yüzü yakın plan → gözünden boş çukur. Etrafa bakarken hafif yatık açı, kısa planlar. |
| 4 | Üç Barış ışınlanıyor | Kopyalar **dövüşmüyor**: yalnız gücün arttığını gösteriyor. Her biri kadraj kenarında, flaş ve sesle aynı karede belirip kayboluyor. 180° kuralı bilerek bozulur. Son plan tepeden: üç Barış üçgen, El-Harkos ortada küçük. |
| 5 | Dövüş | Barış zorlanıyor (ilk deneyimi): ıskalama, sendeleme, tırpanın ağırlığı. Tırpan El-Harkos'a değince kan değil kıvılcım. Güç dengesi Barış'a doğru dönüyor. |
| 5a | **İlk delen darbe** | Dövüşün dönüm noktası: Barış'ın tırpanı El-Harkos'u **ilk kez deliyor**, El-Harkos ilk kez şaşırıyor. Değdiği noktada **kan efekti**, gerçekçi. Filmde saklanan kare donması ve yavaşlatma burada harcanır; darbe iki açıdan art arda gösterilir; El-Harkos'un yüzü yakın plan; bir an sessizlik. |
| 6 | Barış **tek eliyle** gövdesini tutarak **birkaç adım** yavaş yavaş yürüyor, sonra **bayılıyor** | El-Harkos öldü. Barış kazanıyor ama ilk dövüşü ve rakibi güçlüydü: yorgunluktan bayılıyor. 2. sahnenin aynası (aynı kadraj, roller ters); film Barış yerde yatarken açılıp yerde yatarken kapanıyor: ilki yenilgi, ikincisi zafer. |
| 7 | Karanlık oda — **final sahnesinden SONRA** (videonun sonu), gece | Ana kötünün askerleri El-Harkos'un öldüğünü bir yolla öğrenmiş. Tam karanlık; yalnız **iki** beyaz göz (kullanıcı, v7.99.10: *"ben 2 tane göz istemiştim"* — ilk sürüm "iki çift göz" sözünü dört göz diye okumuştu). Kapı açıldığı an **bembeyaz** — asker o ışığın içinden siluet olarak giriyor; hüzmede yoğun toz (yıllardır açılmamış oda). Asker: *"Efendim, El-Harkos görevinde başarısız oldu."* Gözler: *"Tamam o zaman. Deney 081'i getirin."* Asker çıkar, kapı kapanır, karanlık. **Son an (kullanıcının eklemesi):** gözler askerin çıktığı kapıya bakarken **birden kameraya döner** ve **kamera ona doğru ışınlanır** (sert kesme ile aşırı yakın plan), film orada biter — dördüncü duvarın kırılması. **Kural:** kapıdan giren ışık kötüye ULAŞMAZ — ışık şeridi yerde onun önünde biter; gözler kendi ışığıyla parlar, bedenden hiçbir yüzey aydınlanmaz. |

## Replikler — onaylandı

Kullanıcı bölümün anlatımını (bu replikler dahil) *"doğru anlamışsın"*
diyerek onayladı. Karanlık oda replikleri kullanıcının. Gerisini kullanıcı Claude'a
bıraktı, tek şartla: **klişe olmasın** (*"hey oradaki, dur bakalım,
bunu sana ödeteceğim"* türü yok). Hepsi altyazı; seslendirme yok.

İlke: El-Harkos konuşuyor, Barış **hiç** konuşmuyor. El-Harkos bir
ödül avcısı gibi konuşuyor: kısa, işine bakan, duygusuz. İzleyici
"ödül avcısı" ve "silah işlemiyor" bilgisini bu repliklerden alıyor;
ayrı bir anlatıcıya gerek kalmıyor.

| sahne | an | kim | replik |
|---|---|---|---|
| 1 | Barış çukurda yatıyor; El-Harkos cebinden bir kâğıt çıkarıp bakar | El-Harkos | *"Canlı ya da ölü yazıyor. Fiyat aynı."* |
| 2 | Sırtını dönmüş yürürken, kendi kendine | El-Harkos | *"Kırk iki."* (avladığı kişi sayısı) |
| 3 | Boş çukurun başında çömelip toprağa dokunur | El-Harkos | *"Hâlâ sıcak."* |
| 4 | Kopyalar | — | sessiz (müzik de yok) |
| 5 | Tırpan vücudundan kıvılcımla seker | El-Harkos | *"Bunu daha önce de denediler."* |
| 5a | Elindeki kana bakar | El-Harkos | *"Bu… benim mi?"* |
| 6 | Ölmeden önce, Barış'a bakarak | El-Harkos | *"Seni ucuza yazmışlar."* |
| 7 | Karanlık oda | Asker · Gözler | kullanıcının replikleri (yukarıda) |

## Ses

**Sesi Claude hazırlıyor** (kullanıcının kararı). Plan — henüz yapılmadı:

- **Efektler:** CC0 (kamu malı) paketler — Kenney *Impact Sounds*,
  *RPG Audio* (adım, kapı), *Sci-fi Sounds* (ışınlanma). Depoya girebilir,
  `KAYNAKLAR.md`'ye satır yazılır. Eksik kalanlar (orman rüzgârı, gece
  cırcır böcekleri, oda uğultusu, flaş vuruşu) `ffmpeg` ile üretilir.
- **Zamanlama elle değil:** `blender_film.py`'nin zaman çizelgesi her
  temasın, savunmanın, adımın karesini zaten biliyor; ses o karelere
  oturtulur. Görüntüyle ses aynı kaynaktan.
- **Müzik: VAR** (kullanıcı kararı). Yerleşim önerisi kabul edildi:
  geri bakış (3) ve ışınlanma (4) **müziksiz** — korkuyu sessizlik
  büyütüyor; müzik dövüşle (5) giriyor. Kaynak: CC0 sinematik
  parçalar (OpenGameArt). CC0 olsa da YouTube Content ID yine
  işaretleyebilir — liste dışı bir videoda denenmeli.
- **Replikler seslendirilmiyor: yalnız altyazı** (kullanıcı kararı).
- **Minecraft'ın kendi sesleri kullanılmıyor** (Mojang'ın dosyası,
  pakette yok — Steve/Alex dokusu kuralıyla aynı).

Kan efekti için not: kısa süreli tutulursa YouTube'da yaş sınırı riski
azalır (politika kesin ölçülmedi, temkin).

## Yayın — iki parça ve kalite (v7.99.10, kullanıcının kararı)

- Bölüm **iki parça** yayınlanır (*"part 1 part 2 şeklinde yapacağız"*).
  Önerilen kesme: Barış'ın El-Harkos'un önünde belirdiği an (4. sahne
  sonu) — Part 1 ≈ 35 sn (1–4), Part 2 ≈ 68 sn (5–7 + karanlık oda).
- **Kaliteden ödün yok** (*"kaliteden hiçbir şeyi eksiltme"*,
  *"hızlandırılmış Cycles falan kullanmayacağız"*): 1920×1080, 30 fps,
  her kare çizilir, Cycles **Blender varsayılanları** (4096 örnek,
  uyarlamalı eşik 0.01, gürültü giderici, varsayılan ışık sekmeleri).
  v7.99.10'daki 16 örnek + kısıtlı sekme ayarı kaldırıldı.
- Ses: son zincir kompresör → −14 LUFS → limiter (ffmpeg); müzik,
  efekt, ortam ayrıca stem olarak verilir (kullanıcı isterse son
  miksajı Resolve Fairlight'ta yapar).

## Denetim kuralı (kullanıcının şartı)

*"İzleyiciye bozuk bir animasyon vermek kötü olur."* Çizim bitince:

1. **Her sahne ayrı ayrı** taranır (N sahne → N denetim): kemik
   kopması, silahın elden kayması, iç içe geçme, zemine gömülme,
   kamera kesmesinde sıçrama, altyazı zamanı, ses eşleşmesi.
2. Sonra **bütün film bir kez** baştan sona taranır (N + 1).
3. Bulunan her bozukluk düzeltilir ve o sahne yeniden taranır.

Tarama iki katmanlı: ölçülebilen her şey betikle (kare kare sayılarla),
ölçülemeyen her şey karelere bakılarak.

**İlk önizlemeden ders (v7.99.10):** betik "0 sorun" dedi, karelere
bakınca beş ciddi hata çıktı — ikinci katman atlanamaz. Çıkanlar ve
kaynağında kapatılışları:

| görülen | sebep | kilit |
|---|---|---|
| çukur solgun, dokusuz | ufuk düzlemi (z −0.01) çukurun deliğini örtüyordu | ufuk ortası boş |
| aktör ötekini kapatıyor | alçak açı kamerayı B'nin arkasına, omuz üstü B'yi A'nın omzunun arkasına koyuyordu | `kamera_denetim.py` ORTME / ONPLAN |
| ~1 sn gri boşluk | POV kamerası aktörün kendi kafasının içindeydi | ONPLAN (POV) |
| final simsiyah | ay 0.32, gök 0.012 | ışık anahtarları |
| kağıt görünmüyor | kağıt kalkan kolla yatıyordu | kağıt dinlenmede yatay |
| 7 karede bir çizim | ışık döngüsü `adim`'ı eziyordu (1080p'yi de bozardı) | `test/blender_film.mjs` |
| **tam kalite** 9. karede El-Harkos'un elinde beyaz tahta (kullanıcı: *"o sorunu da düzelt"*) | kağıdın ilk karesine anahtar yazılmıyordu; Blender "açık" anahtarını geriye uzatıp kağıdı açılıştan 4,7 sn'ye kadar gösterdi (önizlemede de vardı) | `esya_anahtarlari` + `test/blender_film.mjs` |
| kağıt kol havadayken bir anda yok | `esya: null` `poz_bitir` ile aynı andaydı | kol inerken kaybolur (t_k+4.1) |
| düzeltmeden sonra yerelde eski kodla çizilmiş kareler | işçi diskteki geçerli kareyi "var" sayıyordu | `.girdi` imzası; `test/cizim_dagit.mjs` 4b |
| **kan efekti — kullanıcı B'yi seçti** (Mojang kılavuzu "violence / mature content") | 18 damladan her 3'ü biri çizilir, %60 boy, daha koyu; **yerdeki lekeler aynı** (aynı rnd dizisi) | önizlemeyle ölçüldü: uçuş kareleri değişti, kan yere indikten sonraki kareler (1630, 1980) eski kodla **piksel piksel aynı**. Kan uçuşu: 1577–1618 ve 1919–1969 → bu kareler yeni kodla ayrı işçilerde çizilir, ana işçiler depoda bulup atlar |
| başlık kartı sahnenin üstündeydi (Mojang: "title card ... outside of the actual game content") | `altyazi_bas` başlığı sahneye basmıyor; `film_birlestir` sahneden önce 2,5 sn siyah kart koyuyor | `test/baslik_karti.mjs` (mutasyonla ısırdı) |
| **tam kalite Part 1 denetimi (v7.99.12):** 849, 900, 945'te El-Harkos tek kare 18° dönüp geri geliyor | 592'de başlayan yürüyüşü çarpışma yüzünden hedefe 5 cm kala takılıyor, bitmiyor; yürüyüş yönü her karede "bak"ı eziyor | `tek_kare_donus_suz` yalnız bu üç kareyi değiştiriyor, üçü yeniden çizildi; `test/tek_kare_donus.mjs` |
| Part 1 sesi −11,3 LUFS (hedef −14) | tek geçişli `loudnorm` | `film_birlestir.ses_ayarla` ölçerek; `test/ses_seviye.mjs` |
| ortam sesi (orman rüzgârı) −80 LUFS: müzik/efekt olmayan her an tamamen sessiz | `ruzgar()` yüksek geçireni yalnız sol kanaldan hesaplıyor, ölçeği kenar artığına göre alıyordu (~30 dB kısık) | her kanal ayrı, kenar payı atılıyor, RMS'e göre; rüzgâr −37 LUFS; `test/ses_seviye.mjs` 2c |
| **Part 1 uzun denetimi (v7.99.12):** YouTube'da yeşiller ~6,7 seviye koyu | ffmpeg RGB→YUV'de varsayılan BT.601 matrisini kullanıp etiket koymuyordu; oynatıcılar ve YouTube HD'yi BT.709 sayıyor | `altyazi_bas` ve son kodlama BT.709 matris + etiket; `test/renk_kodlama.mjs` |
| sessiz anlarda rüzgâr ~+20 dB yükseliyor, ayak sesleri rüzgârın altında kalıyordu | tek geçişli `loudnorm` dinamik kipte, otomatik kazanç gibi çalışıyordu | `loudnorm` çıkarıldı; −14 LUFS ölçülerek, doğrusal kazançla; `test/ses_seviye.mjs` 2d |
| ses iki kez AAC'ye çevriliyordu | parça ara dosyasında ses AAC idi | ara dosya FLAC, AAC yalnız sonda bir kez (384k); `test/renk_kodlama.mjs` |
| Part 1'in sonunda, siyaha geçişte tık | parçanın sesi müziğin ortasından dilimleniyor; ses tek örnekte −14 dBFS'ten sıfıra iniyordu (sıçrama filmdeki normal sıçramaların ~22 katı) | iki uca 10 ms geçiş (`kenar_yumusat`, stem'ler dahil); yeniden birleştirmede görüntü bire bir aynı kaldı (1159 karenin piksel özeti eşit); `test/ses_kenar.mjs` |
| açılış 4,4 sn hiç kıpırdamıyordu (kare 1–132; başlık kartıyla ~7 sn) — kullanıcı (b)'yi seçti: *"izleyiciyi ekranda tutmak önemli"* | senaryoda o aralıkta hareket yoktu; "1. BÖLÜM" yazısı ayrı karta taşınınca sahne boş kaldı | ilk iki plana `kaydir` (geniş: 0,4 m/sn, tepeden: 0,375 m/sn); kamera kodu `kaydir`'ı her plan türünde uyguluyor, tür değişmediği için 180 kilidi aynı — **yalnız 2–138 değişiyor** (ölçüldü; türü "elle"ye çevirmek 2170'e kadar değiştiriyordu); 1–138 yeniden çizildi |

**Bilinen hata — 2. bölümden ÖNCE düzelt: takılan yürüyüş.** `git`
komutunun hedefine çarpışma yüzünden ulaşamayan aktör yürüyüşü hiç
bitirmiyor ve o sürede verilen her `bak` yürüyüş yönüyle eziliyor. 1.
bölümde El-Harkos'un 848 (k1), 899 (k2), 944 (k3) ve 1036 (Barış) `bak`
komutları bu yüzden uygulanmadı: 4. sahnede kopyalara hiç dönmedi (k2 tam
arkasında belirdi). Tek karelik titremeler önce süzgeçle kapatılmıştı.

**v7.99.12 uzun denetim — 4. sahne için kapatıldı (kullanıcı: "17:40'ta
gönder, paralel düzelt").** Senaryoya `bak_serbest` aralığı eklendi
(`bolum1.py`, 4. sahne: k1'in belirmesinden Barış'a dönüşten 0,5 sn
sonrasına); o aralıkta yürüyüş yönü `bak`'ı ezmez. Ölçüldü: yalnız
**849–1038** değişiyor (190 kare, yeniden çizildi), Part 2 (1067+) konum,
açı, kamera, eylem, efekt ve altyazı olarak bire bir aynı (çizilmiş Part 2
kareleri geçerli). `test/tek_kare_donus.mjs` kilitliyor.
*v7.99.14:* Part 2 yatma/zemin düzeltmesiyle yeniden çiziliyor ve Part 2'ye
ikinci bir aralık girdi (El-Harkos devrilirken Barış ona bakarak geri adım
atıyor, 62,9–63,8 sn). Test iki aralığı ayrı ölçüyor: Part 1 aralığı Part 2'ye
hiç dokunmuyor, Part 2 aralığı yalnız kendi 36 karesini (2120–2155) değiştiriyor.
**Genel kök düzeltme** (engelde takılan yürüyüşü bitirmek) hâlâ yapılmadı:
Part 2'nin 1094–2456'sını değiştirir. Yeni senaryoda önce düzeltilir,
sonra çizilir.

## Varsayılanlar — cevap beklemeden uygulandı

Kullanıcı *"çizmeye başla"* dedi; aşağıdakiler soruldu ama cevap
gelmedi, o yüzden Claude'un önerisi uygulanıyor. **Kullanıcı
değiştirebilir** — değişirse buradan silinip yukarıya yazılır.

- **Askerin skini:** `okazor` (koyu ton; zaten ışığın önünde siluet).
- **Hedef süre:** ~2,5 dakika.
- ~~Tırpan 1. sahnede de Barış'ın elinde~~ — **DÜZELTİLDİ (kullanıcı, v7.99.10):** *"hikayeye göre mızrak güçlerim uyandıktan sonra geliyor."* Barış çukurda **silahsız** yatar; mızrak güç uyanınca gelir (çukurdan kaybolduğu an, görünmezken). Kopyalar ve geri dönen Barış mızraklı. Dövüş dışında mızrak **ölüm meleği tutuşuyla** (sap dik, bıçak başın üstünde; `film_poz.tirpan_bekle`), dövüşte Antitheus tutuşuyla.
- **El-Harkos'un ölümü:** ilk delen darbeden sonra son alışverişte
  tırpan ikinci kez deliyor; dizlerinin üstüne çöküyor, son repliği
  söylüyor, yüzüstü düşüyor. Kan yine kısa.
- **Gücün rengi:** Karanlık Tırpan'ın mor ışığı (ışınlanma parçacığı
  ve flaş).
- **Açılış kartı:** seri adı uydurulmaz; yalnız *"1. BÖLÜM"*.
- **1. sezonun adı — KARAR (kullanıcı, 2026-10-11): _Karanlık Tırpan_.**
  **Ad sezona ait, seriye değil:** kullanıcının sözü *"serinin 1. sezon
  adı bu olsun, 2. sezonda değişecek; yeni sezonlar geldikçe farklı
  adlarla sunacağız."* 2. sezonun adı o sezon gelince konur; bu ad ona
  taşınmaz.
  Kullanıcı adı Claude'a bıraktı (*"serinin adı sence ne olsun, o izni
  sana veriyorum"*). Gerekçe: Barış'ın silahı ve gücünün rengi bütün
  sezon boyunca duruyor (El-Harkos ve Deney 081 tek bölümlük). Aramada
  aynı adlı bir Minecraft animasyonu çıkmadı (2026-10-11). YouTube
  başlığı: *"Karanlık Tırpan | 1. Bölüm · Part 1 - Bir Minecraft
  Animasyonu"* ("Minecraft" ikinci başlıkta). Açılış kartı değişmedi
  (yalnız "1. BÖLÜM"); seri adını karta koymak ayrı bir karar.

## 2. bölüm — kullanıcının planı (2026-10-10)

Kullanıcının kendi sözü: *"2. bölümün süresi uzayacak ama partlar bu sefer
1-2 değil birden fazla olacak… salı günü başlayacağımı düşünüyorum, pazara
kadar yaparız."*

- 1. bölümden **uzun**; yayın **ikiden fazla parça**.
- **Süre: toplam 3:50 (230 sn), part formatında** (kullanıcı, 2026-10-18:
  *"bu partları toplam saniye olarak toplarsan 3.50 dakika olsun … süreyi
  uzatmayalım … süreyi azaltınca daha iyi olmuyor"*; *"3:50 dakika dedim"*).
  Kural: hiçbir part 1. bölümün en uzun partından (Part 2, 73,7 sn) uzun
  olmaz, parçalar da gereksiz kısaltılmaz. Hesap (Claude): **4 part**, her
  biri ~57,5 sn. Kesme yerleri aşağıda (**4 part kesimi**). Çizim maliyeti
  ~1560 makine-saati (film saniyesi başına ~6,8; 1. bölümün Part 2'si ~500'dü).
- Çalışma salı başlıyor, hedef pazar.
- Hikâyesi henüz yok — burada olmayanı uydurma, kullanıcı anlatınca yazılır.
- Ölçüden çıkan not: 1. bölüm (~103 sn) 22 işçiyle ~1,5–2 gün çiziliyor ve
  asıl darboğaz hesap limiti. Daha uzun bölümde her parça önizlemesi
  onaylanır onaylanmaz çizime girmeli; sonraki parça yazılırken önceki
  çizilir (parçalar sırayla yayına hazır olur).

### Hikâye — İLK TASLAK (kullanıcı, 2026-10-10; değişebilir)

**ONAY BEKLİYOR (2026-10-10):** kullanıcı *"henüz ben bunları onaylamadım … beni bekle"*
dedi. Sıra: 1. bölümün Part 1'i tam kalite çizilir, ses/müzik eklenir, kullanıcıya
teslim edilir ve **orada beklenir**. Onay gelmeden 2. bölümün senaryo JSON'u,
çekimi ya da çizimi başlamaz.

**PART 1 ONAYLANDI (kullanıcı, 2026-11-01):** Part 1'in dokuz sahnesi
("4 part kesimi" tablosu) için *"tamam, onayımı veriyorum"*. Part 1'in
senaryo dosyaları yazılabilir. Part 2–4'ün sahneleri için ayrıca onay
istenir.

Kullanıcı: *"ilk taslak, sonradan değişebilir."* 1. bölümün devamı;
kötü **Ice-man / Deney 081** (1. bölümün sonunda gözlerin "getirin"
dediği). Silahı zaten kayıtlı: Ay Işığı Asası.

| # | sahne | not |
|---|---|---|
| 1 | Barış yerde, baygın yatıyor (ilk dövüş fazla yordu) | 1. bölümün son sahnesinin devamı |
| 2 | Uzaktan **el lambasıyla** biri geliyor | **Barış'ın gözünden** (POV); geleni yalnız **bulanık yüzüyle** görüyoruz |
| 3 | Barış bir yerde uyanıyor, nerede olduğunu anlamaya çalışıyor | artık POV değil, normal kamera açısı |
| 4 | Bir **kitap** görüyor, okuyor | kitapta **ateş büyüleri**; yazı ekranda tam okunmuyor, okuduğunu varsayıyoruz. Metni Claude yazıyor (aşağıda, onay bekliyor) |
| 5 | Kitabı yerine koyuyor; **ağrılarının birden geçtiğini** fark ediyor | |
| 6 | Bulunduğu **bataklıktaki evden** çıkıp yürümeye başlıyor; hafif bir **üşüme** hissi | |
| 7 | Kesme: **Komutan Ömer** (yeni karakter) | oda **ışıklarla dolu, biraz şaşalı**: büyük bir haritanın serildiği, ülkelerin birbirine karşı plan kurduğu bir **savaş/toplantı odası** |
| 8 | Biri kapıyı tıklatıp giriyor: *"Efendim, Doğu bölgesinden çok büyük buz dalgaları hissediyoruz. Hanedanımızın büyücüleri öyle hissetti."* Ömer: *"Tamam."* | |

**Nether komutanının ruhu (kullanıcı, 2026-10-11; mikrofonla anlattı):**
- Cadı Barış'ı evine bıraktıktan sonra **Nether'a** gidiyor (kullanıcı:
  *"büyük ihtimalle malzeme toplamak için"*).
- O sırada **Nether ordusunun en büyük komutanının ruhu** — Nether'ın en
  güçlü ve en acımasız ruhu, büyük bir **kinle** yanıyor — **dünyaya
  giriyor**, ilk olarak Barış'ı görüyor ve **onun bedenine giriyor**.
- Kullanıcının sözü: *"cadı onu evine bıraktıktan sonra uyumadan önce
  güçlü ve nether'ın en acımasız ruhu nether ordusunun en büyük komutanı
  karakterimize giriyor"*.
- **Adı: Satanachia** (kullanıcı: *"isim olarak güzel seçtim, komutan adı
  bu olsun"*).
- **Kini kime (kullanıcı, 2026-11-02):** cevabı 3. bölümde. *"3. bölüm
  tamamen Nether'ın geçmişi ile alakalı"*; Nether'ın geçmişine
  **flashback'lerle** bakılacak. **Cevaplandı (kullanıcı, 2026-12-01):** kini
  **Tuakann'ın oğluna**. Geçmiş aşağıda, "Nether'ın geçmişi — Tuakann".
- **Nether'ın geçmişi — Tuakann (kullanıcı, 2026-12-01; mikrofonla yazdı).**
  Kullanıcının sözü, olduğu gibi:
  > *"Tuakann diye bir İmparator vardı. Karizmatik bir figür olan Tuakann'ın
  > ideolojisi, tüm Nether milliyetçiliğini faşizmle birleştiriyordu. Amacı,
  > Nether'e düzen getirmek ve sürekli savaşlarını birleştirerek sona
  > erdirmekti. Kendini Nether Kralı ilan ettikten sonra, Tuakann, yönetimini
  > meşru olarak tanımayan herkese karşı acımasız haçlı seferleri başlattı. Ve
  > bir seferine giderken öldü ve oğluna bıraktı yani krallığı. Komutanları
  > arasında Satanachia vardı; onun zayıf olduğunu düşünüyordu ve onun oğlunu
  > öldürmek istedi[,] tahtına geçecekti ve seferini tamamlayacaktı, ardından
  > onun ideolojisine göre devam edecekti. Fakat ona inanan, yani eskiden
  > inanan herkes, arkadaş olduğu, askerleri olduğu herkes ona bu durum
  > hakkında reddetti. O da 'onlar yoksa ben yaparım' dedi. Tuakann['ın]
  > oğluna tam suikast uygulayacakken muhafızlar tarafından yakalandı, fakat
  > hepsini tek bir vuruşta indirdi. Ardından tam hamle yapacakken tüm
  > muhafızlar onu durdurmaya çalıştı ve yanlışlıkla lavın içine düştü. Yani
  > oğluna büyük bir kin besliyordu."*
  (Köşeli ayraçlar yazım düzeltmesi; anlam değiştirilmedi.)
  - **Tuakann:** imparator; kendini **Nether Kralı** ilan etti. Karizmatik.
    İdeolojisi bütün Nether milliyetçiliğini faşizmle birleştiriyordu. Amacı
    Nether'e düzen getirmek, sürekli savaşları birleştirerek sona erdirmek.
    Yönetimini meşru tanımayan herkese karşı **acımasız haçlı seferleri**.
    Bir sefere giderken **öldü**; krallık **oğluna** kaldı.
  - **Satanachia:** Tuakann'ın komutanlarından. Oğlu **zayıf** buldu. Planı:
    oğlu öldürmek, tahta geçmek, seferi tamamlamak, Tuakann'ın ideolojisiyle
    sürdürmek. Arkadaşları ve askerleri, ona (eskiden) inanan herkes,
    **reddetti**; *"onlar yoksa ben yaparım"* dedi.
  - **Ölümü:** suikast anında muhafızlar yakaladı; hepsini **tek vuruşta**
    indirdi. Tam hamle yaparken bütün muhafızlar onu durdurmaya çalıştı ve
    **yanlışlıkla lava düştü**. İdam değil, kaza.
    - **Düştüğü yer (kullanıcı, 2026-12-05):** saraydan biraz uzakta. Claude
      sarayın önündeki lav koyunu önerdi; kullanıcı seçenekli soruda: *"Saraydan
      birazcık daha uzak olsun. Boğuşurken Satanachia boş değil yani, en
      acımasız, en güçlü komutanlardan biri; bir kişi gelse 'oho' nerede, alır,
      hiçbir şey yapamazlar adama. En az 100–150 falan, boğuşurken gide gide."*
      Yani **100–150 muhafızla boğuşma** saraydan kopup koyun kıyısı boyunca
      uzadı ve Satanachia lava orada düştü.
      - **Haritadaki yeri (Claude'un yerleştirmesi, kuralı kullanıcının):** Tuakann'ın
        başkentinin (The Regal Domain) önündeki lav koyunun **batı kesimi**,
        Piglin Kingdom sınırına yakın kıyı. Görsel depoda değil.
    - **İskeleti (kullanıcı, 2026-12-05, seçenekli soru):** **iri insan
      iskeleti** (oyuncu biçiminde ama daha büyük; yanık, kararmış kemik
      Claude'un önerisiydi). 15.000 yıldır o lavın içinde.
    - **Lav koyu sahnesi (kullanıcı, 2026-12-05):** *"3. bölümde anlaşılacak bir
      tane sahne hazırlamanı istiyorum: piglinler, bir tane böyle çapa atıyor;
      işte kafasının üstünde soru işareti var, neye takıldığını öğrenmeye
      çalışıyor; ama tabii lava giremez. Lavın altını görüyoruz; lavın altında
      da Satanachia'nın iskeletinin bazı bölgelerini görüyoruz."*
      - **Neye takılıyor (kullanıcı, seçenekli soru):** çapası kıyıda
        topraktan çıkan bir **kemik ucuna takılıyor**; kemik lavın içine doğru
        uzanıyor (Claude'un önerisiydi, kullanıcı seçti).
      - **Çapa (kullanıcı, 2026-12-06, örnek görselle):** **gemi çapası**
        (zincire bağlı, gövdesi dik, üstte çapraz çubuk, altta iki kıvrık kol);
        bahçe çapası değil. "Çapa atmak" gemi çapasını atmak demekti. Taslakta
        ve görseldeki altın çapa (Minecraft'ın bahçe aleti) yanlış anlamaydı;
        kullanıcı şimdilik düzeltilmesini istemedi (*"neyse uğraşma"*).
        Sahneye dönülürse çapa bu biçimde yeniden kurulur (oyunda böyle bir
        eşya yok, model bizim çizimimiz olur).
      - **Açık:** sahnenin yeri (3. bölümden önce, ipucu olarak mı; 3. bölümün
        içinde mi), süresi.
      - **Taslak (2026-12-05, Claude'un önerisi, ONAYLANMADI; senaryo
        scratchpad'de, depoda değil):** 14,3 sn, 7 çekim. Piglin kıyıda yürür
        (arkada iki piglin daha), lavın kenarında altın çapayla toprağa vurur,
        çapa parmak kemiğine takılır; başının üstünde "?", iki kez çekiştirir,
        çıkaramaz, bırakır (çapa takılı kalır); lavın kenarına gidip bakar,
        giremez. Kesme: lavın altı (ateşe dayanıklılıktaki görüş, 5 blok):
        Satanachia kıyı duvarına sırtını vermiş oturuyor, sağ kolu kıyıya
        uzanmış (parmak uçları toprağın 3 px üstünde, çapanın takıldığı yer);
        kafatası kopmuş, tabanda yarı gömülü. Koyun biçimi, iskeletin duruşu ve
        renkleri de Claude'un önerisi.
  - **Kin:** Tuakann'ın oğluna.
  - **Sonrası — batış çağı (kullanıcı, 2026-12-01, aynı gün devamı).**
    Kullanıcının sözü, olduğu gibi:
    > *"Tuakann döneminde Nether'daki [her] mob aynı çatı altında toplanmıştı;
    > Nether'ın altın çağlarından bir tanesiydi. O öldükten sonra maalesef
    > batış çağı başladı ve Satanachia['nın] tahmin ettiği gibi oldu: pek
    > düzgün yönetememişti, hatta savaşlardan kaçıyordu, babasının ideolojisi
    > gibi değildi. Emir altında olan her bir komutan imparatoruna saygı duymak
    > yerine onun bir korkak olduğunu düşünüyordu. O şekilde yavaş yavaş hepsi
    > dağıldı, iç savaşlar başladı ve şu anki durum: tek bir krallık olmak
    > yerine birden fazla krallık var. Hâlâ tabii bazı üyeler var fakat eskisi
    > kadar güçlü değiller. Tabii ileriki sezonlarda krallık değişecek, aklımda
    > birisi var, onu geçireceğim. Ben her bir bölüm yayınladığımda ileriki
    > bölümler için, sezonlar için karakter düşünüyorum, tasarlıyorum."*
    (Köşeli ayraçlar yazım düzeltmesi.)
    - **Tuakann dönemi:** Nether'daki bütün moblar **tek çatı altında**;
      Nether'ın **altın çağlarından biri**.
    - **Oğlun dönemi — batış çağı:** Satanachia'nın tahmin ettiği gibi oldu.
      Oğul iyi yönetemedi, **savaşlardan kaçtı**, babasının ideolojisini
      sürdürmedi. Komutanlar onu **korkak** saydı, saygı duymadı; yavaş yavaş
      dağıldılar, **iç savaşlar** başladı.
    - **Bugün:** tek krallık yerine **birden fazla krallık**. Eski krallığın
      bazı üyeleri hâlâ var ama eskisi kadar güçlü değil.
    - **İleriki sezonlar:** krallık değişecek; kullanıcının aklında bunu
      yapacak bir karakter var, **henüz anlatmadı, uydurulmaz**. Kullanıcı her
      bölüm yayınlandıkça ileriki bölümler ve sezonlar için karakter
      tasarlıyor.
  - **Ne zaman: 15.000 yıl önce** (kullanıcı, 2026-12-01: *"2000 yıl önce
    değil, 15.000 yıl önceden bu olaylar oldu"*). Tuakann'ın dönemi, ölümü,
    Satanachia'nın lava düşmesi bu kadar eski. Karşılaştırma için kayıtlı
    öbür tarihler: cadıların zulmü Barış'tan 5000 yıl önce, wither iskeletinin
    turnuvaları 2000 yıldır (batış çağından çok sonra).
  - **Kraliyet pelerini (kullanıcı, 2026-12-01):** Tuakann'ın pelerini
    *"Nether krallığındaki sadece krallara vermek için tasarlanan bir
    pelerin"*. Görünüşü Tuakann satırında.
  - **Nether halklarının ırksal üstünlüğü (kullanıcı, 2026-12-01):** *"henüz
    parçalanmış bile olsalar yine de güçlüler, çünkü ırksal olarak avantajlılar:
    sıcaklıklara, yaklaşık 600 dereceye kadar [dayanıklılar]; ateş büyülerine
    yatkınlar."* Bugünkü parçalı Nether bu yüzden hâlâ güçlü.
  - **Tuakann için söz (kullanıcının yazdığı, 2026-12-01; olduğu gibi):**
    > *"Sıradan bir Nether vatandaşı olarak tüm hayatınız boyunca diyar
    > bölünmüştü ve bu adamın diyarı birleştirmek ve (sözde) daha iyi bir
    > toplum yaratmak için gerçekten çaba sarf ettiğini görüyorsunuz.
    > Umutsuzluğa kapılan insanlar, Tuakan'ı bir umut ışığı, takip etmek
    > istedikleri, kendilerine liderlik etmesini istedikleri biri olarak
    > görmüş olabilirler."*
    ("Tuakan" yazımı kullanıcının metninde böyle; ad kayıtta "Tuakann".)
    Filmde nasıl kullanılacağı (anlatıcı mı, yalnız arka plan mı): açık.
  - **Oğulun ölümü ve soy (kullanıcı, 2026-12-01).** Kullanıcının sözü:
    > *"Tuakann['ın] oğlu öldü, babasının ölümünden 4 yıl sonra. Nedeni: isyan
    > edilip içerideki askerler ve komutanlar oğlunun kraliyet odasına girerek,
    > orada öldürdüler. Ve krallık onun oğluna geçti. Şu anki dönemimizdeki
    > kral Tuakann['ın] büyük büyük torunu; sadece ömürleri birazcık uzun."*
    - Oğul babasından **4 yıl sonra** öldü: **içerideki askerler ve
      komutanlar isyan edip kraliyet odasında öldürdü.**
    - Krallık oğulun **oğluna** (Tuakann'ın torununa) geçti; soy sürdü.
    - **Bugünkü kral: Tuakann'ın uzak torunu** (kullanıcının sözünde "büyük
      büyük torunu", kısaltma; aşağıda). Nether halklarının ömrü *"birazcık
      uzun"*.
    - **Ömür: ortalama 1.500 yıl** (kullanıcı, 2026-12-01: *"ortalama 1.500
      yıl falan"*).
    - **"Büyük büyük torun" kısaltma (kullanıcı, 2026-12-01):** *"ben
      kısaltmak için öyle dedim; yoksa büyük büyük büyük ... torun deseydim
      fazla uzun olurdu."* Bugünkü kral Tuakann'ın **uzak torunu**, aradan
      **birçok kuşak** geçti (1.500 yıllık ömürle 15.000 yıl en az ~10 kuşak).
      Ömür de süre de olduğu gibi kalıyor.
  - **Açık (sorulacak, uydurulmaz):** ana
    kötünün dost olduğu "Nether krallığı" bugünkü krallıklardan hangisi
    (Tuakann soyunun krallığı mı); Satanachia oğulun öldürüldüğünü biliyor mu,
    kini soya (bugünkü krala) geçiyor mu; Tuakann neden öldü; oğlun, torunun
    ve bugünkü kralın adları; Satanachia'nın ruhu 15.000 yıl nerede kaldı;
    Satanachia'nın o dönemdeki görünüşü.
  - **Nether Empire ve grupları (kullanıcı, 2026-12-02; yazılı liste).**
    Kullanıcının listesi, olduğu gibi:
    > *Nether Empire • Wither Knights · Imperial Loyalists · Piglin Kingdom ·
    > Blaze Kingdom · Soulsand Servitors · Unburnt Rebellion · Illager Clans:
    > nehen Clan, Kulcan Clan, Noletin Clan, Morde Clan · Haze Howlers ·
    > Crimson Order*
    - **Adlar bilerek İngilizce** (kullanıcı: *"çoğu İngilizce, çünkü
      Türkçesi bir garip olurdu, İngilizcesi daha güzel"*). Çevrilmez;
      altyazıda ve konuşmada bu yazımla kullanılır.
    - Dört klan (nehen, Kulcan, Noletin, Morde) listede "Illager Clans"ın
      altında; Illager klanları diye okundu, doğrulanmadı. "nehen" kullanıcının
      metninde küçük harfle.
    - **Açık:** liste Tuakann dönemindeki imparatorluğun parçaları mı, bugünkü
      gruplar mı (ikisi de olabilir); Satanachia hangi gruptandı; Tuakann
      soyunun bugünkü krallığı hangisi (Imperial Loyalists mı, Piglin Kingdom
      mı); ana kötünün dost olduğu grup; wither iskeleti hangi grupta.
  - **Claude'un gözlemi (bağlantı kurulmadı, karar kullanıcının):** lav iki
    kez var: Satanachia lavda öldü, wither iskeletinin yüzü arenada lavla
    yandı.
- **Filmde gösteriliyor.** Ruh **siyah, bulutlu bir küre** olarak çizilir
  (kullanıcı: *"siyah bir top çiz, bulutlu ruh olarak uygun"*).
- 5. sahnede **ağrıların birden geçmesi Satanachia ile ilgili DEĞİL**
  (kullanıcı). Ağrıların neden geçtiği henüz söylenmedi.
- **Dünyaya geçişi:** cadının Nether'a gidip gelirken açtığı **geçitten**.
  Cadı fark etmedi — ruhun **gücünü bile algılayamadı** (kullanıcı).
- **Zamanı ve yeri:** Barış **uyanmadan önce** ("uyumadan önce" = uyanmadan
  önce, kullanıcı teyit etti); filmde 2. sahne (cadının gelişi) ile 3. sahne
  (uyanış) **arasında** gösterilir. Kullanıcı: *"arası titresin biraz"* — o
  aralıkta görüntü biraz titrer.
- **Çarpık hâl (kullanıcının kararı):** ruh girerken, görüntü titrerken Barış
  **bir anlığına `carpik` skinine dönüşür** (eklentideki "Uzak Akraba · Çarpık
  Hal"; çekim setinde aktör skini `carpik`, `Simsek_Skin/uzak_akraba_carpik.png`).
  Anlamı (kullanıcı): *"Satanachia normalde daha ürkütücü, çok daha korkunç;
  Barış daha normal gözükebilmek [için] bu forma bürünmüştür"* — çarpık hâl
  Satanachia'nın gerçek görünüşü değil, onun yumuşatılmış hâli.
  Not: Uzak Akraba / Çarpık Hal kaynağı LORE.md'nin EK dosyaları; seriye
  katmak kullanıcının kararı (2026-10-11). Skin dosyası depoda bizim; dış
  varlık değil (`KAYNAKLAR.md`'de satırı yok).
- **Barış biliyor mu — 3. bölümde öğreniyor** (kullanıcı, 2026-10-11; ilk
  fikir, değişebilir):
  - Satanachia kendini Barış'a **Barış'ın kendi güçlerinden biri** olarak
    tanıtıyor — yani onu **kandırıyor**.
  - Bir **kâğıt** çıkarıp imzalamasını istiyor; Barış imzalıyor, Satanachia
    **şeytani bir şekilde gülümsüyor**. O kâğıt aslında Barış'ın
    **iradesini kıran** bir kâğıt.
  - **Ele geçirme kuralı:** bu kadar büyük kin besleyen bir ruh, bir insanın
    bedenini ele geçirmek için türlü oyunlar oynar; ele geçirebilirse beden
    onundur. Ama o insan **hâlâ kurtulabileceğine inanıyorsa** kontrolü geri
    alabilir: **umutlu** olan kurtulabilir; **umutsuz ve yenik düşen** zihninin
    bir köşesinde **hapis kalır** ve ruhun yaptıklarını izlemek zorunda kalır
    — beden onundur, kontrol eden başkasıdır.
  - **İkinci kâğıt (kullanıcının fikri, 2026-10-11):** imzadan sonra
    Satanachia Barış hakkında her şeyi biliyor ve güçlerinin değerli olduğunu
    görüyor. *"Yanlışlıkla başka bir şey imzalattım, özür dilerim, bunu da
    imzalayabilir misin?"* diyor ve bu sefer **hiç baskı yapmadan** Barış'ın
    imzalamasını bekliyor. Kullanıcının örneği Jujutsu Kaisen'deki
    Sukuna–Itadori bağlayıcı yemini (*"birebir kopyalamayacağız ama fikir
    aynı"*).
    **İçeriği — kullanıcı kabul etti (2026-10-11): A + C birleşimi** (Claude'un
    önerisi). Kâğıt, ilk "yanlışlığı" düzelten bir kâğıt gibi sunulur; Barış
    özgürlüğünü geri aldığını sanıp baskısız imzalar. İçindeki iki madde:
    - **A — Uyku maddesi:** Barış uyurken beden Satanachia'nındır, uyanınca
      geri verilir; "uyurken kimseye zarar vermem". Barış bu maddeyi
      **unutur** (izleyici bilir, Barış bilmez). Satanachia geceleri kimseye
      dokunmadan kendi işlerini yürütür — ne yaptığı henüz yok, uydurulmaz.
    - **C — Güç payı maddesi:** Barış Satanachia'nın gücünü istediği zaman
      kullanabilir. Gizli kısmı: **her kullanımda Barış'ın umudundan bir parça
      Satanachia'ya geçer** — ele geçirme kuralına bağlı: güce yaslandıkça umut
      azalır, umut azaldıkça hapis yaklaşır.
    - Birleşim: uyku maddesi gizli kalır; güç payı izleyicinin gözü önünde,
      yavaş yavaş Barış'ın aleyhine işler.
    - **Göz sistemi (kullanıcının kararı, 2026-10-11):** göz sahneleri Thomas
      Rig Legacy'nin gözleriyle çizilir — yalnız göz, yanak/kirpik süsü yok.
      Ölçüm ve kurallar: `REFERANS_THOMAS_RIG.md`. Sahneye göre seçilir: bazı
      planlar bizim sistemimiz, bazıları bu gözler (kullanıcı: *"bir o bir o"*).
      Kırmızı göz önizlemesi: *"bayağı havalı görünüyor"*; **ışıma daha güçlü
      olacak** (önizlemede `2_Emission = 6` idi). **Seçilen: `Emission = 30`
      + `Blow_Out = 12`** (kullanıcı, 2026-10-11) — irisin pembe-beyaza
      kaydığı bilinerek seçildi.
- **3. bölüm — genel odak Barış–Satanachia ikilisi** (kullanıcı, 2026-10-11).
  **Barış'ın yeni formu** (kullanıcı, 2026-10-11; ayrıntılar 2026-10-12 sabah):
  - **Ne zaman:** Barış **Satanachia'nın güçlerini kullandığında** — formu
    o gücün Barış'ın bedenindeki etkisi (ikinci kâğıdın güç payı maddesiyle
    bağlantılı).
  - **Eller: NORMAL kalıyor** (kullanıcı, 2026-10-12: *"daha büyük yani daha
    iri dediğim eller normal kalacak"*). İlk taslaktaki "elleri canavarımsı,
    eller değişiyor" düştü.
  - **İki kol daha çıkıyor** — toplam dört kol (kullanıcı: *"2 tane daha kolu
    çıkacak"*). **Nereden çıktığı söylenmedi:** model varsayılan olarak ana
    kolların hemen altına kuruldu; başka yerleşimler önizlemeyle gösterilir,
    **karar kullanıcının**.
  - **Boyut: Barış'ın 1,5 katı** (kullanıcı: *"şimdi barış'ın boyutu ne ise
    onun bir buçuk katı"*). "Daha büyük, iri yapılı" bu demek: oranlar aynı,
    bütün beden 1,5 kat ölçeklenir.
  - **Gözler değişiyor — zaten belirlendi:** Thomas gözleri, kırmızı kalıp
    (Emission 30 + Blow Out 12). **Bir göz kırmızı**, çünkü Barış'ın bedeni
    forma **tam alışamadı**; tam alışsaydı iki gözü de kırmızı olurdu.
    **Sonraki bölümlerde iki göz de kırmızı** olacak (kullanıcı). Hangi gözün
    kırmızı olduğu söylenmedi — varsayılan, kullanıcının beğendiği ilk
    önizlemedeki gibi **sol göz**.
  - **Kırmızı olmayan göz: Barış'ın kendi gözü, açık mavi** (kullanıcı,
    2026-10-12): 4 fotoğraf gönderdi; *"ön tarafını gösterdiğim göz"* —
    fotoğraftaki skinde kırmızı benek yok, *"kırmızılıkların olmadığını
    düşün"*: fotoğraflar yalnız göz için. Renk fotoğraftan ölçüldü: sRGB
    **140, 209, 255** → Thomas kalıbı `mavi` (`arac/thomas_goz.py`, ışıma
    yok). Formun göz ayarı: `"goz": {"kalip": "kirmizi", "sag": {"kalip":
    "mavi"}}`; sonraki bölümlerde iki göz kırmızı: `"goz": {"kalip": "kirmizi"}`.
  - **Skin:** çarpık hâl (`carpik`).
  - **Kontrol:** formdayken bedeni **Satanachia** yönetiyor.
  - **Kalite şartı (kullanıcı):** ellerin 3B modeli için *"aşırı şekilde
    uğraşacağız"* — izleyiciye en iyi görüntü verilir. Model bizim küplerimizle
    kurulur (Karanlık Tırpan gibi), önizlemeyle onaylatılır. Model işi
    2026-10-12 sabahı başladı (kullanıcı: *"hemen modellemelere başla"*).
  - **Model (v7.99.14, `arac/form_model.py`):** ana aktör modeli + iki ek
    kol, bütün beden 1,5 kat. Ek kollar ana kolun dokusunu kullanır ve ana
    kola **bağlıdır** (depodaki Ben 10 Dört Kol modelindeki gibi): ana kolla
    birlikte döner, 40°'den büyük vuruşlarda geride kalır, kendi omzunda
    hafifçe sallanır. Senaryoda aktöre `"form": "alt"` (ya da `"omuz"`).
    Yerleşim seçenekleri: `alt` (ana kolun hemen altı ve arkası, 22° dışa;
    varsayılan) ve `omuz` (omuz hizasından yelpaze, 45°). Sırttan kanat gibi
    çıkan üçüncü seçenek denendi, ölçümde ek kollar birbirine ya da ana kola
    giriyordu — konmadı. Seçim kullanıcının. Kollar hiçbir yürüyüş pozunda
    ana kola, başa, bacaklara girmiyor: `test/form_model.mjs` ölçüyor.
  - **İzleyici maddeleri SONRADAN öğrenir** (kullanıcı): 3. bölümde Barış
    **kendi hanedanında, kendi evinde** yatarken uyanır; **çarpık skinle bir
    gözünü açar ve göz kıpkırmızıdır** — uyku maddesinin işlediği böyle
    gösterilir. **3. bölümün SON sahnesi** (kullanıcı). Teknik not: tek
    kırmızı göz Thomas gözleriyle çiziliyor (`arac/thomas_goz.py`, öteki
    göze `sag`/`sol` ile ayrı ayar) — doku varyantı gerekmiyor.
  - **Konuşma yeri:** Barış ile Satanachia normal bir ortamda değil, Barış'ın
    **zihin ortamında** konuşuyor (kullanıcı).
  - **Son sahne: gölge (kullanıcı, 2026-11-02):** *"zihinden çıktıktan sonra
    Satanachia gölgesi normalken birden büyüyor, ondan sonra bazı yerleri
    canavarlaşıyor, ondan sonra bir gözü ile kırmızı şekilde bakıyor, yavaş
    yavaş karanlık çöküyor, gözün ışıltısı hâlâ duruyor."* Amaç: *"burada
    artık izleyicilere bir şeyler vereceğiz bu kişi hakkında."* Sıra: gölge
    normal → büyür → bazı yerleri canavarlaşır → tek kırmızı gözle bakar →
    karanlık yavaş çöker → gözün ışıltısı karanlıkta kalır.
    Açık (sorulacak): yukarıdaki "kendi evinde uyanır, çarpık skinle tek
    kırmızı göz" sahnesiyle aynı son sahne mi (önce uyanış, sonra gölge),
    ayrı mı; kırmızı göz gölgenin mi, Barış'ın mı; canavarlaşan yerler hangileri.
  - **Bölünmüş ekran (kullanıcı, 2026-11-02):** *"burada ekranı ikiye
    böleceğiz, ikisi de senkron olacaklar, izleyici buradan sonra bir şeyler
    fark edecek: zihin boyutunda o gülüyor, Barış da kendi dünyasında gülüyor
    ama farklı."* Bir yanda zihin boyutunda Satanachia, öbür yanda kendi
    dünyasında Barış; ikisi aynı anda (senkron) gülüyor, gülüşleri farklı.
    Açık (sorulacak): son sahnenin neresinde (gölgeden önce mi, sonra mı);
    Barış'ın gülüşü neden farklı (Claude'un okuması: ikinci kâğıtla
    özgürlüğünü geri aldığını sanıp rahatlamış gülüyor, Satanachia kazandığı
    için; doğrulanmadı).
    **Barış bu sahnede çarpık skinle** (kullanıcı, 2026-11-02: *"onda da çarpık
    skin olacak, yani bugün yaptığımız iyileşmiş skin değil"*).
  - **Neden imzaladı (kullanıcı, kesin değil — "olabilir"):** karşısında en
    büyük komutanlardan biri var; muhtemelen **zihinsel olarak büyük baskı**
    uygulayıp onu zorladı, Barış öyle imzalamış olabilir.
- **Ağrıların geçmesi — 2. bölümde GİZLİ kalır** (kullanıcı). İzleyicide
  *"cadı onunla ilgilenmiş"* algısı bırakılmak isteniyor; filmde sebep
  söylenmez, tahmin yazılmaz.

Ice-man hakkında: ortaya çıktığı günden beri ülkeler arası bir
**soğukluk** hissettirmiş. Bir **ordusu** olacak.

**Ice-man ordusu (kullanıcı, 2026-10-10):** Ice-man **yeni bir dönem
açıyor**. Ordusu **ele geçirdiği köylere göre** şekilleniyor: iskeletler,
zombiler, golemler; o köylerin hanedanına ait **farklı farklı creeper'lar**
ve başka yaratıklar. Hepsi buzla ilişkili.
- **Mojang izin verirse:** Minecraft'ın kendi yaratıkları (buz hâlleriyle).
- **İzin yoksa:** kendi buz modellerimiz, kendi dokularımızla — El-Harkos
  ve aktörlerde olduğu gibi. Mojang'ın modeli/dokusu depoya girmez.
- Henüz belli değil: hangi köyler, hangi hanedanlar, creeper çeşitleri.

**Buz virüsü (kullanıcı, 2026-10-10):** Ice-man, **Barış onu yenene kadar**
buzlaşmış bir **virüs** yayıyor; seviyesi ilerledikçe kendi ordusundan kendi
virüsünü üretiyor.
- **Ice-man'in bıraktıkları (kullanıcı, 2026-11-22):** *"Ice-man'in ordusu bir
  hanedan değil, 2. bölümde bitiyor ama Overworld'de dünyada büyük bir kış ve
  bir ordu bıraktı yani etkisi büyük."* Ice-man 2. bölümde ölüyor; ama
  Overworld'de **büyük bir kış** ve **bir ordu** kalıyor (Baskın'daki "patronunu
  kaybedince dağılıyor" ile uyumlu: ordu dağılıyor ama yok olmuyor).
  - **Cevaplandı (kullanıcı, 2026-11-22):**
    - Kalan ordu **başıboş** dolaşıyor, lideri yok (*"başıboş mu dolaşacak, o
      şekilde"*).
    - Kış Overworld'ün **yarısını**, **doğu yarısını** kaplıyor; Barış'ın hanedanı
      da kışın içinde kalıyor (seçenekli soruda seçti).
    - Virüs **ısırıkla sürüyor:** Ice-man'in kendisi artık yeni virüs üretemiyor,
      ama kalan ordunun ısırıkları virüsü taşımaya devam ediyor; ısırılan buzlaşıp
      başıboş orduya katılıyor. Kullanıcının iki cevabı birbirine ters okunduğu
      için seçenekli soruyla soruldu, bu okuma seçildi. Yukarıdaki "Barış onu
      yenene kadar virüs yayıyor" Ice-man'in kendi ürettiği virüs için geçerli.
  - Açık: kışın süresi.
- **Bulaşma:** ısırıkla. Örnek: bir zombi köydeki bir insanı ısırır, virüs
  ısırıktan girer; **önce bedene alışır, sonra buzlaşma başlar.**
- **Tedavi:** kökünden kazımanın yolu, Minecraft'ta zombi köylüyü normal
  köylüye çevirmenin yollarıyla **aynı**: **zayıflık iksiri + altın elma**
  (kullanıcı teyit etti).
- **Neden çözülemiyor:** tek bir hanedan buna kalkışırsa **yeterli malzemesi
  yok**; hanedanların ve krallıkların kendi çıkarları var ve **kimse kimseye
  güvenmiyor** — bu yüzden neredeyse imkânsız.
- **İyileştikten sonra (kullanıcı):** Barış **kendi hanedanına** gidiyor. O
  hanedan, Ice-man ordusunun bulunduğu **Doğu bölgesine biraz yakın**; soğuk
  bu yüzden ağır hissediliyor (6. sahnedeki üşüme). Hanedan tasarımı ayrıca
  konuşulacak (kullanıcının aklında bir şeyler var). Kullanıcı komut/komut
  bloğu hakkında bir şey söyleyip *"neyse"* dedi — kayda geçmedi.

**Barış'ın hanedanı = Komutan Ömer'in bağlı olduğu insan hanedanı (kullanıcı,
2026-10-10).** Yerleşimin tasarımı:
- **Yuvarlak** bir yapı; dış çeperi **surlar**, surlar köy evlerinin **hemen
  dibinde**.
- İçinde **birden fazla sıradan köylü evi** (Minecraft köy evleri); **golemler**,
  **köylüler**; bazı evlerde **insanlar** — köylü ve insan bir arada.
- **Ortada**, dağ gibi yüksek bir yerin üstünde **hanedanın ana yapısı**; oraya
  **merdivenle** çıkılıyor.
- **Kurulum (kullanıcı, 2026-10-17): kendi hanedanımızı kuruyoruz.** Kullanıcının
  gösterdiği Sketchfab haritası (*Survival - Village Castle Map 400x400 v0.1*,
  yapan requlogia) yalnız **görsel referans**: Sketchfab'da indirilemez
  işaretli, lisansı yok (bütün haklar yapanın), dosya alınmadı. Kurucu, orman
  sahnesi gibi `blender_film.py`'de blok blok yazılacak; henüz yazılmadı.
  Tasarımın kaydı bu maddeler; kullanıcının aklında ek ayrıntılar var, henüz
  anlatılmadı.
- **Hanedanın tasarımı ONAYLANDI (kullanıcı, 2026-11-02: *"onaylı, onay veriyorum"*).**
  Claude'un önerisiydi, iki genişletmeden sonra (*"daha fazla genişlet, daha fazla ev
  ekle"*) onaylandı. Kurucu `arac/hanedan.py`, filmde `"mekan": "hanedan"`:
  - yuvarlak sur, yarıçapı 84 blok (3 kalın, 9 yüksek, mazgallı), 16 kule + ana
    kapının iki kulesi; ana kapı güneyde, 5 blok genişliğinde, merdivenin karşısında;
  - ortada 18 blok yarıçaplı, 20 blok yüksek tepe, üstünde ana yapı (kale);
    meydandan merdivenle çıkılıyor;
  - taşlı meydan (yarıçap 29), çevresinde halka sokak;
  - **üç ev halkası** (orta çizgileri 40, 57,5 ve 75,5 blok; en dıştaki surun hemen
    dibinde), aralarında iki halka sokak, ana yönlerde ve köşegenlerde sura giden
    sokaklar; **73 ev** (sıkı dizili), dış halkada 7 tarla;
  - azıcık ağaç (surun içinde 18, tepede 3, dışarıda 20) ve çiçek; **14 köylü**
    (*"biraz az olsun"*), dokuları Mojang'ın, depoya girmez;
  - **Zisa'nın evi** orta halkada, batıda (180°; açılar doğudan, 90° güney), iki katlı, ön
    cephesi meydana bakıyor.
- **Siyasi yapı (kullanıcı, 2026-10-10):** oldukça iyi. Komutanlar birbiriyle
  iyi anlaşıyor, radikal bir kesim yok. Askerler komutanlarla iyi anlaşıyor;
  hanedandan **kaçan ya da isyan eden asker yok**. Buna karşılık asker ile
  komutan arasında **sıkı bir disiplin** var. Sur askerlerinin kuralları
  netleştiriliyor (taslak kullanıcıya sunuldu, onay bekliyor).
- **Kral:** hanedanın onaylanmış bir **kralı** var.
- **Sur askeri seçimi ve unutma iksiri (kullanıcı, 2026-10-10):**
  - Adayların kimliği hakkında **ayrıntılı raporlar** komutanlara verilir;
    yüzlerinin **genel şeması** da çizilir. Yani seçim sırasında komutanlar
    askerlerin kimliğini bilir.
  - Komutan adayları seçer; onayladığı kâğıtları oturduğu odanın **kapısının
    dışındaki iki askere** verir. Onlar kâğıtları **gerekli birime** ulaştırır,
    birim onaylar ve adaylar asker olarak seçilmiş olur.
  - Hanedanın **yeni geliştirdiği bir iksir** var: kralın onayladığı **bilim
    insanları ve büyücüler** yapmış. Komutanların kuralı gereği seçimden sonra
    içilir; komutanın hafızasından **raporların verildiği andan seçimin
    bittiği âna kadarki süreyi siler**. Kesin bir süre sınırı yok, **bir gün
    içinde içilmesi tavsiye ediliyor**.
  - Sonuç: seçimden sonra komutanlar bile kimin sur askeri olduğunu hatırlamaz.
  - **Kâğıtlar yok edilir.** Onaylayan birimin **gözleri sıkı bir bezle
    bağlanır**; onayı gözü kapalı verirler. Yıllardır yaptıkları için nereye
    onay koyacakları onlarda **refleks** olmuştur — yani birim de adayların
    kimliğini görmez.
- **Surların üstünde askerler — sur askerleri (kullanıcı, 2026-10-10).**
  Normal insan gibi görünmezler: Osmanlı dönemindeki zincir zırhların (cevşen /
  cebe) Barış'ın evrenindeki **gelişmiş hâlini** giyerler; zırh **bütün bedeni
  kaplar**. **Birinci kuralları: kimliklerini asla belli etmemek.** Bu, hanedanın
  sur askerleri için temel kural.
  - **Skinler kullanıcının kendi yaptığı** (*"ben yaptım, kaydet"*). Aktöre
    eklendi: `kaynak_doku/aktor/sur_askeri_gri.png` (**pa:skin 10**, md5
    d0df399e58bb88f86901dbe2851de060) ve `sur_askeri_safak.png` (**pa:skin 11**,
    kırmızı omuzlu, md5 ae59d49d831ef53b198159935aba2809). 64×64, kalın kol.
  - **Şafak (kızıl) zırh:** güneşin yeni doğduğu saatte kızıl tonlar öne çıkar.
    Bu askerler şafakta çıkar; bir saldırı olursa gizlenebilmek için saklanır,
    sonra hamlelerini yaparlar.
  - **Gri zırh:** rengi hanedanın komutanları **oyla** seçmiş; özel bir nedeni yok.
  - **Zırhın bedeli:** dayanıklılığı çok artırır ama **ağırlığı yüzünden
    yavaşlatır**. Savaşta bu askerler **ön savunmayı** oluşturur. Düşman birliği
    büyükse **daha hafif zırhlı, kalkanlı** bir birlik çıkarılır; **golemler** de
    yardım eder.
  - Konsey'in beş karakteri önizlemeyle gösterilmişti; sur askeri için
    kullanılmıyorlar (Harkos = El-Harkos, Okazor = ana kötünün askeri).

- **Cevaplandı (kullanıcı, 2026-10-11):** buzlaşan kişi **otomatik olarak**
  Ice-man'in ordusuna katılıyor.
- Açık: virüs yalnız insanlara mı, başka ırklara da mı geçiyor; ısırıktan
  buzlaşmaya ne kadar sürüyor.

**Kitabın metni (Claude yazdı — kullanıcı onayladı: *"kitap metni güzel olmuş"*):**

> ATEŞİN KİTABI
> Ateş, istemeyenin elinde söner; isteyenin elinde büyür.
> I. Kıvılcım — Avucunu aç, nefesini tut, sıcaklığı parmak uçlarına çağır.
> II. Alev Kalkanı — Korku soğuktur. Ateşi göğsünde topla, etrafına çevir.
> III. Kor Yürüyüşü — Ayağının altındaki toprağı ısıt; buz seni tutamaz.
> Uyarı: Ateş, onu çağıranın canından yer. Yorgun bedenle büyü yapılmaz.

**Dünya — kullanıcının anlattığı (2026-10-10):**
- Birden fazla **hanedan ve krallık** var; her biri **farklı bölgede**
  yaşıyor ve her birinin **ırkı farklı**. **End'de ve Nether'da** da
  krallıklar var.
- **Irklar ve krallıklar — TASLAK (kullanıcı, 2026-11-22; mikrofonla yazdı,
  kendi sözü: "bunlar henüz taslak hâlinde"):** *"neredeyse her canlının bir
  krallığı var bir hanedanı var ve bunu göreceğiz zaten mesela köylüler
  ileride hanedanlarını kuracaklar ticaretin ana ağı onlar olacak o şekilde
  neredeyse dediğim yani köpeklerin olmaz mesela veya lamaların endermanlar
  zaten The End yer altında da bir hanedan var yani madenler dediğimiz hani
  oyunculara maden bölgeleri falan vardır ya oralarda var genellikle ama
  kötümüz yönetiyor onları 1 sezondan sonra zaten ana kötü olmayacak çünkü 1
  sezon finalinde onu öldüreceğiz o yüzden bir lidersizlik durumu olacağını
  düşünüyorum"*.
  - Neredeyse her canlının bir krallığı ya da hanedanı var; köpek, lama gibi
    hayvanlarınki yok.
  - **Köylüler** ileride kendi hanedanlarını kuracak, ticaretin ana ağı
    olacaklar.
  - **Endermanlar** The End'de.
  - **Yer altı hanedanı:** madenlerde, oyuncuların maden bölgelerinde; onları
    **ana kötü** yönetiyor ("kötümüz" sonraki cümleyle birlikte ana kötü diye
    okundu).
  - **1. sezonun finalinde ana kötü ölüyor;** ardından bir **lidersizlik**
    dönemi gelecek (kullanıcının düşüncesi).
  - **Taslak harita (Claude, 2026-11-22):** claude.ai'de özel sayfa
    ("Karanlık Tırpan Dünyası"). Yeri kayıtlı olan yalnız hanedanın Doğu
    bölgesine yakınlığı; öbür yerlerin konumu Claude'un önerisi.
- **End — ejderha, kraliçe ve kahin (kullanıcı, 2026-12-01; yazılı mesaj).**
  Kullanıcının sözü, olduğu gibi:
  > *"Siyasi Güç ve Üstünlük Sembolü. Eskiden End krallıkları kendi aralarında
  > savaşırken, bir ejderhayı evcilleştirebilmek en büyük askeri avantajdı.
  > End kraliçesi, bir Ender Ejderhasını evcilleştiren ilk kişi ("İlk Ejderha
  > Terbiyecisi") olarak diğer savaş lordlarına üstünlük sağlamış ve
  > otoritesini kabul ettirmişti.*
  > *• Kehanet ve Ruhani Bağ. Ejderha ile End halkı arasında mistik bir bağ
  > vardır. Örneğin Dragonseer (Ejderha Kahini) unvanına sahip kurdos,
  > ejderhanın gözlerinden dünyayı görebilir ve kimin ejderha terbiyecisi
  > olacağına karar verir. Ayrıca ejderhanın varlığı, End Kristalleriyle
  > doğrudan bağlantılıdır; kristaller aynı anda yalnızca tek bir ejderhayı
  > besleyebilir, biri öldüğünde ancak yeni bir yumurtadan yenisi
  > doğabilir."*
  - **Eskiden:** End krallıkları kendi aralarında savaştı; ejderha
    evcilleştirmek en büyük askerî avantajdı.
  - **End Kraliçesi:** bir Ender Ejderhası'nı evcilleştiren ilk kişi, unvanı
    **"İlk Ejderha Terbiyecisi"**. Bununla öbür savaş lordlarına üstün geldi,
    otoritesini kabul ettirdi.
  - **Ejderha ile End halkı arasında mistik bir bağ** var.
  - **Kurdos — Dragonseer (Ejderha Kahini):** ejderhanın gözlerinden dünyayı
    görebilir; **kimin ejderha terbiyecisi olacağına o karar verir.** (Ad
    kullanıcının metninde küçük harfle "kurdos"; özel ad diye okundu.)
  - **End Kristalleri:** ejderhanın varlığı kristallere bağlı. Kristaller
    **aynı anda yalnız tek bir ejderhayı** besleyebilir; ejderha ölünce
    yenisi **ancak yeni bir yumurtadan** doğar. (Oyundakine yakın: oyunda da
    ejderha kristallerle iyileşir, ölünce yumurta kalır.)
  - **Kraliçe ve kahin netleşti (kullanıcı, 2026-12-02; yazılı mesaj).**
    Kullanıcının sözü, olduğu gibi:
    > *"Kraliçe kaynağı: kraliçe, End Krallıkları Savaşı döneminde ilk
    > ejderha terbiyecisi olarak öne çıkan ve Ender Gözcüleri'ni kuran
    > liderdir. Gücü, doğrudan bir kahin onayından ziyade kendi kurduğu düzen,
    > liderliği ve ejderhalarla kurduğu tarihsel bağla şekillenir.*
    > *• Kahin, Ender Ejderhası'nın gözünden görebilen ve kimin terbiyeci
    > olacağına karar veren figürdür. Savaşta ruhani/hayalet ejderhalar
    > çağırabilir ama gücü daha çok ejderhalarla kurduğu bu manevi
    > bağlantıya dayanır."*
    - Eski savaşın adı: **End Krallıkları Savaşı**.
    - **Kraliçe** o savaşta ilk ejderha terbiyecisi olarak öne çıktı ve
      **Ender Gözcüleri**'ni kurdu. Gücü **kahinin onayına bağlı değil**:
      kendi kurduğu düzen, liderliği ve ejderhalarla tarihsel bağı.
    - **Kahin** ejderhanın gözünden görür, terbiyeciyi seçer; savaşta
      **ruhani/hayalet ejderhalar** çağırabilir; gücü daha çok ejderhalarla
      manevi bağına dayanır.
    - Claude'un okuması (doğrulanmadı): iktidar ikiye bölünüyor; siyasi
      otorite kraliçede ve Gözcüler'de, ruhani yetki (terbiyeci seçimi)
      kahinde. "Ejderhalar" çoğulu, kristal kuralıyla (aynı anda tek
      ejderha) çelişmesin diye zaman içinde art arda gelen ejderhalar ve
      kahinin hayalet ejderhaları diye okundu.
  - **End Dansçısı, Ender Lordu (adı açık; kullanıcı, 2026-12-02, yazılı
    mesaj).** Kullanıcının sözü, olduğu gibi:
    > *"• Yetenek ve Unvanları: "End Dansçısı" ve "Ender Lordu" unvanlarına
    > sahiptir; lanetleri temizleyebilme gücüyle öne çıkar.*
    > *Görünüm ve Hareket Tarzı: Dört ayak üzerinde hızlı hareket eden, kemik
    > yapısında devasa ve zırhlı bir kadim Enderman'dir; bu çevikliğini büyük
    > bir kılıçla birleştirir.*
    > *Endstone Deltaları'ndaki kabilevi End Dansçısı medeniyetini yönetmiş,
    > Ender Krallıkları Savaşı'nda Boşluk Krallığı'na karşı Ender Gözcüleri
    > ile ittifak kurmuş."*
    - **Kadim bir Enderman:** devasa, kemik yapılı, zırhlı; **dört ayak
      üzerinde** hızlı hareket ediyor; **büyük bir kılıçla** dövüşüyor.
    - Unvanları **"End Dansçısı"** ve **"Ender Lordu"**; **lanetleri
      temizleyebiliyor.**
    - **Endstone Deltaları**'ndaki kabile düzenindeki **End Dansçısı
      medeniyetini** yönetti.
    - Savaşta **Ender Gözcüleri ile müttefik**, **Boşluk Krallığı**'na karşı.
      Savaşın bir tarafı böylece belli: kraliçe, Gözcüler ve End Dansçıları
      Boşluk Krallığı'na karşı.
    - Savaşın adı kullanıcının iki mesajında farklı: *"End Krallıkları
      Savaşı"* (2026-12-02, ilk) ve *"Ender Krallıkları Savaşı"* (bu mesaj;
      haritanın başlığı da "The Ender Kingdoms"). Hangisi: açık.
    - Kayıttan çıkan (Claude): Enderman'ler bu evrende akıllı, kendi
      medeniyetleri ve hükümdarları olan bir halk.
  - **Açık (sorulacak, uydurulmaz):** Ender Gözcüleri ne (ordu, muhafız, tarikat); End Dansçısı'nın adı ve bugün yaşayıp yaşamadığı; savaşın adı (End mi Ender mi); kraliçe bugün de terbiyeci mi; End Kraliçesi bugün yaşıyor ve
    hüküm sürüyor mu, ırkı (Endra mı), adı; insanlarla müttefik End krallığı
    onun krallığı mı; Kurdos'un ırkı ve bugün yaşayıp yaşamadığı; bugünkü
    ejderha ve terbiyecisi; Zisa'nın babasını göçe zorlayan iç karışıklığın
    bununla bağı; bu olayların ne zaman olduğu.
- **Nether ve End haritaları — TASLAK (kullanıcı, 2026-12-02).** Kullanıcı
  aklındaki haritayı bir yapay zekâya çizdirdi (*"aklımdaki haritayı
  çizdirmeye çalıştım, o da çizdi; fakat adları İngilizce, bir de bazı
  yerleri yanlış yapmış; haritayı sonra hallederiz"*). **Gelecek sezonlar
  için önceden çizdirildi ve şimdilik yeterli** (kullanıcı, aynı gün: *"bir
  tık gelecekteki sezonların haritasını çizdirdim, bu yeterli olur diye
  düşündüm"*). Görseller depoya
  alınmadı (depo herkese açık). Hangi yerin yanlış olduğu ve Türkçe adlar
  **açık**; harita işi sonraya bırakıldı. Görsellerdeki adlar, olduğu gibi:
  - **Nether:** Wither Forest, The Regal Domain, Acrid Steppes, Nether
    Wastes, Sovereign Peninsula, The Great Ocean of Fire, Soulsand Valley,
    Scarlet Woods, The Scorched Sea, Crimson Wastes, Basalt Deltas, Magma
    Serpent Hunting Grounds, Warped Wilderness, Treacherous Wastelands,
    Sulfur Flats.
  - **End ("The Ender Kingdoms"):** Shattered Blades Island, Meteorite Sea,
    Shulker Kingdom, The Moon Kingdom, Domain of the Endermite Princess,
    Domain of the Endermite Prince, Orchid City, Chorus Bay, Endermite Sea,
    The Void Islands, The Umbral Kingdom, Lightborne Isles, Aeromancers
    Enclave, The Gateways, Obsidian Sea, The Endstone Deltas, Dragonspire,
    Ender Watchers Hideout, End Witch Coven, Dragon Tower, Dragon Nesting
    Grounds, The Gloom Peninsula, Tomb of the Dragon King.
  - **Nether'da grupların toprakları (Claude'un önerisi, 2026-12-02;
    kullanıcı haritayı görünce: *"Harita güzel olmuş"*).** Kullanıcının
    Nether haritasının üstüne çizildi (bölgeler ve adlar onun, dağılım
    Claude'un); görsel depoda değil. Dağılım:
    Imperial Loyalists → The Regal Domain + Sovereign Peninsula (**Tuakann'ın
    başkenti The Regal Domain'de**) · Wither Knights → Wither Forest · Piglin
    Kingdom → Nether Wastes + Crimson Wastes · Crimson Order → Scarlet Woods ·
    Blaze Kingdom → Basalt Deltas · Haze Howlers → Acrid Steppes · Soulsand
    Servitors → Soulsand Valley · Unburnt Rebellion → Treacherous Wastelands ·
    Illager Clans → Warped Wilderness · Sulfur Flats sahipsiz / tartışmalı
    (piglinlerle blaze'ler arasında). Lav denizleri (Great Ocean of Fire,
    Scorched Sea) ve Magma Serpent Hunting Grounds kimsenin değil.
    Kullanıcı bir yeri değiştirmek isterse burası güncellenir.
  - Claude'un 2026-11-22 taslak haritasındaki (claude.ai, "Karanlık Tırpan
    Dünyası") Nether ve End yerleşimi Claude'un önerisiydi; harita işine
    dönülünce kullanıcının bu haritaları esas alınır.
- **Bayraklar (kullanıcı, 2026-11-02):** her topluluğun **kendi bayrağı**
  olmalı: insan hanedanları, Nether'dakiler, End'dekiler (*"her birinin bir
  bayrağı olmalı, biz bunu düşünmedik"*). Tasarım henüz yok.
  - **Biçim: Minecraft sancağı** (kullanıcı, 2026-11-02): ölçü ve görünüş
    sancağınki. Oyunun boya ve desen sınırları filmi bağlamaz (kullanıcı,
    2026-11-04: animasyonun telefondaki/tabletteki Bedrock oyunuyla ilgisi yok).
  - **İlk görüneceği yer:** Ömer'in savaş odası (strateji, savaş planı, öbür
    ülkelere karşı neler yapılabileceği konuşulan yer); bayraklar **kapının
    girişinde** dikili (kullanıcı).
  - **Renkler anlamlarına göre seçilecek** (kullanıcı: *"renklerin anlamları
    ile yapacağız"*). Araştırma özeti kullanıcıya sunuldu; seçim bekliyor.
- **Komutan Ömer:** **insanlara** ait hanedanın askerî bir bölgesindeki
  komutan.
- **El lambalı kişi:** **cadı** ırkından.
- **Cadıların geçmişi:** bir zamanlar insan topluluğunun içinde
  yaşıyorlardı; insanlar onları hor gördü, "tanrının kutsamadıkları"
  diye ayırdı. Bazıları idam edildi, bazıları kaçabildi. Bu, **Barış'ın
  çağından 5000 yıl önce**, daha ilkel bir dönemde oldu — o yüzden
  kullanıcı "krallık/hanedan" değil **"insan topluluğu"** diyor.
- Cadı soylarından hangilerinin hangi bölgelerde yaşadığı ya da yaşamadığı
  **henüz bilinmiyor** — kullanıcının bilgisi, ileride paylaşacak.

**Barış'ın geçmişi, kız arkadaşı ve cadıların iki yolu (kullanıcı, 2026-10-17;
mikrofonla anlattı, özeti onayladı):**
- **Ailesi:** soylu, kraliyet ailesine yakın bir aileydi. Entrikalar sonucu
  dağıtıldı ve **cadı soyundan geldiği şüphesiyle idam edildi**; krallık
  cadıları hiç sevmiyor.
- **Barış'ı aile dostları büyüttü:** geriye yalnız onlar kaldı; kimi okuttu,
  kimi evinde yaşattı.
- **Kız arkadaşı:** genç ve yetenekli bir **büyücü**, cadı değil (kullanıcı:
  *"kız arkadaş cadı değil yetenekli büyücü dedim ya"*); **yarı insan yarı
  Endra** (2026-10-19, aşağıda). Bir gün tanışmışlar,
  *"birlikte geçindiler"*. **Skin: Zisa** — kullanıcının kendi yaptığı skin
  (*"skin ben yaptım, kız arkadaş rolünü oynacak"*), ad Cermen
  mitolojisinden (kullanıcı mitolojiden bir ad istedi, Claude'un iki
  önerisinden Zisa'yı seçti). `kaynak_doku/aktor/zisa.png`, aktör listesinde
  `zisa` (14. sıra, `pa:skin` = 13; mevcut numaralar kaymadı), 64×64 RGBA,
  **ince kol** (Alex tipi), gelen dosya bire bir (md5
  `b3f33291b33b539e38da0cabb61364d3`). Uzun beyaz saç, dış katmanda siyah taç,
  kırmızı gözler. **Karakterin adı da Zisa** (kullanıcı, 2026-10-18: *"evet
  öyle"*). **Film aracı ince
  kolu v7.99.15'ten beri çiziyor** (2026-10-25): skin ince kolluysa model
  kendiliğinden seçiliyor, oyundaki gibi (`FILM_YETENEK_HARITASI.md`).
  Araç skinleri yatay da aynalıyor (en
  çok bacak deseninde görünüyor); ayna kararı kullanıcıda (2026-10-17
  önizlemesi).
- **Zisa (kullanıcı, 2026-10-18):**
  - **Kraliyet büyücülüğü:** yetenekleri ve başarısıyla kraliyet büyücülüğüne
    aday seçildi. Adaylar sırayla, tek tek seçiliyordu, bir sınav
    yapılacaktı; Ice-man saldırınca süreç mecburen durduruldu.
  - **Kavrama:** olağanüstü bir kavrama yeteneği var; bir konuyu ya da işi
    çok hızlı kavrıyor.
  - **Barış:** onu seviyor, meraklı ve komik buluyor.
  - **Büyüler:** olağanüstü büyüler yapabiliyor; bazılarını kraliyet
    büyücüleri bile zor yapıyor. Minecraft'taki etkiler bu dünyada da var:
    2. bölümde **koruma büyüsü** (Minecraft'taki Direnç gibi) ve **Saldırı
    II** (Minecraft'taki Güç II gibi) görülüyor.
  - **Büyü işareti (kullanıcı, 2026-10-19):** büyü yaptığını belirten tek
    şey **alnındaki bir sembol; büyü yaparken parlıyor** (*"oraya bir tane
    sembol çizeceğiz, o sembol büyü yaptığında parlasın"*). Alın perçemin
    altında kaldığı için saçlar **hafifçe kalkıyor** ki parlama görünsün,
    dik yukarı değil (*"hafif uçması gerekiyor, direkt yukarıya uçarsa pek
    olmaz gibi geliyor"*). Sembol, kullanıcının bulduğu cadılık sembolleri
    tablosundaki **Tanrıça** (*"Öpücük yanındaki sembolü koy, tanrıça"*):
    sırt sırta iki hilal, `)(`. Tablonun resmi hiçbir yere girmiyor; biçim
    bizim çizimimiz.
    - **Renk: mor** (kullanıcı, 2026-10-19: *"mor kullanalım"*; Claude
      Ender'le uyumu için önermişti). Saldırı II'nin rengi de bununla kapandı:
      Zisa'nın büyü rengi mor.
    - **Açılma: ilk taslaktan biraz az** (kullanıcı: *"taslaktakinden
      birazcık daha az olsun"*). Taslakta perçem dış katmanın 1–6. sütunu,
      altı ayrı tel, menteşe tacın hemen altında; teller yanlara açılıyor
      (ortadakiler 26°, sonrakiler 19° ve 11°; ilk taslak 32/24/14'tü),
      ~21° öne-yukarı kalkıyor ve titriyor. Alın 6×3 skin pikseli; bu boyda
      hilal çizilemediği için sembol ayrı bir katman ve skin pikselinin 8
      katı çözünürlükte. Dinlenmede görünüm skinin aynısı (dört yandan piksel
      piksel ölçüldü); kullanıcının skin dosyası değişmiyor.
    - **Ender Armblades çağrılırken de parlıyor** (kullanıcı: *"evet parlıyor
      ama belli olmuyor, ama ışık çıkacak; o detayı ekle"*): perçem kalkmıyor,
      sembol saçın altında kalıyor, ışığı saçın arasından sızıyor. Taslakta
      teller sembolün renginde hafifçe ışıyor (ortadakiler en çok) ve perçemle
      alın arasındaki küçük bir ışık yüze vuruyor.
    - **Film aracına bağlandı (2026-11-28, kullanıcı: *"4. Maddeyi hallet"*):**
      `arac/alin.py`. Aktörde `"alin": true`; `"buyu": sn` koruma büyüsü (perçem
      kalkar, sembol parlar), `"percem": false` Ender bıçakları. Açılar onaylanan
      taslağınkiler (26/19/11, ~21°), sembol `)(` mor. Taslağın kendi betiği bu
      oturumda yoktu; sayılar bu kayıttan kuruldu.
    - **ONAYLANDI (kullanıcı, 2026-11-29: *"Herşeyi onaylıyorum"*):** önizleme
      (dinlenme, koruma büyüsü, Ender bıçakları; aşırı yakın plan) ve kayıtta
      olmayan, Claude'un seçtiği sayılar: giriş 0,25 sn, iniş 0,35 sn,
      titreme 2,5° kalkma / 2° açılma, 7 Hz; ışık gücü ve tellerin ışıması
      (`alin.py`). Normal çekim ölçeğindeki görünüş ilk sahne önizlemesinde.
  - **Irkı: yarı insan yarı Endra (kullanıcı, 2026-10-19):** önce *"Zisa ve
    onun ailesi aslında dünyalı değil, yani insan değil; The End'de bir
    Endra"* dedi, aynı gün düzeltti: *"bu tam bir Endra değil, yarı insan
    yarı Endra."*
    - **Ailesi (kullanıcı, 2026-10-19):** **babası Endra**, annesi insan. O
      dönemde The End'de bir iç karışıklık vardı; babası dünyaya göç etmek
      zorunda kaldı. Bu krallık seçildi, çünkü The End'deki o krallıkla
      insanlar arasında bir ittifak vardı (kullanıcının mikrofonla söylediği
      "iltifat" ittifak diye okundu); buraya yerleştiler. Babası annesiyle
      Zisa doğmadan önce tanıştı, evlendiler. **Krallık onun farklı bir
      soydan geldiğini biliyor.**
    - Güç listesi kullanıcının kendi buluşu (*"tamamen hayal gücümle
      yaptığım şeyler"*), bir kaynaktan gelmedi.
    - **Güçleri ve özellikleri** (kullanıcının saydığı; yarı Endra olmanın
      bunları nasıl etkilediği aşağıda "ırksal dezavantaj"ta):
    - **Ender Armblades:** kol bıçaklarını ikinci bir doğasıymış gibi
      zahmetsizce çağırıp kullanma. Bıçağın görünüşü (kullanıcı,
      2026-10-19):
      - **Renk, çekirdekten dışa:** tek renk düz bir mor değil. Tam
        ortadaki iç çekirdek göz alıcı saf beyaz, beyazın hemen etrafındaki
        çerçeve parlak neon pembe/eflatun (magenta), en dıştaki keskin
        piksel kenarlar koyu mor. Karanlıkta kendi ışığını yayıyor.
      - **Kalınlık ve kesim:** kâğıt gibi düz değil; Minecraft'ın standart
        3B eşya kalınlığında (~1 piksel derinlik), kenarları merdiven
        basamağı gibi pikselli, uçları 45 derecelik keskin açılarla
        sivriliyor.
      - **Kola bağlanma:** bıçak elle kavranmıyor; el ve parmaklar serbest
        (bıçak açıkken de büyü yapabiliyor ya da yumruk atabiliyor). Bıçak
        bilekliğin/zırhın dış yüzeyinden birkaç milimetre dışarıda, havada
        asılıymış gibi duruyor; kola saf bir enerji bağıyla kilitli.
      - **Belirme ve kaybolma:** çağrıldığı anda ön koldan dışarıya doğru mor
        şimşekler ve parçacıklar saçarak saliseler içinde uzuyor;
        kapatıldığında duman ve mor enerji zerrelerine dönüşüp havada
        dağılıyor.
      - **Biçim: kullanıcının kendi çizimi** (2026-10-19, tablette bir-iki
        günde çizdi; *"renk detaylarını sen eklersin, beyaz çizdim"*).
        Piksel ızgarası 24×56, 444 beyaz piksel, sağ-sol simetrik; ikinci
        gönderilen 2K çizim aynı ızgarayı bire bir verdi (0 piksel fark).
        Uç yukarıda, dirsekteki taban kanatlı; içinde yarıklar, uzun bir
        boşluk ve tabanda haç biçimli bir delik var.
      - Taslak (Claude, onay bekliyor): renk katmanları çizimin dışına
        ekleniyor: çizimin beyazı çekirdek, çevresinde 1 piksel magenta,
        onun dışında 1 piksel koyu mor (28×60). Rengi çizimin içine koyan
        yorum da denendi; beyazın çoğu kayboluyordu. Bir bıçak pikseli
        skin pikselinin üçte biri, kalınlık bir bıçak pikseli; boy ~20
        skin pikseli (dirsekten yumruğun ~13 piksel ötesine). Bileklikten
        0,5 piksel boşluk, iki küçük enerji bağı.
    - **Ender Boost:** kendi fiziksel gücünü, hızını ve dayanıklılığını Ender
      büyüsüyle anında katlama.
    - **Ender Refinement:** elindeki fiziksel silahları Ender enerjisiyle
      kaplayıp keskinliğini ve yıkıcılığını artırma.
    - **Ender Heal:** hedefin üzerindeki zehirleri, lanetleri ya da zihin
      bozulmalarını arındırıp tersine çevirme.
    - **End Blessing (Kutsama Bahşetme):** End dışındaki ölümlü varlıklara
      (örneğin insanlara) kendi Ender gücünden bir parça aktarıp onları
      güçlendirme.
    - **Dreamscape (zihin/rüya boyutu) erişimi:** bir zihin kontrolcüsünün
      (Mentokinetic) etkilediği yapıya dokunarak doğrudan hedefin zihin/rüya
      boyutuna girebilme.
    - **Yaşlanma:** gerçekte 300 yaşındaki bir Endra, görünüş ve biyolojik
      dinçlik bakımından 33–34 yaşındaki bir insanla aynı durumda; 500
      yaşında bile fiziksel olarak ~43 yaşında görünür.
    - **Su:** suya karşı körelmiş, kalıtsal bir hoşnutsuzlukları var; ama
      sıradan Enderman'lerin aksine sudan hiç hasar almıyorlar.
    - **Irksal dezavantaj (kullanıcı, 2026-10-19):** *"yarı insan olduğu için
      yeteneklerini tam anlamıyla kullanamıyor, ırksal bir dezavantaj var."*
      Sınırın biçimi (hangi güç, ne kadar, bedeli ne) söylenmedi.
    - **Yaş (kullanıcı, 2026-10-19): 21**, gerçek yaşı da görünüşü de
      (*"ikisi de eşit, 21 21"*; Barış da 21). Claude'un önerisiyle seçildi:
      kullanıcının iki sayısı (300 yaşında 33–34, 500 yaşında ~43) Endra'nın
      ~20 yaşına kadar insan gibi büyüyüp sonra ~21 kat yavaş yaşlandığını
      veriyor. 21 yaşında bu fark henüz görünmüyor; ileride Barış
      yaşlanırken Zisa çok daha yavaş yaşlanacak. Yarı Endra'nın tam hızı
      söylenmedi.
    - Açık: koruma büyüsü ve Saldırı II birer End Blessing mi; Ender
      Armblades hangi sahnede görünüyor (*"o şekil bir şey gözükecek"*);
      ırksal dezavantajın biçimi.
- **Cadı ve büyücü AYRI (kullanıcı, 2026-11-22):** *"Ne zaman dedim ben,
  lütfen, bu ikisini ayırdım, bir şey olmalı; örneğin Işık Yolu ile başka bir
  yol daha vardı cadılarda."* Bu satırda 2026-10-19'dan beri *"ikisi de aynı
  şey"* yazıyordu; kullanıcı böyle demediğini söyledi. Kaynak konuşma buradan
  doğrulanamadı, büyük ihtimalle mikrofon yazısı ya da Claude yanlış anladı.
  Yanlış kayıt silindi.
  - Kullanıcının verdiği örnek: cadıların kendine ait iki yolu var (Işık Yolu,
    Karanlık Yolu; aşağıda).
  - Farkın tam tanımı **açık**. Claude'un önerisi (onay bekliyor): cadı bir
    **soy/ırk** (kendi tarihi, iki yolu ve insanların ona önyargısı var),
    büyücü **eğitimle olunan bir uğraş**, her ırktan olabilir. Kayıttaki
    büyücüler buna uyuyor: Zisa (yarı Endra, kraliyet büyücülüğüne aday) ve
    Mikami (kraliyet büyücüsü); krallık cadıları sevmiyor ama kraliyet
    büyücüleri tutuyor.
- **Cadıların iki yolu:** **Işık Yolu** (iyi) ve **Karanlık Yolu** (kötü).
  5000 yıl önce cadıların bir kısmı idam edildi, bir kısmı kaçtı; bundan
  **500 yıl sonra** iki kardeş bu iki yolu kurup ayrıldı ve birbirine düşman
  oldu. Karanlık Yolu'nu kuran kardeşin sözü *"insanlar bizi hor gördü"*,
  Işık Yolu'nu kuranınki *"hor görmediler, yanlış anlaşıldık"*. Takipçileri
  de onların peşinden gitti. **Bugün cadılar anlaşma içinde.**
- **İki kardeş filmde yalnız simsiyah siluet** (kullanıcı: *"tamamen kapkara
  olacaklar"*). Hangi sahnede, kimin anlatımıyla görünecekleri henüz yok.
- **Barış'ı kurtaran el lambalı cadı Işık Yolu'ndan.**
- **2. bölümün sırası (ekleme):** 6. sahne (bataklıktaki evden çıkış) → 7–8
  (Ömer) → Barış **yalnız kız arkadaşının evine** uğrar → o sırada **Ice-man
  hanedana baskın yapar**; Barış aile dostlarının evine gidemez.

**Cevaplananlar (kullanıcı, 2026-10-10; mikrofonla yazıyor, "şikayet hatsanı"
= "hikâye taslağını", "aysima" = "Ice-man"):**
- **Cadının adı:** henüz yok. Yorumlara göre ileride kullanıcı verecek; uydurulmaz.
- **Barış'ı neden kurtardığı:** *"gizli kalsın"* — filmde açıklanmaz, tahmin yazılmaz.
- **Bataklıktaki ev cadının.** Tasarım: Minecraft'ın **bataklık kulübesi (cadı
  kulübesi) ile aynısı** (*"o kulübenin aynısı olacak"*). Blok blok ölçülerek
  kurulur, tahminle değil; Mojang'ın yapı dosyası depoya girmez, sahne bizim
  betiğimizle kurulur (orman sahnesi gibi).
- **Ice-man ordusu:** zombi, iskelet, creeper — **bizim modellerimiz**, buzlaşmış
  hâlleriyle — ve **insanlar**. **Örümcek de orduda** (kullanıcı, 2026-11-22:
  *"örümcek creeper zombi iskelet bunların genel görünüşünü bulalım"*).
  **Genel görünüş ONAYLANDI (kullanıcı, 2026-11-24, seçenekli soruda
  "Önerdiğin gibi"):** zombi donmakta (bir kısmı buz kabuklu), iskelet kristalli
  ve buz yaylı, creeper kar renginde ve tıslarken yüzü ışıyan, örümcek koyu
  lacivert ve sırtı kristalli; hepsi Ice-man'in turkuaz renklerinde, gözleri
  camgöbeği. Dayanağı buz virüsü: yaratıklar buzdan yapılmış değil, buzlaşmakta;
  aynı yaratığın 2–3 buzlaşma aşaması kalabalıkta çeşitlilik verir (Claude'un
  2026-11-22 önerisi). Skinleri **Claude kodla çiziyor**, kullanıcı önizlemede
  onaylıyor. Kutu ölçüleri oyunun kendi model kodundan okunur (köylüde olduğu gibi). İnsan skinlerini kullanıcı bulup indirme linkini
  verecek; her biri `KAYNAKLAR.md` üç kademe kuralına göre kaydedilir.
  **Modeller ve deriler (2026-11-24):** `arac/buz_ordu.py`. Dördünün kutuları Java 26.3 model kodundan okundu, deriler kodla çizildi. Zombinin 3, öbürlerinin 2 aşaması var; iskeletin buz yayı ayrı bir model. Ayrıntılar şöyle:
  - Virüs boynun sol dibindeki ısırıktan yayılıyor: ışıyan camgöbeği damarlar ve damarları izleyen buz.
  - Creeper tıslarken ağzından çatlaklar yayılıyor ve yüzü ışıyor.
  - Örümceğin sırtında kristaller ve teal oklar var.
  Önizleme kullanıcıya gönderildi.
  **Zombi ve iskelet yenilendi (kullanıcı, 2026-11-24: *"Zombi ve iskeleti daha iyi
  yapmaya çalış"*).** Creeper ve örümcek için bir şey söylenmedi; değişmedi.
  - Buz artık boya değil hacim: gövdeyi saran yarı saydam kabuk. Kalınlığı oyunun zırh
    katmanından alındı.
  - Zombi:
    - ısırık V yakadaki tende;
    - damarlar yalnız tende, koyu çerçeveyle;
    - kabuk sol yarıda;
    - uzanan kolların altında buz sarkıtları;
    - morarmış eller ve ayaklar, açık ağızda buz dişler.
  - İskelet:
    - kaburga araları boş, içinde ışıyan buz kalbi;
    - kafatasında ışıyan buz çatlağı ve buz tacı;
    - bilek ve inciklerde içinden kemik görünen kabuk.
  **ONAYLANDI (kullanıcı, 2026-11-24):** yeni zombi ve iskelet önizlemesine *"onaylıyorum"*.
  Creeper ve örümcek ilk önizlemeden sonra değişmedi; kullanıcı yalnız zombi ve iskeletin
  iyileştirilmesini istemişti.
  **Film aracına bağlandı (2026-11-24, kullanıcı: *"1. maddeyle başlayalım"*):** `arac/yaratik_film.py`.
  Olaylar: zombi `saldirgan` ve `saldir`, iskelet `nisan`, creeper `tisla`. Creeper ile örümcek
  oyunun bacak formülleriyle yürüyor. Patlama ve gedik sonraki maddede.
  **Buz okları ve savuşturma bağlandı (2026-11-25, kullanıcı: *"iskeletlerin buz okları ve
  Pipos'un okları iskeletlere geri savuşturması, ikisini de yap"*):** `arac/ok_film.py`.
  İskelet `ok` olayıyla atar (1 sn gerer), ok oyunun fiziğiyle uçar. Pipos `savustur`
  aralığında oku atanına geri yollar; ok iskeleti vurur, `dusur` verilirse düşürür.
  Pipos savuştururken oyundan gelen elsiz savunma duruşunu kullanıyor. Kaplan sanatının
  kendi hamlesi `DOVUS_KAPLAN_SANATI.md` onaylanınca yazılacak.
  **Creeper patlaması ve gedik bağlandı (2026-11-25, kullanıcı: *"Sırada 3. madden devam et"*):**
  `arac/gedik.py`. Creeper `tisla`dan 1,5 sn sonra `patla` ile patlar; bloklar oyunun
  patlamasıyla kırılır, moloz ve toz filmin kuralı (hazır paket planındaki Pooka patlaması ve
  Kenney siyah dumanı yerine kendi kodumuz: film aracının patlama efekti ve toz bulutu). Ölçüm (karar değil): oyunun kuralıyla tek
  creeper 3 kat taş suru delemiyor; doğu surunda 4 creeper sırayla patlayınca 3 blok genişliğinde,
  2 blok yüksekliğinde geçit açılıyor. Kaç creeper'ın nereden geleceği sahne yazılırken.
  **Kar fırtınası ve yıldırım bağlandı (2026-11-25):** `arac/firtina.py`. Senaryoda `"firtina"`:
  yoğunluk zamanla artar (Ice-man koyulaştırır), doğu yarısı kararır, fırtına duvarı yaklaşır, kar
  ve sis yoğunlukla koyulaşır; yıldırım oyunun biçim ve zamanlamasıyla, gök gürültüsü uzaklığa göre
  gecikmeli. Hazır paket planındaki Pooka karı ve yıldırımı ile Kenney dumanı yerine kendi kodumuz.
  **Ordu ve Ice-man'in asası bağlandı (2026-11-29, kullanıcı: *"Herşeyi onaylıyorum ve devam et"*;
  5. madde):** `arac/ordu.py`: senaryoda `"ordu"` yüzlerce yaratığı tek satırla kurar (gevşek sıralar,
  bekleme, önden arkaya ilerleme); hanedanda yaratıklar surun dışındaki çimende (85,5–112 blok) durur,
  ağaçları atlar. `arac/asa_ayisigi.py`: Ay Işığı Asası oyundaki çizimin aynısı, filmde sapı dik
  (oyunda çapraz); Ice-man beklerken asayı yanında dik tutar, `asa_kaldir` ile başının üstüne
  kaldırır, `asa_parla` ile küre parlar. Dizilim, tutuş ve parlama Claude'un önerisi; ilk sahne
  önizlemesinde kullanıcıya sunulacak. Asayla dövüş (asa seti) 3.–4. partta.
  **Ordu büyük (kullanıcı, 2026-11-29, 123 yaratıklı önizlemeye bakınca):**
  *"Orduyu azıcık daha büyüt, bayağı büyük yani olsun."* Ordu surun dışındaki
  26 blokluk çimen şeridine sığmıyordu; artık blokların ötesindeki ovada (ufuk
  düzlemi) de duruyor. Deneme: 780 yaratık (100 creeper önde, 400 zombi, 200
  iskelet arkada, 80 örümcek iki yanda); sayı ve dizilim Claude'un önerisi,
  kesin sayı 2. sahne yazılırken.
  **Karlı zemin (kullanıcı, 2026-11-29):** *"karların yağmasına rağmen yerlerin
  hâlâ dümdüz olduğunu fark ettin mi, bunu ayarlamamız lazım."* Fırtına
  sahnelerinde zemin karlı (`arac/kar_ortusu.py`, senaryoda `"kar_ortusu"`):
  taban Java'nın kar kuralı (1 katman). Oyunda karsız kalan üç yer seçenekli
  soruyla soruldu; kullanıcının cevabı *"Yollar, Çatılar"*: filmde merdivenli
  çatılar, alt yarım basamaklar ve toprak yollar da karlı. Fenerlerin 5 blok
  çevresi seçeneklerde vardı, seçilmedi: oyundaki gibi karsız.
  **Okçular ve ölüm — ONAYLANDI (kullanıcı, 2026-11-29: *"Her şeyi
  onaylıyorum"*):** 6. madde (`arac/olum.py`, `arac/yay_film.py`). Sayılar
  oyunun; Claude'un oyunda olmayan üç seçimi raporda ayrıca soruldu ve
  onaylandı: (1) okçunun oku hedefe giden alçak yaydan atılır (oyunda nişan
  elle), (2) sur askerlerinin oku buz okunun biçiminde, oyunun normal ok
  renklerinde, (3) ölümde ses yok (oyundaki ölüm sesi Mojang'ın).
  **Kalkana vuran zombi sendeler, sıçramaz (kullanıcı, 2026-11-30):** *"normal
  oyundayken kalkanla bir zombi sana vurduğu zaman zombi zıplar ya, o mekanik
  olmasın, gerçekçi değil bence; onun yerine sendelesin, bence daha iyi."*
  Filmde oyunun geri itmesi (2,58 blok geri, 1,15 blok havalanarak) kalktı:
  saldıran yerden kesilmeden sendeler. Sendelemenin ölçüleri (ne kadar geri,
  ne kadar sürede, gövde ve kolların açısı) Claude'un önerisi; ilk sahne
  önizlemesinde kullanıcıya sunulacak.
  **Surun önündeki ordu Ice-man'in ordusunun yalnız çeyreği (kullanıcı,
  2026-11-30):** *"surun arkasındaki onca asker sadece çeyreği, daha büyük
  ordusu var; burayı fethedecek bunları getirmiş; eğer ordusunu getirseydi
  mantıksız olurdu; çeyrek ile de bu işi halledebilir diye düşündü."* (Sesli
  yazımda "turun" ve "çehre" geçiyor; "surun" ve "çeyrek" diye okundu.)
  Ice-man'in bütün ordusu daha büyük; hanedanı almaya çeyreğini getirdi,
  çeyreğin yeteceğini düşündü. Görünen orduya dokunmuyor (bayağı büyük kalıyor).
  **Filmde söylenmez, arka plan bilgisi (kullanıcı, 2026-11-30):** *"Arka plan
  bilgisi olarak kalsın."* Ordunun asıl büyüklüğü açık.

- **Kulübeye eklenenler (kullanıcı):** asıl kulübede olmayan **yatak** ve
  **kitaplık** bizim eklememiz — kulübe *"bunlar eklenmiş şekilde"* olacak.
  Barış yatakta uyanır (yatak **kırmızı**), ateş kitabı kitaplıktan. Dokular MCprep paketinde var
  (ölçüldü: `bookshelf`, `*_bed_*`, `lectern_top`, `cauldron_side`,
  `crafting_table_front`, `spruce_planks`, `oak_log`, `flower_pot`,
  `red_mushroom`, `lily_pad`, `vine`). Kulübeyi kuran kod henüz yok; onaydan
  sonra `blender_film.py`'ye blok blok yapı kurucu olarak yazılır.

**Hâlâ açık:** cadı soylarının bölgeleri; başka eşya istenip istenmediği.
(Parça sayısı ve sınırları kapandı: aşağıda, 4 part kesimi.)

**Mojang kısıtı (kullanıcı, 2026-10-10):** kullanıcı "Mojang'a ait hiçbir
şey kullanmama" kararının kendisini kısıtladığını, Mojang'a yazıp izin
istemek istediğini söyledi. Bizim kuralımız kendi koyduğumuz bir temkin
(Mojang dosyaları depoya/pakete girmiyor, Minecraft sesleri yok);
Mojang'ın kullanım yönergeleri videoya ve reklam gelirine genel olarak
izin veriyor görünüyor ama resmî metin o gün okunamadı (minecraft.net
503 verdi).

**KARAR (kullanıcı, 2026-10-10): Mojang'a yazılmıyor; Minecraft Kullanım
Kılavuzu'na uyularak zombi, iskelet, creeper, golem filmde kullanılabilir.**
Kullanıcının kendi araştırması (Google'ın yapay zekâ özeti) ve bizim ikinci
el kaynaklarımız aynı yönde. Her videoda uyulacaklar:
- Açıklamada: *"NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR
  ASSOCIATED WITH MOJANG OR MICROSOFT."* (güncel kılavuzda "OR
  MICROSOFT" ekli olabilir; eklemek zarar vermez). **Part 1 dahil.**
- Başlık "Minecraft" ile başlamaz: "<Ad> - Bir Minecraft Animasyonu".
- Resmî Minecraft logosu kapakta/videoda kullanılmaz.
- Minecraft müziği kullanılmaz (Content ID); bizde zaten CC0 müzik var.
- Videoda yeterince **özgün içerik** olmalı (reklam geliri şartı) — bizim
  filmler kendi hikâyemiz, kendi karakterlerimiz.
- **Ayrı kural, değişmedi:** Mojang dosyaları (doku, ses, model) herkese
  açık depoya ve pakete girmez. Filmde gerekirse yalnız çizim makinesinde
  kullanılır (MCprep'in yaratık iskeletleri resmî kaynaktan kurulumla gelir).
- **Resmî sayfa 2026-10-10'da okundu** → tam liste ve gerekçeler:
  **`REFERANS_MOJANG_KILAVUZ.md`**. Doğrulanan: uyarı metninde "OR
  MICROSOFT" VAR. Yeni çıkan iki madde: başlık kartı oyun içeriğinin
  dışına (ayrı karta) konur; kılavuz "violence / mature content"i
  markaya zararlı sayıyor → kan efekti kararı kullanıcıda.

### Dövüş tarzı (kullanıcı, 2026-10-12)

**Kendi dövüş hareketlerimiz (kullanıcı, 2026-11-04):** *"sadece bu iki mod üzerinden yapmayalım, kendi dövüş şeylerimiz de olsun ... ben Bedrock oynuyorum diye onunla alakalı bir durum da olmayacak, ne alakası var animasyonla bir oyunun Bedrock sürümü."* Epic Fight / WoM yalnız kaynaklardan biri; karakterlerin kendi hamle setleri anahtar karelerle yazılır (film pozları gibi). Filmin hareketleri Bedrock'a bağlı değil: Bedrock biçimi yalnız aynı dosyaların oyun eklentisinde de kullanılmasından. Kalan tek sınır Minecraft görünüşü (tek parça kol; diz filmde var). Hangi setin önce yazılacağı ve hamlelerin kendisi henüz konuşulmadı.
Araştırma notları (2026-11-04, kullanıcı istedi): `REFERANS_DOVUS_KOREOGRAFI.md`, 61 konu (iki tur), kaynaklı; "Bizde" satırları öneri, karar değil.
**Dövüş kimlikleri — karakterlere işlendi (kullanıcı, 2026-11-04: *"bu öğrendiğin şeylerden hepsini
karakterlerimize yedir, entegre et"*).** Araştırmanın 61 dersi karakterlere yazıldı; ayrıntı, kaynaklar ve 61 dersin
çapraz tablosu `DOVUS_KIMLIKLERI.md`'de, film aracındaki karşılığı `arac/dovus_kimlik.py` (aktör `"kimlik"`, olay
`"dovus"`). Bunlar **dövüş kimliğidir, hikâye olayı değil**: sahne, konuşma, bedel ya da ilişki eklemez; kullanıcı birini
değiştirmek isterse değişir.
- **Ortak:** her hamle başlangıç–temas–toparlanma, ağırlık sınıfı, önceden işaret, savrulma, vuruş donması (hafif 1, orta 2,
  ağır 3 kare) ve vurulanın tepkisiyle yazılır; her mekânda bir ana plan, temastan önce kesme yok, son darbeden önce bir
  durgunluk ("ma"), dövüş başına bir-iki ağır çekim; 180° ekseni yalnız bir kez, bilerek.
- **Barış:** önce zorlanan, ateşi bulunca yakın baskı; taban Kuzey Shaolin (uzun duruş, tekme, sıçrayış); bekleme duruşu
  öne eğik, hızlı nefes; tırpanda imza hamlesi içe çekiş. Ateş bedenden çıkar: Kıvılcım avuçtan, Alev Kalkanı göğüsten,
  Kor Yürüyüşü ayaktan. Part 3'teki ilk ateş dağınık, Part 4'teki toplu (acemi → usta); ateş onu yorar (kitabın uyarısı).
  Güçlü vuruşta kısa bağırış. Buzdan çıkış: sessizlik → kalp atışı → içten turuncu çatlak → patlama → sessizlik.
- **Ice-man:** en az hareket eden karakter (nefesi neredeyse yok); alan tutucu, asa = menzil; önce yavaşlatır sonra
  dondurur, her büyük büyüsü işaretli (küre parlar, yerde buz çizgisi); küre ilk sahnede bir kez söner (zayıf noktanın
  önceden ekilmesi); beş mekân onun beş evresi; hiç bağırmaz. Sonunda ağır çekim düşüşün başında, lava değmeden kesme.
- **Pipos:** karşı vurucu; taban Hung Gar kaplan pençesi; alçak, geniş at duruşu, yavaş nefes; bekle → tek kısa geri adım
  ve savuşturma → karşı vuruş → durgunluk → tek bitiriş; sessiz, yalnız nefes; gerekmedikçe yaralamaz. Taslağa işlenenler
  `DOVUS_KAPLAN_SANATI.md` 9. bölümde.
- **Ömer:** ağır komutan; topuz zırh kırıcı, onun bile buz duvarını kıramaması Ice-man'in gücünü ölçer; duvarı kıramadığı
  an askerlerine dönüp onları yönlendirir; topuzu indirirken derin bir ses.
- **Zisa:** koruyucu; büyü alnındaki sembolden çıkar, jest içe çekip dışa yayar; koruma büyüsü görünmez başlar, ok çarpınca
  Barış'ın dış çizgisi onun renginde bir an parlar ve ok seker; Saldırı II Barış'ın vuruşunu bir ağırlık sınıfı yükseltir.
- **Çocukluk arkadaşı:** menzil ve çeviklik; iki tabanca gövdeye yakın, yakın dövüşle iç içe; imza pozu çapraz kollarla iki
  yöne ateş; Pipos'la birbirini tamamlar (birlikte dövüşüp dövüşmeyecekleri kullanıcının kararı).
- **Sur askerleri:** gedikte omuz omuza kalkan duvarı; kalkanla it, kısa vur, yerinde kal; toplu bağırış (altyazı).
- **Ordu:** zombiler aynı adımla yürümez, çekimde tek etkin saldıran; iskeletler moloz tepesinde siluet, okçu çek–dayan;
  creeper'ların tıslaması seyirciye işaret; sur delinmesi: yaklaşma → tıslama → patlama → toz → gedik → dumandan geçen zombi.
- **Satanachia:** 2. bölümde dövüşmez; Barış'ın ateşinde tek karelik kırmızı-siyah iz gibi az ve tekrar eden ipuçları
  (içeriği ve sıklığı kullanıcının kararı).

Kullanıcının sözü: *"2. bölümde bayağı bayağı efekt kullanacağız, yani ortam
direkt kullanılacak, dövüş detaylı; 'ben 5 vurdum o bir vurdu' gibi
olmayacak."*

- **Karşılıklı:** her hamleye bir karşılık var. Taraflar birbirinin **zayıf
  noktasını** düşünüyor, ötekinin **yapacağı hamleyi tahmin etmeye**
  çalışıyor.
- **Kullanıcının saydığı örnekler** (kimin yaptığı söylenmedi):
  - biri **ateş topu** atıyor, öteki **yarım küre bir kalkanın** içinde
    korunmaya çalışıyor;
  - biri **asker gönderiyor**, öteki askerleri durdurmaya çalışıyor.
- **Ortam dövüşün parçası** (1. bölüm Part 2'deki blok fırlatmanın çok daha
  geniş hâli).
- **Açık soru:** hamlelerin kime ait olduğu. Akla yatan eşleşme — Barış
  ateş büyüsünü 4. sahnedeki kitaptan öğreniyor, askerler Ice-man ordusu —
  **kullanıcıya sorulacak, yazılmadı.**
- **Teknik durum (ölçüm, karar değil):** var olan — balistik mermi (yol,
  kavrama, kırılma; `toprak_parcalari`), kıvılcım/kan/toprak parçacıkları,
  ışık flaşı, donma/yavaşlatma, çok aktörlü zaman çizelgesi, kamera
  denetimi. Yazılacak — ışık saçan ateş topu (iz + patlama), yarı saydam
  kalkan kubbesi (çarpınca dalga), kalabalık asker (birden çok aktörün
  çarpışmadan yürümesi), kırılan/devrilen ortam. Efektli dövüş çizimi
  uzatır; hesap limiti asıl darboğaz olduğu için 2. bölümde her parça
  önizlemeyle onaylanıp hemen çizime girmeli (yukarıdaki not).

### Baskın — 2. bölümün dövüşü (kullanıcı, 2026-10-17/18; mikrofonla anlattı)

Yalnız kullanıcının anlattıkları. Mikrofon hatası olabilecek sözler tırnak
içinde, okunuşu yanında; doğrulanmayanlar öyle işaretli.

- **Saat:** öğlen.
- **Açılış:** Barış ile Zisa evde konuşurken dışarıdan sesler geliyor.
  Askerler *"Hey, gelin gelin, saldırı var!"* diye bağırıp saldırının olduğu
  yere koşuyor. İkisi askerlerin koştuğu yere bakıyor: orada büyük bir
  **fırtına** var. Saldırı hanedanın *"hiç kısmından"* giriyor (anlaşılmadı;
  Part 2 planında "doğu kısmı" diye okundu, kullanıcı planı onayladı, 2026-11-24).
- **Sur:** çok sayıda **creeper** suru patlatıyor; ardından **iskeletler ve
  zombiler** giriyor. Zombilerle askerler savaşıyor.
- **Barış çıkıyor:** *"Gideceğim, onlara yardım edeceğim"* diyor. Zisa: bu
  hâlinle yapamazsın, *"yüklerim de yok"* ("güçlerin de yok" diye okundu;
  kullanıcı Part 2 planında onayladı, 2026-11-24), kendini tehlikeye atamazsın. Zisa, Barış'ın güçlerinin
  uyandığını bilmiyor. Barış bir anda **Antitheus'u çıkarıyor** (kullanıcının
  sözü; 2026-11-24'te netleşti: Karanlık Tırpan 2.0 **"Hilal Ay"**, aşağıda),
  **camı kırıp aşağı atlıyor**,
  koşmaya başlıyor.
- **Zisa'nın koruma büyüsü:** Zisa Barış'a koruma büyüsü yapıyor. Barış bunu
  iskeletlerin okları çarpıp işlemeden **geri sekince** fark ediyor.
- **Ömer:** elinde bir **topuzla** geliyor. Ice-man bir **buz duvarı**
  oluşturuyor; Ömer topuzla vuruyor, duvarı **kıramıyor**. Sonra hanedana
  daha fazla zarar veremesinler diye hanedana ilerleyen **orduyla
  savaşıyor**. **Topuz kendi modelimiz** olacak (kullanıcı, 2026-10-18).
  Blender'da, MCprep'te ve toplulukta açık lisanslı, Minecraft tarzında
  hazır bir topuz bulunamadı. Biçimi **Osmanlı topuzu** (Claude önerdi,
  kullanıcı onayladı: *"Bunuda onaylıyorum"*): dilimli küre baş, altın
  bilezik, kırmızı deri kabza, 17 px. Oyunda da eşya, adı **"Osmanlı
  Topuzu"** (`pa:osmanli_topuzu`); **elin sapta kayması kapalı**
  (kullanıcı, 2026-10-18: *"Tamamdır onaylıyorum"*). Dövüş seti **Epic
  Fight'ın balta seti**, hızı **demir baltanınki (0,9)** (kullanıcı,
  2026-10-19, seçenekli soruda ikisi de). Önce demir asa onaylanmış, sonra
  uzun kılıç seçilmişti; ölçümde ikisi de topuza uymadı: asa beş vuruşun
  üçünde sapın arka ucuyla vuruyor, uzun kılıçta topuz beş vuruşun beşinde
  bedene giriyor (havada vuruşta kafanın içinden). Epic Fight Minecraft'ın
  kendi topuzunu da balta sayıyor. Set baltadan türetilmiş `topuz` seti
  (`arac/wom_cevir.py` `TURETILMIS`): iki seri vuruş, koşu ve hava vuruşu;
  bekleme duruşu Epic Fight'ın normal duruşu. Eşyanın oyundaki değerleri
  (hasar 7, dayanıklılık 500, nadirlik RARE) yalnız eşya dosyasının istediği
  yer tutucular; film onları okumuyor ve kullanıcı oyunda denemeyecek
  (2026-10-19: *"oyunda denemeyeceğim ki"*).
- **Donma:** Zisa, Ice-man'in **zayıf noktasını** anlıyor (asadaki küre;
  aşağıda, dövüşün yapısında). Ama Ice-man Barış'ı buz güçleriyle **donduruyor**: *"Bu kadar
  kolaysın."* Ordusuna: *"O kızı da getirin, ordumuzun büyücüsü olabilir."*
- **Ateş:** Barış buzun içinde bağırıyor, **gözleri parlıyor**. Cadının
  evinde öğrendiği ateş büyülerinin **temel mantığını** kavradığı için artık
  ateşe yönelik büyüler yapabiliyor.
- **Mekan değişimi:** dövüş tek mekanda kalmıyor; güçlü bir darbe rakibi
  itince mekan değişiyor.
- **Son:** son mekanda biraz **jeot** (geode) biçimli bir **lav çukuru** var
  (kullanıcının sözü *"lavuk çukuru"*). Barış Ice-man'i lav çukuruna
  düşürüyor (*"teklifi"*, "tekmeyle" diye okundu, doğrulanmadı) ve **Ice-man
  ölüyor**.
- **Ordu:** **büyük** olacak (kullanıcı: *"bayağı büyük bir ordu yap"*).
  Patronları ölünce etrafa **dağılıyor** (*"tek onları o yöne eğitim"*,
  "yönetecek kimse kalmadığı için" diye okundu, doğrulanmadı).
- **Dövüşün yapısı: beş mekan, yedi düşünme anı.** Claude önerdi, kullanıcı
  onayladı (2026-10-18: *"yok onayladım"*). Zayıf nokta ve lav çukurunun
  yeri önerinin içinde geçtiği gibi yazıldı.
  1. **Sur gediği (kuşatma):** hanedan öğle güneşinde; doğudan gelen fırtına
     göğün yarısını karartıyor, ovada büyük ordu bekliyor.
     *Düşünme 1 (Ice-man):* okçular creeper'ları sura varmadan vuruyor;
     Ice-man fırtınayı koyulaştırıp creeper'ları karın içinde saklıyor ve sur
     patlıyor. Gedikte ağır zırhlı sur askerleri duvar gibi duruyor, zombiler
     geçemiyor; Ice-man iskeletleri molozun üstüne çıkarıp askerlerin
     üstünden ok yağdırıyor.
  2. **Sokaklar:** Barış pencereden inip gediğe koşuyor; dar sokakta ilk
     zombilerle zorlanıyor. *Düşünme 2 (Barış):* oklar çarpıp sekince
     kalkanı fark ediyor ve okların arasından yürüyüp iskeletlerin üstüne
     gidiyor. Ardından Saldırı II: vuruşları ağırlaşıyor, zombiler çitlere
     ve duvarlara savruluyor (dövüşün ilk yükselmesi).
  3. **Meydan (dip noktası):** Ice-man kendisi geliyor. *Düşünme 3
     (Ice-man):* Barış ışınlanıyor, kar belireceği yerde girdap yapıyor;
     Ice-man bunu okuyup Barış'ı belirdiği anda donduruyor: *"Bu kadar
     kolaysın."* *Düşünme 4 (Zisa):* zayıf noktayı o an görüyor: **asadaki
     küre her büyük büyüden sonra bir an sönüyor.** *"O kızı da getirin"*;
     askerler Zisa'ya yürüyor. Barış buzun içinde bağırıyor, gözleri
     parlıyor, buz içeriden turuncu ışıkla çatlıyor. *1. mekan değişimi:*
     Barış'ın ilk ateşli darbesi Ice-man'i bir evin duvarından geçirip
     merdivenlerin dibine fırlatıyor.
  4. **Ana yapıya çıkan merdivenler:** *Düşünme 5 (Barış):* Ice-man
     merdivenleri buzla kaplıyor, Barış kayıyor; Kor Yürüyüşü ile ayağının
     altını ısıtıyor ve buz onu tutamıyor. Kıvılcım'a karşı yarım küre buz
     kalkanı geliyor; kalkan yerden büyüyor, ısıtılmış zeminde büyüyemiyor.
     *Düşünme 6 (Ice-man):* ateşin Barış'ı yorduğunu görüyor (*"Ateş, onu
     çağıranın canından yer"*) ve merdivene asker dalgaları yolluyor;
     aşağıda sur askerleri ve Zisa dalgaları durduruyor. *2. mekan
     değişimi:* Ice-man yerden bir buz sütunu çıkarıyor, kaya kırılıyor,
     ikisi **ortadaki tepenin içindeki** boşluğa düşüyor.
  5. **Jeot biçimli lav çukuru (final, tepenin içinde):** kristal duvarlar,
     ortada lav, mağarayı lavın turuncu ışığı aydınlatıyor; sıcakta Ice-man
     zayıflıyor. Üstünde dövüşebileceği bir zemin için lavın yüzünü
     donduruyor; Minecraft'taki gibi su lavla buluşunca kabuk bağlıyor, buhar
     çıkıyor. Bu dev büyüden sonra küre sönüyor. *Düşünme 7 (Barış, hamleyi
     tahmin):* Barış tam bunu bekliyordu; kabuğu Kor Yürüyüşü ile ısıtıp
     çatlatıyor ve Ice-man'i lav çukuruna düşürüyor. Ağır çekim yalnız bu
     anda. Ordu patronunu kaybedince dağılıyor.
  - Ömer'in buz duvarı **meydanda** (3. mekan): Claude önerdi, kullanıcı
    onayladı (2026-10-19, *"tamam"*).
- **Kapanan sorular (kullanıcı, 2026-10-19):**
  - Seslendirme: askerlerin bağırışları **yalnız altyazı** (*"altyazı
    olsun"*). Kullanıcı daha önce *"sesleri sen yaparsın veya ElevenLabs ile
    yaparız"* demişti; altyazı seçildi.
  - Saldırı II'nin rengi: **mor**, Zisa'nın büyü rengi (Zisa bölümünde).
- **Pipos ve Mikami baskında (kullanıcı, 2026-11-22; mikrofonla yazdı):**
  *"Pipos karakterimiz hem oradaki köylüleri ve insanları kurtarıyor hem de
  buz iskeletlerinden gelen oklar onlara geri savuşturuyor o şekilde mikami
  ise orduya haber ediyor çünkü oradaki insanların ol diye koşacak vakti yok
  hem ok yağmuruna hem de zombiler saldırıyor mikami ise baskın olduğunu
  söylüyor komutan Ömer'e"*.
  - Pipos köylüleri ve insanları kurtarıyor; buz iskeletlerinin oklarını
    **onlara geri savuşturuyor**. Bu, Kaplan sanatının savunmayı öne alan
    üslubuna uyuyor (`DOVUS_KAPLAN_SANATI.md`, onay bekliyor).
  - Mikami orduya haber veriyor; baskın olduğunu **Komutan Ömer'e** o
    söylüyor. Gerekçe: oradakilerin hem ok yağmuru hem zombiler yüzünden
    koşacak vakti yok. ("ol diye koşacak" kısmı "haber vermeye koşacak" diye
    okundu, doğrulanmadı.)
  - İskeletler **buz iskeleti** (kullanıcının sözü).
  - Yeri: **Part 2**, sur gediğinden sonra (5. ve 6. sahne; kullanıcı Part 2
    planını onayladı, 2026-11-24).
- **PART 2 ONAYLANDI (kullanıcı, 2026-11-24):** seçenekli soruda *"Onaylıyorum"*,
  ardından *"Onayı veriyorum"*. Öğle, hedef 60–65 sn (sınır 73,7). Sahneler ve
  replikler (Claude yazdı, kullanıcı onayladı):
  1. Zisa'nın evi. Zisa: *"Herkes seni merak etti. Neredeydin?"* Barış:
     *"Anlatması uzun."* Dışarıdan sesler; askerler koşuyor: *"Hey, gelin gelin,
     saldırı var!"*
  2. Pencereden: doğudan gelen fırtına göğün yarısını karartmış; ovada Ice-man ve
     büyük ordu (zombi, iskelet, creeper, örümcek).
  3. Doğu suru: okçular creeper'ları vuruyor; Ice-man fırtınayı koyulaştırıyor,
     karın içinde saklanan creeper'lar sura varıyor: tıslama, patlama, gedik.
  4. Gedik: kalkanlı sur askerleri duvar gibi duruyor, zombiler geçemiyor;
     iskeletler molozun üstünden ok yağdırıyor.
  5. Pipos köylüleri kurtarıyor (*"Evlere girin!"*), buz oklarını iskeletlere
     geri savuşturuyor.
  6. Mikami kaleye koşuyor: *"Komutanım! Doğu surunda gedik açıldı, baskın
     var!"* Ömer topuzunu alıyor.
  7. Zisa'nın evi. Barış: *"Gideceğim, onlara yardım edeceğim."* Zisa: *"Bu
     hâlinle yapamazsın. Güçlerin de yok, kendini tehlikeye atma."* Barış
     silahını çıkarıyor, camı kırıp aşağı atlıyor.
  8. Zisa'nın alnındaki sembol parlıyor (koruma büyüsü, görünmez başlıyor);
     Barış koşarak sokağa giriyor. Son.
  - Zisa Thomas ağzıyla konuşamıyor (gözleri skinin 6. satırında), **dokuyla
    çizilen ağızla** konuşuyor.
  - Ice-man'in **insan askerleri** skinleri gelene kadar bu partta **yok**.
  - **Pozlama (kullanıcı, 2026-12-05, seçenekli soru):** fırtınalı dış
    çekimler **poz −0,5**. Aşırı parlaklığın sebebi göğün güneş diskiydi; fırtınada
    kapatıldı (FILM_YETENEK_HARITASI.md "Part 2 önizlemesi").
- **Barış'ın silahı: Karanlık Tırpan 2.0 "Hilal Ay" (kullanıcı):** 2026-11-21
  görünüş yenilensin, kapsam *"yalnız filmde"*; üç taslak (Hilal Ay, Ruh Ateşi,
  Gölge ve Kemik); 2026-11-22 *"Hilal Ay olsun"* (2. bölüm Part 1'in kapağı
  bununla, "yere saplanmış" duruşla çizildi); 2026-11-24 Part 2'de bu çıkıyor ve
  *"Hilal ay depoya alabilirsin"*. Üreteç `arac/tirpan_hilal.py` (kilit
  `test/tirpan_hilal.mjs`): onaylanan taslağın 220 küpünü aynı ölçü, renk ve
  ışımayla veriyor; pivotu ve sapı oyundaki tırpanla aynı. Oyundaki Karanlık
  Tırpan değişmiyor. Film aracına bağlandı (2026-11-24): `"silah": "karanlik_tirpan_hilal"`,
  ışıması piksel piksel.

### 4 part kesimi ve hazır paketler (Claude'un kararı, 2026-10-19)

Kullanıcı ikisini de Claude'a bıraktı. Paketler için: *"Bunu sen karar
vereceksin, en uygununu seçmeye çalış"*. Partlar için: *"2. bölümü 4 parta
bölmek tamam, onu da böyle yapalım"*. Hikâyeye yeni olay eklenmedi;
yukarıdaki sahneler bölündü ve onları çizecek hazır parçalar seçildi.
Süreler tahmin: her part senaryosu yazılırken ölçülür (tavan 73,7 sn,
hedef ~57,5).

**Kesim:** her part bir dönüş noktasında biter.

| part | sahneler | biter | süre |
|---|---|---|---|
| **1 — Uyanış** | Barış baygın · el lambalı cadı (POV) · Satanachia geçitten girer · kulübede uyanış · ateş kitabı · ağrıların geçmesi · kulübeden çıkış, üşüme · Ömer'in odası, buz dalgası haberi · Barış Zisa'nın evinde | evde, baskından hemen önce | ~57 sn |
| **2 — Baskın** | evde konuşma, sesler, *"saldırı var!"*, fırtına · 1. mekan sur gediği (Düşünme 1) · Barış'ın çıkışı: Antitheus, cam, atlayış · Zisa'nın koruma büyüsü | Barış koşarak sokağa girerken | ~57 sn |
| **3 — Dip noktası** | 2. mekan sokaklar (Düşünme 2, Saldırı II) · Ömer ve buz duvarı · 3. mekan meydan (Düşünme 3–4): donma, *"Bu kadar kolaysın"*, zayıf nokta, *"O kızı da getirin"*, buzun çatlaması | 1. mekan değişimi: ateşli darbe Ice-man'i duvardan geçirir | ~57 sn |
| **4 — Final** | 4. mekan merdivenler (Düşünme 5–6) · 2. mekan değişimi, tepenin içine düşüş · 5. mekan jeot lav çukuru (Düşünme 7), ağır çekim, Ice-man'in ölümü · ordunun dağılması · *"Bir hafta sonra"* (yazı) · mavi küre eğitimi, Pipos + Mikami (kullanıcı, 2026-11-08) | eğitim sahnesi (ayrıntı sonra) | ~57 sn + eğitim (ölçülecek) |

- Ömer'in buz duvarı Part 3'te, meydanda (Claude önerdi, kullanıcı
  onayladı, 2026-10-19).
- Çizim: part başına ~390 makine-saati (1. bölümün ortalaması). Efektli
  sahnelerde ölçülmedi; her çekimin ilk önizleme karesi ölçer.
- Sıra: Part 1 en az efekti istiyor. Önizlemesi onaylanınca çizime girer;
  o çizilirken Part 2'nin kurucuları (hanedan, ordu) yazılır.
- Her partın film aracında yazılacakları (bugün yok, `FILM_YETENEK_HARITASI.md`):
  1 — bataklık kulübesi, ışıklı harita odası, kitap ve el lambası, POV
  bulanıklığı, görüntü titremesi, Satanachia küresi;
  2 — hanedan (sur, köy evleri, tepe, merdiven), fırtına, ordu, ok, cam kırılması,
  pencereden atlayış, Zisa'nın büyü işareti (perçem telleri, alın sembolü); 3 — Saldırı II, buz duvarı, kar girdabı, donma kabı, duvar
  delinmesi; 4 — buz kaplı merdiven, Kor Yürüyüşü, Kıvılcım, yarım küre buz
  kalkanı, buz sütunu, jeot ve lav, lavın donması.

**Ağız ve boynuz sistemi — ilk karar 2. bölüm Part 2'den itibarendi (kullanıcı, 2026-11-02; ağız 2026-11-07'de Part 1'e de alındı):**
kullanıcı iki yöntem getirdi ve *"bu yöntemleri ekleyelim, bütün araçları bul,
yapmaya başla; 2. bölümün Part 2'sinde bu sisteme geçelim"* dedi.
- **Ağız:** dokuyla yapılan ağız; ağız şekilleri bir resimde yan yana (kapalı,
  az açık, tam açık, "O", gülümseme, dişli sırıtma), yüzün hemen önünde bir
  düzlem, kafa kemiğine bağlı; ifade kareye göre anında değişir (kayarak değil);
  dudak senkronu kaba: M/B/P kapalı, A geniş, O yuvarlak, E/İ dişli; 2-3 karede
  bir değişim yeter.
- **Boynuz:** küplerden kademeli şekil; **şeytan boynuzu** (kısa, yukarı ve
  hafif öne/dışa kıvrık, sivrilen) ya da **keçi boynuzu** (geriye ve aşağı,
  kulağın çevresinden dolanan); simetrik ikinci boynuz; koyu kırmızı ya da
  siyah; kafa kemiğine bağlı.
- **Thomas Rig Legacy'nin ağzı** (kullanıcı, 2026-11-02: *"Thomas Rig Legacy.
  Kullan, onda ağız da"*): Thomas kafasının kullanıldığı planlarda iskeletin
  kendi 3B ağzı konuşur (dişler, dil); öbür planlarda doku ağzı. Ölçüm:
  `REFERANS_THOMAS_RIG.md` "Ağız".
- **Part 1 de ağızlı (kullanıcı, 2026-11-07):** *"ağız modellerini herkese ekle,
  Part 1'de de olsun, herkes altyazıyla senkron"*; seçim: 2. bölümün tamamı,
  Part 1 dahil; **1. bölüm değil** (yeniden çizilmez). Part 1'in altı
  senaryosunda `"agiz": true`; konuşma yalnız savaş odasında (askerin raporu,
  Ömer'in "Tamam."ı), öbür sahnelerde ağız dinlenmede (skinin kendi yüzü).
  Ölçüldü: Pipos'un altın maskesi (şapka katmanı) ağız bölgesinin 12
  pikselinin 10'unu kaplıyor; konuşursa ağzı görünmez (Part 2'de karar).
- **Ağız Thomas Rig Legacy'nin 3B ağzıyla (kullanıcı, 2026-11-07):**
  *"Thomas Rig Legacy vardı ya, onunla yapacaksın bu işi."* Konuşma
  çekimleri `goz: "thomas"` planı; konuşanın Thomas kafası var (dişler,
  dil, altyazıdan dudak senkronu). Göz rengi uydurulmadı, skinin kendi göz
  pikselinden (Ömer `#291500`, asker `#fd0301`; ışıma yok). Doku ağzı
  konuşmuyor. Önizlemede görülen: Thomas gözü askerin kırmızı nokta
  gözlerini beyaz göz + kırmızı halkaya çeviriyor; Ömer'in gözü skinine
  yakın. Askerin bu görünüşü kullanıcıya soruldu; **kullanıcı (2026-11-07):
  *"asker kalsın"*** — beyaz göz + kırmızı iris bu hâliyle kalıyor.
  Kullanıcı Ömer'de dört göz buldu (Thomas gözleri 4. satırda, Ömer'in
  gözleri 5. satırda); Thomas gözleri skinin kendi göz satırına indirildi.
  Kalan ince çizgi için Thomas kafasının skin kopyasında boyalı gözler
  tenle siliniyor (skin dosyası değişmiyor).
- **Çizilen karelerin incelemesinden iki karar (kullanıcı, 2026-11-08):**
  - Ruh sahnesinin kararan son karesi (284): *"önerimi kabul ediyorum"* —
    birleştirmede 284'ün yerine 283 konur, yeniden çizim yok.
  - Kulübedeki kitap sahnesi (kitap başın üstünde belirip kayboluyor):
    *"olduğu gibi bırak, limitleri daha fazla harcamayalım"* — düzeltilmiyor,
    yeniden çizilmiyor.
- **Beğen / abone animasyonu her videoda 3 kez (kullanıcı, 2026-11-08):**
  *"izliyorlar ama abone olmuyorlar, like atmıyorlar"* diye istendi; ikinci
  turdan sonra *"iyi olmuş, bundan sonraki her videoda bunu ekleyelim, 3 tane
  olsun, farklı yerlerde."* `film_birlestir.py` bunu kendiliğinden yapar:
  videonun %15, %50 ve %85'ine ortalanmış üç an (başlık kartından sonra,
  siyah sondan önce, üst üste binmeden). Yerleri elle `--cagri 12,40,70`
  ile değişir; `--cagri yok` yalnız denemeler için. Animasyon:
  `arac/cagri_animasyon.py` (FILM_YETENEK_HARITASI.md "Yazı ve ses").
- Açık (sorulacak): boynuz kimde ve hangi tür; hangi karakterler ağızla konuşur;
  seslendirme kaydı olacak mı (dudak senkronu ses kaydından mı, altyazı
  metninden mi).

**Part 1 kararları (kullanıcı, 2026-11-01):**
- **Cadının skini:** kullanıcının gönderdiği skin (*"cadı skin'i bu olsun"*):
  `kaynak_doku/film_aktor/cadi.png`, 64×64 RGBA, geniş kol, md5
  `20430b0b19c70ec8ab7caf9b1ab8a72d`. Mor saç, kırmızı göz, lacivert elbise,
  sarı-kahve çizgili kollar, arkada kahverengi pelerin. Yalnız film; aktör
  listesine girmedi (Pipos'la aynı sebep). **Kullanıcının kendi yaptığı skin**
  (2026-11-02: *"cadı'yı ben yaptım"*).
- **Kapıyı tıklatıp Ömer'e haberi getiren:** gri sur askeri
  (`kaynak_doku/aktor/sur_askeri_gri.png`; kullanıcı: *"gri olsun"*).
- **Günün saatleri** (Claude önerdi, kullanıcı: *"tamam"*): cadının gelişi ve
  Satanachia **gece** (1. bölüm ay ışığında bitiyor) → kulübede uyanış
  **sabah** → Ömer'in odası ve Zisa'nın evi **öğleye yakın** (baskın öğle
  güneşinde).
- **Geçit:** Minecraft'taki gibi **obsidyen çerçeveli mor geçit**. Yeri: ilk
  önizlemede kulübenin 15 blok batısındaydı; kullanıcı *"birazcık daha uzak
  olsun ama birazcık"* dedi, 20 bloğa alındı (`arac/kulube.py` `GECIT`).
- **Cadı geçidi açarken görünür,** Barış'ın gözünden DEĞİL: normal kamerayla,
  kendi skiniyle (kullanıcı: *"cadı görünecek ama Barış'ın gözünden değil,
  cadının skini olsun"*). Barış'ın gözünden yalnız el lambalı geliş (2. sahne).
- **Kulübeden iniş:** Barış verandadan **atlar** (kullanıcı: *"atlasın"*);
  merdiven eklenmedi. Film aracına zıplama/düşme yazılacak.
- **Savaş odası kalenin içinde** (kullanıcı: *"evet"*).
- **Skin aynası aynı kalıyor** (kullanıcı, 2026-11-02: *"aynı kalsın"*): film aracı
  skinleri yatay aynalı çizmeye devam ediyor, 1. bölümle aynı görünüş. Barış'ın
  kollarındaki desen filmde oyundakinin ters tarafında görünür; bilinerek seçildi.
- **Barış'ın yaraları iyileşiyor** (kullanıcı, 2026-11-02): *"Barış skin'ini düzenleyelim,
  çünkü yaraları iyileştiği için yaraları uygun şekilde dolduracağız"*; referans olarak
  iyileşmiş hâlin dört ekran görüntüsünü verdi. Skin: `kaynak_doku/film_aktor/baris_iyilesmis.png`
  (md5 `2725b595cd0ddae055a6232214b31261`): kan, yara ve sargılar yok; iki göz açık mavi,
  üstlerinde camgöbeği kaş; göğüste camgöbeği X ve elmas; sağ kolun önünde ve dışında, sol
  kolun önünde ve arkasında camgöbeği çizgiler. Yaralı skin (`uzak_akraba.png`) 1. bölümün;
  iyileşmiş skin **kulübede uyandığı andan itibaren** (kullanıcı, 2026-11-02: *"direk
  uyandığında öyle olsun"*). Baygın yattığı orman ve cadının gelişi yaralı skinle.
  **Genel kural (kullanıcı, 2026-11-02):** *"Barış yara aldığı zamanlarda, yani dövüşlerde
  falan, yaralı hâlini göreceğiz; dövüş olmadığı yerlerde iyileşmiş hâliyle göreceğiz."*
  Dövüşte ve yaralandığı anlarda `uzak_akraba.png`, dövüş dışında `baris_iyilesmis.png`.
- **Part 1'e iç ses ve anlatım — ONAYLANDI (kullanıcı, 2026-11-22).** Kullanıcı
  çizilmiş Part 1'i izledi: *"daha konuşma ekle"* (74 sn'de yalnız iki satır vardı:
  askerin raporu, Ömer'in "Tamam."ı). Seçimi **iç ses / anlatım** (yeniden çizim
  yok); satırları Claude taslak yazdı, kullanıcı **14 satırın hepsini onayladı**
  (*"Hepsini onaylıyorum"*). Kayıt: `film/yazi_ekleri/bolum2_p1.json`; birleştirmede
  altyazıya eklenir, kareler değişmez. Biçim: iç ses gri ve parantezli, anlatıcı gri,
  Pipos beyaz ve adıyla. **1. bölümdeki "Barış hiç konuşmuyor" ilkesi 2. bölümde
  değişti:** Barış'ın iç sesi var (sesli konuşması değil).
  - Orman: *(Kazandım... değil mi?)* · *(Işık... Biri geliyor.)* · *(Kimsin...?)*
  - Ruh (anlatıcı): *Cadı onu kulübesine bıraktı, sonra Nether'a geçti.* · *Ama
    geçitten yalnız cadı geçmedi.* · *Nether'ın en acımasız ruhu bir beden buldu.*
    (Satanachia'nın adı söylenmiyor; Barış onu 3. bölümde öğrenir.)
  - Kulübe: *(Ormanda bayılmıştım. Bu yatağa kendim gelmedim.)* · *(Ateş
    büyüleri... Bir cadının evindeyim galiba.)* · *(Acımıyor. Hiçbir yerim
    acımıyor.)* · *(Bataklığa kar mı yağıyor?)* (ağrıların neden geçtiği
    söylenmiyor — henüz belirlenmedi).
  - Giriş, Pipos (altın maske ağzı örttüğü için ağız oynamadan konuşabiliyor):
    *Hâlâ görünmüyor.* · *Bir şey olsaydı... duyardık, değil mi?* · *Barış!* ·
    *Geç kaldın, evlat.*
  - Savaş odası ve Zisa'nın evi olduğu gibi. Mikami ve Zisa'nın yüzü
    göründüğü için onlara yazı eki satırı verilmedi (ağızları oynamazdı).
  - Part 2'den itibaren konuşma senaryolara baştan yazılır (ağızlı).
- **Part 1 bilinen görsel kusurlarıyla yayınlanır (kullanıcı, 2026-11-22: *"Olduğu
  gibi kalsın"*).** Yeniden çizim de 2D onarım da istenmedi; kusurların listesi
  `FILM_YETENEK_HARITASI.md` "Bütün Part 1'in incelemesi".
- **Beğen / abone anında film durur (kullanıcı, 2026-11-22):** *"abone ol beğen
  geldiği an animasyon dursun, sonlandıktan sonra başlasın"*. Her videoda; film
  son karede 6 sn donar, sonra kaldığı yerden sürer.
- **Part 1'in sonu:** Barış Zisa'nın evinin **içinde** (kullanıcı: *"ev içi"*).
- **Pipos ve çocukluk arkadaşı hanedanın girişinde bekliyor** (kullanıcı, 2026-11-03: *"en son eklediğimiz iki karakter ... hanedanın girişinde beklesinler ve akıl hocam Pipos endişeli görünecek"*; endişenin tarifi: *"biri bir yerdeyken onun arkasından endişelenen kişi genelde yerinde duramaz ve hep kötü bir senaryo düşünür"*). Sahne `film/bolum2_p1_4b_giris.json` (12,1 sn), Part 1'in toplamı 73,4 sn yazılı, çizilen 2209 kare = 73,63 sn (sınır 73,7). **ONAYLANDI (kullanıcı, 2026-11-07: *"giriş sahnesini de onaylıyorum"*; Barış'ın gelişi dahil son hâli).** Claude'un önerisiydi: sahnenin yeri savaş odasından sonra, Zisa'nın evinden önce; öğleye yakın, surun büyük güney kapısının önü. Pipos kapının önünde volta atıyor, uçlarda durup yola uzun uzun bakıyor, ellerini ovuşturuyor, yola doğru birkaç adım atıp duruyor, sonunda kapıya dönüp yere bakıyor. Arkadaş kulenin dibinde elleri arkada sakin bekliyor, başıyla Pipos'u izliyor (zıtlık). Konuşma yok (metin uydurulmadı). Arkadaşın elinde silah yok: kullanıcı ilk denemede kavuşmuş kolları silah sandı, poz değişti.
  - **Barış'ın gelişi görünür** (kullanıcı, 2026-11-03: *"Barış'ın geldiği görülsün ... o sahneden sonra yani kaygılı sahneden sonra Barış'ı direkt Zisa evinde görüyoruz"*). Bekleyiş biraz kısaldı; yola bakan çekimde Barış (iyileşmiş skin) uzaktan yürüyerek gelir, Pipos onu görüp ona doğru koşar adım gider, arkadaş ellerini çözüp arkadan gelir; son çekim Barış'ın omzunun arkasından, Pipos'la yüz yüze, arkada kapı. Sonra Zisa'nın evi. Karşılaşmada konuşma ya da sarılma yok (Claude'un sade önerisi; kullanıcı isterse eklenir).

**Hazır paketler — hangi sahnede ne.** Aşağıda adı geçen her Pooka efekti
ve MCprep TNT'si Cycles'ta tek başına çizildi (`REFERANS_HAZIR_PAKETLER.md`,
"Cycles denemesi"); **Kenney resimleri ve MCprep yaratıkları henüz
çizilmedi**. İlke: önce film aracında zaten olan (kıvılcım: vuruşta sarı,
savunmada mavi; mor ışınlanma flaşı; uçan ve kırılan blok; temas sesleri),
sonra Minecraft tarzı olan (Pooka, MCprep); Kenney yalnız ikisinde de
karşılığı olmayan için.

- **Part 1:** Satanachia'nın geçidi → Pooka **Nether geçidi parçacıkları**
  (mor, Minecraft'taki gibi); ruhun siyah bulutlu küresi → bizim küre +
  Kenney **siyah duman**; kulübeden çıkıştaki üşüme → çok seyrek Pooka **kar**
  (doğudan gelen soğuk); Ömer'in ışıklı odası → Pooka **ışık huzmesi**
  (pembe varsayılanı beyaz-sarıya çekilir) ve **alev** + meşale dumanı.
- **Part 2:** fırtına → yoğun Pooka **kar**, Kenney **beyaz duman** (fırtına
  duvarı), bulutta ara ara Pooka **yıldırım**; sur patlaması → Pooka
  **patlama** (creeper başına bir) + Kenney siyah duman + filmdeki **uçan
  blok** (moloz); Zisa'nın koruma büyüsü → Zisa'nın **alın sembolü** parlar
  (kullanıcının kararı, Zisa bölümünde) ve Barış'ın çevresinde Pooka **iksir
  parçacığı** (Minecraft'taki etki gibi); seken oklara filmdeki mavi
  **savunma kıvılcımı**.
- **Part 3:** Saldırı II → Pooka iksir parçacığı (mor, Zisa'nın büyü rengi) + ağır
  vuruşta Pooka **kritik vuruş** parçacığı + Kenney **savurma izi** (Minecraft'ın
  süpürme vuruşu gibi); zombiler çite ve duvara çarparken qubodup **darbe
  sesi**; Ömer'in topuzu buz duvarına → filmdeki mavi savunma kıvılcımı ve
  **metal temas** sesi (duvar kırılmıyor, kritik vuruş parçacığı bu yüzden
  yok); Ice-man'in her büyük büyüsü → asadaki küreden Pooka **şok halkası**
  (camgöbeği), ardından küre söner (Zisa'nın gördüğü zayıf noktayı izleyici
  de görür); ışınlanma → var olan mor flaş +
  Pooka Nether geçidi parçacıkları; kar girdabı → Pooka kar taneleri bizim
  spiralimizle + Kenney **girdap** (Pooka'nın hazır kasırgası 45 m'lik bir
  sütun; buradaki girdap ışınlanma noktasında küçük bir ipucu); buzun
  turuncu çatlaması → Kenney **alev** + filmdeki sarı kıvılcım; duvardan geçiş
  → MCprep **TNT patlaması** (koyu moloz) + Pooka **duman** + filmdeki
  **kırılan blok** (evin duvarı).
- **Part 4:** Kor Yürüyüşü → Kenney **yanık izi** ve küçük alev + eriyen buzdan
  Pooka meşale dumanı; Kıvılcım → Kenney **ateş izi**, çarpınca filmdeki sarı
  kıvılcım; buz sütunu ve lavın donması → Pooka şok halkası; lav çukurunun
  havası → Pooka **kül** (Nether'in bazalt deltalarındaki gibi); lav donunca
  buhar → Pooka **duman** + Kenney beyaz duman; Ice-man'in düşüşü → Kenney
  alev + filmdeki sarı kıvılcım; aşağıda dalgaları durduran Zisa → alın
  sembolü ve iksir parçacığı (Part 2'deki gibi).
- **Ordu:** MCprep rig'leri — iskeletler **Stray** (Minecraft'ın buz iskeleti),
  zombiler, creeper'lar, golemler (demir golem); buzlaşmış görünüm bizim
  malzememiz. Zombi yürüyüşü Quaternius **Zombie_Walk_Fwd_Loop**. Mojang
  modelleri yalnız çizim makinesinde (kullanım kılavuzu kararı).
- **Hareket (Quaternius, aktarma henüz denenmedi):** Zisa'nın ve Barış'ın büyü
  atışı **Spell_Simple_***, pencereden atlayış **Jump_***, Ice-man'in duvardan
  fırlatılışı **Hit_Knockback**, tepenin içine düştükten sonra kalkış
  **LayToIdle**.
- **Kullanılmayanlar:** JangaFX VDB'leri (gerçekçi hacim, Minecraft tarzına
  uymuyor, Cycles CPU'da pahalı); Pooka'nın kasırgası (yazarın `Unused`
  koleksiyonunda, 45 m'lik sütun: girdap için ölçeği yanlış); sculk ruhu
  simülasyonu (çiziliyor ama camgöbeği; Satanachia'nın ruhu kullanıcının
  tarifiyle siyah bulutlu küre); çağırma çemberi (şeklini bir stok resimden
  okuyor, o resim temiz kopyadan çıkarıldığı için boş).

### Mavi küre eğitimi — 2. bölüm Part 4 sonu, "Bir hafta sonra" (kullanıcı, 2026-11-08; ayrıntılar sonra)

Kullanıcının sözü: *"genel referans olarak bir tane anime geldi aklıma …
Barış karakterimize bunu Part 2'de akıl hocası öğretsin, elinde mavi bir
küre … nasıl yapıldığını görselli bir şekilde göstereceğiz … insan
anatomisi var ya, görsellerle gösteriyorlar, onun Minecraft'taki hâli …
arkada akıl hocası anlatacak, o sırada Minecraft anatomisi gelecek: şu
damarından şunu uygulaman gerekiyor, bunu şahman gerekiyor, hissetmen
gerekiyor … detaylandırırız daha sonra."*

- **YERİ DEĞİŞTİ (kullanıcı, 2026-11-08, aynı gün):** eğitim Part 2'de değil,
  **Part 4'te Ice-man'le final dövüşünden sonra**. Ekranda yazıyla
  *"Bir hafta sonra"*; ardından Pipos ve **Mikami** birlikte anlatır
  (*"Mikami ile anlatacaklar, çünkü o da kraliyet büyücüsü"*). Part 4'ün
  tahmini süresi ~57 sn ve tavan 73,7 sn: sahne eklenince ölçülür; sığmazsa
  kullanıcıya sorulur (bölümün toplamı 3:50 kararı).
- **Kayıtlı olan:** Pipos (akıl hocası) Barış'a elde mavi bir
  küre yapmayı öğretir. Anlatım görselli: Pipos konuşurken ekrana
  Minecraft tarzı bir "anatomi" görünümü gelir (bedenin içi, damarlar,
  enerjinin yolu) ve tekniğin nasıl yapıldığını adım adım gösterir.
- **Referans bir anime sahnesi; kopya değil.** Önceki kural geçerli
  (*"birebir kopyalamayacağız ama fikir"*): adı, görünüşü ve anlatımı bizim.
- **Açık (kullanıcı detaylandıracak, uydurulmaz):** kürenin ne olduğu
  ve adı (Barış'ın güçleri ateş: Kıvılcım, Alev Kalkanı, Kor Yürüyüşü);
  Pipos'un ve Mikami'nin sözleri, kimin neyi anlattığı; anatomi görünümünde
  hangi adımlar gösterileceği.
- Film aracında bu görünüm yok (yeni yetenek: bedenin içini gösteren yarı
  saydam beden, sırayla yanan damarlar, avuçta toplanan küre).

## Part 2 düzeltmeleri (kullanıcı, 2026-10-12 — *"bozuk bir şey sunamayız asla"*)

Kullanıcı Part 2'yi indirip izledi, üç sorun buldu; düzeltilmeden yayın yok.

- **Dövüş dengesiz:** *"ben 5 tane vuruyorum adam bir tane vuruyor"* —
  ölçüldü: Barış 8 saldırı (Antitheus kombosu, 1,7–2,5 sn), El-Harkos 4
  (tek yumruk, 0,4 sn). Kullanıcı: dövüş **çukurun hemen yanında**; insan
  *"azıcık ortamda etkileşime girer, mesela ağaç falan fırlatır — birazcık
  abartmış oldum tabii"*. Öneri v2 **onaylandı** (*"azıcık daha uzatabilir
  misin, bir iki saniye daha ekle bazı yerlerde"*) ve yapıldı: dövüş
  (35,6–50,7 sn) yeniden yazıldı, sonrası **+6,3 sn** kaydı; orman 2456 →
  **2645 kare** (Part 2: 1067–2645), `cizim_surum` 2.
  Sayılar (Part 2, 35,5 sn sonrası): Barış 8 → 7 saldırı, El-Harkos 4 → **12**
  (8 yumruk, 2 hücum, yere yumruk, blok fırlatma). El-Harkos'un iki serisini
  Barış savuşturuyor, üçüncüsü onu fırlatıyor; Barış sırtüstü düşüp kalkıyor
  (`dus` + yeni `kalk`); bir seri isabet ediyor, Barış sendeliyor; hücumu
  kaçışla boşa çıkıyor. Iskalanan yumruk yere iner, toprak sıçrar ve önüne
  bir **toprak bloğu** fırlar; El-Harkos onu iki eliyle kaldırıp atar
  (`yere_yumruk`, `blok_al`, `blok_at` — eller bloğu tutuyor, 0,15 blok
  denetimli), Barış tırpanla havada böler. Replikler, kâğıt, kanlı vuruşlar,
  diz çöküş, ölüm aynı.
  Onaylanan öneriden üç küçük sapma (uygulamada çıktı): blok fırlatma yer
  yumruğunun hemen ardından geliyor (blok oradan çıkıyor); El-Harkos güneyden
  saldırıyor ki Barış kuzeye, çukurun dışına fırlasın (çukurun halkasına
  düşen beden yarı boşta yatıyordu); süre +4,5 değil +6,3 sn (uzatma isteği).
  Mekanik (`blender_film.py`): kaçış anında vuruş geçmez; vuruşa `itme`
  çarpanı; `dusur` ile düşen aktör de zemin denetiminden geçer; toprak
  bloğunun yaşamı `toprak_parcalari` (yere vuruş → sıçrama → kavrama →
  balistik uçuş → kırılma). Kamera denetimi yeni dövüşte iki çekim buldu
  (fırlatmadan sonra alçak açı Barış'ı 40° kadraj dışına atıyordu; kaçışta
  eksen 62° döndüğü için geniş açı bir karede 0,8 blok sıçrıyordu); ikisi de
  sabit kameralı çekim oldu, denetim artık elle çekimde `a`/`b`'yi de konu
  sayıyor. Sonra her çekimden bir kare çizildi (640×360) ve denetimin
  ölçemediği sorunlar çıktı: kalıp açılar ayaktaki aktöre göre kurulu —
  diz çöken El-Harkos'un yumruğu kadraj dışındaydı, bloğu kaldırırken
  kadraj gökyüzüydü, atılmada ve fırlatmada bir gövde ötekini örtüyordu,
  kaçan Barış kameraya yaklaşıp başı kadrajdan taşıyordu, yere düşen Barış
  kenarda kesikti. Çekimler elle kuruldu: profilden atılma + yer yumruğu
  (tek çekim), alttan kaldırış, yüksekten fırlatış, alttan kesiş; aralarında
  ≥ 30°. Önizleme ayrıca çizimi ilk karede çökerten bir hatayı yakaladı
  (noktasız `parca` efekti, `KeyError`) — işçiler başlamadan.
- **Kötünün bedeni yok:** yukarıda (Karakterler, Ana kötü). İkinci bulgu
  (kullanıcı, 8 kat parlatılmış önizlemeye bakınca): *"340 daha beyaz, 610 kare
  siyah"*. Ölçüldü: 340'ta beden 6,69/255; sis gizlenince 0,08/255 — ışık
  bedene gelmiyordu, griyi kamerayla kötü arasındaki **aydınlanmış sis**
  veriyordu (kapı açık). 610'da kapı kapalı, sisi yalnız gözler aydınlatıyor.
  Düzeltme `blender_film.kotu_karanlik_kur`: bedenin kapladığı piksellerde
  yalnız kendi gözlerinin ışığı kalır (Cryptomatte kapsamı + gözlerin ışık
  grubu). Sonuç: 340 beden 1,62/255 (gözlerin kendi parıltısı), duvar aynı
  (11,02), 610 bire bir aynı (fark 0).
  Üçüncü bulgu (kullanıcı): *"sadece karakterin kendisine karaltı uygulanmış ...
  etrafı da karanlık kendisi de karanlık, sadece gözleri gözükecek"*. Karanlık
  bölge eklendi: kötünün merkezine 2,2 bloktan yakın her yüzey tam karanlık,
  3,5 bloğa kadar yumuşakça normale döner; içinde yine yalnız gözlerin ışığı.
  Konum sissiz ayrı bir katmandan okunur (ana katmanın konumu sisle kayıyordu,
  ilk denemede maske karıncalandı). 340: kare ortalaması 2,53/255, yalnız
  gözler görünüyor. `test/kotu_karanlik.mjs`.
- **Havada yatma / havada yürüme:** kullanıcı: *"yavaş yavaş yürüyüp yere
  yatıyor ya, o zaman uçuyormuş gibi oluyor; azıcık daha yürüsün, orada öyle
  yatsın"*. Ölçüldü, üç ayrı sebep (`arac/zemin_denetim.py`, `test/zemin.mjs`):
  1. **Poz:** yüzüstü'de kafa 30° yana dönüktü, 8 px kafa küpünün köşesi
     gövdeyi 3,46 px (0,22 blok) kaldırıyordu; bayıl'da gövde sol kolun
     üstündeydi, düz zeminde bile 4,2 px havada. Düzeltme (ızgara araması):
     kafa tam yana döner (yanak yerde), üst gövde belden 10° kalkar (omuzlar
     kafanın boyu kadar yukarıda, kalça yerde); bütün parçalar ≤ 0,1 px.
  2. **Zemin:** aktörler hep z = 0'daydı; çukurun üstünden zemin hizasında
     yürüdüler (Part 2'de Barış 314 kare, dövüşün başında 0,35 blok havada).
     Artık aktör ayak izinin (0,6×0,6) altındaki en yüksek bloğa basar
     (`blender_film.zemin_yuksekligi`; çukuru çizen `zemin_kur` aynı
     `cukur_derinligi`'ni kullanır); basamağa çıkış anında, iniş yumuşak.
     Part 1'deki `"z": 0.0` olayı (16,45 sn) `null` oldu: çukurdan çıkınca
     zemini izler. Part 1 teslim edildi, yeniden çizilmiyor.
  3. **Yer:** Barış çukurun halkasına bayılıyordu (bacakların alt yüzünün
     yarısı boşta); El-Harkos yüzüstü düşerken kafası Barış'ın ayaklarının
     0,165 blok içine giriyordu. Senaryo: El-Harkos devrilirken Barış ona
     bakarak 0,8 blok geri adım atar (çukurun basamağına iner; ara 0,64
     blok); sonra aynı uzunlukta (2,95 blok) yürür ve çukurdan uzakta, düz
     çimende bayılır (`[-4.45, -1.65]`); son kamera aynı ölçüde kaydırıldı.
  `dus` pozu da düzeltildi (dövüş v2'de Barış onunla düşüyor): kafanın arkası
  omuzları kaldırıyordu, sonra başın üstündeki kollar omuzdan 0,65 px havada
  kaldı; kollar yanlara alındı, bütün ana parçalar ≤ 0,05 px. Part 1'in
  başında çukurda yatan Barış eski pozla çizildi (gövde 2,7 px havada);
  Part 1 teslim edildi, istenirse o kareler ayrıca düzeltilir.

## Açık

- **Seslendirme — KAPANDI (kullanıcı, 10 Ekim gecesi):** *"altyazılı devam,
  bundan sonra her bölümde her part'ta altyazılı olacak."* Seslendirme yok;
  bütün bölümler ve parçalar altyazılı. (9 Ekim'deki "sesli sohbet sesleri"
  fikri bu kararla düştü; araştırılmasına gerek kalmadı.)
- ~~Seslendirme — yeniden konuşulacak (kullanıcı, 9 Ekim gecesi):~~ *"normal
  sohbette sesli konuşma var ya, onun seslerini bulsan onları kullansak."*
  Bakılacak: Claude uygulamasının sesli sohbet seslerine bu makineden
  ulaşılabiliyor mu, kullanım izni bir YouTube videosunda kullanmaya
  izin veriyor mu. Vaat yok; önce araştırılıp kullanıcıya söylenecek.
