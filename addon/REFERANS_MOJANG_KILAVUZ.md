# Minecraft Kullanım Kılavuzu — okundu, uyulacak kurallar

Kaynak: <https://www.minecraft.net/en-us/usage-guidelines> — 2026-10-10'da
resmî sayfadan okundu (ilk iki denemede 503, sonra 200). Kullanıcının
isteği: *"o kurallardan asla çıkmamıza yarayabilir."* Kılavuz değişebilir
(kendisi söylüyor: "It's up to you to occasionally check back") — her
yayından önce sayfa yeniden açılıp bu belge doğrulanır.

Tanımlar: "isim" = Minecraft adı ve benzerleri; "marka" = logo, yazı tipi,
**dokular** ve ayırt edici özellikler; "varlık" = kod, grafik, **doku,
model, ses**, oyundan alınan video/ekran görüntüsü. Bizim filmlerimiz
blok dokusu ve (2. bölümden itibaren) yaratık kullandığı için **kılavuzun
kapsamında.** Kılavuz paylaşılan her şeyi "ticari kullanım" sayıyor —
para kazanılsın ya da kazanılmasın.

## Her video için kontrol listesi

| # | kural (kılavuzdan) | bizde |
|---|---|---|
| 1 | Resmî/onaylı/ilişkili izlenimi verme | kendi kanalımız, kendi hikâyemiz |
| 2 | Açıklamaya belirgin uyarı: *"NOT AN OFFICIAL MINECRAFT [PRODUCT/SERVICE/EVENT/etc.]. NOT APPROVED BY OR ASSOCIATED WITH MOJANG OR MICROSOFT"* | videolar için: **"NOT AN OFFICIAL MINECRAFT VIDEO. NOT APPROVED BY OR ASSOCIATED WITH MOJANG OR MICROSOFT."** — Part 1 dahil her videonun açıklamasına |
| 3 | "Minecraft" adı yalnız **ikincil** başlıkta; başlığın baskın/ilk öğesi olamaz | "<Ad> - Bir Minecraft Animasyonu" biçimi |
| 4 | Logo ya da markanın başka bir parçası (logoya benzeyen yazı tipi dahil) kendi markamızda kullanılmaz | kapakta/videoda Minecraft logosu yok |
| 5 | Video tamamen **ücretsiz** izlenebilir (ödeme duvarı yok); kopyası satılmaz; ücretli platformda (iTunes, Prime Video) dağıtılmaz | YouTube, reklam geliri — kılavuzun "we're cool with this" örneği |
| 6 | Reklam geliri için **yeterince özgün içerik** | kendi senaryo, karakter, kurgu, ses |
| 7 | **Başlık kartı, jenerik, sponsor notu ve diğer ibareler oyun içeriğinin DIŞINA** konur; sponsorlar çocuklara uygun olmalı | "1. BÖLÜM" yazısı sahnenin üstünden alınıp **ayrı (siyah) karta** konmalı — birleştirmede yapılır, kare yeniden çizilmez |
| 8 | Markaya zarar veren içerik yok: *"gambling, pornography, violence, terrorism, or other unsafe/mature content"* | **kan efekti dikkat**: kılavuz "violence" ve "mature content" sayıyor; dövüş Minecraft videolarında yaygın ama **gerçekçi kan** en riskli öğemiz (kullanıcı kararı bekliyor) |
| 9 | Kullanılan her müzik/ses için sahibinden izin, gerekli ücretler | CC0 müzik; Minecraft müziği yok |
| 10 | Minecraft ile ilgisiz ürün/hizmet reklamı için video yapılmaz | — |

## Mod tarafı (mod oturumu için)

Kılavuzun "Extended functionality and modifications" bölümü: mod =
Mojang'ın telifli kod/içeriğinin önemli bir kısmını **içermeyen** özgün
eklenti. Dağıtılabilir, eğer: yalnız mod dağıtılır (modlanmış Minecraft
değil); gerçek paraya dönen kazanç (play-to-earn) yok; oyun dışı ürün
sahipliğini (ör. NFT) doğrulayan bir işlev yok. Depo kuralımız bununla
uyumlu: Mojang dosyaları depoya/pakete girmez.

## Bilinçli yorum

Kılavuzun video bölümü oyun görüntüsü (gameplay) için yazılmış; Blender'da
çizilmiş bir animasyon da "varlık" (doku, model) kullandığı için aynı
kuralları uyguluyoruz — en dar okumayı seçiyoruz.

## Köylü dokuları ve modeli (v7.99.16)

Kullanıcı: *"köylüler de olacak fakat biraz az olsun … skinler bayağı fazla
hepsini indir."* MCprep'te yalnız çıplak köylü (`villager.png`) var; biyom,
meslek ve rütbe katmanları yok. Hepsi Mojang'ın Java istemcisinden alındı.

