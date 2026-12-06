# Film aracı — yetenek haritası

v7.99.16 · 2026-11-01 (akıcı hareket eklendi; 2026-10-25'te ince kollu model; 2026-10-19'da Osmanlı Topuzu, balta seti ve dizli bacak; ilk hâli v7.99.14 · 2026-10-17). Kaynak: `arac/blender_film.py`, `film_poz.py`, `hareket.py`,
`kamera_denetim.py`, `zemin_denetim.py`, `form_model.py`, `thomas_goz.py`,
`film_ses.py`, `film_birlestir.py` ve `test/` altındaki film testleri.
Kod okunarak çıkarıldı; bu bir envanter, karar değil. Sayılar ya kod
sabiti ya da kayıtlı ölçüm.

## Hazır olan / hiç olmayan

**Akıcı hareket (v7.99.16, senaryoda `"akici": true`)**

Kullanıcı: *"robotik dövüşlerden ya da hareketlerden memnun değilim."*
Kodda ölçülen sebepler ve karşılıkları (`arac/hareket.py`, kilit
`test/hareket.mjs`):

**Hareket denetimi (v7.99.16, kullanıcı: *"yürüyüşler her şey robotik olmayacak değil mi, bunları ayrıca denetle"*):** `python3 arac/hareket_denetim.py film/<senaryo>.json` her oyuncunun kökünü kare kare ölçer: tek karede hız sıçraması (> 18 blok/sn²; zıplayış inişinden sonraki 0,5 sn'de > 47), ani dönüş (> 4160°/sn² ya da > 790°/sn), ışınlanma (> 0,5 blok/kare), yürümeden kayma. `"akici": true` açık diye güvenilmez, ölçülür. 1. bölüm dışındaki her senaryo temiz olmalı (`test/hareket_denetim.mjs`). İlk koşuda Part 1'in beş senaryosunda 8 bulgu çıktı; aşağıdaki tablonun son üç satırı onların düzeltmesi. Kemik düzeyi (kol, bacak) bu denetimin dışında: onu önizleme gösterir.

| robotik görünen | eskisi | akıcıda |
|---|---|---|
| dönüş | sabit 540°/sn, ilk karede 22,5° atlıyor, anında duruyor | ivme sınırlı yay: ilk karede ~2°, en çok 26,6°/kare, yavaşlayarak oturur (180° ≈ 0,8 sn) |
| yürümeye başlama/durma | ilk karede 0 → 4,3 blok/sn, varışta anında durma | 9 blok/sn² ivme, varışa yaklaşırken frenleme; son 0,3 blokta hız kalanın 0,6. kuvvetiyle söner (fren hiç 9'u aşmaz, son kare ~0,2 blok/sn; v7.99.16 denetimi: sabit frenle son karede 0,6 → 0) |
| yürürken yeni `git` | yol tek karede kırılıyor (yan ivme 51 blok/sn²) | yol kavisli: hareket yönü hedefe en çok 9 blok/sn² yan ivmeyle döner, hedef yanda kaldıkça yavaşlar; son 0,15 blokta doğrudan hedefe |
| zıplama | kalkış karesinde bir kare yerinde (yürürken 2,6 → 0 → 2,6), yere değince yatay hız tek karede 4,5 → 0 | kalkış olayın karesinde; inişte yatay hız sürtünmeyle söner (τ 0,12 sn, ~0,5 blok kayma, Minecraft'ın yer sürtünmesine yakın) |
| adım | sert bacak açılınca iki ayak havada (40°'de 1,5 px, koşuda 3 px) | gövde ayak temasına iner (bacağın alt köşesi, gerçek modelle bire bir); doğal inip kalkma |
| yürüyen gövde | yalnız kol ve bacak sallanıyor | hıza göre öne eğilme, göğüs burulması (baş sabit), kollar gövdeye sürtmez |
| baş | kendiliğinden hiçbir yere bakmıyor | vurduğu / yürüdüğü / `bak`tığı aktöre, yoksa 10 blok içindeki en yakına döner; yayla gecikir (dönüşe baş önce başlar); vuruşta %70 azalır, film pozunda poz yönetir. `"bak_bas": [x, y, z]` başı bir NOKTAYA çevirir (aşağı eğim sınırı 25° yerine 45°; yerde yatanın yüzü), `null` olağan takibe döndürür |
| hareketler arası geçiş | 0,12 sn doğrusal | aynı süre, smoothstep (yumuşak giriş-çıkış). Aynı anda biten ve başlayan iki film pozunda eski poz, yenisi tam girene kadar tutulur (poz devri): geçiş iki poz arasında olur, tabandaki ayakta duruş araya girmez |
| film pozları (`dus`, `kalk`...) | birkaç anahtar arası doğrusal | Blender'ın "auto clamped" eğrisi (taşmasız), kol ve baş gövdeden 0,05 sn geride (örtüşme), büyük kol hareketinin sonunda hafif taşma; yere değen pozlar 30 Hz'de yeniden zemine oturtuluyor. Temas hesaplı pozlarda (`_cozum`) kaydırma ve taşma yok: el yere/bloğa aynı anda değer |
| darbe tepkisi | hep aynı | vuruşun yönüne ve gücüne göre baş ve gövde ırkilmesi, küçük deterministik oynama; savunan da hafifçe sarsılır |
| itme sönümü | karede ×0,8 (kare hızına bağlı) | zamana bağlı (24 kare/sn'de eskisiyle aynı) |
| duran karakter | yalnız nefes | nefese ek ağırlık aktarma (5,3 sn) |
| **yürürken duruş (kullanıcı: "Barış'da duruş bozukluğu var")** | setin TAM duruşu yürürken de kalıyordu: Barış antitheus duruşunun 21° yana dönük kökü ve 12–20° burulmuş bacaklarıyla, salınım üstüne eklenerek yürüyordu. Oyun hareket edince `durus_ust`a geçiyor, film hiç geçmiyordu. **1. bölümün iki partında da var; kullanıcının kararı: 1. bölüm yeniden çizilmeyecek** (*"1. bölüm artık çok geç, çizme en iyisi"*, 2026-11-01). | yürürken üst beden duruşuna yumuşak geçiş (oyundaki gibi): kök ve bacak burulması 0° |
| dizsiz bacak | Epic Fight duruşu dize kurulu; tek kutu bacak uyluğun açısını alınca ayak gövdenin altından kayıyor (ayaklık üstünde durur gibi) | akıcı senaryoda diz varsayılan (`"diz": false` ile kapanır) |

**`akici` yazılmayan senaryo eski hareketi verir**: 1. bölümün iki
senaryosu değişmedi (dosyayı değiştirmek özetini değiştirir, çizilmiş
her blok "başka sürümle çizilmiş" uyarısı verirdi). Eski ve yeni kod
1. bölümün 14.487 karesinde bire bir aynı çıktı verdi. `film/` altındaki
1. bölüm dışı her senaryo `"akici": true` taşımak zorunda (test kilitliyor).
Önce/sonra karşılaştırması (önizleme kalitesi): aynı sahne iki kez
çizildi, yan yana video kullanıcıya gönderildi.

**Hamle**
- Hazır:
  - **Hareket:** `git` (yürüme 4,3, koşma 5,6 blok/sn; `adim` ile elle hız), `bak` (540°/sn), `kacin` geri/sağ/sol (2,4 blok, 0,3 sn; kaçış sırasında vuruş geçmez), `isinlan` (iki mor flaş), `gizle`/`goster`.
  - **Saldırı:** `vur` türleri `oto` (kombo sırası; 2 sn ara verilince başa döner), `kosu`, `hava` (havaya kalkan vuruş) ya da vuruşun adı. Ayarları: `hiz`, `hamle` (atılma çarpanı), `itme`, `kan`, `dusur` (vuruşla yere düşürme). Temas anı ve hamle izi oyundaki WoM verisinden geliyor; menzil 3,5 blok.
  - **Savunma ve tepki:** `savun` (süreli) önden gelen vuruşun itmesini %35'e indirir, darbe tepkisi oynatmaz. Darbe tepkisi (0,4 sn) otomatik. İki aktörün merkezleri arasında en az 1,05 blok kalır.
  - **Ok ve savuşturma (2026-11-25, `arac/ok_film.py`, kilit `test/ok_film.mjs`; kullanıcı: *"iskeletlerin buz okları ve Pipos'un okları iskeletlere geri savuşturması, ikisini de yap"*):**
    - Atan: `{"t", "aktor": "i1", "ok": "pipos" | [x, y, z], "ad", "sapma": [x, y, z], "dusur"}`. Ok t'de çıkar. Atan 1 sn önceden yayı gerer ve hedefe döner (iskeletin yay duruşu).
    - Ok oyunun fiziğiyle uçar (REFERANS_MOJANG_KILAVUZ.md "Buz okları"): 14 blok ~0,45 sn.
    - Ok tikin içinde de ilerler (oyunda istemci iki tik arasını ara değerle çizer): 30 fps'de her karede ~1,07 blok, 0,25 ağır çekimde ~0,27. Temas, savuşturma ve saplanma tikin içindeki gerçek anında işlenir. İlk yazışta ok yalnız tik sınırında ilerliyordu: 30 fps'de her üç karenin birinde, ağır çekimde savuşturma noktasında 3 kare duruyordu. Çizimden önce kayıttan ölçülerek bulundu; `test/ok_film.mjs` 2b kilitliyor.
    - Vurduğu aktöre darbe tepkisi ve geri itme verir (yakın dövüş itmesinin yarısı); `dusur` verilirse o film pozuyla yere düşürür.
    - Boşa giden ok yere eğik saplanır ve sahne boyunca kalır. Atanını vurmaz.
    - Savuşturan: `{"t", "aktor": "pipos", "savustur": sn, "dusur"}`. O aralıkta gövdesine 1,1 bloktan yakın gelen oku aynı hızla atanına yollar; geri dönen ok oyunun nişan kuralıyla gider.
    - Savuşturan 0,12 sn önce savunma duruşuna geçer (0,35 sn). Savuşturmada buz kırığı çıkar, savuşturan hafifçe ırkilir. Geri dönen ok atanını vurunca savuşturanın `dusur`u uygulanır.
    - Bilinmeyen aktör ya da aynı adlı iki ok çizimden önce HATA verir.
    - Sesler (2026-11-25, ilk yazışta oklar sessizdi): bırakışta ince savrulma, saplanınca yumuşak darbe ve buz çıtırtısı, savuşturmada metal tıngırtısı (kitaplıkta kiriş vızlaması yok).
  - **Can ve ölüm (2026-11-29, `arac/olum.py`, kilit `test/olum.mjs`; Part 2 planı: okçular creeper'ları vuruyor, Pipos buz oklarını iskeletlere geri savuşturuyor):**
    - Yaratığın canı oyununki (creeper, iskelet, zombi 20; örümcek 16; zombinin zırhı 2). Aktörde `"can": n` yazılırsa o; yalnız yaratıkta, insanda HATA.
    - Ok hasarı oyunun formülüyle: `ceil(hız × 2)`; buz oku (~1,5 blok/tik) 3–4. Kritik ok (tam gerilmiş oyuncu yayı) ek alır; rastgelesi okun adından tohumlu.
    - Son tam isabetten sonraki 10 tik içinde gelen ok yalnız aradaki fark kadar hasar verir. Yaralanan yaratık 10 tik kırmızı yanar (oyunun katmanı: rengin %69,8'i kalır, %30,2 kırmızı); elindeki eşya yanmaz.
    - Can bitince yaratık durur: yürüyüşü, bakışı ve sürü/ordu olayları sessizce düşer, elle yazılmış eylemi (ok, patla, tisla...) HATA verir. Sol yanına devrilir (ayak ortası etrafında, oyunda olduğu gibi gövdenin yarısı zemine girer; örümcek sırtüstü), 13,5 tikte yatay. Ölümden kaldırılana kadar kırmızı.
    - 20 tikte (1 sn) kaybolur ve "puf": oyunun 20 parçacığı, kameraya dönük, `generic_7`'den `generic_0`'a küçülerek yükselir, gölge düşürmez. Ok ölmekte olan yaratığın içinden geçer; ölmüş hedefe ok atmak HATA.
    - Okun isabet kutusu artık creeper (0,6 × 1,7) ve örümcek (1,4 × 0,9) için kendi boyunda; önceden ikisi oyuncu kutusuyla vuruluyordu.
  - **İnsan okçu (2026-11-29, `arac/yay_film.py`, kilit `test/okcu.mjs`; Part 2 planı, 3. sahne: okçular creeper'ları vuruyor):**
    - Aktörde `"silah": "yay"`; ok olayı iskeletinkiyle aynı (`{"t", "aktor", "ok": hedef}`). Okçu 1 sn gerer (güç 1, kritik ok), hedefe döner.
    - Elde oyuncunun yayı: MCprep'in `bow` ve `bow_pulling_0..2` dokuları, her opak piksel 1 px küp; germe kareleri 0,65 ve 0,9 sn'de değişir, bırakışta yay dinlenme karesine döner. Yer oyunun el zinciriyle (sağ el; ince kolda 0,5 px içeride).
    - Kollar: gererken ikisi de ileri (iskeletin yay duruşu, bırakıştan sonra 0,15 sn tutar), gerilmezken sağ kol −18° (oyunun ITEM duruşu).
    - Ok: hız 3 blok/tik; hedefe giden alçak yaydan atılır (nişan filmin kuralı, uçuş oyunun fiziği), menzil dışı HATA. Ok "normal": buz okunun biçimi, oyunun ok dokusundan ölçülen renkler, ışımasız; isabette buz kırığı yok, yumuşak darbe sesi.
  - **Kalkan (2026-11-29, `arac/kalkan_film.py`, kilit `test/kalkan.mjs`; 7. madde, 4. sahne: kalkanlı sur askerleri duvar gibi duruyor):**
    - Aktörde `"kalkan": true` (insan; yaratıkta HATA): sol elde oyunun kalkanı (`ShieldModel`, oyunun el zinciri). `{"t", "aktor", "kalkan_kaldir": sn}` kalkanı kaldırır: sol kol blok duruşunda (`poseBlockingArm`), kalkan blok hâlinde; kaldırmazken sol kol −18° (ITEM).
    - Kaldırdıktan 0,25 sn sonra, başın baktığı yönle 90° içinden gelen her saldırıyı karşılar. Ok kalkandan hızının −0,1 katıyla geri seker, kalkanın önüne düşüp saplanır, aynı kalkana bir daha çarpmaz.
    - Zombinin hedefli vuruşu: `{"t", "aktor": "z1", "saldir": "s1"}`. Menzil oyununki (saldıranın kutusu yatayda 0,828 şişer), menzil dışı HATA. Karşılanırsa zombi **sendeler** (kullanıcı, 2026-11-30: *"zombi zıplar ya, o mekanik olmasın, gerçekçi değil; onun yerine sendelesin"*; oyunun geri itmesi, 2,6 blok geri ve 1,15 blok havalanma, filmde yok): yerden kesilmez, bel −18° geri (4° yana), baş −15°, kollar −20° ve ±45° dengeye açılır (1. bölümün `sendele` film pozunun açıları), 0,06 sn'de tepe yapıp 0,8 sn'de yumuşakça toparlanır; ayaklar 0,55 sn'de 0,6 blok geri gider, durarak başlar (`kalkan_film.sendeleme_yolu`, `sendeleme_pozu`; ölçüler Claude'un önerisi), sendelerken yürümez; kalkan sesi; karşılanmazsa hedef darbe alır (yaratıkta 3 hasar), yumruk sesi. Kol savruluşu eskisi gibi (`saldir` değeri doğru olan her olay).
    - Kalkanın dokusu MCprep'te yok: `arac_kur.sh` resmî JAR'dan tek dosya olarak kurar (`$KALKAN_DOKU`), depoya girmez.
  - **Creeper patlaması ve gedik (2026-11-25, `arac/gedik.py`, kilit `test/gedik.mjs`; 3. madde):**
    - `{"t", "aktor": "c1", "patla": [x, y]}` (ya da `[x, y, z]`; `"guc"` 3, yüklü creeper 6; `"tohum"`). Creeper o anda noktada (0,6 blok içinde) ve tam şişmiş olmalı: önce `tisla` 1,5 sn (oyunda 30 tik). Yoksa, creeper değilse ya da nokta bir bloğun içindeyse (creeper'ın boyu 1,7 blok) çizimden önce HATA.
    - Oyunun patlaması (REFERANS_MOJANG_KILAVUZ.md "Creeper patlaması"): 1352 ışın, blokların direnciyle kırılan bloklar. Creeper kaybolur; parlama, duman, surun dokusunda uçan parçalar, sarsıntı, patlama sesi.
    - Yakındakiler oyunun formülüyle itilir (2 × yarıçap içinde, görünürlükle); güçlü itilen insan aktör yere düşer.
    - Filmin kuralı: kırılan taşın yarısı gediğin dibine moloz olarak yarım blok yarım blok yığılır (üstüne yürünür), 0,3 sn sonra belirir; birkaç saniye kalan toz bulutu (hacim). Gedik senaryodan hesaplanır: zemin, kamera denetimi ve çizim aynı gediği bilir.
    - Oyunun gerçeği: tek creeper 3 kat taş surun yalnız dış katını oyar; hanedanın doğu surunda 4 creeper sırayla (ikisi dış yüzde, ikisi açılan oyukta) 3 blok genişliğinde, 2 blok yüksekliğinde geçit açıyor (test kilitliyor).
- Dövüş setleri (17):
  - `antitheus` (Barış): `auto_1/2/4`, koşu vuruşu `agression`, hava vuruşu `guillotine`.
  - `yumruk` (El-Harkos).
  - 6 asa seti: `staff_auto_1–3`, `squall`, `kingkong`.
  - `topuz` (Ömer, v7.99.15): Epic Fight baltasından **türetilmiş** (`arac/wom_cevir.py` `TURETILMIS`): `axe_auto1/2`, koşu `axe_dash`, hava `axe_airslash`, bekleme duruşu Epic Fight'ın normal duruşu. Vuruşlar, süreler, hasar ve hamle baltayla aynı (hız demir balta, 0,9). Silah elde kaymıyor; çarpışma düzeltmesi önce kolda, kalanı bilekte, ikisi de izlemeli.
  - `balta` (v7.99.15): Epic Fight'ın tek elli baltası; eşyası yok, yalnız topuzun tabanı.
  - ruine, longsword, satsujin, evil_tachi, nova, herrscher, solar.
- **Zıplama ve düşme (v7.99.16, yalnız blok mekânda):** `zipla: [x, y]` Minecraft'ın tik hesabıyla (0,42 blok/tik, yer çekimi 0,08, tik başına %2 sürtünme; tepe 1,2522 blok) hedefe tam iner; kenardan yürüyen aktör de aynı yer çekimiyle düşer. Hızlı inişte diz çöker (uyluk θ, baldır 2θ: ayak kalçanın altında kalır), iniş sesi. Basamağa çıkış Minecraft gibi 0,6 blok. Kilit `test/mekan.mjs`. **Tavana çarpma (2026-11-30, 9. madde, `blender_film.ziplama_tavani`, `mekan.Mekan.tavan`, kilit `test/pencere.mjs`):** baş bir bloğun tabanına değince orada durur, düşey hız sıfırlanır, sonra yer çekimiyle iner (Java 26.3, REFERANS_MOJANG_KILAVUZ.md "Tavana çarpma"). Tavan ayak izinin üstünde, yatay yolun o tikteki yerinde sorulur; kenara tam değmek çarpmak değil. Hiç değmeyen zıplamada hesap bire bir eskisi (Part 1'in iki zıplamalı sahnesi ölçüldü, test kilitliyor). Duran yerden zıplayış hareket denetiminde `ani_kalkis` verir: pencereye koşarak zıplanır (oyunda da öyle).
- Ortam: `yer_vurus` (yumruk yere iner, toprak sıçrar, önüne 0,5 blokluk bir blok kopar) → `parca_al` (iki elle; el ile blok arası ≤ 0,15 blok denetleniyor) → `parca_at` (balistik uçuş 0,15–1,5 sn, hedefin önünde kırılır).
- Yok:
  - büyü saldırısı ve oktan başka mermi, kalkan, bir aktörü tutup fırlatma, aynı anda birden çok kişiye vuruş;
  - yol bulma, engelden dolaşma, tırmanma, uçma; duvar çarpışması (blok mekânda aktör zemine basar ama duvarın içinden geçebilir: yolu senaryo seçer);
  - ağaç devirme; patlamadan başka blok kırma; topraktan başka uçan blok türü;
  - **Karanlık Tırpan ve Osmanlı Topuzu dışında çizilen silah modeli.** Ay Işığı Asası'nın modeli eklentide var ama filme bağlı değil; başka setle dövüşen aktör eli boş savurur.

**Poz** (`film_poz`, 20)
- Hazır:
  - **Film pozları:** `dus`, `kalk`, `sendele`, `diz_cok`, `yuzustu`, `bayil`, `govde_tut` (yaralı yürüyüş), `comel_dokun`, `etrafa_bak`, `kagit`, `yere_yumruk`, `blok_al`, `blok_at`, `tirpan_bekle`; Ay Işığı Asası için `asa_bekle`, `asa_kaldir`, `asa_indir` (2026-11-29, aşağıda "Karakter").
  - **2. bölüm Part 1 (v7.99.16, kilit `test/kulube_sahne.mjs`):** `dogrul` (yatakta sersem doğrulma, oturup bakınma; `dus` ile yatırılmış aktörden; yatağa oturur, en alt nokta her an ≤ 0,1 px), `kitap_al` / `kitap_oku` (sayfa çevirir, döngü) / `kitap_koy` (aynı kol açısından birbirine bağlanır), `titre` (üşüme, 8 Hz döngü), `kapi_tikla` (iki vuruş).
  - **Dövüş kimliği (2026-11-04, kilit `test/dovus_kimlik.mjs`; kullanıcı: *"öğrendiklerinin hepsini karakterlerimize entegre et"*):** aktöre `"kimlik": "baris" | "ice_man" | "pipos" | "omer" | "zisa" | "arkadas" | "asker"` (`arac/dovus_kimlik.py`), dövüşe `"dovus": true` olayıyla girilir, `false` ile çıkılır. Dövüş hâlinde (yalnız akıcı) nefesin süresi ve genliği, ağırlık aktarması ve dövüşe hazır bekleme duruşu (bel eğimi, ayak açıklığı) karaktere göre: Ice-man kıpırtısız (nefes %15), Barış hızlı solur ve beli 8° önde, Pipos geniş ve yavaş. Bekleme duruşu yürürken söner. Dövüş dışında her sayı bire bir eski: Part 1'in altı senaryosu kimlik etiketi taşıyor, pozlar etiketsiz hâliyle aynı (ölçüldü). Aynı modülde kendi hamle setlerimizin künye doğrulaması (`kunye_dogrula`: başlangıç < temas ≤ toparlanma, ağırlık sınıfı, işaret, savrulma 2–6 kare önce, vurulanın tepkisi) ve vuruş donması sayıları (`donma_kare`: hafif 1, orta 2, ağır 3 kare, Saldırı II +1); donma henüz zaman haritasına bağlı değil (ilk kendi setimizle bağlanacak). Tasarım: `DOVUS_KIMLIKLERI.md`, araştırma: `REFERANS_DOVUS_KOREOGRAFI.md`.
  - **Hanedanın girişi (2026-11-03, kilit `test/part1_parcalar.mjs` 13. bölüm):** `endise` (eller karnın önünde kenetli, birbirini ovuşturur, döngü; baş eğik), `eller_arkada` (sakin bekleyiş, eller sırtta). `eller_arkada` `"_bas_serbest"` taşır: film pozu başı yönetmez, baş takibi sürer (bekleyen arkadaş Pipos'u gözüyle izler); öbür film pozları başı eskisi gibi yönetir. Geri alınan iki deneme: eli çenede (düz Minecraft kolu çene için fazla uzun, kol yüzün önünden yatay geçti) ve göğüste kavuşmuş kollar (iki kolun ucu kameraya bakıyor, kullanıcı elde silah sandı).
  - **Oyundan gelenler:** `savun`, üç yöne `kacin`, `darbe`, `konus`.
  - **Otomatik:** nefes ve yürüyüş.
  - Yere değen pozlar ölçülerek zemine oturtuluyor.
- Yok: yataktan kalkıp yatağın yanına inme (Part 1'de kesmeyle: oturan aktör gizlenir, ayaktaki gösterilir), sandalyede oturma, büyü yapma ya da el açma, kalkan duruşu, selam.

**Efekt**
- Hazır:
  - kıvılcım (vuruşta sarı, savunmada mavi), mor ışınlanma flaşı, gücü ayarlanabilen toprak sıçraması, uçan ve kırılan blok, azaltılmış kan;
  - toz bulutu (`toz`, 2026-11-25, creeper patlamasında): bej-gri hacim, 0,8 sn'de büyür, rüzgârla kayar, ~5 sn'de söner;
  - **kar fırtınası ve yıldırım** (2026-11-25, `arac/firtina.py`, kilit `test/firtina.mjs`; aşağıda "Sahne"): yoğun rüzgârlı kar, fırtına duvarı, göğün kararması, sis, oyunun biçim ve zamanlamasıyla yıldırım;
  - buz kırığı (`buz_kirigi`, 2026-11-25): okun isabetinde 12, savuşturmada 18 ışıyan camgöbeği parça, 0,35 sn'de 0,55 bloğa saçılır;
  - çukur (`zemin.cukur`): t anında açılır, ezik zemin ve saçılmış toprak bırakır, aktör çukura basar;
  - `efekt` olayıyla bu efektlerden biri istenen noktaya konabiliyor;
  - `zaman` aralığıyla ağır çekim (0,25) ve donma (≤ 0,04);
  - sarsıntı: savunulmamış vuruşun son temasında ve yer yumruğunda kendiliğinden, **sabit şiddette** (0,06 blok, 0,3 sn).
- Yok:
  - ateş, alev, duman, patlama ışığı;
  - yarı saydam kalkan kubbesi ve çarpma dalgası;
  - buz ve donma efekti (seyrek kar ve okun buz kırığı var);
  - şiddeti ayarlanabilen sarsıntı (görüntü titremesi artık var, aşağıda);
  - beyaz geçiş (kararma var, aşağıda);
  - yumuşak hız rampası (`zaman` aralıkları basamak gibi değişiyor).
- **Ağız ve boynuz (v7.99.16, kilit `test/agiz.mjs`; kullanıcı: 2. bölüm Part 2'den itibaren, 2026-11-07'den beri ağız Part 1'de de; 1. bölümde yok):**
  - Senaryoda `"agiz": true` (ya da aktörde `"agiz": true/false`): dokuyla yapılan ağız. Yüzün ağız satırlarına (varsayılan 6–7; Zisa'da yalnız 7, gözleri 6'da) ince bir katman, kafa kemiğine bağlı, kafanın ön yüzüyle aynı UV kuralıyla (`B.kupler`; skin aynası dahil hizalı), yüzün 0,05 px önünde (şapka katmanının arkasında). Şekil kareye göre anında değişir.
  - Şekiller: dudak senkronunun alışılmış harfleri (A kapalı M/B/P, B az açık, C açık, D geniş, E yuvarlak, F büzük, G F/V, H L, X dinlenme = skinin kendi yüzü) + `gulumse`, `sirit`, `kahkaha`. Varsayılan şekiller kendi çizimimiz (kodla, skinin tenine göre); kullanıcı çizerse `kaynak_doku/agiz/<skin adı>` geçerli (hücreler yan yana, `agiz.SEKILLER` sırasında).
  - Dudak senkronu `"soyle"` metninden (seslendirme kaydı yok): Türkçe harf → şekil, en kısa tutma 2 kare, konuşma altyazı süresine ve bir sonraki konuşmanın başına sığar. İfade: `{"aktor", "agiz": "sirit"}`, `null` dinlenmeye döner; konuşmadan sonra ifade geri gelir. Kayıt gelirse Rhubarb Lip Sync (MIT, Türkçe için `phonetic` tanıyıcı) aynı harflerle zaman çizelgesi verir; bu makineden GitHub sürüm sayfası 403 verdi, kurulmadı.
  - Aktörde `"boynuz": "seytan"` (kısa, yukarı, öne/dışa kıvrık, sivrilen; 5 kademe) ya da `"keci"` (geriye ve aşağı, kafanın üstünden dolanan; 9 kademe); iki yan ayna simetrik, koyu kırmızıdan siyaha; `{"tur", "renk": [[r,g,b], [r,g,b]]}` ile renk.
  - **Thomas Rig Legacy'nin 3B ağzı** (kullanıcı: *"onda ağız da var"*; 2026-11-07'den beri bütün konuşmalar bununla — her konuşma anı `goz: "thomas"` planında, göz rengi skinin kendi pikselinden, `test/agiz.mjs` 6. bölüm): `goz: "thomas"` planlarında aynı çizelgeyle iskeletin kendi ağzı konuşur (kontroller ölçüldü, `REFERANS_THOMAS_RIG.md` "Ağız"; dişler ve dil yalnız ağız açıkken çizilir); o planlarda doku ağzı gizli. Öbür planlarda doku ağzı.
  - Yazılmazsa hiçbir şey eklenmez: 1. bölüm ve Part 1 bire bir eskisi.
- **2. bölüm Part 1 parçaları (v7.99.16, kilit `test/part1_parcalar.mjs`):**
  - `"kararma": [{"t": [t0, t1], "giris", "cikis"}]`: görüntü pozlamayla siyaha iner ve açılır (göz kapanıp açılması, bayılma). Titremeyle aynı pozlama eğrisinde; titremenin rastgele dizisini değiştirmez.
  - `"bulaniklik": [{"t", "fstop", "mesafe", "gecis"}]`: odak gözün önüne çekilir, diyafram açılır (Barış'ın gözünden bulanık cadı). Yalnız bulanıklık için açılan alan derinliği aralık dışında f/128: odak yazmayan çekim keskin kalır.
  - `"kar": {"t", "merkez", "alan", "sayi", "hiz", "ruzgar", "tohum"}`: Minecraft kar tanesi gibi küçük beyaz kareler, rüzgârla batıya kayar, yere inen tane tepeden yeniden başlar. Pooka karı bağlanmadı; seyrek kar için bu yetti.
  - `"esya": "fener"`: Minecraft'ın asılı feneri sol yumruktan sarkar, içinde sıcak nokta ışığı (`"fener_guc"`, W).
  - Savaş odası (`arac/hanedan.py` `savas_odasi`): kalenin zemin katının kuzey yarısı, bölme duvarında açık kapı, harita masası, kırmızı halı, tavandan sarkan fenerler, meşaleler, kitaplık, altın köşeler; kapının iki yanında iki sancak. Kalenin dışı bire bir aynı. Biçim Claude'un önerisi.
  - Sancak ve savaş haritası **kendi çizimimiz**, kodla piksel piksel üretiliyor (dosya yok): sancak 20×40 Minecraft sancağı ölçüsünde, "Surda Şafak" (kullanıcı onayı bekliyor). İkinci sürüm (kullanıcı: *"daha iyi yap, detaylı"*): düz üç renk yerine piksel doku — çekilen gecenin son yıldızları, ufka doğru turuncuya dönen kızıl gök, on altı ışınlı güneş mazgallı surun ARKASINDAN doğuyor, tuğlalı sur, kemerli tahta kapı, altın kenar şeridi.; harita parşömen üstünde kıta, buzlu doğu, bölge sınırları, ülke işaretleri.
- **Satanachia'nın ruhu ve görüntü titremesi (v7.99.16, kilit `test/ruh_kure.mjs`):**
  - `"ruh": {"yaricap", "yol": [{"t", "nokta"}], "gir", "parilti"}` kara duman küre: küçük mat siyah çekirdek, çevresinde kenarı gürültüyle lime lime olan siyah hacim (ışığı yutar, saçmaz). İlk noktada 0,35 sn'de büyüyerek belirir, yol boyunca zamana göre Catmull-Rom eğrisiyle gider (anahtarda hız sıçramaz), `gir` anında son noktada küçülüp kaybolur.
  - `"parilti": {"renk", "guc", "isik"}` **Claude'un önerisi, varsayılan değil:** dumanın içinde seyrek, sönük közler, isteğe bağlı olarak içinde kızıl nokta ışığı. Gece katıksız kara duman kara gökte ve karanlık odada kayboluyordu.
  - `"titreme": [{"t": [t0, t1], "guc"}]`: o aralıkta kamera her karede biraz kayar ve döner, pozlama kırpışır; uçlarda 0,15 sn'de açılıp kapanır. Ayrı tohumla çalışır; `titreme` yazmayan senaryonun kamerası bire bir eskisi kalır.
- **Kurulu ama bağlı değil (v7.99.15):** ateş, duman, patlama, yıldırım,
  kritik vuruş ve büyü parçacıkları (Pooka, Kenney), gerçekçi VDB patlamaları
  (`--vdb`), Quaternius dövüş animasyonları (yumruk, yuvarlanma, kalkan,
  fırlatma, yerden kalkış, büyü atma), MCprep yaratık rig'leri. Yukarıdaki
  "Yok" maddelerinin bir kısmı bunlarla kapanabilir; film aracı henüz hiçbirini
  okumuyor. Ölçüm (Cycles denemesi dahil): `REFERANS_HAZIR_PAKETLER.md`;
  2. bölümde hangisi nerede: `SERI_SEZON1.md` ("4 part kesimi").

**Kamera**
- Hazır:
  - 10 kalıp (`genis`, `yan`, `omuz`, `yakin`, `yakin_on`, `ust`, `dusuk`, `yorunge`, `takip`, POV için `goz`) ve `elle` (nokta, `kaydir`);
  - ayarlar: `gecis`, `lens`, `yatik`, `odak` (alan derinliği), `taraf`, `kam_dz`/`bak_dz`;
  - kamera denetimi blok mekânda (v7.99.16): kamera bir bloğun içindeyse `DUVAR`; duvar, yaprak ve sarkan sarmaşık konuyu kapatıyorsa `KADRAJ`. Orman ağaçları yalnız ormanda sayılır.
  - 180° kilidi ve yumuşak takip kendiliğinden.
- Yok:
  - çekim içinde zoom (lens çekim boyunca sabit);
  - sürekli el kamerası titremesi;
  - diz çöken, yatan ya da birbirine giren aktöre uyan kalıp. Kalıplar ayaktaki aktöre göre kurulu; bu anlar `elle` çekim istiyor.

**Karakter**
- Hazır:
  - skin ve isim;
  - `form`: 1,5 kat boy ve iki ek kol (`alt` ya da `omuz`);
  - Thomas gözleri: `kirmizi`/`mavi` kalıp, her göze ayrı ayar, `goz_kapak`, `goz_bakis`; planda `goz: "thomas"` ile açılır;
  - `silah`: `karanlik_tirpan` (Barış) ya da `osmanli_topuzu` (Ömer); `silah_gizli`/`silah_goster`, `durus`, sol elde kâğıt;
  - üreteçli silah (2026-11-24): `karanlik_tirpan_hilal` (Hilal Ay, 2. bölüm Part 2'den) ve `buz_yay` (iskeletin varsayılanı). Çizim klasörüne üretiliyor (`silah_yollari`), ışıması piksel piksel (`_isik.png`). Diskteki silahlar eskisi gibi ışımasız;
  - yaratık (2026-11-24, `arac/yaratik_film.py`): `"yaratik": "zombi" | "iskelet" | "creeper" | "orumcek"`, `"asama"`. Hareketin sabitleri oyunun kodundan (REFERANS_MOJANG_KILAVUZ.md "Buz ordusu modelleri"):
    - zombi ve iskelet aktörün kemikleriyle ve kendi pivotlarıyla hareket ediyor;
    - creeper ve örümcek oyunun bacak formülleriyle ve oyundaki yürüme sayacıyla yürüyor;
    - olaylar: zombi `saldirgan` (kollar −120°) ve `saldir` (0,3 sn kol savurma); iskelet `nisan: sn` (oyunun yay duruşu, kollar başı izler; `ok` olayında bırakmadan 1 sn önce kendiliğinden gerer); creeper `tisla: sn` (oyunun şişmesi, `_tislama.png` oyunun yanıp sönme ritmiyle) ve `patla` ("Hamle", creeper patlaması);
  - sol elde kitap (v7.99.16): `"esya": "kitap"` kapalı (raftan alırken, koyarken), `"kitap_acik"` sırttan V açık, sayfalar okuyana dönük (`blender_film.kitap_ormesi`);
  - **Ice-man'in Ay Işığı Asası (2026-11-29, `arac/asa_ayisigi.py`, kilit `test/asa_ayisigi.mjs`; 5. madde):** `"silah": "ay_isigi_asasi"` (üreteçli):
    - Çizim oyundaki eşyanın 32 × 32 dokusu, piksel piksel (285 küp, oyundakiyle aynı yer ve doku pikseli). Oyunda kolun yanında çapraz; filmde **dik**: sap ekseni çizimden ölçülüyor (basın altındaki piksellerin ana ekseni, 39,4°), küpler çizimin düzleminde döndürülüyor. Boy oyundakiyle aynı: 41,9 px (~2,6 blok).
    - Dönüş **küplerde**: film aracı silahın kendi kemiğinin dönüşünü sıfırlıyor (`kemik_kupleri`), küp dönüşünü uyguluyor. Kemiğe yazılsaydı filmde asa çapraz kalırdı.
    - Işıma: buz mavisi 23 piksel (küre 3 × 3, pençenin uçları, saptaki işaretler); lacivert gövde ve gri metal ışımaz.
    - Tutuş: `film_poz.silah_tutus` (tırpanın çözücüsü genelleştirildi; tırpanın 22 pozu bire bir aynı). Asalı, dövüş seti ve `durus`'u yazılmamış aktörün taban duruşu kendiliğinden `asa_bekle`: asa dik, dibi yerden 1,5 px, çizim öne bakar, pençe başın üstünde. `asa_kaldir` (0,6 sn; `"tut": true` ile tutulur) kolu başın hizasına kaldırır, asa dik kalır, pençe ~58 px'te; `asa_indir` (`"poz_bitir": true`) beklemeye döner. Tutuş her 0,1 sn'de bir önceki çözümden Levenberg-Marquardt ile yeniden çözülüyor (ızgara 6 sn × 15 olurdu); her 0,01 sn'de el sapta ≤ 0,35 px, asa dikten ≤ 0,05°.
    - `{"t", "aktor": "i", "asa_parla": sn}`: küre ve asanın buz mavisi pikselleri dört kat ışır, kürede buz mavisi ışık (40 W), giriş 0,35 sn, çıkış 0,6 sn; derin bir uğultu (forceField_001, perde 0,6). Asası olmayan aktörde ya da süre 0'da HATA.
    - Fırtınayı koyulaştırma: `asa_kaldir` + `asa_parla` + fırtınanın `yogunluk` eğrisi senaryoda birlikte yazılır (ayrı yardımcı yok).
  - **Komutan Ömer'in zırhı — ONAYLANDI (2026-11-29, `arac/omer_zirh.py`, kilit `test/omer_zirh.mjs`; kullanıcı: *"Her şeyi onaylıyorum"*, taslak 3):** aktörde `"zirh": "omer"`: zırhlı skin (gövde, kollar, bacaklar; baş değişmez) + aktörün kemiklerine binen küp parçalar (kask ve aslan alın tepeliği, aslan madalyonlu omuzluklar, eldiven yakaları, göğüs plakası, kürk aslan yelesi, pelerin; taslak 3, altı referansın hepsinden parça). Parçalar silahla gizlenmez. Kask gözleri örtmez (test ölçüyor). **Pelerin (2026-11-30, `arac/pelerin.py`, kilit `test/pelerin.mjs`):** oyunun pelerin formülüyle sallanıyor (Java 26.3: `ClientAvatarState.moveCloak`, `AvatarRenderer.extractCapeState`, `PlayerCapeModel.setupAnim`; REFERANS_MOJANG_KILAVUZ.md "Pelerin"). Pelerin noktası aktörü her tik 0,25 oranında izler; ileri yürüyüşte arkaya kalkar (4,3 blok/sn'de ~49°, adımla ± 3,2°), yana kayınca karşı yana, zıplarken iner, düşerken kalkar, geri yürürken öne gelmez; durunca dinlenmeye (6°) iner. Film aracında gövdenin alt boşu (`<aktor>_pelerin`), dönüş pelerinin üst kenarı etrafında, kare kare. Yalnız zırhlı aktörün kaydında `"yerde"` var (bob'un hedefi). Filmin kuralı: adım çırpması var (oyuncunun kendi karakteri), ilk karede görünen aktör önceden aynı hızla geliyordu, görünür olan aktör yeni varlık. Senaryoda ayar yok: `"zirh": "omer"` yeterli.
  - **Zisa'nın büyü işareti (2026-11-28, `arac/alin.py`, kilit `test/alin.mjs`; 4. madde):** aktörde `"alin": true` (yalnız `zisa.png`; perçem ve alın onun skininden ölçüldü):
    - Perçem şapka katmanının önündeki 1–6. sütun: altı ayrı tel, menteşe taç bandının altında. Dinlenmede skinin bire bir aynısı (gövdeye perçemi silinmiş skin kopyası giydirilir; kullanıcının dosyası değişmez).
    - Alının 6 × 3 pikselinde Tanrıça sembolü `)(`: 48 × 24, mor (açık çekirdek, mor gövde, koyu kenar).
    - `{"t", "aktor": "z", "buyu": sn}` koruma büyüsü: sembol parlar, alnın önünde mor ışık yüze vurur, teller ~21° öne-yukarı kalkar ve yanlara açılır (içteki çift 26°, sonraki 19°, dıştaki 11°), titrer; giriş 0,25 sn, iniş 0,35 sn. `"percem": false` Ender bıçakları: perçem kalkmaz, teller sembolün renginde hafifçe ışır (ortadakiler en çok). Ses: yumuşak vızıltı. Alınsız aktöre `buyu` HATA.
    - Doku ağzı zaten vardı (Zisa'da 7. satır, gözleri 6. satırda); değişmedi.
  - aktörün başlangıç `"bak"`ı bir nokta da olabilir (v7.99.16; eskiden sessizce yok sayılıyordu);
  - `diz: true` (v7.99.15): bacak uyluk + baldır, diz açısı Epic Fight'ın (`wom_cevir.py --diz`; dövüş setlerinin bütün duruş ve vuruşlarında). Yazılmazsa eski düz bacak; oyundaki model değişmez.
  - İnce kol (v7.99.15, Alex tipi, 3 px): skin ince kolluysa model `aktor_ince.geo.json`, kollar kendi pivotlarında (y 21,5) döner. Yazılmazsa skinden oyundaki ölçüyle anlaşılır (`kol_uret.aktor_ince_mi`: sağ kolun 4. sütunu boş); `ince: true`/`false` elle, `form` ile birlikte hata. Bugün ince olan tek skin Zisa'nınki; 1. bölümün skinleri geniş, çizimleri değişmedi.
- Yok:
  - ağız ve yüz ifadesi;
  - golem modeli;
  - yaratıkta dövüş seti;
  - kâğıt, kitap ve el fenerinden başka eşya.

**Sahne**
- Hazır:
  - **orman:** çimen, açıklığın dışında ağaçlar, çukur, gökyüzü (Blender 5.2'de fiilen `MULTIPLE_SCATTERING`, aşağıda "2. bölümden önce açık"), güneş ve ay; `isik` anahtarlarıyla sabahtan geceye geçiş;
  - **oda:** deepslate oda, açılan kapı, bembeyaz dış, ışık hüzmesi, sis, toz, iki göz, kötünün karanlığı. Kötü yerinden oynayamaz.
- **Blok mekânlar (v7.99.16, senaryoda `"mekan": "bataklik"`, `"hanedan"` ya da `"lav_koyu"`; `arac/mekan.py`, kilit `test/mekan.mjs`):**
  - **bataklık ve cadının kulübesi** (`arac/kulube.py`, önizleme `arac/kulube_onizle.py`, kilit `test/kulube.mjs`): ölçülen kulübe + kırmızı yatak ve kitaplık, Minecraft'ın bataklık renkleri ve bataklık meşesi, havuzlar, nilüfer, sarmaşık, mor geçit;
  - **hanedan** (`arac/hanedan.py`, `hanedan_onizle.py`). Köylüler filmde henüz çizilmiyor (yalnız önizlemede).
  - **Köylü (2026-11-29, `arac/koylu_film.py`, kilit `test/koylu_film.mjs`; 8. madde, 5. sahne: Pipos köylüleri kurtarıyor):** aktörde `"yaratik": "koylu"`, isteğe bağlı `"tip"` (biyom, varsayılan plains), `"meslek"` (none), `"seviye"` (stone). Model `koylu.py`'ninki (Java'dan okunan, 0,9375 ölçek), dokusu `$KOYLU_DOKU` katmanlarından çizim anında birleşir (şapka kuralı dahil; paletli PNG'yi okuyan saf Python okuyucu). Yürüme oyunun (`VillagerModel.setupAnim`): bacaklar tam hızda ±40°, baş bakışa döner, kollar kavuşmuş. Hızı yaratıklar gibi senaryodan (`git`, `kos`, `adim`). Blok mekânda `"kat": 1` (hanedanın zemini 1,0'da; yazılmazsa 0,6 blokluk adımla yola çıkamaz).
  - **Lav koyu ve Nether (2026-12-05, `arac/lav_koyu.py`, kilit `test/piglin_lav.mjs`; 3. bölümde anlaşılacak sahne, kullanıcı: *"lavın altında da Satanachia'nın iskeletinin bazı bölgelerini görüyoruz"*):** `"mekan": "lav_koyu"`. Netherrack kıyı, 3–4 blok derin lav gölü (yüzeyi kıyıdan 2 px aşağıda, 14/16), magma ve netherrack taban, kıyıda çakıl, uzakta ruh kumu ve alçak tepecikler. Mekân bilgisinde `"boyut": "nether"` olunca `nether_kur`: gök ve güneş yok, arka plan biyomun sis rengi (`nether_wastes` #330808); Nether sisi senaryonun `"atmosfer"`'iyle (10 → 96 blok, `the_nether.json`). Lav dokusu oyundaki gibi akar (`lav_canlandir`: 20 kare, kare başına 2 tik, 0..19..1 gidip gelen; `.mcmeta`), yüzeyi ışır (`LAV_ISIK`). **Lav altı görüşü** (`lav_hacmi_kur`): lav sütunlarını kaplayan kutuda soğurma + ışıma hacmi, renk oyunun lav sisi (0x991A00, `LavaFogEnvironment`). **Filmin kuralı:** görüş ateşe dayanıklılıktaki gibi 5 blok (oyunda 1 blokta hiçbir şey görünmez); oyunun sisi doğrusal, hacim üstel, yoğunluk 0,3 ile 2 ve 3 blokta oyunla aynı oran (test). **Satanachia'nın iskeleti** (`iskelet_kur`; iri insan, 1,5 kat, voksel; yüz başına kemik / is / kor rengi, kor ışır): kıyı duvarına sırtını vermiş oturuyor, sağ kolu kıyıya uzanmış, orta parmağı toprağın tam 3 px üstüne çıkıyor (`lav_koyu.takilma_noktasi`, çapanın takıldığı yer); kafatası kopmuş, tabana yarı gömülü, yüzü lav altı kamerasına; sol bacak yok. Duruş, renkler, koyun biçimi **Claude'un önerisi**.
  - **Piglin (2026-12-05, `arac/piglin_film.py`, kilit `test/piglin_lav.mjs`):** aktörde `"yaratik": "piglin"`; model, kulak salınımı, savuruş ve boy Java 26.3'ten (REFERANS_MOJANG_KILAVUZ.md "Piglin"); elinde altın çapa (`"silah": false` gizler). Olaylar: `"capa": true` (6 tiklik savuruş; bel öne eğilir, **filmin kuralı**), `"takil": sn` (vuruş anında durur, çapa yerde takılı), `"cek": true` (0,5 sn çekiştirme; çapanın ucu ≤ 1,5 px kayar), `"birak": true` (çapa takıldığı yerde kalır, piglin 0,4 sn'de doğrulur), `"soru": sn` (başın üstünde oyunun yazı tipinden "?", gölgesiyle, kameraya döner). Çapanın ucunu bir noktaya oturtmak için piglinin yeri hesapla bulunur (baş eğimi dahil).
  - **Kapı (2026-11-29, `mekan.kapi_olaylari`; köylü eve kaçarken):** `{"t", "blok_kapi": [x, y, z], "ac": true|false}`, yer kapının ALT yarısı. İki yarı birlikte açılır, kapanır (`ZamanliMekan`'ın kalkış/geliş aralıkları; çizim ve zemin aynı yoldan), kapı sesi. Alt yarı olmayan yer, üst yarı ya da yanlış `ac` HATA. Kapalı kapıdan aktör geçebilir (film yatay blok çarpışması yapmıyor): açmadan önce geçirme.
  - **Ordu (2026-11-29, `arac/ordu.py`, kilit `test/ordu.mjs`; 5. madde):** senaryo düzeyinde `"ordu": [{"ad", "tur", "asama", "sayi", "merkez", "en", "derinlik", "yon", "aralik", "sapma", "bakis", "bekle", "tohum", "kat", "ilerle": [{"t": [t0, t1], "yol"}], "saldirgan"}]` yüzlerce yaratığı tek satırla kurar (üyeler `<ad>000`...). Izgara gözlerinin rastgele alt kümesi, her üye gözünde oynar; üyeler arası en az ara (zombi/iskelet/creeper 1,1, örümcek 1,6) gruplar ve yazılı aktörlerle de korunur. Blok mekânda her gözün ve ilerleme yolunun zemini ve baş yüksekliği denetlenir: ağaç, ev, sur gözü atlanır, yetmezse HATA. Bloklar bittiği yerde zemin çizilen ufuk düzlemi (2026-11-29, kullanıcı: *"orduyu azıcık daha büyüt, bayağı büyük olsun"*; hanedanda 0,9, merkezden 400 bloğa kadar; ötesi HATA); her üyenin `kat`'ı kendi zemini. Yürüyen üyenin yolu başka grupların üyelerine ≥ en az ara (ilk büyük ordu denemesinde öne yürüyen zombiler creeper grubuna girmiş, film aracı onları temas noktasında durdurmuştu: 19 `ani_kalkis`); gruplar yazıldığı sırayla yerleşir, duran grup önce yazılır. İlerlemede ön sıra önce kalkar (sıra başına 0,2 sn), hız herkese aynı, ara yolda daralmaz; yürüyüşte dönme olayı yok, beklerken ara sıra yön ± `bekle`. Üyeler senaryoya yazılmaz (`ordu.aktorler`, `ordu.olaylar`; film aracı, sürü ve ses oradan okur). Adım sesi grubun kök N'ine bölünür. Ölçüm (3 sn'lik sahnenin zaman çizelgesi): 1 yaratıkta 38 sn, 160 yaratıkta 40 sn, hanedanda 42 sn (süreyi pozların hesabı belirliyor); hareket denetimi 123 aktörde 0 bulgu. Büyük ordu (780 yaratık, 6 sn): hareket denetimi 2 dk 20 sn, 0 bulgu; Blender'da kurulum + 1280×720 16 örnekli bir kare 5 dk.
  - Aktör bloklara basar (yatak 9/16, basamak yarım yarım, kulübenin içindeki aktör çatıya basmaz); başlangıç yüksekliği `"kat"`. Senaryo eksenleri Blender'ın: Minecraft (x, z) → senaryo [x, -z].
  - Fener, meşale ve geçit doku rengiyle ışır (`mekan_kur`'un kendi malzemesi; `doku_malzemesi`'ne dokunulmadı).
  - Ufuk ortası boş: bataklıkta kare çerçeve, hanedanda surdan başlayan halka.
  - **Zamanla değişen bloklar (2026-11-25, `mekan.ZamanliMekan`):** senaryoda `patla` varsa kırılan bloklar o anda kalkar, moloz belirir; zemin, görüş ve kamera denetimi o anın bloklarına bakar. Patlamanın çevresinde zeminin altı toprak (3 kat) ve taşla doldurulur, taş yapının altı taş temel (hanedanın zemini tek kat, çukur boşluğa açılıyordu). Patlamalı senaryoda halka ufuk zemin bloklarının bittiği yere (hanedanda 109,6) çekilir: sur dışındaki çukuru örtmesin, blokların üstünde görünüş aynı.
  Blok kurucu (`arac/blok_kur.py`) bu iş için: biyom boyası, blok başına boya, ova dışında çimen yan yüzüne boyalı örtü, Nether geçidi, şerit dokularda (su, geçit) yalnız ilk kare.
- Yok:
  - Nether, zihin ortamı, karlı arazi (savaş odası var, aşağıda);
  - yağmur ve gök gürültülü yağmur (kar fırtınası var, aşağıda).
- **Kar örtüsü (2026-11-29, `arac/kar_ortusu.py`, kilit `test/kar_ortusu.mjs`; kullanıcı: *"karların yağmasına rağmen yerler hâlâ dümdüz"*):** senaryoda `"kar_ortusu": {"katman": 1}` (yalnız blok mekânda). Kural oyunun kodundan (REFERANS_MOJANG_KILAVUZ.md "Kar örtüsü"): her sütunun en üstteki bloğu üstte tam yüzlüyse (çimen, taş, yaprak, üst yarım basamak) ve üstündeki gözün blok ışığı < 10 ise üstüne 2 px kar; çimen karlı yan dokuya döner. **Filmin kuralı** (kullanıcı, seçenekli soruda *"Yollar, Çatılar"*): oyunda kar tutmayan merdivenli çatılar, alt yarım basamaklar ve toprak yollar da karlı (`FILM_KARLANAN`). Kar bloğun kendi kutularından üstü açık kalan yüzlere 2 px iner (merdivende üst basamağa da alt basamağın açık yarısına da, yolda 15/16 yüksekliğe); havada kar yok, test ölçüyor. Su, duvar (taş tuğla duvar), fenerin kendisi ve fenerin 5 blok çevresi karsız (fener çevresi seçeneklerde vardı, seçilmedi); çiçek ve ot olan sütuna kar yok. Kar katmanı altındaki blokla aynı çizim grubuna girer (patlamada birlikte kalkar). Ova düzlemi karın renginde. Kar zemin sayılmaz: tek katman oyunda da ayağı tutmuyor; bu yüzden yalnız 1 katman (oyunun varsayılanı). Hanedanda 39.381 sütunun 34.840'ı karlı (26.200 oyunun kuralıyla, 8.640 filmin kuralıyla): çimenin %71'i, en üstte görünen yolların 3.779 / 4.463'ü, çatı basamaklarının 3.952 / 4.190'ı; kalanlar fener ışığında.
- **Kar fırtınası (2026-11-25, `arac/firtina.py`, kilit `test/firtina.mjs`; senaryo düzeyinde `"firtina"`, plan başına yazılmaz):**
  - `"yogunluk": [[t, 0..1], ...]` (Ice-man koyulaştırır; parça parça doğrusal), `"gelis": "dogu"` ya da `[x, y]`.
  - **Kar:** kamerayla giden kutuda (40 × 40 × 24 blok) geometri düğümleriyle, taneler dünyaya bağlı; görünen tane sayısı yoğunlukla (12.000'e kadar), rüzgâr fırtınanın tersine 8 blok/sn, düşüş 4 blok/sn (tane başına ±%25). Kameraya 3 bloktan yakın tane gizli. **Çatının altına yağmaz (2026-12-03):** blok mekânda her sütunun en üst katı yüzeyinin (`mekan.cati_haritasi`; kapı, fener, çiçek sayılmaz) altındaki tane silinir; Minecraft'ta da yağış sütunun en üst engelinde durur. Patlamadan önceki bloklar sayılır (gediğin üstü duruyor).
  - **Gök:** fırtınanın geldiği yarı kararır (yoğunlukla), güneş söner (`isik` anahtarı yoksa; varsa güneşi `isik` yönetir). **Göğün kendi güneş diski fırtınada kapalı (2026-12-05):** fırtınada güneşi yalnız lamba temsil eder; fırtınasız senaryoda disk açık kalır (1. bölümün görünüşü).
  - **Fırtına duvarı:** fırtına yönünde 150°'lik yay, 150 blok yüksek, `"uzaklik": [[t, blok]]` ile yaklaşır; tabanda dolu, tepede seyrek, iki ucu solar; gölge düşürmez.
  - **Sis:** fırtına grisi, yoğunlukla koyulaşır (kompozitör). `atmosfer` ile birlikte yazılırsa HATA.
  - **Yıldırım:** `"yildirim": [{"t", "nokta": [x, y], "tohum"}]` ya da `{"sayi", "tohum"}` (duvarın yönünde, yoğunlukla ağırlıklı anlarda). Oyunun biçimi (8 × 16 blok, 2 dal, 4 toplanan katman) ve ömrü (ilk çakıştan sonra 1–3 yeniden çakış, her biri yeni biçim, her çakış 2 tik); çakışta gök ve sahne beyaz-mavi parlar. Gök gürültüsü ışıktan uzaklık / 343 sn sonra (filmin kuralı; oyunda anında), uzakta kısık.
  - **Ses:** rüzgâr yoğunlukla güçlenir.
  - elde meşale ve ateş ışığı (el feneri ve görünmeyen dolgu ışığı var, aşağıda).
- **Dolgu ışığı (v7.99.16):** senaryoda `"isiklar": [{"nokta", "guc", "renk", "yaricap", "t"}]` görünmeyen nokta ışığı (sinemadaki gibi); `t` verilirse yalnız o aralıkta yanar. Kulübenin içinde Barış'ın siyah kıyafeti ışıksız okunmuyordu.

**Yazı ve ses**
- Hazır:
  - **Yazı:** `soyle` (isim ve metin), `anlat`, `baslik` (ayrı siyah kart).
  - **Efekt sesleri** karelere oturuyor: adım, savurma, temas (yumruk, metal, tahta), kan, yer vuruşu, kırılma, fırlatma, düşüş, ışınlanma, kapı, kâğıt, donma vurgusu.
  - **Ortam sesi:** rüzgâr, cırcır böceği, oda uğultusu.
  - **Müzik:** tek parça ve susma aralıkları.
  - Seviye −14 LUFS; stem'ler ayrı veriliyor.
- Yok: ateş, buz, büyü ve kalkan sesleri; ikinci bir müzik parçası.
- **Beğen / abone çağrı animasyonu (2026-11-08, 2. tur; `arac/cagri_animasyon.py`, kilit `test/cagri.mjs`):** 6 sn, saydam. Minecraft arayüzü panelinde Barış'ın yüzü (tıklamada başını sallar, iki kez göz kırpar); üstünde sohbet satırı "<Barış> Beğen ve abone ol!"; piksel imleç kavisli yollarla beğen → ABONE OL → zil (üstüne gelinen düğme parlar; tıklamada halka, beğende kıvılcım ve "+1", abonede ışık süzülmesi, beyaz parlama, çizilen tik ve konfeti, zilde sallanma, ses dalgası ve "1" rozeti); sağ üstte "Başarım kazanıldı! / Kanala abone oldun!" bildirimi. Yazı tipi kendi piksel çizimimiz (Türk alfabesi tam, Minecraft gibi gölgeli); YouTube logosu ve Mojang yazı tipi/dokusu yok. Sesler: Kenney (CC0) kumaş ve zil + sentez tık, pop, 8-bit ezgi. Her şey altyazının üstünde (y ≤ 920), ekranın ortası hiç kapanmıyor. Filme: **her videoda kendiliğinden 3 kez** (kullanıcı, 2026-11-08; %15 / %50 / %85, üst üste binmez, kısa taslakta sığmayan atlanır, küçük çözünürlüklü taslakta ölçeklenir); yerleri elle `film_birlestir.py ... --cagri 12,40,70` (durdurmasız filmin saniyeleri, başlık kartı dahil), kapatmak `--cagri yok`; **animasyon gelince film durur** (kullanıcı, 2026-11-22): son kare 6 sn donar, film sesi susar, sonra kaldığı yerden sürer, kare atlanmaz, her çağrı videoyu 6 sn uzatır (`durdurma_filtre`); varsayılan an bir altyazının ortasına düşerse en yakın altyazısız ana kayar (ilk denemede Part 1'in üç anının ikisi cümle ortasındaydı); kendi kurgu programı için alfalı `cagri.mov` (ProRes 4444); `--zemin kare.png` ile herhangi bir karenin üstünde önizleme.

**Çizim ve denetim**
- Taslak seçenekleri:
  - `--onizleme` (yarım çözünürlük, 6 örnek);
  - `--adim N`, `--kare`, `--aralik`;
  - `motor: workbench` kodda var ama hiç ölçülmedi.
- Tam kalite: 1920×1080, 30 fps, 4096 örnek. Yarıda kalırsa kaldığı yerden sürer.
- Aynı senaryo her seferinde aynı hareketi verir: taslakta görülen dövüş tam kalitede bire bir aynı oynar (`blender_film.mjs`).
- Blender'sız denetim: `kamera_denetim` (9 kural), `zemin_denetim`, tek kare dönüş süzgeci.
- **Yazı ekleri — çizimden sonra altyazı (2026-11-22, `film_birlestir.yazi_ekleri`, kilit `test/yazi_eki.mjs`):** `film/yazi_ekleri/*.json` içinde senaryonun adıyla yazılan iç ses, anlatıcı ya da ağzı görünmeyen birinin konuşması, birleştirmede çizimin `yazilar.json`'una eklenir. Kareler ve senaryo değişmez, yeniden çizim yok. Sahneden taşan ya da başka bir satırla çakışan satır hata verir (altyazı onu sessizce keserdi). Ek konuşmada (`soyle`) `isim` ve `neden` zorunlu; ağzı görünen karakter için kullanılmaz, çünkü senaryodaki `soyle` ağız ve konuşma hareketi çizdirir. Biçim: iç ses gri ve parantezli, anlatıcı gri, konuşma beyaz ve sarı isimli. İlk kullanım: 2. bölüm Part 1'in 14 satırı (kullanıcı onayladı).
- Denetim paftası (v7.99.15, `denetim_pafta.py`): çizimden ya da videodan çekim çekim kare numaralı pafta; altyazı her karenin altında. Bütün kareyi bozan tek karelik hatayı (siyah kare, ışık titremesi, başka yerden gelmiş kare) ölçüp kırmızı çerçeveyle gösterir. Yerel tek kare hatasını aramaz. Gemini'nin denetimi bunun üstüne kurulu (`GEMINI_ISCI.md`).

**Dövüş hissi ve efektleri (2026-11-08, kullanıcı: "daha fazla araştır, hepsini ekle")**
Yöntem `REFERANS_DOVUS_KOREOGRAFI.md` §62–§74. **Yeni her dövüş senaryosu
`"vurus_donmasi": true` ve `"darbe_vurgusu": true` taşır**; ikisi de yazılmazsa
film bire bir eskisi (1. bölüm ve Part 1 bayraksız, testler kilitliyor).
- Hazır (bayrakla):
  - **Vuruş donması** (`vurus_donmasi`): temas karesinden sonra bütün sahne durur; kare sayısı saldıranın kimlik ağırlığından (hafif 1, orta 2, ağır 3; savunulan 1; Saldırı II +1). `test/vurus_donmasi.mjs`.
  - **Darbe vurgusu** (`darbe_vurgusu`): travma modeli kamera sarsıntısı (ağırlıkla, düzgün gürültü, vuruş yönüne eğilimli, donma boyunca da söner); ağır vuruşta temas ışığı; kıvılcım sayısı ağırlıkla; savrulma sesi temastan 2/4/6 kare önce, darbe sesi katmanlı ve arka arkaya aynı değil; **sıralı ırkilme** (gövde → kollar → baş, baş ~2 kare sonra). `test/darbe_vurgusu.mjs`, `test/dovus_efekt.mjs` 7.
  - **Dövüş planı denetimi** (`kamera_denetim.py` 10–11): temastan önceki 6 karede kesme yok; ilk vuruşta iki taraf kadrajda. `test/dovus_denetim.mjs`.
- Hazır (olayla, `arac/dovus_efekt.py`, `test/dovus_efekt.mjs`):
  - **İşaret:** `{"t", "efekt": "isaret", "nokta", "sure": 0.35, "renk", "boyut", "cizgi": [x, y]}` — noktada büyüyen parıltı ve ışık, bırakışta tepe, 0,12 sn'de söner; `cizgi` verilirse yerde hedefe ilerleyen çizgi (buz çizgisi). Ses: yükselen vızıltı.
  - **Cam kırılması:** `{"efekt": "cam_kir", "nokta", "genislik", "yukseklik", "normal": [x, y], "tohum", "butun": true}` — levha 1/4 blokluk parçalara ayrılır, darbe yönünde balistik uçar, yerde kalır. **Blok mekânda (2026-11-30, 9. madde, `arac/kirilma.py`):** `{"t", "blok_kir": [[x, y, z], ...], "aktor" ya da "yon": [x, y], "tohum"}` blokları o anda mekândan kaldırır (`mekan.ZamanliMekan`; zemin, görüş, kamera denetimi ve çizim o anın bloklarına bakar). Camlar tek levha `cam_kir` (bütün yok; normal camdan aktörün tersine ya da `yon`; tek düzlemde olmalı): her parça kendi düştüğü yerin zeminine iner (çiçek kutusu, yol, çimen), yana açılan parça pervaza değince yanal hareketi kalır. Öteki bloklar (saksı) oyunun kırılma parçacıklarıyla dağılır (her eksen en az 2 bölme, ömür 4–40 tik, kenar 0,1–0,2, kameraya dönük, rengi dokunun 0,6'sı). Boş yer, kapı ya da aynı bloğu iki kez kırmak çizimden önce HATA. Ses: cam `cam_kir`'in sesi, saksı kısa taş kırılması.
  - **Patlama (creeper):** `{"efekt": "patlama", "nokta", "guc", "tohum", "doku"}` — güçlü kısa ışık, büyüyüp sönen gri-beyaz küp duman, uçan bloklar, kamera sarsıntısı, boğuk patlama sesi.
  - **Darbe karesi:** `{"efekt": "darbe_karesi", "kare": 1-3, "ters": false}` — yüksek kontrastlı siyah-beyaz kare(ler). Yalnız adı konmuş doruk vuruşlarına (§64); karar sahne yazılırken.
  - **Sürü düzeni:** senaryoda `"suru": {"hedef", "uyeler", "t": [t0, t1], "tohum", "yaricap": 3.2, "tempo": 1.5}` — hedefin vuruş menzilinde aynı anda tek saldıran; sıradaki halkadan içeri adım atar; ötekiler halkada kendi hızıyla dolaşır, durunca hedefe döner (`"varinca_bak"` — `git` olayına da yazılabilir). **Sınır:** halka hedefin BAŞLANGIÇ konumuna kurulur; sürü aralığında hedef yerinde kalmalı.
  - **Sis perdesi:** senaryo düzeyinde `"atmosfer": {"yogunluk", "renk", "baslangic", "derinlik", "egri"}` (kompozitörde mist geçişi). Plan başına yazılamaz (süreklilik, §54); kar zaten senaryo değeri.
  - **Siluet paftası:** `denetim_pafta.py --gri` (renk atılır, kontrast açılır).
- Deneme çizimi (2026-11-08, 640×360, düşük örnek): altı efekt çöktmeden çizildi; sis, patlama, darbe karesi, yer çizgisi göründü. **İşaret küresi aydınlık, beyaza yakın gökyüzünün önünde seçilmiyor** (ışıma 20 → 2'ye indirildi, nesne ölçüldü, yerinde); karanlık ve fırtınalı sahnede ilk dövüş önizlemesinde bakılacak.

## 1. bölümde ne kullanıldı

- **Dövüş:** 17 vuruş, 4 savunma, 3 kaçış.
- **Kamera:** 40 çekim: `elle` 12, `omuz` 8, `yan` 6, `genis` 5, `dusuk` 4, `yakin_on` 3, `goz` 1, `ust` 1.
- **Hiç kullanılmayanlar:** `yorunge`, `takip`, `yakin`, `gecis` (bütün geçişler sert kesme) ve `efekt` olayı.
- **Ağır çekim ve donma:** yalnız iki delen darbede (57,0 ve 63,7 sn).

## Geçmiş hatalar ve onları yakalayan katman

**Kamera denetimi** (kilit: `kamera_denetim.mjs`)
- İlk koşuda 399 sorunlu kare: aktörler birbirinin içinden geçiyordu, 180° kuralı a/b sırasıyla bozuluyordu, yakın planda yüz kadrajı taşıyordu.
- Hamle ve çarpışma çözümü aktörü bir karede ışınlıyordu (1,7 blok).
- Dövüş v2'de fırlatmadan sonra alçak açı Barış'ı kadraj dışına atıyordu; kaçışta geniş açı 0,8 blok sıçrıyordu.

**Önizleme karesi** (betik "0 sorun" derken bulunanlar)
- Ufuk düzlemi çukuru örtüyordu.
- Bir aktör ötekini kapatıyordu. ORTME/ONPLAN kuralları buradan çıktı.
- POV kamerası kafanın içindeydi: ~1 sn gri boşluk.
- Final sahnesi simsiyahtı; kâğıt görünmüyordu.
- Hamle, Barış'ı rakibin içinden geçiriyordu.
- Sönmeyen kıvılcımlar görüntüyü kaplıyordu.
- `adim` adlı bir değişken `--adim`'i ezip 7 karede bir çiziyordu.
- AgX renkleri soldurdu.
- Odada göz kafanın içinde kaldı, taç karanlıkta parladı.
- Thomas kafası 180° ters oturdu.
- Form rakibin içine giriyordu.
- Dövüş v2'de beş kadraj hatası ve çizimi ilk karede çökerten `KeyError`.
- Zisa'nın ince kollu skini 4 px kollu modele giydiriliyordu: kolun boş dış sütunu kenarda kırık bir şerit olarak görünüyordu (kilit: `ince_kol.mjs`).
- Kulübe sahnesi denemesi (v7.99.16, kilit: `kulube_sahne.mjs`): iç mekân ışıksız kaldı, Barış'ın siyah kıyafeti zeminle birleşti (dolgu ışığı eklendi); aktör tanımındaki `"bak": [x, y]` sessizce yok sayıldı, Barış kitaplığa değil duvara uzandı; kapalı kitapla okumak garip durdu ve kol -80'de kitap yüzü kapattı (açık kitap, göğüs hizası); ayakucundaki kamera doğrulan Barış'ın sırtını gösterdi.
- Part 1 önizlemesi, kullanıcının bulduğu üç hata (v7.99.16, kilit: `part1_parcalar.mjs` 10–12. bölüm): Barış doğrulurken bir an kalkıp geri yattı (`dus` sönerken `dogrul` giriyordu, ikisi tabanın üstüne yarım yarım karışınca arada ayakta duruş %31 göründü; poz devri); POV'da cadının başı hep yana baktı (baş en yakın aktörün KÖKÜNE, ayakta göz hizasında bakıyordu, yani yerde yatan Barış'ın ayaklarının üstündeki boşluğa; `bak_bas` + önüne zayıf dolgu ışığı, yüz arkadaki tek ışıkta karanlıktı); cadı geçide yanından girdi, düzeltince de iniş kayması onu 0,3 blok ileri taşıyıp mor yüzün ARKASINA geçirdi ve parlamadan önce kayboldu (zıplayış obsidyenin üstüne, kayma bitince mor yüzün önünde durur).
- Part 1 önizleme denetimi (v7.99.16, kilit: `part1_parcalar.mjs` 9. bölüm): askerin 103 harflik cümlesi ekrana sığmıyordu ve süresi Ömer'in "Tamam."ına taşıyıp ikisi aynı satıra üst üste basıldı. Altyazı artık sığmazsa iki satır (`altyazi_satirlari`), bir konuşmanın altyazısı sonraki konuşma başlayınca biter; senaryoda Ömer'in cevabı okuma süresinden sonraya alındı.
- Part 1 denemeleri (v7.99.16, kilit: `part1_parcalar.mjs`): POV'da bulanıklık f/0,5'te her şeyi lapaya çevirdi (f/0,8, odak 0,45 m); `"adim"` hızdır (blok/sn), 0,8 verilince cadı ağır çekimde yürüdü; çömelen cadı kameranın içine girdi (ayakta kalıp eğiliyor); yürürken verilen `"bak"` yürüyüşün yönüyle ezildi (varıştan sonra verilir); kale tepede, oyunculara `kat` yazılmayınca yerin altında kaldılar; köşe kulesinin duvarı odanın köşesine giriyor, ilk kamera onun içinde kaldı; sancak kumaşının iki ters yüzü üst üste binip simsiyah çıktı (tek yüz); gece–sabah kesmesi tek senaryoda temiz olmuyor (ışık anahtarları 7 karede bir, yumuşak), Part 1 beş dosyaya bölündü.
- Ruh küresi denemesi (v7.99.16, kilit: `ruh_kure.mjs`): ilk çizimde Blender düştü (sıfıra yakın ölçekli hacim, openvdb "Non-zero scale values required"; ölçek tabanda kalıyor, nesne gizleniyor); büyük parlak çekirdek bilye gibi durdu, duman soluk gri sis gibi kaldı (çekirdek küçültüldü ve matlaştı, duman siyah ve yoğun); gece kara küre görünmedi, kızıl parıltı tek başına kırmızı bir top yaptı (közler dumanın içine alındı); yol anahtar noktalar arasında süreler eşit değilken her noktada hızı 1,4 blok/sn sıçratıyordu (düz Catmull-Rom; zamana göre teğet). Klibin son saniyesi neredeyse kapkara çıktı: dolgu ışığının `t` aralığı Blender 5.2'de hiç sabitlenmemiş, ışık 3 sn boyunca yavaş yavaş sönmüş. Blender 5'te `action.fcurves` yok, eski kod onu `hasattr` ile sorup sessizce boş liste alıyordu (`egriler()`; kilit: `kulube_sahne.mjs` 7. bölüm).
- Bataklıkta ilk film denemesi (v7.99.16, kilit: `mekan.mjs`): kamera sarkan sarmaşıkların arasına düştü, kare kapandı, denetim "0 sorun" dedi (sarmaşık görüşü kesen sayılmıyordu; çekimin konusu da yazılmamıştı). İlk zıplama 0,89 blok çıktı (sürekli zamanlı hesap; Minecraft 1,25) ve hedefi 0,26 blok aştı (yatay hareket bir kare erken başlıyordu).
- Bataklık önizlemesi (v7.99.16, kilit: `kulube.mjs`): ufuk düzlemi havuzların suyunu örtüyordu (hanedanda da tarla sularını); su dokusu 32 karelik şerit hâlinde bir bloğa sıkışıyordu; çimen yan dokusundaki hazır ova yeşili havuz kenarlarında parlak çizgi oluyordu, örtü konunca kuzey yüzleri "ön" sayıldığı için örtüsüz kaldı; kapının önüne sarmaşık sarkıyordu.

**Kullanıcının izlemesi**
- Tırpan tutuşu: sağ el 10–18 px kayıktı (kilit: `tutus.mjs`, `silah_govde.mjs`).
- Kâğıtla el arasında boşluk vardı.
- Dört göz çizilmişti, istenen iki gözdü.
- Tam kalitede elde beyaz tahta görünüyordu: kâğıdın ilk karesine anahtar yazılmamıştı (kilit: `blender_film.mjs`).
- Part 2'de dövüş dengesizdi (8 saldırıya 4).
- Part 2'de kötünün bedeni yoktu ve griydi (kilit: `kotu_karanlik.mjs`).
- Part 2'de aktörler havada yatıyor ve yürüyordu (kilit: `zemin.mjs`).
- Topuz önizlemesinde "ayaklar yerden kesiliyor" (2026-10-18): dizsiz bacak eğilince yere tek köşesiyle basıyordu (asanın `staff_auto_3`'ü: destek bacağı 25° eğik, tabanın öbür köşeleri 1–2 px havada). Dizli bacakla kapandı (kilit: `diz.mjs`). Asanın `kingkong`'unda beden inişten sonra 2,1 px havada kalıyor (aşağıda, açık).

**Tam kalite çıktının uzun denetimi**
- 849, 900 ve 945. karelerde tek kare 18° dönüş vardı; El-Harkos kopyalara dönmüyordu. Sebep takılan yürüyüş (kilit: `tek_kare_donus.mjs`).
- Açılış kıpırdamıyordu.
- Renk BT.601'le kodlanıyordu (kilit: `renk_kodlama.mjs`).
- Ses: −11,3 LUFS, −80 LUFS rüzgâr, sessiz anda +20 dB yükselme, iki kez AAC kodlama, sonda tık (kilit: `ses_seviye.mjs`, `ses_kenar.mjs`).
- Birleştirmede Part 2'nin son karesi düşüyordu (kilit: `ses_dilim.mjs`).

**Silah ölçümü** (çizimden önce, `topuz.mjs`)
- Demir asada el sap boyunca 5–26 px kayıyordu; 17 px'lik topuzda yumruk silahın dışına çıkardı. Asa beş vuruşun üçünde sapın arka ucuyla vuruyor, sol yumruk sapın 14–16 px gerisini tutuyordu (görünmeyen bir sap).
- Çarpışma düzeltmesi yalnız küplerin orta çizgisine bakıyordu, köşeleri 0,9 px kaçırıyordu (`silah_kose`).
- Uzun kılıçta topuz beş vuruşun beşinde bedene giriyordu (düzeltmesiz toplam 2,5 sn, havada vuruşta kafada 3,6 px, `auto1`'in bitişinde yumruk gövdede). Sıfırdan çözüm derin batmada takılıyordu: itmeler birbirini götürüyor (`auto1` t=0,7: tork 8°'de durdu, kaba arama 37°'de temiz). İzlemeyle temizlemek kolu 48°, bileği 50° çeviriyordu.
- On bir set topuzun modeliyle, düzeltmesiz ölçüldü (bedene 0,5 px'ten derin batma süresi, toplam): balta 0,95 sn, asa 1,3, herrscher 1,6, uzun kılıç 2,5, Epic Fight tek elli kılıç 2,5, nova 2,65, evil_tachi 3,35, solar 5,1, antitheus 5,4, ruine 6,15, satsujin 8,6. Balta dört vuruşun dördünde başı önde, sol el sapı hiç tutmuyor; Epic Fight Minecraft'ın topuzunu da balta sayıyor. Kullanıcı baltayı seçti (2026-10-19).
- Baltadan türetilmiş topuz: en derin batma 0,40 px (eşik 0,5); düzeltme kolda en çok 35° (yalnız `axe_auto2`'nin kalkışı: düzeltmesiz topuz kafanın içinden 2,5 px geçiyordu, 0,35 sn'de sıfıra iner), bilekte en çok 25,6°. Bekleme duruşu baltanınkiyle bire bir.

**Süre ölçümü**
- Tek tek anahtar kare yazmak sahne kurulumunu 12 dk yapıyordu; anahtarlar toplu yazılıyor.
- Ağaçlar küp küp nesneydi; tek örgüye birleştirildi.

**Bulut işçisi**
- Kompozitör GPU/EGL istedi, oda işçisi durdu; kompozitör CPU'ya alındı.
- İşçi eski kodla çizilmiş kareyi "var" saydı; kareye `.girdi` imzası eklendi (kilit: `cizim_dagit.mjs`).

**Çizilen karelerin incelemesi** (2026-11-08, kullanıcı: *"her birini ciddi olarak incele"*; 2. bölüm Part 1'in o ana kadar çizilen 919 karesi: orman 316, ruh 284, kulübe 319)
- Yöntem: her kare gizli depodan açılıp kayıttaki piksel md5'iyle karşılaştırıldı (hepsi tuttu); tam çözünürlükte boyut, saydamlık, siyah/beyaz/mor (eksik doku), parlak nokta, gürültü ve önceki kareyle fark ölçüldü, aynı çekimde komşu karelerden sapan işaretlendi; her kare küçük paftada gözle, şüpheliler ve eski hata anları tam boyutta incelendi.
- **Ruh sahnesinin son karesi (284) karardı:** kulübenin dolgu ışığı 6,41–9,81 yazılı, sahne 9,41'de bitiyor; `kare_bul` bitişi son kareye kırptığı için ışığın sönme anahtarı son kareye yazılıyordu. Aynı kalıp karda da vardı (`kar` aralığı sona kadarsa son karede kayboluyordu; kulübenin 619. karesi) ve orman 316'da (kararmanın altında görünmüyor). Sebep kod; hiçbir test ışığın/karın son karedeki durumuna bakmıyordu. Düzeltme: `aralik_anahtarlari` (bitiş sahnenin son anına ya da sonrasına düşüyorsa kapanma anahtarı yazılmaz); kilit `part1_parcalar.mjs` 14 (mutasyonla ısırıyor). Çizilmiş 284: **kullanıcının kararı (2026-11-08) birleştirmede yerine 283 konur**, yeniden çizilmez.
- **Kameranın dibinden geçen kar tanesi** (2026-11-08, ikinci inceleme; kulübenin 3. çekimi, kareler 534–562 ≈ 1 sn): bir kar tanesi kameranın 0,6–0,86 m önünden geçiyor, ekranda 150–218 px'lik keskin beyaz küp oluyor (düşen bir blok sanılır). Nasıl: `kar_kur` taneleri `merkez` çevresindeki alana dağıtıyor, kameranın bulunduğu yer de bu alanın içinde; 7 cm'lik tane lense yaklaşınca büyüyor, alan derinliği kapalı olduğu için de bulanıklaşmıyor. Sebep kod (yakınlık sınırı yoktu). Neden yakalanmadı: hiçbir denetim tanenin kameraya uzaklığına bakmıyordu; ölçüm tabanlı kare incelemesi de yakalamadı (parlaklık ortalaması az değişiyor), paftada gözle görüldü. Kesin liste hesapla çıkarıldı (tane yolu ve kamera belirli): yalnız bu 29 karede 80 px'i aşan tane var; öteki karlı karelerde en büyük tane ~80 px. Düzeltme: kameraya `KAR_YAKIN` (1,5 blok) içindeki tane o karede gizlenir (`kar_gizli_kareler`); kilit `part1_parcalar.mjs` 15. Çizilmiş/çizilecek 29 kare eski kodla (işçiler `5a5a34a`'da): karar kullanıcının.
- **Ruh sahnesinin ışınlanma parçaları beyaza yakın** (86–97): kodda mor (ışıma 25), renk doyup beyaz küp gibi çıkıyor. 1. bölümdeki ışınlanma da böyleydi; yeni hata değil, kayıt.
- **Kulübede kitap başın üstünde beliriyor ve kayboluyor** (≈ 145–181 al, 286–322 koy): `kitap_al`/`kitap_koy` sol kolu sabit açıyla (öne-yukarı −118°) kaldırıyor, rafın gerçek yerine çözmüyor; Barış raftan ~1 blok uzakta ve kamera açısından kalkan kol yüzün önünden geçiyor; kitap kavrama anında el başın üstündeyken görünür oluyor. Okurken kitabın açık yüzü rafa dönük, izleyici yalnız kenarını görüyor. Sebep poz ve sahne kurulumu (render değil); denetimler kolun rafa ulaşıp ulaşmadığını ölçmüyor. Düzeltilmedi: **kullanıcının kararı (2026-11-08) olduğu gibi kalır** (yeniden çizim limit harcar). Yeni bir raftan kitap sahnesi yazılırsa kolun rafa uzanması önce ölçülmeli.
- Kasıtlı olup ölçünün işaretlediği: orman kararmaları (göz açılıp kapanması), ruhta portal çakması ve Barış–Çarpık değişimi (7,66–7,96), kulübede kar taneleri (parlak nokta sayısı), çekim geçişleri.

**Bütün Part 1'in incelemesi** (2026-11-22, kullanıcı: *"izleyicinin anormal bir şey görmesini istemem, sadece görsel açıdan"*; 2209 karenin hepsi, son 7 kare gelince onlar da; hepsi ardışık paftalarda tek tek, 24 kare/sayfa)
- Yöntem: yukarıdaki ölçümler + **tek kare titreme taraması**. Bir bölge (32×32 px) iki komşusundan da farklıysa, komşular birbirine benziyorsa ve çevresinde hareket yoksa işaretlenir; kesme anları ve eksik kareler dışarıda kalır. Komşu ±6 karenin ortancasıyla karşılaştıran ölçüm, küçük bir alanın tek karelik yanıp sönmesini kaçırıyordu; aşağıdaki ilk madde ancak bu taramayla bulundu. Zisa'nın 174 karesi ve girişin 175–364'ü ardışık paftada tek tek, öbürleri çekim çekim paftada, işaretli her kare de büyük kırpıntıyla gözden geçti. Part 1'in bütün kareleri aynı girdi durumuyla (`d84209974896a2cc`) çizilmiş; sahne içinde sürüm sıçraması yok.
- **Dış katmanlar eş düzlemli bindiriyor, yakın planda şerit yanıp sönüyor:**
  - Savaş 391–445 (yakın çekim): sağ omzun altındaki açık bant 55 karede 22 kez uzayıp kısalıyor. Titreyen uç 25 px; uzun olduğu kareler 397, 402, 405, 411, 416, 420, 422–423, 430–431, 435, 437–438, 442–444.
  - Giriş 310–317: Pipos yürüyüp dönerken bacaklarının ortasında koyu dikey şerit karede bir beliriyor (310, 311, 313, 315, 317).
  - Nasıl oluyor: `aktor.geo.json`'da ceket ve kol katmanı 0,25 şişirilmiş. İkisi x −4,25…−3,75 arasında (0,5 birim) üst üste biniyor ve ön yüzleri aynı düzlemde (z −2,25). Pantolonlar da −0,35…0,35 arasında (0,7 birim) aynı biçimde biniyor. Cycles eş düzlemli iki yüzden hangisini önde göstereceğini uzvun en küçük hareketiyle değiştiriyor.
  - Ölçü tutuyor: o yakın çekimde 1 birim ≈ 50 px, titreyen uç da 25 px.
  - Sebep: model ölçüsü. Bu, Minecraft oyuncu modelinin kendisi; oyunun çizicisi katmanları sırayla çizdiği için oyunda görünmüyor.
  - Neden yakalanmadı: hiçbir test eş düzlemli bindirmeye bakmıyor; kare ölçümü de alan küçük olduğu için kaçırdı.
  - **Düzeltildi, yalnız kod** (kullanıcının kararı, 2026-11-22: "B — yalnız kodu düzelt"; çizilmiş kareler yeniden çizilmez). Film aracı modeli okurken komşulara az farklı şişirme veriyor (`blender_film.dis_katman_ayir`, `DIS_KATMAN_PAY`): kollar +0,02, sağ pantolon +0,01, sol pantolon +0,03, sol bacak +0,01. En büyük pay 0,03 birim (~2 mm). Oyunun dosyası değişmez.
  - Geometri denetimi iki çifte daha rastladı: iki bacağın taban küpü (0,2 birim) ile ceket–pantolon bel şeridi ve kol–pantolon köşeleri. Düzeltme bunları da kapsıyor.
  - Bilerek ortak kalan tek yer dizin eklem düzlemi (y = 6): uyluk ve baldır orada buluşuyor, o yüzler içeride kalıyor.
  - Bundan sonra çizilen her kare bu geometriyle çıkar; 1. bölümün yeniden çizimi de dahil, fark yalnız şeritlerde.
  - Kilit: `dis_katman.mjs`. Ham modelde bindirmeler var; film modelinin altı çeşidinde yok. Mutasyonda tablo boşaltılınca, kol payı silinince, pantolonlar eşitlenince ve çağrı kaynaktan kaldırılınca test düşüyor.
- **Savaş 391–445, saçın tepesi:** saçın üst kenarı arkadaki parlak pencerenin önünde duruyor. Kenardaki beyaz boşluk ve ince çizgiler kare kare değişiyor. Muhtemel sebep şapka katmanının saydam pikselleri ve katmanla baş arasındaki 0,5 birimlik boşluk (pencere aradan görünüyor); doğrulanmadı.
- **Kulübe 404–418, ikinci yakın kar tanesi (küçük):** sol alt köşeden ~0,5 sn'de kadraj dışına düşüyor, en çok ~60–80 px, kameraya en yakın 2,07 m. Kar yolu ve kamera izinden hesaplandı: bütün kar aralığında 80 px'i aşan tek tane 534–562'deki (218 px); bu ikincisi eşiğin altında, yakın tane olarak okunuyor. `KAR_YAKIN` (1,5 m) bunu gizlemez; kayıt, düzeltilmedi.
- **Giriş 175–282, aşırı parlak:** omuz üstünden dışarı bakan çekimde gökyüzü bembeyaz. 255–282 arasında zırh da patlıyor: beyaz vizör gökyüzüne karışıyor, miğferin üstü havada duruyor gibi görünüyor; 277 soluk. Sebep ışık ve pozlama; ölçülmedi.
- **Kullanıcının kararı (2026-11-22): "Olduğu gibi kalsın."** Yukarıdaki kusurlar (yakın çekim şeritleri, saç tepesi, iki yakın kar tanesi, girişin parlaklığı) Part 1'in yayınlanan videosunda kalıyor. Kareleri yeniden çizmek ("B" kararıyla) ve yeniden çizmeden görüntü işlemeyle onarmak (2D onarım: temiz arka planla kapama, komşu karelerin sabit hâli, maskeli gökyüzü) önerildi; ikisi de istenmedi. Part 1 için bir daha önerilmez; kod düzeltmeleri (`dis_katman_ayir`, `KAR_YAKIN`) sonraki çizimlerde geçerli.
- Kasıtlı olup ölçünün işaretlediği:
  - Ruh 217–259: senaryodaki sarsıntı (`titreme` 7,21–8,61) ve Barış–Çarpık değişimi.
  - Ruh 91: portal parçacıkları.
  - Giriş: hızlı kol hareketi (177) ve kameranın dibinden geçen karakter (303–305).
  - **Kulübe 328:** başın yanında tek karelik beyaz şerit. Bu arkadaki pencere; dönen baş onu yalnız bu karede açıyor. Poz hesabı düzgün (baş 0,3°→0,3°→0,4°, gövde 139°→150°→159°), çizim doğru.

**Kod okunurken** (Part 2'nin önizlemesinden önce, 2026-12-03)
- **Fırtına karı iç mekâna yağıyordu:** Part 2'nin savaş odası (s4) ve Zisa'nın evi (s5) sahnelerinde fırtına açık, kamera odanın içinde. Kar kutusu (40 × 40 × 24) kamerayla gidiyor; tane yalnız sıra numarasıyla (yoğunluk) ve kameraya 3 bloktan yakınsa siliniyordu, bloklara hiç bakılmıyordu. Odanın içindeki, kameraya 3 bloktan uzak taneler çizilecekti. Sebep kod: fırtına 2026-11-25'te açık havada (sur, ova) kuruldu, o gün iç mekân çekimi yoktu. Neden yakalanmadı: `firtina.mjs` kar tanesinin yerine bakmıyordu; kar örtüsünün tersine (`kar_ortusu` blokların üstüne iniyor) fırtına karı mekândan habersizdi. Kod okunarak bulundu. Düzeltme: `mekan.cati_haritasi` + `firtina_kar_kur` çatının altındaki taneyi siliyor.
- **Kameranın dibindeki fırtına tanesi hiç gizlenmiyordu (2026-11-25'ten beri):** maskeli ilk önizlemede (savaş odası, kare 27) oda hâlâ karlıydı. Blender'da ölçüldü: 4000 tanenin 3439'unda örneklenen çatı yüksekliği o tanenin sütununa ait değildi. Sebep kod (geometri düğümleri): silme seçimi `SetPosition`'dan SONRA, taşınmış noktalarda hesaplanıyor; orada `Position` zaten dünyadaki yer. Seçim, konumu yeniden hesaplayan alanı (`son_`) kullandığı için taşıma ikinci kez uygulanıyor, soru başka bir yerde soruluyordu. Aynı alan "kameraya 3 bloktan yakın" kuralını da besliyordu: o kural kurulduğu günden beri rastgele taneleri siliyor, kameranın dibindekini bırakıyordu. 2026-11-25 önizlemesindeki "büyük beyaz küp" düzeltmesi yeniden çizilmediği için görülmedi. Fırtına henüz hiçbir yayın karesinde yok (1. bölümün karı `kar_kur`, nesne başına anahtar kare, bu hata onda yok). Düzeltme: seçim konumu yeniden okuyor (`yer_`). Ölçü: üç kamerada (savaş odası, Zisa'nın odası, sokak) çatı altında 0, kameraya 3 bloktan yakın 0 tane. Neden yakalanmadı: test yalnız fırtına ayarına bakıyordu, düğüm ağacına bakmıyordu.
- Kilit: `firtina.mjs` 7 (sütunun en altındaki blok alınınca, seçime katılmayınca ve `son_` yeniden bağlanınca düşüyor).

**Part 2 önizlemesi** (2026-12-03, 25 kare, çekim başına bir; senaryolar taslak, depoda değil)
- **Konusuz `elle` çekim denetlenmiyor:** 25 çekimin 18'i `elle` ve sabit bir noktaya bakıyordu; `a`/`b` yazılmadığı için `kamera_denetim` o çekimlerde hiçbir aktörü sınamadı ("0 sorun" anlamsızdı). Bulunanlar: Zisa'nın evinde geniş planda Barış kitaplığın arkasında (yalnız tırpanı görünüyor), son planda Barış kadraj dışında, "Evlere girin!" çekiminde Pipos ve köylüler kadraj dışında. Sebep senaryo (Claude yazdı); kural CLAUDE.md'de vardı (`elle` çekim `a`/`b` taşırsa denetim konu sayar). s5'te konular eklenince denetim iki şey daha buldu (dış çekim Barış duvarın arkasındayken başlıyordu; Barış 0,17 sn Zisa'nın arkasından geçiyor, bilerek bırakıldı).
- **Thomas planı yanlışlıkla silinmişti (kullanıcı buldu: "Thomas Rig kullanmıyor musun, ağızda ben kullan dedim"):** ilk önizleme "kamera planında goz=thomas var ama hiçbir aktörde goz ayarı yok" hatasıyla durdu. Claude, Barış'a göz ayarı eklemek yerine s1 ve s5'teki Thomas planını sildi; Barış'ın konuşmaları doku ağzına düştü. Bu, kullanıcının 2026-11-07 kararına ters (konuşma çekimleri `goz: "thomas"`, konuşanın 3B ağzı; yalnız Zisa doku ağzıyla, gözleri 6. satırda). Sebep senaryo. Neden yakalanmadı: `agiz.mjs` 6 bu kuralı ölçüyor ama yalnız `bolum2_p1_` dosyalarında; Part 2 taslakları scratchpad'de. Düzeltme: Barış (`#8cd2ff`, 5. satır), Mikami (`#306f8e`, 5. satır) ve asker (Part 1'deki ayar) Thomas gözlü; dört konuşmanın hepsi Thomas planında (ölçüldü: Thomas dışında konuşma karesi 0). Kilit: Part 2 depoya girerken `agiz.mjs` 6 `bolum2_p2_` dosyalarını da kapsayacak (Zisa istisna; Pipos'un maskesi kararı bekliyor).
- **Cam erken kırılıyor (s5):** `blok_kir` 7,9 sn'deydi, Barış pencereye 9,0 sn'de varıyor; cam kendiliğinden patlıyordu. Senaryo; denetimlerin hiçbiri olayın aktöre değip değmediğine bakmıyor. Düzeltildi: 8,9 sn.
- **Fırtınalı dış çekimlerde aşırı pozlama:** karlı zeminin %30–75'i doymuş beyaz (s2b, s3, s5 son plan), gök fırtınalı değil açık. İlk teşhis ("senaryonun pozlaması ve güneşi") **yanlıştı; ölçüm çürüttü** (2026-12-05, dört çekimden altı deneme karesi, −2 pozlamayla çizilip yazılımla pozlandı): güneş lambası 0,9'dan 0,25'e indirilince kare yalnız %1,5 karardı; −2 pozlamada bile dört karenin üçünde görüntünün %14–35'i doymuştu, yani hiçbir pozlama kurtarmıyordu. **Sebep kod:** göğün kendi güneş diski. Blender 5.2'nin varsayılan gökyüzü türü (`MULTIPLE_SCATTERING`, eski `NISHITA`) diskini açık getiriyor ve sahnenin asıl ışığı o; senaryodaki güneş lambası onun yanında küçük kalıyor. Fırtına göğün bir yarısını boyuyor ama diski söndürmüyordu. Çimenli 1. bölümde görünmedi: çimenin yansıtması düşük, kar ~0,95. Neden yakalanmadı: hiçbir test ışığı ölçmüyor; önizlemede "parlak" görüldü, sebebi ölçülmeden senaryoya yazıldı. Doğrulama: aynı karede yalnız disk kapatılınca −2'de doyma %31,9 → %0, pozlama 0'da da %0. Düzeltme: `firtina_gok_kur` diski kapatıyor (fırtına yoksa dokunmuyor). Kilit: `firtina.mjs` 8 (satır kaldırılınca düşüyor). Pozlama değeri kullanıcının kararı.
- **Pencereden doğuya bakış (s2a):** kale tepesi ovayı ve fırtına duvarını kapatıyor; gök kararması (yoğunluk 0,22–0,28) seçilmiyor. Kadraj kararı, düzeltilmedi.
- **Lav koyu, ilk önizleme (2026-12-05, onaysız taslak):** (1) uç yakın planı piglinin kolunun arkasından çekilmişti, çapa görünmüyordu; (2) çekiştirme planında piglin 64° eğik olduğu için başı kameranın dibindeydi, soru işareti kadrajın üstünde kesikti; (3) lav altı planı iskeletin yalnız kol/omurga sütununu yandan görüyordu. Üçü de senaryo (kamera yerleri); kamera denetimi (2) ve (3)'ü yakalamaz (soru işareti ve iskelet aktör değil). İkinci turda (4) kafatasının yüzü duvara bakıyordu: `lav_koyu.iskelet` yüz yönünü yanlış eksenden kuruyordu (kod). (5) Kemiklerin %12'si kor ve yarısı is rengindeydi, sisin içinde iskelet magma bloğu gibi okunuyordu (renk oranı; kemik %62, is %33, kor %5 yapıldı). (6) Leğen ve el çerçeveleri sol elliydi, yüzleri içe bakıyordu (kod; Cycles iki yüzü de çizdiği için görüntüde fark edilmedi, çerçeveler ölçülerek bulundu). Düzeltmeler kodda ve taslakta; test (4)–(6)'yı değil, takılma noktasını ve lavın içinde görünen parçaları ölçüyor.
- **Lav koyu, yanlış çapa (2026-12-06, kullanıcı örnek görselle düzeltti):** kullanıcı "piglin çapa atıyor" derken **gemi çapasını** kastetmişti; taslak da, sonradan yapılan görsel de Minecraft'ın **altın çapasını** (bahçe aleti) kullandı. Nasıl oluştu: Türkçede "çapa" iki şey; "çapa atmak" deyimi gemi çapasını gösteriyordu, ama Minecraft'ta bulunan eşya seçildi. Belirsizlik bu haritada açık soru olarak yazılmıştı, **sorulmadan** üretime geçildi (senaryo kararı; kod hatası değil). Neden hiçbir katman yakalamadı: test ve denetimler çapanın biçimini değil, ucunun kemiğe değdiğini ölçüyor; kelimenin anlamı makinenin sorabileceği bir şey değil. Ders: kullanıcının sözünde iki anlamlı bir nesne varsa üretimden önce sorulur. Düzeltme yapılmadı (kullanıcı: "neyse uğraşma").

**Dış iskeletle karşılaştırma**
- **Ömer'de dört göz (2026-11-07, kullanıcı buldu; savaş odası, 13,0 sn'den sona, Thomas ağzıyla "Tamam"):** Thomas iskeletinin gözleri yüzde sabit yükseklikte, Steve'in göz satırında (4. satır); Ömer'in skininde o satır kaş, gözleri 5. satırda. İskeletin göz yuvaları kaşın yerine açıldı, skine boyalı gözler altında kaldı. Sebep ölçü: skinin göz satırı iskeletinkiyle hiç karşılaştırılmamıştı (önceki Thomas skinlerinin gözü 4. satırdaydı); test göz rengini ölçüyor, yerini ölçmüyordu; önizlemeye bakarken Claude da kaçırdı. Düzeltme: aktörün `goz.satir` ayarı → `Eyes_UP_DOWN` (1 satır = kemikte 0,1; Blender'da ölçüldü: kemik −0,06 → göz 0,036 iner, ilk deneme 0,06 ile yarım kaldı). Kilit: `goz_thomas.mjs` 11, `agiz.mjs` 6 (Thomas gözü skinin göz satırında). Sınır: iskelet gözü en çok 5. satıra iner; Zisa (gözleri 6. satırda) Thomas kafasıyla konuşamaz, kod HATA verir. **İkinci tur (kullanıcı yakından baktı: "hâlâ var"):** satıra indirmek yetmedi; Thomas gözü ~0,9 px boyunda, boyalı gözün alt kenarı her gözün altında ince çizgi olarak kaldı. Düzeltme: Thomas kafasının skin kopyasında boyalı gözler tenle siliniyor (`boyali_gozler`: göz satırında tenden belirgin farklı pikseller; bizim kafa kendi resmini kullanıyor, değişmiyor). Ömer ve asker yakından çizildi, iz yok. Kilit: `goz_thomas.mjs` 12 (iki mutasyonla ısırıyor). Ders: düzeltilen kareye **yakından** bakılır; 960 px'lik karede ince çizgi gözden kaçtı.
- Bizim araç skinleri yatay aynalıyor. **Kullanıcının kararı (2026-11-02): aynı kalsın** (1. bölümle aynı görünüş).

**Ders:**
- Betik temiz derken karede hata çıktı: v7.99.10'da beş, dövüş v2'de beş.
- Part 2'nin üç hatası tam kalite çizimden sonra bulundu ve yeniden çizim gerekti.
- Bu yüzden sıra: Blender'sız denetim → her çekimden önizleme karesi → taslak video → tam kalite.

## 2. bölümden önce açık

- **Hilal Ay ve buz ordusu — BAĞLANDI (2026-11-24, `arac/yaratik_film.py`, kilit `test/yaratik_film.mjs`):** ayarlar yukarıda, "Karakter". Kalan ve bilinenler:
  1. Yaratığın dövüş seti yok; creeper patlaması ve gedik sonraki madde. Buz oku ve savuşturma 2026-11-25'te bağlandı (aşağıda).
  2. Hareket ve kamera denetimi yaratıklı senaryoda çalışıyor (deneme senaryosu 0 bulgu), ama yaratığı insan gibi ölçüyor (silindir, insan adımı).
  3. Film aracı "mirror"u uygulamıyor. Java'da aynalı olan parçalara (sol kol ve bacak, creeper'ın bacakları, örümceğin sol bacakları) ayrı UV verildi.
  4. Yarı saydam üst katmanlar var: zombinin buz kabuğu ve şapkası, iskeletin bilek ve incik kabuğu. İskeletin kaburga araları bilerek boş, içinde ışıyan buz kalbi duruyor. Cycles'ta saydamlık örnek ister.
  5. Zombinin sol bacağı 0,01 px şişik. Oyunun ölçüsünde bacaklar 0,2 px üst üste biniyor; ön yüzler aynı düzlemde olduğu için ışık o şeritte kendi gölgesine düşüyor ve iki bacak arasında siyah bir çizgi çıkıyordu (ilk önizlemede görüldü). Çare aktördekiyle aynı (`DIS_KATMAN_PAY["leftLeg"]`).
- **Buz okları ve savuşturma — BAĞLANDI (2026-11-25, `arac/ok_film.py`, kilit `test/ok_film.mjs`):** ayarlar yukarıda, "Hamle". Kalan ve bilinenler:
  1. Savuşturma oyunda yok, filmin kuralı. Savuşturan, oyundan gelen elsiz savunma duruşunu kullanıyor. Pipos'un kendi savuşturma hamlesi `DOVUS_KAPLAN_SANATI.md` onaylanınca yazılacak; taslakta yeni imza hareketi uydurulmadı.
  2. Hareket denetimi ok isabetinin geri itmesini `ani_kalkis` sayıyor: deneme senaryosunda 39,6 blok/sn², sınır 18. Bu, yakın dövüşteki darbe itmesiyle aynı açık madde (aşağıda) ve kararı ilk dövüş sahnesinde verilecek. Oyunda da her isabet hedefi iter.
  3. Kamera denetimi oku konu saymıyor. Okun nereden gelip nereye gittiğini plan seçer.
  4. Önizleme (2026-11-25, düşük örnek, 2 kare): savunma duruşu ve geri dönen ışıyan ok karede seçiliyor. Buz kırığı parçaları seçilmedi; gerçek sahnenin ilk önizlemesinde yakın planda bakılacak.
  5. Filmde olmayanlar: atış sapması (ıska için `sapma`), saplanan okun titremesi ve gövdeye saplı ok. İsabet eden ok kaybolur.
- **Can ve ölüm — BAĞLANDI (2026-11-29, `arac/olum.py`, kilit `test/olum.mjs`):** ayarlar yukarıda, "Hamle". Kalan ve bilinenler:
  1. Yalnız ok hasar veriyor. Yakın dövüşün (sur askerleri zombilere karşı, 7. madde) hasarı yazılmadı.
  2. İnsan aktörün canı yok; oka vurulan insan eskisi gibi darbe tepkisi ya da `dusur` alır, kırmızı yanmaz (1. bölüm bire bir).
  3. Ölüm sesi yok: oyundaki ölüm çığlığı Mojang sesi, kitaplığımızda karşılığı seçilmedi. Poof oyunda da sessiz.
  4. Koruma süresinde hasar vermeyen ok oyunda geri seker; filmde temas noktasında biter. Poof parçacıkları bloklara çarpmaz.
  5. Önizleme (2026-11-29, 1 kare, 960 × 540): yatan kırmızı creeper ve öbürünün pufu seçiliyor. İlk çizimde puf parçacıkları yere gölge düşürüyordu; kapatıldı.
- **İnsan okçu — BAĞLANDI (2026-11-29, `arac/yay_film.py`, kilit `test/okcu.mjs`):** ayarlar yukarıda, "Hamle". Kalan ve bilinenler:
  1. Nişan filmin kuralı: oyuncu elle nişan alır, filmde ok hedefe giden alçak yaydan gider; oyunun atış sapması (1,0) yok, ıska için `sapma`.
  2. Yalnız tam germe (1 sn, güç 1). Yarım germe ve yay kullanmadan bekleme dışında bir duruş (yürürken salınımın yarıya inmesi) yok: gerilmezken sağ kol sabit −18°.
  3. Okçunun kol duruşu kolları ezer: okçuya `dus` gibi bir film pozu verilirse kollar pozu izlemez. Part 2'de okçular yalnız atıyor.
  4. Önizleme (2026-11-29, 1 kare, 960 × 540): germede yay ellerin ucunda çapraz, boşta bel hizasında sağ elde. Yayın teli ve takılı ok bu çözünürlükte seçilmiyor; gerçek sahnenin önizlemesinde yakın planda bakılacak.
- **Kalkan — BAĞLANDI (2026-11-29, `arac/kalkan_film.py`, kilit `test/kalkan.mjs`):** ayarlar yukarıda, "Hamle". Kalan ve bilinenler:
  1. Kalkanla vuruş ("kalkanla it, kısa vur") yok: oyunda kalkan vurmaz; itme yalnız karşılanan saldıranın geri itilmesi. Kısa vuruş için askerin sağ eline silah gerekir, kararı sahne yazılırken.
  2. Blok ve ITEM duruşunda kolun animasyondaki salınımı sayılmıyor (oyunda `xRot × 0,5`): filmde kalkan kolu sabit.
  3. Zombinin vuruşu yalnız `saldir: "<hedef>"` yazılınca işlenir; yapay zekâ yok, kimin kime ne zaman vurduğu senaryoda.
  4. Önizleme (2026-11-29, 1 kare): kalkan sol elde, askerin önünde dik; karşılanan zombi havada.
- **Köylü ve kapı — BAĞLANDI (2026-11-29, `arac/koylu_film.py`, `mekan.kapi_olaylari`, kilit `test/koylu_film.mjs`):** ayarlar yukarıda, "Karakter". Kalan ve bilinenler:
  1. Kapıyı köylü kendisi açmıyor (oyunda `InteractWithDoor` açar, geçince kapatır): kapı olayları senaryoda.
  2. Mutsuz köylünün baş sallaması ve el sallaması yok; köylü ölünce oyunun devrilmesi ve pufu uygulanır (canı 20).
  3. Önizleme (2026-11-29, 2 kare): açık kapıdan eve giren köylü (sundurmanın gölgesinde) ve açıkta kütüphaneci.
- **Pencereden atlayış — BAĞLANDI (2026-11-30, `arac/kirilma.py`, `mekan.kir_olaylari`, `blender_film.ziplama_tavani`, kilit `test/pencere.mjs`):** ayarlar yukarıda, "Hareket" (tavana çarpma) ve "Dövüş hissi" (blok mekânda cam kırılması). Kalan ve bilinenler:
  1. Zisa'nın evi (`hanedan.zisa_evi`): Barış'ın kıracağı pencere A, dünyada camlar (−54, 6–7, −2…−1), önünde çiçek kutusu (−53, 5) ve iki saksı (−53, 6). Oda 2,94 blok; içeride boş zemin x −59'dan başlıyor (arka duvarda kitaplıklar; ilk deneme sahnesi oradan başlıyordu, test yakaladı). B penceresinin içinde sandık var.
  2. Deneme sahnesi (testte): koşu (5,6 blok/sn), denizliğe zıplayış (baş 7,987, tavan 8), iniş kayması onu çiçek kutusuna taşıyor, kutunun kenarından yürüyüp düşüyor, yola iniyor (diz çökmesi, ses). Hareket denetimi temiz, Barış hiçbir bloğa girmiyor. Koreografi (silahla kırış, sahnenin kamerası) Part 2 senaryosunda kurulacak; kullanıcının onayına gelecek.
  3. Üst sıradaki üç cam parçası çıkışta lentoyu (8,0) bir iki kare kenarından sıyırıyor (merkezleri 7,97–7,99): bırakıldı. Parçalar duvar yüzlerine çarpmıyor, yalnız pervaza ve zemine.
  4. Önizleme (2026-11-30, 2 kare): kırılmadan 0,3 sn sonra cam parçaları pencerenin önünde, kutunun kenarında iki küçük saksı parçacığı; Barış pencere boşluğunda denizlikte, kutuda düşmüş cam parçaları.
- **Piglin ve lav koyu — BAĞLANDI (2026-12-05, `arac/piglin_film.py`, `arac/lav_koyu.py`, kilit `test/piglin_lav.mjs`):** ayarlar yukarıda, "Blok mekânlar". Sahne taslağı (scratchpad, 14,3 sn, 7 çekim) **kullanıcının onayını bekliyor**: yeri (3. bölümün içinde mi, öncesinde ipucu mu) ve uzunluğu. **Çapa yanlış:** kullanıcı gemi çapasını kastetmiş (2026-12-06, SERI_SEZON1.md); filmdeki altın çapa (bahçe aleti) sahneye dönülürse zincirli gemi çapasıyla değişir, kullanıcı şimdilik istemedi. Kalan ve bilinenler:
  1. Soru işareti oyunun isim etiketi gibi ayaktaki boyun üstünde duruyor; piglin 64° eğikken başının epey üstünde ve gerisinde kalıyor.
  2. Lav yüzeyi aşağıdan da görünüyor (ışıyan tavan); oyunda lavın içinden yalnız sis görünür.
  3. Lav, çapa ve piglin sesi yok. Piglinlerin oyundaki yapay zekâsı (altına bakma, takas) yok; arka plandaki piglinler silahsız.
  4. Baş eğimi 45° ile sınırlı: çapanın ucu kemiğe 0,135 blok yükseklikte değiyor (orta parmak 0,28, yandakiler 0,19).
  5. Önizleme (2026-12-05, 1. tur 6 kare, 2. tur 4, 3. tur 2; 960 × 540): sorunlar ve sebepleri "Geçmiş hatalar"da.
- **Dokular küp küp aynalı — TEŞHİS (2026-11-29, ölçüldü; karar kullanıcının):** film aracının çizimi (`bedrock_onizleme.kupler`, kutu UV'si) Java/Bedrock'un kutu UV'sine göre **her küpü kendi yerinde aynalı** çiziyor: Java modelinde her küpün ayna bayrağı ters çevrilince köylünün 66 yüzünün 66'sı aynı, oyunun kendisiyle 0'ı (`test/koylu_film.mjs` 3. bölüm). Yan yüzler yer değiştiriyor (sağ kolun dış yüzünde iç yüzün dokusu), her yüz yatayda ters (yüzdeki tek yanlı bir iz öbür yanda). Yer sayısı ve kemik yeri doğru; skin bölgeleri doğru parçalarda. Nasıl oluştu: `kutu_uv` ilk sütun alanını (`u, v+d`) "east" yüzüne veriyor, Java onu −x yüzüne (modelin sağı) veriyor; yüz içi UV köşe sırası da ters. Neden yakalanmadı: bugüne kadar hiçbir test dokuyu oyunun modeline karşı ölçmedi, `bedrock_onizleme.py` başında "bir ayna kadar sapabilir" diye yazılı kaldı; simetrik skinlerde görünmüyor. Bütün aktörleri (1. bölüm ve 2. bölüm Part 1 dahil) etkiliyor. Düzeltme iki satır, ama çizilmiş partlarla süreklilik değişir: kullanıcıya soruldu. Köylü öbür aktörlerle aynı kuralda bırakıldı (düzeltilirse hepsiyle birlikte düzelir).
- **Creeper patlaması ve gedik — BAĞLANDI (2026-11-25, `arac/gedik.py`, kilit `test/gedik.mjs`):** ayarlar yukarıda, "Hamle". Kalan ve bilinenler:
  1. Çukurun kenarları 1,5–2,5 blok yüksek: yürüyüş (0,6 blok) ve zıplama (tepe 1,25) aşamıyor. Sonraki creeper'ların ve zombilerin oyuğa nereden gireceği Part 2'nin sahnesi yazılırken kurulacak (hanedanın doğusunda kuzey kenardan dolaşıp bir zıplama yetiyor, ölçüldü).
  2. Patlamanın itmesi hareket denetiminde `ani_kalkis` (deneme senaryosunda 248 blok/sn²): darbe ve ok itmesiyle aynı açık madde.
  3. Moloz ve toz filmin kuralı; moloz çoğunlukla çukurların dibini dolduruyor, gedikte belirgin bir "tepe" oluşmuyor. İskeletlerin duracağı yer sahne yazılırken seçilecek.
  4. Creeper'ın tıslama sesi yok: kitaplıkta uygun ses yok, Mojang'ın sesi kullanılmıyor.
  5. Önizleme (2026-11-25, düşük kalite, 2 kare): patlama anında parlama ve çukur, 4 sn sonra gediğin üstünde toz bulutu seçiliyor.
- **Kar fırtınası ve yıldırım — BAĞLANDI (2026-11-25, `arac/firtina.py`, kilit `test/firtina.mjs`):** ayarlar yukarıda, "Sahne". Kalan ve bilinenler:
  1. Önizleme (2026-11-25, düşük kalite, 3 kare): doğuya bakınca yıldırım, kar ve gri fırtına; kuzeye bakınca batı yarısı açık mavi, doğu yarısı koyu gri. İlk önizlemede açık sis (0,80) kararan göğü yeniden açıyordu, sis fırtına grisine (0,56–0,64) çekildi; duvarın ucu keskin dikey çizgiydi, solma eklendi; kameraya 1,5–3 blok yakın taneler büyük beyaz küp gibiydi, gizleme 3 bloğa çıktı. Son iki düzeltme yeniden çizilmedi.
  2. Kar kutusu kameraya bağlı: sarsıntıda kutu da sarsılır, kutunun kenarındaki taneler bir an yer değiştirebilir (görülmedi).
  3. Gök gürültüsünün gecikmesi hanedanın ortasından ölçülüyor (kamera her çekimde başka yerde; 40 blokluk fark ~0,1 sn).
  4. Gök parlaması oyunun formülüyle değil (ClientLevel okunmadı): süresi oyunun (çakış tikleri), gücü filmin.
  5. ~~Karlı arazi yok: kar yerde birikmiyor.~~ — KAPANDI (2026-11-29): `"kar_ortusu"` (aşağıda, "Sahne").
- **Zisa'nın büyü işareti — BAĞLANDI (2026-11-28, `arac/alin.py`, kilit `test/alin.mjs`):** ayarlar yukarıda, "Karakter". Kalan ve bilinenler:
  1. Önizleme (2026-11-28, düşük kalite, 3 kare, aşırı yakın plan): dinlenmede skinle aynı; büyüde teller açılıp kalkıyor, `)(` parlıyor; bıçak türünde teller yerinde, hafif mor ışıma. Normal çekim ölçeğinde (yüz ~100 px) bakılmadı.
  2. "Işığın saçın arasından sızması" yaklaşık: ışık alnın 1,5 px önünde, sızma tellerin kendi ışımasıyla. Işık perçemle alın arasına konunca 0,25 px uzaktan alnı beyaza patlatıyordu.
  3. Koruma büyüsünün Barış'taki etkisi (ok çarpınca dış çizginin mor parlaması, okun sekmesi) ve Ender bıçaklarının kendisi film aracında yok.
- **Ordu ve Ay Işığı Asası — BAĞLANDI (2026-11-29, `arac/ordu.py`, `arac/asa_ayisigi.py`, kilit `test/ordu.mjs`, `test/asa_ayisigi.mjs`):** ayarlar yukarıda, "Sahne" ve "Karakter". Kalan ve bilinenler:
  1. Önizleme (2026-11-29, düşük kalite, 2 kare, iki çizim): ilk çizimde asa 4. saniyede kalçada yatay ileri dönmüştü. Sebep: film pozu `tut` yazılmazsa uzunluğu bitince söner, asalı aktörün taban duruşu yoktu. Düzeltme: asalı setsiz aktörün taban duruşu `asa_bekle` (test her anı ölçüyor). İkinci çizimde asa beklemede dik, kaldırınca başın üstünde, küre parlıyor.
  2. Asayla dövüş (WoM asa setleri) bağlanmadı: 3.–4. partta, o asanın kendi geometrisiyle tutuş ölçülerek. `dus`/`bayil` pozlarındaki `rightItem` tırpana göre; asalı aktör düşerse asa yanlış durur.
  3. Sürüye yaratık üye girebilir, ama sürü saldırana `vur` yaptırıyor ve yaratığın dövüş seti yok (eski sınır): yaratık sürüsü bugün HATA verir. Zombiler askerlere yüklenirken (4. sahne) ayrıca yazılacak.
  4. ~~Ordunun üyeleri yalnız blokların üstünde durabiliyor~~ — KAPANDI (2026-11-29): blokların ötesinde zemin ufuk düzlemi. Ufuk düzlemi düz ve tek renk: ordunun durduğu ovada çimen dokusu, ot ve çiçek yok.
  5. Küre ışığı gündüz pek seçilmiyor (önizlemede fırtına yoğunluğu ~0,7); karanlık fırtınada görülecek.
- **Gökyüzü türü (v7.99.16'da ölçüldü):** Blender 5.2'de `NISHITA` yok (`SINGLE_SCATTERING`, `MULTIPLE_SCATTERING`, `PREETHAM`, `HOSEK_WILKIE`). `blender_film.py` türü ayarlarken hata alıyor ve aynı `try` içindeki `gunes_yukseklik`'i atlıyor: gökyüzü fiilen varsayılan `MULTIPLE_SCATTERING`, `isik` anahtarı olmayan senaryoda `gunes_yukseklik` uygulanmıyor. `isik` anahtarları yüksekliği ayrı bir `try` içinde yazdığı için 1. bölümün orman çizimi etkilenmedi. Film aracında düzeltilmedi (1. bölümün görünüşü bu); önizleme betikleri (`hanedan_onizle`, `kulube_onizle`) yüksekliği artık ayrı yazıyor.
- **Takılan yürüyüş:** kök düzeltmesi yapılmadı (SERI_SEZON1, "bilinen hata"). Kalabalık sahneler bunu sık tetikler.
- **Skin aynası — KAPANDI (kullanıcı, 2026-11-02: "aynı kalsın"):** düzeltilmiyor. Thomas planıyla bizim plan arasında yüz aynalanır; skinin iki yanı farklıysa (Barış'ın kolları) filmde taraflar ters görünür.
- **Antitheus `auto_3`:** kullanılmıyor, çünkü sap 0,1–0,2 sn boyunca başın içinden geçiyor.
- **Zıplayan vuruşta iniş:** Barış'ın `guillotine`'inde beden inişten sonra 6,7 px, asaların `kingkong`'unda 2,1 px havada kalıyor; düzeltilmedi. Part 2 çizilirken `antitheus` setine dokunulmadı.
- **Film pozlarında diz yok:** dizli aktörde de `diz_cok`, `dus`, `yuzustu` gibi film pozlarında baldır düz kalır (diz kanalı yalnız dövüş setlerinin animasyonlarında).
- **İnce kolda el:** silahın ve kâğıdın tutma noktası geniş kolunki, ince elde yarım piksel dışta kalır (oyunda da öyle). Zisa'nın bıçakları elde tutulmuyor; ölçülmedi. Denetimler ince kolu ayırmıyor ama etkilenmiyor da: zemin denetimi kollara bakmıyor, kamera denetimi aktörü kaba bir silindirle ölçüyor.

- **Hareket denetimi dövüşte temiz değil (2026-11-08'de ölçüldü, sürü testinde):** `hareket_denetim.py` iki kişilik **her** dövüşte `ani_kalkis` buluyor: hamlenin kendi atılması (Epic Fight kök hareketi, ~135–164 blok/sn²) ve darbe itmesi (~99). Sınır yürüyüş için (18). Part 1'de dövüş olmadığı için görülmemişti. Düzeltilmedi; ilk dövüş sahnesi yazılırken karar: denetim hamle ve itmeyi ayırsın mı, yoksa atılma yumuşatılsın mı.
- **180° dönüşün sonu:** akıcı dönüş yayı hedefe otururken tek karede açısal ivme sınırın ~1,1–1,25 katına çıkıyor (sürüde geri çekilen üyede ölçüldü). Bütün akıcı senaryolarda ortak (`hareket.aci_yayi`); Part 1 çizilirken değiştirilmedi. `test/dovus_efekt.mjs` kötüleşmeyi tutuyor.
- **Cam sesi gerçek cam kaydı değil:** Kenney Impact Sounds'un cam dosyaları depoda yok; site otomatik indirmeyi reddetti (403). Şimdilik metal tıngırtıları yüksek perdeyle. Kullanıcı CC0 cam sesi verirse `film_ses.py`'de tek satır.

## Maliyet ölçüsü

- **Tam kalite:** 1. bölüm Part 2, 2210 kare (orman 1579 + oda 631; 73,7 sn) ve yaklaşık 500 makine-saati sürdü. Ortalama ~13,6 dk/kare, yani **film saniyesi başına ~6,8 makine-saati**. Tek bir kare 6–25 dk arası sürüyor.
- **Ağır çekim ve donma:** bu kareler de tek tek çiziliyor; film süresi, hikâye süresinin hıza bölümü kadar uzuyor. 1. bölümdeki 0,12 sn'lik donma (hız 0,03) 4 sn film tuttu, yaklaşık 27 makine-saati.
- **Taslak:** tek ölçüm `--onizleme` için var: 640×360, 6 örnek, kare başına ≈ 2,4 sn (4 çekirdek, v7.99.9). Bu hızla 74 sn yaklaşık 1,5 makine-saati. 960×540'ta, sisli ya da efektli sahnede ölçülmedi.

## Test koşusu (2026-10-25, v7.99.15)

- **Tam takım** (`kos.sh`'in aynısı, `cizim_dagit.mjs` hariç): 165 testin 164'ü geçti, 37 dk. Düşen yine `efsane_dunyasi.mjs` (aşağıda). `denetim_pafta.mjs` takım başladıktan sonra yazıldı; ayrı koşuldu, geçti.
- **Yeni testler:** `ince_kol.mjs` (geometri, oyunla aynı ölçü, Blender'ın satır sırası, ayar, mutasyon) ve `denetim_pafta.mjs` (çekim, zaman, altyazı, tek kare, video, güvenlik, mutasyon). İkisinde de kod kasıtlı bozulunca ilgili kontrol düşüyor.
- **Blender'da ölçülen:**
  - İnce kol algılaması Blender'ın kendi okumasıyla da aynı: 11 skinden yalnız Zisa'nınki ince.
  - Geniş kollu sahne (düz, dizli ve formlu aktör, üç kare) eski ve yeni film aracında **piksel piksel aynı**.
  - Denetim paftası gerçek bir dövüş önizlemesinde (1. bölüm 1140–1330, 191 kare, 28,5 dk çizim) yanlış alarm vermedi. Aynı karelere eklenen siyah kare, ±%8 ışık titremesi ve başka çekimden gelmiş kare yakalandı; 4 px kamera kayması ve sırası karışmış kare yakalanmadı (aranmıyor).

### Önceki koşu (2026-10-19)

- **Tam takım** (`kos.sh`'in aynısı, `cizim_dagit.mjs` hariç): 164 testin 163'ü geçti, 32 dk. Düşen `efsane_dunyasi.mjs` (gökyüzü paketinin sürümü 7.94.0, ana paket 7.99.8): HEAD'de de düşüyor, bu işle ilgisi yok.
- **Yeni testler:** `topuz.mjs` (eşya, baltadan türetilmiş set, tutuş, çarpışma, mutasyon) ve `diz.mjs` (geometri, Epic Fight'ın diz açısı, film aracı, mutasyon).
- **Blender'da ölçülen:** dizli aktör film aracında çiziliyor (Ömer topuzla, iki balta vuruşu); `diz` yazılmayan senaryoda HEAD'in film aracıyla bugünkü aynı kareyi **piksel piksel aynı** çiziyor (1. bölüm etkilenmiyor).

### Daha önceki koşu (2026-10-17)

- **Çalıştırılan:** Blender gerektirmeyen 16 film testi; 122 madde geçti, 0 düştü. Testler: `blender_film`, `kamera_denetim`, `zemin`, `tek_kare_donus`, `kotu_karanlik`, `form_model`, `goz_thomas`, `baslik_karti`, `renk_kodlama`, `ses_dilim`, `ses_kenar`, `ses_seviye`, `tutus`, `silah_govde` (tek başına ~20 dk), `onizleme`, `arac_kur`.
- **Bilerek çalıştırılmayan:** `cizim_dagit.mjs` (çizim işçilerini taklit ediyor) ve `wom_kilic.mjs` (oyun içi eklenti testi). Blender bu makinede kurulu değildi.
- **Yan etki:** testler depoya hiçbir şey yazmadı; çalışma ağacı temiz kaldı.