| ne | değer |
|---|---|
| kaynak | Mojang resmî sürüm listesi `piston-meta.mojang.com` → Java **26.3** (son kararlı sürüm, 2026-09-15) |
| istemci JAR'ı | `https://piston-data.mojang.com/v1/objects/e877b6a07acd633fb3bb475002175cec036e7b87/client.jar` (41.483.720 bayt) |
| SHA-1 (Mojang'ın listesinden) | `e877b6a07acd633fb3bb475002175cec036e7b87` |
| SHA-256 (bizim ölçümümüz) | `4508d006323f24fa02876310c192d739af56516eb259000ac50f0909a68c9a2d` |
| alınan | yalnız `assets/minecraft/textures/entity/villager/` (35 doku: çıplak yetişkin ve bebek, 7 biyom, 14 meslek, 5 rütbe, 7 bebek biyomu; 8 `.mcmeta`) |
| kurulum | `arac/arac_kur.sh` → `$KOYLU_DOKU` (`/opt/araclar/paketler/koylu`); JAR silinir |

**Depoya ve pakete girmez:** Mojang dosyası; yalnız filmde (videoda)
kullanılıyor, yukarıdaki kontrol listesiyle. `test/arac_kur.mjs` hem
sürümü ve iki özeti hem de depoda köylü dokusu olmadığını ölçüyor.

**Model uydurulmadı.** `arac/koylu.py`'deki kutular, pivotlar, kol açısı
(−0,75 rad) ve ölçek (0,9375) aynı JAR'dan `javap` ile okundu:
`VillagerModel.createBodyModel`, `LayerDefinitions`
(`MeshTransformer.scaling(0.9375)`) ve `VillagerProfessionLayer` (şapka
kuralı: biyomun şapkası yalnız mesleğin şapkası yoksa ya da yarımsa ve
biyomunki tam değilse görünür). Mojang 26.x'te Java kodunu karartmadığı
için sınıf ve yöntem adları okunur durumda. JAR sürüm atlarsa: yeni
JAR'ı indir, aynı üç sınıfı `javap -c -p` ile oku, `koylu.py`'deki
`PARCALAR`, `OLCEK`, `KOL_ACISI` değerlerini karşılaştır, sonra
`node addon/test/hanedan.mjs`.

## Buz ordusu modelleri (2026-11-24)

Kullanıcı: *"Ölçülerini oyunun kendi model kodundan okuyup skinlerini kodla
çizeceksin."* Zombi, iskelet, creeper ve örümceğin kutuları köylüdeki
JAR'dan (aynı SHA-1) `javap -c -p` ile okundu. JAR yalnız geçici klasöre
indi, depoya girmedi. **Dokuların hiçbir pikseli Mojang'ın değil:**
`arac/buz_ordu.py` her pikseli kodla çiziyor ve hiçbir dosya okumuyor
(`test/buz_ordu.mjs` bunu ölçüyor).

| yaratık | sınıf | okunan |
|---|---|---|
| zombi | `LayerDefinitions.createRoots`: `ZOMBIE = HumanoidModel.createMesh(NONE, 0)` | kafa 8³ (şapka katmanı +0,5), gövde 8×12×4, kol ve bacak 4×12×4; kol pivotu (±5, 2, 0), bacak (±1,9, 12, 0) |
| iskelet | `SkeletonModel.createBodyLayer` → `createDefaultSkeletonMesh` | kafa ve gövde zombininki; kol ve bacak 2×12×2, kol (±5, 2, 0), bacak (±2, 12, 0); `translateToHand` eşya için kolu 1 px içeri alıyor |
| creeper | `CreeperModel.createBodyLayer(NONE)` | kafa ve gövde (0, 6, 0); dört bacak tek kutu listesi, 4×6×4, (±2, 18, ±4) |
| örümcek | `SpiderModel.createSpiderBodyLayer` | kafa (0, 15, −3) 8³; body0 (0, 15, 0) 6³; body1 (0, 15, 9) 10×8×12; bacak 16×2×2, pivot (±4, 15, 2 / 1 / 0 / −1); dönüş y ±π/4 · ±π/8, z ±π/4 · ±0,58119 |

Hareket sabitleri (aynı JAR'dan; 2026-11-24'ten beri film aracında,
`arac/yaratik_film.py`):
- **Zombi kolları** (`AnimationUtils.animateZombieArms`): el boşsa xRot
  −π/2,25 (saldırganken −π/1,5), yRot sağda −0,1, solda +0,1.
- **Yay duruşu** (`HumanoidModel.poseRightArm`, BOW_AND_ARROW): sağ kol
  xRot −π/2, yRot −0,1; sol kol xRot −π/2, yRot 0,1 + 0,4.
- **Creeper yürüyüşü:** çapraz bacak çiftleri xRot = cos(0,6662·adım)·1,4·hız
  (öbür çift +π).
- **Yürüme sayacı** (`LivingEntity.calculateEntityAnimation`, `updateWalkAnimation`,
  `WalkAnimationState.update`): her tikte alınan yatay yol d (blok) → hedef
  min(4·d, 1); hız += (hedef − hız)·0,4; konum += hız. Yetişkinde konum
  ölçeği 1, bebekte 3. Aşağıdaki "adım" bu konum, "hız" bu hız.
- **Creeper şişmesi** (`CreeperRenderer.scale`): f1 = 1 + sin(100·ş)·ş·0,01;
  f = sınırla(ş, 0, 1)⁴; enine (1 + 0,4·f)·f1, boyuna (1 + 0,1·f)/f1. Beyaz
  parlama (`getWhiteOverlayProgress`): ⌊10·ş⌋ çiftse 0, tekse sınırla(ş, 0,5, 1).
  Filmde beyaz yerine tıslama ışıması bu ritimle yanıp sönüyor.
- **Örümcek yürüyüşü:** f = 0,6662·adım. Dört bacak çiftinde (arka, orta-arka,
  orta-ön, ön) yRot'a −cos(2f + 0 / π / π⁄2 / 3π⁄2)·0,4·hız, zRot'a
  |sin(f + 0 / π / π⁄2 / 3π⁄2)·0,4|·hız eklenir (sağda +, solda −).

**Buz kabuğunun kalınlığı da oyundan:** `LayerDefinitions` statik
başlangıcında `INNER_ARMOR_DEFORMATION = 0.5`, `OUTER_ARMOR_DEFORMATION = 1.0`.
Oyunun kendi buz iskeleti Stray'in dış katmanı (`STRAY_OUTER_LAYER`) ise
`HumanoidModel.createMesh(new CubeDeformation(0.25), 0)`, doku 64×32: ince
kemiği insan boyu kutularla sarıyor. Zombinin kabuğu gövde kutularını 0,5
şişiriyor (iç zırh). İskeletin bilek ve incik kabuğu kemiğin kendi kesitini
her yandan 1 px (dış zırh) sarıyor; boyu bizim seçimimiz (alt yarı).

**Dönüşte x'in işareti açık:** `jar_model_coz.py` Java'dan Bedrock'a −rx
yazıyor, film aracının `bb_mat` kuralından türetme ise +rx veriyor. Bu dört
modelin dinlenme pozunda x dönüşü yok. `buz_ordu.cevir_donus` x dönüşü
görürse duruyor: önce ölçülsün diye. Y ve z işaretlerinde iki kaynak aynı
sonucu veriyor; örümceğin bacak uçları film aracının zincirinden geçirilip
ölçüldü (zeminde, dışa ve doğru yöne).

JAR sürüm atlarsa: yeni JAR'ı indir, aynı sınıfları `javap -c -p` ile oku,
`buz_ordu.py`'deki `JAVA` tablosuyla karşılaştır, sonra
`node addon/test/buz_ordu.mjs` çalıştır.

## Buz okları (2026-11-25)

Kullanıcı: *"Sıradaki 2. madde: iskeletlerin buz okları ve Pipos'un okları
iskeletlere geri savuşturması, ikisini de yap."* Okun fiziği, iskeletin
atışı ve okun modeli aynı JAR'dan (aynı SHA-1) `javap -c -p` ile okundu.
JAR yine yalnız geçici klasöre indi ve silindi. Film aracında
`arac/ok_film.py`, model `arac/buz_ordu.py` (`ok_kupleri`), kilit
`test/ok_film.mjs`.

| ne | sınıf | okunan |
|---|---|---|
| çıkış | `AbstractArrow(EntityType, LivingEntity, …)` | atanın göz yüksekliğinin 0,1 blok altı, atanın ekseninde |
| atış | `AbstractSkeleton.performRangedAttack` | hedef noktası hedefin boyunun 0,3333'ü; düşey farka yatay uzaklığın 0,2'si eklenir; hız 1,6 blok/tik, yayın gücünden bağımsız; sapma `rangedAttackUncertainty` |
| germe | `RangedBowAttackGoal.tick`, `BowItem.getPowerForTime` | iskelet yayı 20 tik gerip bırakır; güç f = tik/20 için (f² + 2f)/3, 20. tikte 1 |
| uçuş | `AbstractArrow.tick` | konum += hız; havada hız × 0,99 (`getAirDrag`), suda × 0,6; düşey hız −0,05 (`getDefaultGravity`) |
| boylar | `EntityType` | oyuncu 0,6 × 1,8 (göz 1,62); iskelet ve Stray 0,6 × 1,99 (göz 1,74); zombi 0,6 × 1,95 (göz 1,74); ok 0,5 × 0,5 |
| model | `ArrowModel.createBodyLayer` | iki çapraz düzlem `addBox(−12, −2, 0, 16, 4, 0)` (x dönüşü π/4 ve 3π/4, UV ölçeği 1,0 / 0,8), arkada 5 × 5 kanat düzlemi (x −11, π/4, ölçek 0,8); bütün parça × 0,9; doku 32 × 32 |
| yön | `ArrowRenderer.submit` | önce y ekseninde yRot − 90°, sonra z ekseninde xRot |
| saplanma | `ArrowModel.setupAnim` | saplanan ok z ekseninde −sin(3·shake)·shake derece titrer |

Filmde bu sayılarla 14 blok öteden atılan ok hedefe ~0,45 sn'de varıyor.
Tik arası filmde de ara değerle: ok tikin içinde doğrusal ilerliyor, hız
tik sınırında değişiyor; 30 fps'de her karede ~1,07 blok. **Filmde olmayanlar:** atış sapması (ıska için
olay `sapma` taşır), saplanma titremesi, suda yavaşlama ve gövdeye saplı
okun çizimi (isabet eden ok kaybolur). **Savuşturma oyunda yok, filmin
kuralı:** ayarları `ok_film.py` başında (`SAVUSTURMA_*`), geri dönen ok
atanına oyunun nişan kuralıyla gider.

Buz okunun görünüşü bizim: ölçü oyunun okununki (uç 3,6 px önde, kuyruk
10,8 px arkada; 16 × 0,9 = 14,4 px), kesit ve doku kodla. Kristal uç ve
kanatlar ışıyor; hiçbir piksel Mojang'ın değil.

## Ölüm ve yaralanma (2026-11-29)

Part 2 planı (kullanıcı onaylı): okçular creeper'ları vuruyor, Pipos buz
oklarını iskeletlere geri savuşturuyor. Aynı JAR'dan (aynı SHA-1) `javap -c -p`
ile okundu; JAR yalnız geçici klasöre indi ve silindi. Film aracında
`arac/olum.py`, kilit `test/olum.mjs`.

| ne | sınıf | okunan |
|---|---|---|
| ok hasarı | `AbstractArrow.onHitEntity` | `ceil(hız × baseDamage)` (hız float'a çevrilir), `baseDamage` 2,0; kritik okta `+ nextInt(hasar / 2 + 2)` |
| mob oku | `AbstractArrow.setBaseDamageFromMob` | `hız × 2 + triangle(zorluk × 0,11, 0,57425)` |
| zırh | `CombatRules.getDamageAfterAbsorb` | `f = clamp(zırh − hasar / (2 + sertlik / 4), zırh × 0,2, 20)`; hasar × (1 − f / 25) |
| can | `Attributes.MAX_HEALTH`, `Spider.createAttributes`, `Zombie.createAttributes` | varsayılan 20; örümcek 16; zombinin zırhı 2 |
| koruma | `LivingEntity.hurtServer` | `damageCooldownTime > 10` iken hasar yalnız `lastHurt`'ten büyükse ve farkı kadar; değilse `lastHurt` = hasar, sayaç 20, `hurtTime` 10; ölmekte olan yaratık hasar almaz |
| kırmızı | `LivingEntityRenderer`, `OverlayTexture`, `entity.fsh` | `hurtTime > 0 \|\| deathTime > 0`; satır 3 ARGB `0xB2FF0000`; `mix(katman, renk, katman.a)` |
| devrilme | `LivingEntityRenderer.setupRotations` | `YP(180 − gövde)` sonra `ZP(f × getFlipDegrees)`, `f = sqrt((deathTime − 1) / 20 × 1,6)`, en çok 1; 90°, `SpiderRenderer` 180° |
| ölüm | `LivingEntity.tickDeath` | `deathTime` her tik +1; 20'de olay 60 (poof) ve kaldırılır |
| poof | `LivingEntity.makePoofParticles` | 20 parçacık; hız Gauss × 0,02; yer `getRandomX(1) − hız × 10`, `getRandomY() − hız × 10` |
| parçacık | `ExplodeParticle`, `Particle.tick`, `QuadParticleRenderState` | hız += (r × 2 − 1) × 0,05; gri 0,7 + 0,3 r; `quadSize` 0,1 × (r₁ r₂ × 6 + 1), köşeler ±1 (kenar 2 katı); ömür `int(16 / (r × 0,8 + 0,2)) + 2`; yerçekimi −0,1 (`yd −= 0,04 × g`), sürtünme 0,9 |
| kare | `ParticleResources$MutableSpriteSet`, `particles/poof.json` | `yaş × 7 / ömür`; sıra `generic_7` (en büyük) → `generic_0` (tek piksel) |
| boylar | `EntityTypes` | creeper 0,6 × 1,7 (göz varsayılanı boyun 0,85'i); örümcek 1,4 × 0,9 (göz 0,65) |

Ölen yaratık **sol yanına** devrilir: `setupRotations` karesinde yaratığın
sağı +X (sağ kol `scale(−1, −1, 1)` sonrası +5'te), `ZP` yukarıyı −X'e
çevirir. Pivot ayak ortası, bu yüzden gövdenin yarısı zemine girer (oyunda
da öyle). **Filmde olmayanlar:** zorluk (mob okunun üçgen payı alınmadı,
taban 2,0), koruma süresinde seken ok (filmde temas noktasında biter),
parçacığın bloklara çarpması. Poof dokuları MCprep'in (Mojang): çizim
anında okunur, depoya girmez.

## Okçu (2026-11-29)

Part 2 planı (kullanıcı onaylı): 3. sahnede okçular (sur askerleri)
creeper'ları vuruyor. Aynı JAR'dan (aynı SHA-1) `javap -c -p` ile ve
JAR'ın varlık dosyalarından okundu; JAR geçici klasöre indi ve silindi.
Film aracında `arac/yay_film.py` + `ok_film.oyuncu_atis_hizi`, kilit
`test/okcu.mjs`.

| ne | kaynak | okunan |
|---|---|---|
| güç | `BowItem.getPowerForTime` | f = tik / 20, (f² + 2f) / 3, en çok 1 |
| bırakış | `BowItem.releaseUsing` | güç 0,1'in altındaysa atış yok; hız güç × 3 blok/tik, sapma 1,0, kritik yalnız güç 1 iken |
| germe kareleri | `items/bow.json` | kullanırken `use_duration` × 0,05: < 0,65 `bow_pulling_0`, 0,65–0,9 `_1`, ≥ 0,9 `_2`; kullanmazken `bow` |
| model | `ItemModelGenerator` | dokunun her opak pikseli 1 px kalın (z 7,5–8,5) |
| el | `PlayerModel.translateToHand` | önce kökün, sonra kolun dönüşü; ince kolda x 0,5 (sağ elde içe) |
| elde | `ItemInHandLayer.submitArmWithItem` | `XP(−90)`, `YP(180)`, öteleme (±1, 2, −10) / 16 (yetişkin) |
| görüntü dönüşümü | `ItemTransform.apply`, `$Deserializer` | öteleme (sol elde x ters; JSON × 0,0625, ±5), `rotationXYZ`, ölçek, en son (−0,5, −0,5, −0,5) |
| yay | `models/item/bow.json` | `thirdperson_righthand`: dönüş (−80, 260, −40), öteleme (−1, −2, 2,5), ölçek 0,9 |
| kol | `HumanoidModel.poseRightArm` | ITEM: `xRot × 0,5 − π/10`, `yRot` 0; BOW_AND_ARROW: iskeletinki |
| ok renkleri | `entity/projectiles/arrow.png` (MCprep) | gövde (180, 144, 90) ve (159, 132, 77), uç (158, 158, 158) ve (193, 193, 193), tüy (226, 226, 226) ve beyaz |

Zincirle eşyanın merkezi geniş kolda dinlenmede (5, 0, 14,5) px'e düşüyor
(kolun ortası, omuzdan 7,5 px aşağı); test bunu elle hesaplanmış değerle
kilitliyor. **Filmin kuralı:** oyuncu nişanı elle alır, filmde ok hedefe
giden alçak yaydan atılır (uçuş oyunun fiziği), sapma yok. Yay dokuları ve
küplerin yeri (dokunun alfası) çizim anında MCprep'ten okunur, depoya
girmez; normal okun biçimi buz okununki, renkleri yukarıdaki ölçüm.

## Kalkan (2026-11-29)

7. madde (kullanıcı: *"7. madde ve 8. madde hallet"*). Aynı JAR'dan
(aynı SHA-1) `javap -c -p` ile ve varlık dosyalarından okundu; JAR geçici
klasöre indi ve silindi. Film aracında `arac/kalkan_film.py`, kilit
`test/kalkan.mjs`.

| ne | kaynak | okunan |
|---|---|---|
| model | `ShieldModel.createLayer` | plaka `texOffs(0, 0)` `addBox(−6, −11, −2, 12, 22, 1)`; sap `texOffs(26, 0)` `addBox(−1, −3, −1, 2, 6, 6)`; doku 64 × 64 |
| doku | `textures/entity/shield/shield_base_nopattern.png` | MCprep'te yok; `arac_kur.sh` resmî JAR'dan kurar |
| özel model | `items/shield.json` | dönüşüm ölçek (1, −1, −1); kullanırken `item/shield_blocking` |
| elde | `models/item/shield.json`, `shield_blocking.json` | `thirdperson_lefthand`: taşırken dönüş (0, 90, 0), öteleme (10, 6, 12); blokta dönüş (45, 155, 0), öteleme (11,51, 7, 2,5); ölçek 1 |
| kol | `HumanoidModel.poseBlockingArm` | `xRot × 0,5 − 0,9424779 + clamp(baş eğimi, −1,3962634, 0,43633232)`; `yRot` sağda −30°, solda +30° + `clamp(baş dönüşü, ±0,5235988)` |
| blok | `Items.SHIELD` `BlocksAttacks` | gecikme 0,25 sn; tek indirim: yatay 90°, bütün türler, taban 0, katsayı 1 (tam karşılar); `BYPASSES_SHIELD`; ses `SHIELD_BLOCK` |
| açı | `LivingEntity.applyItemBlocking` | `acos(baş yönü (eğimsiz) · kaynağa yatay yön)`; delici ok karşılanmaz |
| ok | `AbstractArrow.onHitEntity`, `ProjectileDeflection.REVERSE` | hız × −0,5, yaw + 170…190; `deflect` ölçeği 0,2: hız × −0,1 |
| itme | `LivingEntity.blockedByItem`, `knockback` | saldıran `knockback(0,5)`: yatay hız/2 − 0,5, yerdeyse düşey min(0,4, düşey/2 + 0,5). **Filmde kullanılmıyor** (aşağıda) |
| sürtünme | `LivingEntity.travelInAir` | sürtünme hareketten önce, bir önceki tikin yer durumuyla: yerde 0,6 × 0,91, havada 0,91; düşey (vy − 0,08) × 0,98 |
| menzil | `Mob.DEFAULT_ATTACK_REACH`, `getAttackBoundingBox` | `√2,04 − 0,6`: saldıranın kutusu yatayda bu kadar şişer, hedefin kutusuyla kesişmeli |
| zombi | `Zombie.createAttributes` | `ATTACK_DAMAGE` 3, `ARMOR` 2 |

**Filmin kuralı:** blok ve ITEM duruşunda kolun animasyon `xRot`'u 0
sayılır; itilen yaratığın yapay zekâsı itilirken yürümez. Kalkanla
vuruş oyunda yok, filmde de yok. **Geri itme yerine sendeleme (kullanıcı, 2026-11-30):** *"normal oyundayken kalkanla bir zombi sana vurduğu zaman zombi zıplar ya, o mekanik olmasın, gerçekçi değil bence; onun yerine sendelesin."* Karşılanan saldıran yerden kesilmez; ölçüler (0,6 blok, 0,55 sn, 0,8 sn'de toparlanma) Claude'un önerisi, açılar 1. bölümün `sendele` film pozundan; oyunda sendeleme yok.

## Köylü filmde (2026-11-29)

8. madde. Model `koylu.py`'den (yukarıda "Köylü dokuları"); film için
eklenenler aynı JAR'dan okundu. Film aracında `arac/koylu_film.py`, kilit
`test/koylu_film.mjs`.

| ne | sınıf | okunan |
|---|---|---|
| yürüme | `VillagerModel.setupAnim` | baş `yRot` = bakış, `xRot` = eğim; mutsuzken baş `zRot` 0,3 sin(0,45 yaş), `xRot` 0,4; bacaklar cos(yürüme × 0,6662 (+ π)) × 1,4 × hız × 0,5, `yRot` 0 |
| boy | `EntityTypes.VILLAGER` | 0,6 × 1,95, göz 1,62 |
| can | `Attributes.MAX_HEALTH` | varsayılan 20 |

Köylü dokularının 30'u paletli PNG (25'i 8 bit, 5'i 4 bit, saydamlık
tRNS'de), 5'i RGBA: film aracı onları saf Python okur (Pillow'la piksel
piksel aynı, ölçüldü). **Filmde olmayan:** mutsuz köylünün baş sallaması,
köylünün kapıyı kendisinin açması (`InteractWithDoor`; filmde kapı olayı).

## Pelerin (2026-11-30)

Komutan Ömer'in zırhının pelerini (taslak 3 onaylı; kullanıcı: *"Her şeyi
onaylıyorum"*). Aynı JAR'dan (aynı SHA-1) `javap -c -p` ile okundu; JAR
geçici klasöre indi ve silindi. Film aracında `arac/pelerin.py`, kilit
`test/pelerin.mjs`.

| ne | sınıf | okunan |
|---|---|---|
| gecikme | `ClientAvatarState.moveCloak` | her eksende fark = konum − pelerin noktası; \|fark\| > 10 ise noktaya atlar (önceki değer de), değilse nokta += fark × 0,25 |
| sıra | `AbstractClientPlayer.tick` | `avatarState.tick(position(), deltaMovement)` hareketten ÖNCE: pelerin bir önceki tikin sonundaki konuma yaklaşır; `walkDistO = walkDist` aynı yerde |
| açı | `AvatarRenderer.extractCapeState` | d = pelerin − konum (ikisi de kısmi tikle ara değerli), f = gövde yönü: `capeFlap` = clamp(d.y × 10, −6, 32); `capeLean` = (d.x sin f − d.z cos f) × 100 × (1 − elitra), clamp(0, 150); `capeLean2` = (−d.x cos f − d.z sin f) × 100, clamp(−20, 20); sonra `capeFlap` += sin(yürüme × 6) × 32 × bob (kırpmadan sonra) |
| model | `PlayerCapeModel.createCapeLayer` | gövdenin alt parçası `cape`: `texOffs(0, 0)` `addBox(−5, 0, −1, 10, 16, 1)`, doku ölçeği (1, 0,5); yer (0, 0, 2), dönüş (0, π, 0); doku 64 × 64 |
| dönüş | `PlayerCapeModel.setupAnim`, `ModelPart.rotateBy` | `Model.setupAnim` önce `resetPose`; `cape.rotateBy(Y(−π) X(6 + lean/2 + flap) Z(lean2/2) Y(180 − lean2/2))`; `rotateBy` = dinlenme × q, ZYX Euler (joml `getEulerAnglesZYX`). Dinlenmeye göre: X(6 + lean/2 + flap) Z(lean2/2) Y(−lean2/2) |
| bob | `AbstractClientPlayer.updateBob` (`aiStep` başında) | hedef: yerde, ölmeyen, yüzmeyen için min(0,1, \|hız yatay\|), değilse 0; `bob += (hedef − bob) × 0,4`; binerken `resetBob` |
| yürüme | `LocalPlayer.move` | `walkDist += length(Δx, Δz) × 0,6` — YALNIZ `LocalPlayer`; `RemotePlayer`'da artmaz (başka oyuncunun pelerininde adım çırpması yok) |
| katman | `CapeLayer.submit` | görünmez ya da pelerin kapalıysa yok; göğüste kanat (elitra) varsa yok; göğüs zırhı varsa (0, −0,053125, 0,06875) blok kayar; `NO_OVERLAY` (kırmızı yanmaz) |

Ölçülen: 4,3 blok/sn yürüyüşte gecikme 4 tik (0,25'lik yaklaşmanın denge
noktası), `capeLean` = 400 × hız (blok/tik) = 86, pelerin 6 + 43 = 49°,
adım çırpması ± 3,2°.

**Filmin kuralı:** aktör oyuncunun kendi karakteri gibi (`LocalPlayer`,
üçüncü şahıs kamera): adım çırpması var. İlk karede görünen aktör önceden de
aynı hızla geliyordu (40 tik geriye uzatılır; pelerin ilk karede oturmuş
durur). Görünür olan aktör yeni varlık sayılır (oyunda yeni varlığın
pelerini konumuna atlar). Pelerin farkı aktörün o karede çizildiği konumla
alınır (oyunda da çizilen konum). Pelerin kendi modelimiz (10 × 20,5 × 0,75,
`omer_zirh`), açı oyununki. Zırhın kendi geometrisi olduğu için göğüs
zırhı kayması uygulanmadı.

## Tavana çarpma (2026-11-30)

9. madde, pencereden atlayış: Zisa'nın üst katı 2,94 blok, oyunun
zıplaması (1,25 blok) başı tavana sokuyordu. Aynı JAR'dan (aynı SHA-1)
`javap -c -p` ile okundu; JAR geçici klasöre indi ve silindi. Film aracında
`hareket._tavan_adimi`, `blender_film.ziplama_tavani`, `mekan.Mekan.tavan`;
kilit `test/pencere.mjs`.

| ne | sınıf | okunan |
|---|---|---|
| çarpışma | `Entity.move` | hareket kutusu bloklara göre kırpılır; dikey kırpılınca `verticalCollision` |
| hız | `Entity.restituteMovementAfterCollisions` | dikey çarpışmada düşey hız `(0 − vy) × 1 × sekme`; sekme `getEntityBounciness` (Entity'de 0): düşey hız 0 |
| sonra | `LivingEntity.travelInAir` | hareketten sonra `(vy − 0,08) × 0,98`: tavana değen tikin ardından −0,0784 |

**Filmin kuralı:** tavan ayak izinin (0,6 × 0,6) üstündeki, başın
tepesinden yukarıdaki en alçak katı kutunun tabanı; kutunun kenarına tam
değmek çarpmak sayılmaz, zaten içine girilmiş kutu sayılmaz (oyunda da
çarpışma yalnız yeni değilen kutuya). Yatay yol hedefe doğrusal (zıplamanın
eski kuralı); tavan yolun o tikteki yerinde sorulur. Hiç değmeyen zıplamada
hesap bire bir eskisi (Part 1'in iki zıplamalı sahnesi ölçüldü).

## Blok kırılması (2026-11-30)

9. madde. Aynı JAR'dan. Film aracında `arac/kirilma.py`, olay `blok_kir`
(`mekan.kir_olaylari`), kilit `test/pencere.mjs`.

| ne | sınıf | okunan |
|---|---|---|
| dağılım | `ClientLevel.addDestroyBlockEffect` | bloğun şekil kutularının her biri için kenar en çok 1, eksen başına max(2, ceil(kenar / 0,25)) bölme; her hücrenin ortasında bir `TerrainParticle`, hız argümanı (u − 0,5, v − 0,5, w − 0,5) |
| hız | `Particle(level, x, y, z, xd, yd, zd)` | her bileşene (r × 2 − 1) × 0,4; büyüklük (r + r + 1) × 0,15 × 0,4'e ölçeklenir, düşey + 0,1 |
| ömür | `Particle(level, x, y, z)` | int(4 / (r × 0,9 + 0,1)) tik |
| boy | `SingleQuadParticle`, `TerrainParticle` | 0,1 × (r × 0,5 + 0,5) × 2, yarısı: köşeler ± boy (kenar 0,1–0,2 blok); kameraya dönük |
| renk | `TerrainParticle` | 0,6 × boya (boyasız blokta 0,6); doku bloğun parçacık dokusunun çeyreği (uo, vo = r × 3; u uo/4 … (uo + 1)/4) |
| tik | `Particle.tick`, `Particle.move` | yaş++ ≥ ömür ise silinir; yd −= 0,04 (yer çekimi 1); hareket; hız × 0,98; yerdeyse yatay × 0,7; düşey hareketi tamamen kesilen parçacık durur (`stoppedByCollision`) |

**Filmin kuralı:** cam bloklar oyunun parçacıkları yerine filmin cam
levhasıyla kırılır (`dovus_efekt.cam_parcalari`, 2026-11-08'den beri
`cam_kir`); blok mekânda her parça kendi düştüğü yerin zeminine iner ve yana
açılan parça pervaza değince yanal hareketi orada kalır. Parçacıklar tohumlu,
duvara çarpmaz, yalnız zemine iner (puf gibi). Ses kitaplığımızdan (Mojang'ın
sesi kullanılmıyor): cam için `cam_kir`'in sesi, öteki bloklar için kısa taş
kırılması.

## Creeper patlaması (2026-11-25)

Kullanıcı: *"Sırada 3. madden devam et"* (surda creeper patlaması ve gedik).
Aynı JAR'dan (aynı SHA-1) `javap -c -p` ile okundu; JAR geçici klasöre indi
ve silindi. Film aracında `arac/gedik.py` + `mekan.ZamanliMekan`, kilit
`test/gedik.mjs`.

| ne | sınıf | okunan |
|---|---|---|
| şişme | `Creeper.tick` | `swell` her tik `swellDir` kadar artar; `maxSwell` 30 tik, ulaşınca patlar |
| patlama | `Creeper.explodeCreeper` | yarıçap `explosionRadius` 3, yüklü creeper 2 katı; merkez ayakların hizası (`getX`, `getY`, `getZ`); creeper o an yok olur (`discard`) |
| ışınlar | `ServerExplosion.calculateExplodedPositions` | 16 × 16 × 16 ızgaranın yüzeyindeki 1352 yön; güç yarıçap × (0,7 + rastgele × 0,6); 0,3 blokluk adımlar; blok ya da sıvı varsa güç −= (direnç + 0,3) × 0,3, hâlâ > 0 ise o blok kırılır; her adımda güç −= 0,225 |
| direnç | `ExplosionDamageCalculator` | max(blok, sıvı); hava ve sıvısız hücrede yok |
| itme | `ServerExplosion.hurtEntities` | 2 × yarıçap içindeki varlık, göz hizasından patlamaya doğru (1 − uzaklık / (2 × yarıçap)) × görünürlük blok/tik itilir. Görünürlük `getSeenPercent`: varlığın kutusundaki ızgara noktalarından patlamaya çizgi, blok kesmeyenlerin oranı. Sıra: önce ışınlar, sonra itme (bloklar yerinde), en son bloklar kalkar |
| boy | `EntityType` | creeper 0,6 × 1,7 (patlama noktasında baş yüksekliği denetimi) |

**Direnç** (`Blocks`, `strength(sertlik, direnç)`): taş tuğla, yosunlu,
çatlak ve oymalı taş tuğla, taş, andezit, cilalı andezit, kırık taş ve
yosunlu kırık taş 6,0; duvar, basamak ve yarım bloklar ana bloğun kopyası
(`registerWall`, `registerLegacyStair`, `registerSlab`); çimen 0,6, çakıl
0,6, tarla 0,6, toprak yol 0,65, toprak 0,5; tahta ve tahta basamak 3,0,
kütük 2,0 (`logProperties`), yaprak 0,2 (`leavesProperties`); cam ve cam
bölme 0,3; kar bloğu 0,2, kar 0,1; buz 0,5; fener 3,5; su 100; fıçı,
sandık, tezgâh 2,5; kitaplık 1,5; ocak 3,5; pişmiş toprak 4,2; ot, çiçek,
ekin ve meşale anında kırılır (0). Tabloda olmayan blok patlamaya girerse
`gedik.direnc` HATA verir: önce ölçülüp yazılır.

**Filmin kuralı (oyunda yok):** moloz yığını (kırılan taşın yarısı, yarım
blok yarım blok, 0,3 sn sonra), toz bulutu, güçlü itilen insanın düşmesi.
Hanedanın zemini tek kat olduğu için patlama çevresinde zeminin altına
toprak ve taş, surun altına taş temel konuyor (oyunda da zeminin altı dolu).

## Yıldırım (2026-11-25)

Kullanıcı: *"Sırada 3. madden devam et"* (sis duvarıyla yoğun kar fırtınası
ve şimşek). Aynı JAR'dan `javap -c -p` ile okundu, JAR silindi. Film
aracında `arac/firtina.py`, kilit `test/firtina.mjs`.

| ne | sınıf | okunan |
|---|---|---|
| ömür | `LightningBolt` | yaratılınca `life` 2, `flashes` = rastgele(3) + 1. Her tik: `life` 2 ise gök gürültüsü (ses 10000, perde 0,8 + rastgele × 0,2) ve çarpma sesi (perde 0,5 + rastgele × 0,2); `life`−−; `life` < 0 iken `flashes` 0 ise biter, değilse `life` < −rastgele(10) olunca `flashes`−−, `life` = 1 ve yeni tohum. `life` ≥ 0 olan tiklerde gök aydınlanır (`setSkyFlashTime(2)`) |
| biçim | `LightningBoltRenderer` | 8 parça × 16 blok. Ana çizgi tepeden aşağı her parçada yatayda rastgele(11) − 5 blok kayar ve çarpma noktasında biter (kaymalar önceden toplanıp çıkarılır); 2 dal: 7 − dal'ıncı parçadan başlar, 3 parça, rastgele(31) − 15. 4 iç içe katman, aynı tohum; yarı genişlik 0,1 + katman × 0,2, ana çizgide alt uçta (parça − 1) × 0,1 + 1, üst uçta parça × 0,1 + 1 katı. Renk (0,45, 0,45, 0,5), saydamlık 0,3, `RenderTypes.lightning` (toplanarak) |

Bu sayılarla bir yıldırım ilk çakıştan sonra 1–3 kez yeniden çakar ve her
seferinde biçim değiştirir (2–4 biçim), her çakış 2 tik parlar.

**Filmde oyundan farklı (filmin kuralı):** gök gürültüsü ışıktan uzaklık /
343 sn sonra çalar (oyunda anında, her yerde); gök parlamasının gücü filmin
(ClientLevel'in formülü okunmadı). Kar fırtınası, fırtına duvarı, göğün
kararması ve sis oyunun hava çiziminden alınmadı: bizim kodumuz.

## Kar örtüsü (2026-11-29)

Kullanıcı: *"karların yağmasına rağmen yerlerin hâlâ dümdüz olduğunu fark
ettin mi, bunu ayarlamamız lazım"*. Java 26.3 istemci JAR'ı (SHA-1
`e877b6a07acd633fb3bb475002175cec036e7b87`, resmî adres) scratchpad'e indi,
`javap -c -p` ile okundu, **JAR silindi**; depoya giren yalnız sayılar. Film
aracında `arac/kar_ortusu.py`, kilit `test/kar_ortusu.mjs`.

| ne | sınıf | okunan |
|---|---|---|
| kalınlık | `SnowLayerBlock` | `SHAPES[i] = Block.column(16, 0, i * 2)`: katman başına 2 px. Görünüş `SHAPES[katman]`, çarpışma `SHAPES[katman − 1]`: tek katman ayağı tutmaz |
| nereye | `SnowLayerBlock.canSurvive` | alttaki blok `CANNOT_SUPPORT_SNOW_LAYER` (buz, sıkıştırılmış buz, bariyer) ise hayır; `SUPPORT_OVERRIDE_SNOW_LAYER` (bal bloğu, ruh kumu, çamur) ise evet; yoksa alttakinin çarpışma biçimi üstte tam yüz (`isFaceFull UP`) ya da 8 katman kar |
| ne zaman | `Biome.shouldSnow` | yer boş (hava), blok ışığı < 10, `canSurvive` |
| hangi göz | `ServerLevel.tickPrecipitation` | `MOTION_BLOCKING` yükseklik haritasının üstü (çiçek, ot, meşale çarpışmasız: hareketi engellemez ama bulunduğu göz boş olmadığı için oraya kar yağmaz); katman en çok `min(max_snow_accumulation_height, 8)` |
| kaç katman | `GameRules` | `max_snow_accumulation_height` varsayılan **1** (0..8) |
| karlı çimen | `SnowyBlock` | üstünde `SNOW` etiketli blok (kar katmanı, kar bloğu, toz kar) olan çimen `SNOWY`: yan yüzü `grass_block_snow` |
| ışık | `Blocks` | fener 15, duvar meşalesi 14 (hanedandaki iki ışık bloğu; ötekiler doğrulanmadı) |

Sonuç: yollar (`dirt_path` 15/16 yüksek), merdiven ve alt yarım basamak
çatılar, çit, cam bölme ve fener kar tutmaz; fenerin 5 blok içinde kar
yağmaz. **Filmde oyundan ayrılan yer (kullanıcı, 2026-11-29: "Yollar,
Çatılar"):** yollar, merdivenler ve alt yarım basamaklar filmde de karlı;
kar bloğun üstü açık yüzlerine iner. Bu oyunun kuralı değil, filmin
kararı; fenerin çevresi oyundaki gibi karsız.
**Filmin kuralı (oyundan okunmadı):** ışığın yayılışı blok blok (opak
tam küpten geçmez, her adımda 1 azalır); oyunun ışık motoru (`LightEngine`)
okunmadı, yaprağın ve suyun ışığı fazladan kısması yok. Ova düzlemi karın
ortalama rengi (MCprep `snow.png`, sRGB 249, 254, 254).

## Piglin (2026-12-05)

Kullanıcı: *"3. bölümde anlaşılacak bir tane sahne: piglinler, bir tanesi
çapa atıyor, kafasının üstünde soru işareti var."* Aynı Java 26.3 istemci
JAR'ından `javap -c -p` ile ve varlık dosyalarından okundu; JAR depoya
girmedi. Film aracında `arac/piglin_film.py`, kilit `test/piglin_lav.mjs`.

| ne | kaynak | okunan |
|---|---|---|
| model | `AdultPiglinModel.createBodyLayer` | `PlayerModel.createMesh` (geniş kol; ceket, kol, pantolon katmanları 0,25) + `AbstractPiglinModel.addHead`: baş 10 × 8 × 8, burun 4 × 4 × 1, iki diş 1 × 2 × 1; kulaklar (±4,5, −6, 0)'da 1 × 5 × 4, ±30°; şapka boş |
| kulak | `AbstractPiglinModel.setupAnim` | `a = yaş × 0,1 + yürüme × 0,5`, `g = 0,08 + yürüme hızı × 0,4`; sol zRot `−30° − cos(1,2 a) g`, sağ zRot `30° + cos(a) g` |
| çapa | `items/golden_hoe.json` → `item/handheld.json` | `thirdperson_righthand`: dönüş (0, −90, 55), öteleme (0, 4, 0,5), ölçek 0,85; model `ItemModelGenerator` (her opak piksel 1 px kalın) |
| savuruş | `HumanoidModel.setupAttackAnimation`, `SwingAnimation.DEFAULT` | WHACK, 6 tik: gövde yRot `sin(√s 2π) 0,2`; kol xRot `−= sin(outQuart(s) π) 1,2 + sin(s π)(0,7 − baş xRot) 0,75`; kol yRot `+= 2 × gövde`; kol zRot `+= −0,4 sin(s π)` |
| elde | `HumanoidModel.poseRightArm` (ITEM) | kol xRot `× 0,5 − π/10` |
| boy | `EntityTypes` PIGLIN | 0,6 × 1,95, göz 1,79 |
| can | `Piglin.createAttributes` | 16 |
| soru işareti | `textures/font/ascii.png` ('?' hücresi), `Font` | 5 × 7 glif; gölge 1 px sağa ve aşağı, renk / 4 |

**Filmin kuralı:** oyunda çapayı yere indiren bir hareket yok (oyuncu
havada savurur); filmde savuruş sırasında bel öne eğilir (`BEL_EGIM`
65°). Takılma, çekiştirme (bel 4° geri, kol ucu yerinde tutar) ve
bırakma oyunda yok. Soru işareti oyunun yazı tipi, ama oyunda böyle bir
işaret yok: filmin anlatımı.

## Nether ve lav (2026-12-05)

Lav koyu sahnesi için (Satanachia'nın eridiği yer). Aynı JAR'ın veri
paketinden ve `javap` ile; film aracında `arac/lav_koyu.py`, kilit
`test/piglin_lav.mjs`.

| ne | kaynak | okunan |
|---|---|---|
| boyut | `data/minecraft/dimension_type/the_nether.json` | tavan var, gök ışığı yok, `skybox` none; sis başı 10, sonu 96 blok; ortam ışığı 0,1 |
| biyom | `data/minecraft/worldgen/biome/nether_wastes.json` | sis rengi #330808 |
| lav sisi | `LavaFogEnvironment` | renk `0xFF991A00` (0,6 / 0,1 / 0); sis 0,25 → 1,0 blok; ateşe dayanıklılıkta 0 → 5,0; seyircide −8 → görüş uzaklığının yarısı |
| lav dokusu | `textures/block/lava_still.png.mcmeta` | 16 × 320, 20 kare, `frametime` 2, kareler 0..19..1 |
| lav yüzeyi | sıvı modeli | kaynak bloğun üstü 14/16 (komşusu lav değilse) |

**Filmin kuralı:** lav altı çekimi ateşe dayanıklılıktaki görüşle (5 blok;
yoksa 1 blokta hiçbir şey görünmez). Oyunun sisi doğrusal, Cycles hacmi
üstel: yoğunluk 0,3 ile 2 ve 3 blokta geçirgenlik 0,55 ve 0,41 (oyun 0,60
ve 0,40). Satanachia'nın iskeleti (iri insan, 1,5 kat; renkler, duruş)
oyunda yok: Claude'un önerisi.
