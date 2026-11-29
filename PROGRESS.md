# PROGRESS – stav projektu NEON WRECK

> Tento soubor si přečti na začátku každé práce na projektu.

## Aktuální stav
**Fáze 2 – demolice, 1. krok (promáčkliny, praskající a rozbitá skla, uvolněné a odpadlé díly, hoření → výbuch): HOTOVO, čeká na otestování.**
Hráč ještě otestuje 9. kolo a odpoví na otázky. Čeká se na zapojení 50 nových aut (modely jsou v `assets/cars`, seznam v `assets/cars/SEZNAM_NOVYCH_AUT.md`).
**Test Tripo – Skyline R34: HOTOVO** – stažený model vyhrál (výsledky níže, snímky `assets/test_tripo/vysledek/`).
**Dílna (`tools/dilna/`): Skyline R34 HOTOVO** – 10 odpadávajících dílů, motor pod kapotou, čeká na otestování hráčem.
Další auta půjdou přes dílnu postupně (s nimi i zapojení 50 nových aut).

## Fáze
| # | Fáze | Stav |
|---|------|------|
| 1 | Základ: projekt, auto, jízda, kamera, základní poškození a výbuch | ✅ hotovo |
| 1b | Přepracování: skutečná auta, styl NFSU2, velká mapa, tachometr, nová fyzika | ✅ hotovo (čeká na zpětnou vazbu) |
| 2 | Plná demolice: deformace, odpadávající díly, kouř/oheň, rozbitné okolí, zvuky | 🔧 probíhá (1. krok hotov) |
| 3 | Zbraně a nástrahy | – |
| 4 | Soupeři (AI) | – |
| 5 | Neonové město a tratě, HUD závodu | – |
| 6 | Garáž a kariéra | – |
| 7 | Doladění, menu, nastavení, gamepad, export .exe | – |

## Zpětná vazba hráče k fázi 1 (a co se s ní udělalo)
- Drift se „zasekával“ na 12° → nový plynulý model pneumatik + auto se bez volantu samo srovná. ✅
- Na mokru málo klouže → `mokra_silnice = 0.78`, menší přilnavost ve smyku. ✅
- Auta příliš křehká → poškození až od ~25 km/h, náraz 100 km/h ≈ 10–14 %. ✅
- Chce styl a pocit co nejblíž NFSU2 → noční město, mokré ulice, sodíkové lampy, neony, mlha,
  nízká kamera, rozmazání v rychlosti, nitro plameny, body za drift. ✅ (bez kopírování obsahu hry)
- Bylo moc tma → mnohem světlejší (lampy, okna, výlohy, obloha, expozice). ✅
- Hranaté ošklivé auto → skutečné 3D modely (Octavia, Mustang, Silvia, CC BY). ✅
- Skutečná auta a značky jsou OK (soukromý projekt) → výkon/hmotnost/pohon podle skutečných aut. ✅
- Větší trať: parkoviště + město s ulicemi. ✅
- Bez pruhu poškození v HUD; poškození vidět na autě. ✅ (zatím kouř/oheň/matný lak, promáčkliny ve fázi 2)
- Moderní tachometr vpravo dole. ✅
- Začít Octavií. ✅ (výchozí auto)

## Zpětná vazba hráče k fázi 1b (a co se s ní udělalo)
- FPS: VYSOKÁ 100–120, ULTRA ~80 (RTX 3060 Ti) → rezerva na víc světla.
- Auta „vůbec nezatáčela“, jen ruční brzdou, hodně klouzala → nové řízení:
  natočení kol podle rychlosti (kola nepřejdou do smyku), auto se otáčí přesně podle volantu,
  arkádová přilnavost (auto jede tam, kam míří), drift jen ruční brzdou + plyn/protismyk,
  pojistka proti roztočení, po smyku/nárazu se auto samo srovná. ✅
  Naměřeno (všechna 3 auta): 60 km/h → poloměr 10–17 m, 100 km/h → ~52 m, slalom stabilní, bez smyku.
- Silvia „splašená“, Mustang se překrucoval → zadní přilnavost ≥ přední, menší vliv plynu na smyk. ✅
- Silvii se „motala kola“ → kola se otáčí kolem skutečné osy pneumatiky, brzdové třmeny se netočí. ✅
- Pořád moc tma, auto není vidět → expozice 1.45, ambient 1.5, silnější lampy, jemné světlo nad autem hráče,
  lak méně kovový (víc barvy). ✅
- Nápisy originálněji → vymyšlené podniky (česky/anglicky), 12 neonových písem, rámované cedule,
  svislé hotelové cedule, šipky s běžícím světlem, blikající neony, billboardy se žárovkami. ✅
- Kód NFSU2 není veřejný (EA), nelze ho použít – řízení je postavené na stejných arkádových principech.

## Zpětná vazba hráče – 3. kolo (a co se s ní udělalo)
- Auta pořád málo zatáčela, přední kola nebyla vidět natočená, zatáčelo se jen ruční brzdou,
  do driftu šla moc snadno a špatně z něj vyjížděla →
  - varianty řízení na F7: ARKÁDA (výchozí, ~2× ostřejší), SPORT (předchozí), DRIFT, EASY VEHICLE PHYSICS (převzaté, MIT),
  - přední kola jsou vidět natočená i v rychlosti (jen vzhled),
  - drift začne až po podržení ruční brzdy (0,3 s) v zatáčce nad 40 km/h; skončí, když hráč srovná volant
    nebo pustí plyn.
  Naměřeno (Octavia, 100 km/h, plný rejd): ARKÁDA R≈24 m, DRIFT ≈35 m, SPORT ≈52 m, EVP ≈35 m.
- Nový otáčkoměr ve stylu NFSU2 (moderně): kouřový ciferník, šikmé číslice, svítící oblouk otáček, převod
  se šipkou pro přeřazení, velká rychlost, modrý oblouk N2O nahoře vpravo, malý budík turba.
- Pro vývoj den (F8 přepne na noc s neony).
- Otázka Blender / jiný engine – zodpovězeno v chatu (Blender je na modely, Godot zůstává).

## 4. kolo – „vylaď to jako velmi dobře hratelnou arkádu“ (hráč dal volnou ruku)
- **Nové jádro řízení** (`scripts/car/car.gd`, část „Jizda v rovine“): žádné pneumatiky po kolech, ale arkádový model:
  volant → cílová rychlost otáčení auta (omezená `ostrost_zataceni` / rychlost a nejmenším poloměrem),
  boční síla drží auto ve směru jízdy do `prilnavost` (g); když se auto točí rychleji, než unese přilnavost,
  vybočí zadkem nejvýš o `max_uhel_smyku` a otáčení se přibrzdí (krátký smyk, ne roztočení).
  Drift: ruční brzda v zatáčce → menší přilnavost, volant řídí natočení, plyn drží rychlost, volant rovně = konec.
  Boční síla působí pod těžištěm → karoserie se naklání na pružinách.
- **Proč:** tři kola ladění hybridního modelu (síly pneumatik + asistenti) hráči nesedla („nezatáčí“).
  Nový model má pár srozumitelných čísel a jde měřit.
- **Měření řízení počítačovým jezdcem** (`scripts/car/ai_driver.gd`): jede po zaoblené stopě s rychlostním profilem,
  volant ovládá jako klávesnice (jen vlevo/vpravo/nic). Výsledek (okruh 1080 m, 8 zatáček):
  všechna 3 auta kolo ~40–41 s, odchylka od stopy ≤ 1,2 m, 0 nárazů, zatáčky v ~70 km/h, smyk do 12°.
  Při přehnané rychlosti auto vyjede ven (nedotáčivě), neroztočí se. Jezdec poslouží ve fázi 4 jako soupeř.
- **Okruh** (`scripts/world/circuit.gd`): trasa přes 8 křižovatek, svítící šipky, brána START/CÍL, čas kola v HUD,
  klávesa T postaví auto na start.
- **Lampy jdou porazit** (v rychlosti nad 25 km/h), hydranty odstrčit; menší tření o zdi (auto se o zeď otře a jede dál).
- **Kamera:** dívá se ve směru jízdy (je vidět natočení auta v zatáčce a ve smyku), při brzdění se přiblíží,
  při zrychlení a nitru zaostane, nevleze do budov.
- **Zvuky** (`scripts/car/car_audio.gd`, `tools/generuj_zvuky.py`): vše syntetické – motor (R4 / V8, dvě vrstvy podle otáček),
  kvílení pneumatik podle smyku, nitro, vítr, nárazy, škrábání, řazení, odfuk turba. Klávesa M = ztlumit.
  Pozor: zvuk nešlo v cloudu poslechnout, jen změřit (hlasitost, frekvence) – čeká na ohlas hráče.
- **Aktualizace bez stahování ZIPu:** `AKTUALIZOVAT.bat` (git fetch + reset, případně nainstaluje Git přes winget),
  `HRAT.bat` spustí hru přímo bez editoru.
- Varianty F7: ARKÁDA (výchozí), SPORT, DRIFT násobí hodnoty auta (`x_...` v auta.cfg); EVP = převzaté řízení.

## 5. kolo – velké město, okruh, zvuk motoru, tachometr (přání hráče)
- **Velké město** (`scripts/world/city_map.gd` = plán, `city_builder.gd` = stavba): graf ulic místo mřížky –
  22 křižovatek, 42 ulic, 16 km silnic, průměr ~1,7 km. Okružní bulvár (široký, plynulé oblouky), vnitřní okruh,
  paprsky, centrum s úhlopříčkami (nepravidelné úhly, vlásenky až 124°). ~1800 domů (dvě řady, v centru věžáky),
  ~315 lamp, ~680 cedulí. Zdi podél ulic jsou jedna souvislá kolize (auto se neodráží o spáry).
  Úprava plánu: stačí změnit `NODES` / `EDGES` v city_map.gd; kontrola `godot --headless --path . -s res://scripts/dev/map_check.gd`.
- **Tréninková plocha**: blok bez domů (~58 000 m²) severozápadně od centra – rampy, kontejnery, sudy, sklad „NITRO GARÁŽ“.
- **Městský okruh** (`circuit.gd`): 3,7 km, 10 křižovatek (bulvár → vnitřní okruh → centrum → zpět), svítící šipky,
  brána START/CÍL, průjezdní body. Auto začíná na startu; T = zpět na start.
- **Minimapa** (`scripts/ui/minimap.gd`) vlevo dole: natáčí se podle auta, okruh azurově, zelená tečka = kam jet.
- **Počítačový jezdec** má závodní stopu (`Circuit.racing_line()`: zatáčky najíždí zvenku, poloměr podle šířky ulice).
  Naměřeno (g = 1,5, klávesnicové řízení): Octavia 1:43, Mustang 1:41, Silvia 1:41, 0 nárazů, zatáčky od 63 km/h, max ~205 km/h.
- **Tachometr přepracován** (`scripts/ui/tachometer.gd`): moderní digitální přístrojovka, písmo Oxanium, rovné číslice,
  svítící oblouk otáček, uprostřed rychlost, dole převod (zeleně = přeřaď), vpravo modrý oblouk N2O. Budík turba zrušen.
- **Zvuk motoru znovu** (`tools/motor_synth.py`): model výfukových pulsů → svody → potrubí → tlumič + šum sání a mechaniky.
  3 motory: `r4` (Octavia, kultivovaný), `r4s` (Silvia, chraplavý, praská do výfuku), `v8` (Mustang, bublavý).
  Pro každý 5 smyček pod plynem + 3 bez plynu, hra mezi nimi prolíná (malé přelaďování = přirozenější), hvizd turba.
  Volně dostupné nahrávky (OpenGameArt, CC0) jsem zkoušel – jen hluboké bručení, nepoužitelné.
  Starý zvuk měl 95 % energie v pásmu 80–200 Hz (proto zněl jako bzučení), nový má harmonické do ~2–4 kHz.
  Pozor: pořád nešlo poslechnout, jen změřit. Když nebude stačit → skutečné nahrávky přes Cowork (např. Freesound).
- Ve dne okna a výlohy svítí jen slabě (v noci naplno).

## 6. kolo – obří město (přání hráče: „asi 10× větší, nepravidelné, podle reálných měst“)
- **Plán města se generuje předem skriptem** `tools/generuj_mesto.py` → `data/mesto.json` (hra ho jen načte).
  Rozměr ~5,7 km napříč (plocha ~24 km², 10× víc), **213 km silnic** (dřív 16), 722 křižovatek, 1 124 ulic.
  Vzory ze skutečných měst: řeka s nábřežími a 10 mosty (Praha, Paříž), okružní třída kolem starého města
  (Vídeň), paprskové bulváry + druhý okruh (Moskva, Paříž), pravidelná mřížka s mrakodrapy (Manhattan),
  městská dálnice dokola (pařížský Périphérique), předměstí se zatočenými ulicemi, průmyslová čtvrť s velkými bloky.
  Jak to funguje: hlavní tahy jsou křivky → najdou se křížení → mezi ně se nasypou body (hustota podle čtvrti)
  → spojí se tak, aby se ulice nekřížily (Gabrielův graf) → pročistí se (ostré úhly < 44°, slepé ulice, ulice moc
  blízko sebe, příliš ostré oblouky) → řetězy bodů se spojí do plynule zatočených ulic.
  Změna města = upravit skript (hustoty `SPACING`, tahy v `build_majors`, `SEED`) a spustit ho; náhled: `python3 tools/generuj_mesto.py nahled.png`.
- **Stavba města po dlaždicích** (`city_builder.gd`, dlaždice 320 m): ~20 000 domů se kreslí hromadně (MultiMesh,
  jeden shader, vzhled podle čtvrti – staré město nízké cihlové, mřížka mrakodrapy, průmysl haly);
  lampy (~3 600), cedule (~5 700) a drobnosti existují jen do ~400 m od kamery a načítají se po kouscích
  (nejdelší krok ~8 ms). Zdi = jedna kolizní síť. V mezerách mezi domy stojí plot (neviditelná zeď nikde není „ve vzduchu“).
  Dálnice má protihlukové stěny se svítícím pruhem, nábřeží a mosty zábradlí, řeka vodní hladinu.
- **Volné plochy**: 3 tréninkové plochy (klávesa **P** přenese na další), 12 parkovišť/dvorů, náměstí s pomníkem ve starém městě.
- **4 okruhy** (klávesa **O** přepíná, **T** = na start): Centrum 3,4 km · Nábřeží 8,7 km · Dálnice 12,1 km · Velký okruh 7,0 km.
  Počítačový jezdec (g = 1,5) je všechny projel bez nárazu: Centrum 1:40 (Octavia), Nábřeží 3:12 a Velký okruh 3:19 (Mustang),
  Dálnice 3:07 (Silvia, max 247 km/h).
- **Velká mapa města** na **TAB** (`scripts/ui/big_map.gd`), minimapa kreslí jen okolí + řeku + sever (červená tečka).
- **Tachometr potřetí** – styl novějších NFS: žádný kotouč, tenký oblouk s dílky, svítící „ocas“ za ručičkou, velká rychlost,
  převod v šikmém rámečku, nitro jako řada šikmých dílků. Číslice rovné (písmo Oxanium).
- Načtení hry trvá o ~6–8 s déle (staví se město). Kdyby vadilo → uložit postavené město do souboru.

## Fáze 2, 1. krok – demolice auta (`scripts/car/car_damage.gd`)
Postup rozpadu: promáčkliny → praskající skla → uvolněné díly (plandají) → rozbitá skla → odpadlé díly
→ kouř (50 %) → černý kouř (75 %) → oheň (90 %) → po 8 s hoření výbuch (`cas_horeni` v auta.cfg) nebo hned při 100 %.
- **Promáčkliny**: v místě nárazu se posunou vrcholy sítí karoserie dovnitř (síla a poloměr podle rychlosti nárazu,
  odolnosti auta, max. 32 cm), „zvlnění“ plechu a natočení normál, aby byla promáčklina vidět i ve světle.
  Funguje u všech aut bez nastavování. Mřížka vrcholů se počítá ve vlákně po postavení auta, samotné promáčkliny
  taky ve vlákně; hlavní vlákno jen znovu sestaví dotčené sítě (naměřeno do ~6 ms). Vnitřek auta (motor, sedadla)
  se nepromačkává. Kolizní krabice auta se nemění.
- **Skla**: každé okno zvlášť (sklo se rozdělí na souvislé kusy). Nejdřív praskne (textura s paprskovitými prasklinami),
  pak se rozbije a vysypou se střepy; čelní a zadní sklo vydrží víc. Při 80 % poškození praskne všechno, při výbuchu
  se všechno rozbije. Zvuk `sklo_1/2.wav`.
  Okna se najdou podle předvolby „sklo“ v `modely_aut.cfg`, podle průhlednosti materiálu nebo jména.
  **Silvia, RX-7 a BMW M3 zatím skla nemají** (okna nejsou poznat: neprůhledný materiál / jedna textura) – doplnit názvy materiálů.
- **Díly** (`dily` v `modely_aut.cfg`): kapota, kufr, dveře, nárazníky, blatníky. Po prvních nárazech se uvolní
  a plandají na pantu (kapota/kufr podle brzdění, dveře v zatáčkách, nárazník visí na jednom konci), dalším poškozením
  upadnou a zůstanou ležet (zvuk `dil_1/2.wav`). Nastaveno: Octavia (10 dílů), Mustang (6), Silvia (4), Supra (8), Impreza (zadní difuzor).
  **Skyline, RX-7 a BMW nemají díly jako samostatné části modelu** → zatím jen promáčkliny a skla.
- **Test**: `godot --path . -- --demotest=octavia [--shots=SLOZKA]` – zmrazené auto dostane 12 umělých nárazů
  ze všech stran, vypíše stav skel a dílů a časy; se `--shots` fotí auto.

## Dílna – příprava aut pro demolici (`tools/dilna/`, návod `tools/dilna/README.md`) – Skyline HOTOVO 29. 11.
- **Blender 5.2 LTS** v cloudu (stáhnout z download.blender.org do scratchpadu, `blender -b --python ...`; náhledy přes `xvfb-run -a`).
- `dilna.py` + nastavení auta `tools/dilna/auta/<auto>.json` → `assets/cars/<auto>/<auto>-dilna.glb` (původní .glb zůstává).
  `analyza.py` vypíše objekty a nakreslí spáry/ostré hrany karoserie (podle nich se nastaví `seed`/`box` dílů).
- Díly se vyřezávají „vyplněním“ od bodu uvnitř dílu; zastaví se na spáře (Skyline má spáry jako otevřené hrany sítě),
  ostré hraně nebo hranici krabice. Nárazníky potřebovaly 2 krabice (bok nárazníku je nižší než střed), blatníky se řežou dřív.
- **Tloušťka plechu**: vnější plocha zůstává přesně původní (i s normálami), přidá se jen vnitřní strana a lem
  (Solidify na kopii). Solidify přímo na dílu smazal ručně laděné normály modelu → pod klikou byl vidět hrbol.
  Karoserie má zevnitř tmavé obložení (`interier`) – přes okna už není vidět „skrz“ auto.
- **Hra** (`car_model.gd`): materiály pojmenované jako předvolba (`lak`, `sklo`, …) dostanou předvolbu samy, kola `kolo_pl/pp/zl/zp`
  a díly pojmenované podle klíče se najdou samy → v `modely_aut.cfg` stačí `soubor`, `otoceni`, `polomer_kola`, `svetla_predni`.
  Demolice zná i `zrcatko_l`/`zrcatko_p`.
- **Skyline**: kapota, kufr (se spoilerem), 2× dveře (s okny a klikou), 2× blatník, 2× nárazník, 2× zrcátko; motor pod kapotou
  (vana, blok, červené víko ventilů, sání, filtr, chladič, věže tlumičů, baterie). 57 tis. vrcholů (původně 32 tis.), 5,6 MB.
  Jízda beze změny (0–100 km/h 3,6 s, okruh Centrum s jezdcem 110,1 s vs. 110,3 s původní). Náraz bez vykreslování 0–10 ms.
  Snímky: `tools/dilna/nahledy/` (díly barevně, demolice původní vs. dílna ve dne a v noci).
- Původní Skyline zůstal jako auto `skyline_puvodni` (pro srovnání, je i v nabídce aut ve hře).

## Test Tripo vs. stažený model (Skyline R34) – HOTOVO 29. 11.
**Výsledek: stažený model je pro hru výrazně lepší.** Snímky: `assets/test_tripo/vysledek/` (souhrn_noc/den, porovnani_noc/den,
studio_detail, studio_vse). Tripo (Cowork, 4 pohledy, H3.5 Preview, 8K textura, segmentace Detailed, AI Completion) dodal:
- **Celý model** (`skyline_tripo_celek`): tvar velmi věrný, ale 4,87 mil. trojúhelníků (náš 62 tis.), 149 MB, jeden materiál
  (lak nejde přebarvit, světla nesvítí), kola srostlá s karoserií, **okna neprůhledná a namalovaná** (interiér nakreslený na skle,
  v noci okna svítí jako lampy), uvnitř nic. Promáčkliny: přestavba sítě 142 ms na náraz (náš ~1 ms) = záškub.
- **Na díly** (`skyline_tripo`): 71 dílů, 3,26 mil. trojúhelníků, 1 mil. vrcholů, 99 MB. **Textury dílů spadly na 32–256 px**
  (jen jeden díl 1024) → skvrnitý, „hrbolatý“ lak, švy mezi díly. **Kapota je jeden kus se střechou.** Kola: 4–8 kusů na kolo
  (nesouměrně). Okna jsme udělali průhledná → **auto je uvnitř prázdné** (přes čelní sklo jsou vidět zadní světla zevnitř).
  Odpadávání dílů naší demolicí fungovalo (dveře, nárazníky, blatníky). Přestavba sítě 5,6 ms na náraz (náš ~1 ms).
  **Oprava měření:** dříve uváděné „náraz až 343–464 ms“ bylo zkreslené vykreslováním v cloudu (první zobrazení nových
  materiálů, např. prasklého skla) – bez vykreslování (`--headless`) trvá náraz u všech modelů 1–10 ms.
  Hořící auto nezčerná (nemá materiál „lak“).
- Vstup byl ten nejlepší možný (snímky našeho modelu). Z obyčejných fotek by výsledek byl horší.
- Závěr: auta dál ze stažených modelů + dílna (díly, sklo, interiér); Tripo na rekvizity, zbraně, interiér/motor (viz rozhodnutí).
- Konfigurace testovacích aut zůstává v `modely_aut.cfg`/`auta.cfg`; bez modelů se auta nenabízí. ZIPy s modely z Tripa
  (105 MB) jsou jen v historii gitu, aby se hráči nestahovaly: `git show ab93d68:assets/test_tripo/skyline-tripo-dily.zip > x.zip`
  (a `skyline-tripo.zip`), rozbalit do `assets/test_tripo/modely/`.
  Poznámka: `skyline_tripo_celek` nemá kola → test vypíše chybu „index 2“ (jen testovací auto, nevadí).

### Jak byl test připraven
- **Vstup pro Tripo**: `assets/test_tripo/vstup/` = 4 pohledy (Front, Left, Back, Right) + 3/4 pohled našeho Skyline
  na světlém pozadí, stejné měřítko, 1024 px. Složka má `.gdignore` (Godot ji neimportuje). Návod pro hráče: `assets/test_tripo/NAVOD.md`,
  prompt pro Cowork (vygeneruje v Tripu a nahraje GLB do `assets/test_tripo/` v této větvi): `assets/test_tripo/PROMPT_COWORK.md`,
  obrázky i jako `skyline_tripo_vstup.zip` (repo je veřejné, odkaz `github.com/marty2427/NEW-NFSU2/raw/<větev>/assets/test_tripo/skyline_tripo_vstup.zip`).
  Vyrobeno: `godot --path . --resolution 1536x1536 res://scenes/dev/model_viewer.tscn -- --car=skyline --vstup --out=SLOZKA/skyline`
  (`--vstup` = světlé pozadí, odlesky z denní oblohy, stín, ořez všech pohledů stejným čtvercem).
- **Srovnání**: `--demotest=ID --detail` = bez HUD, 8 záběrů nového auta (3/4 zepředu a zezadu, bok, předek, shora,
  detail světlometu, detail kola, interiér oknem) a po 3/6/9 nárazech a výbuchu 3/4 a interiér.
  `python3 tools/porovnani_aut.py A B vystup.png --nazvy "Stažený model,Tripo"` složí snímky vedle sebe.
  V cloudu trvá jeden běh ~8 min (softwarové vykreslování).
- Až model dorazí: zapojit jako `skyline_tripo` (modely_aut.cfg + tuning se stejnými hodnotami jako `skyline`),
  vyfotit obě auta ve dne i v noci, poslat hráči srovnání a rozhodnout o dílně.

## 9. kolo – zpětná vazba k 8. kolu (přání hráče)
- **Neviditelné překážky a křivé chodníky u křižovatek ve svahu** (hlavní stížnost):
  roh chodníku je teď pás mezi okrajem vozovky a okrajem bloku (nezasahuje do silnice), výška rohu podle obou ulic,
  a ulice se u křižovatky zkracují i o šířku chodníku (generátor i `CityMap` stejným vzorcem, max. 48 m).
  Nová automatická kontrola `scenes/dev/road_check.tscn` projede celou mapu paprsky:
  **překážky 0** (dřív 16 míst), „schody“ nad 9 cm jen na 93 místech a max. 22 cm (lom povrchu ve svahu, auto přejede).
- **Řízení**: jen ARKÁDA a SPORT (F7), drift a GEVP smazány. Víc zatáčí hlavně bez plynu (`zataceni_bez_plynu`),
  v ostré zatáčce bez plynu auto trochu zpomalí (`ubrani_v_zatacce`). Ruční brzda otáčí méně (`otaceni_v_driftu`),
  ale bez limitu – auto se dá přetočit až o 180°. Slabší brzdy (10 500). Těžší auta: přídavná gravitace
  `extra_gravitace = 0.6` a měkčí odskok tlumičů → méně odskakují z obrubníků a hrbolů.
  Test: všech 8 aut × oba režimy objelo okruh Centrum; M3 objelo všech 8 okruhů.
- **Kamera** (C přepíná): Blízko, Za autem, Výš (výchozí), Zhora, Ptačí, Kapota. Ve svahu se kamera naklání s autem
  (vyhlazeně), takže z kopce je vidět silnice před autem.
- **Časy kol**: kola se počítají dál, HUD ukazuje kolo, poslední, nejlepší a **rekord**. Rekordy pro okruh + auto + řízení
  se ukládají do `zaznamy/rekordy.json`, každé kolo do `zaznamy/casy_kol.csv` (ve složce hry, aktualizace je nesmaže,
  do gitu nejdou). T = na start okruhu.
- **Navigace**: nahoře uprostřed ukazatel příští zatáčky (šipka + vzdálenost, blíž = větší, těsně před ní bliká),
  větší svítící šipky v zatáčkách. Křižovatky mají přechody pro chodce a u větších semafory → jsou poznat z dálky.
  Velká mapa (TAB): auto má pulzující kruhy, velkou šipku a zaměřovací kříž přes celou mapu.
- **Mapa** (`tools/generuj_mesto.py`, 3571 ulic, 2298 křižovatek): **dvě města** vedle sebe (A a protáhlé B),
  dohromady ovál; řeka přes obě; **pás hor na severu** (výšky až 800 m, hřebenovka, 2 serpentiny, 3 výjezdy, okruhy přes vrcholy);
  **magistrála** (39,8 km) jako nepravidelný ovál přes obě města – zatáčky doleva i doprava, dlouhé rovinky mezi městy,
  12 nájezdů; 8 náměstí, 5 tréninkových ploch (10–47 ha). Okruhy: Centrum, Nábřeží, Dálnice A, Velký okruh,
  Magistrála, Kopce, Centrum B, Dálnice B (okruhy „Dvě města“ a „Hory B“ se zatím nepodařilo sestavit).
- **Tréninkové plochy**: 6 skokánků (výška 0,8–6 m) s volným rozjezdem a dopadem a svítícími pruhy před nájezdem.
- **Tachometr**: ostřejší – plynulý stín místo vrstvených kruhů, „ocas“ ručičky jako jeden plynulý přechod,
  vyhlazené okraje; nitro jako **plynulý šikmý pruh** (jako NFSU2).
- **Plamen nitra**: nový – dva kužele (zelenkavý plášť + svítivé jádro), „diamanty“, mihotání a zelené světlo pod autem
  (`scripts/fx/nitro_flame.gd`, `shaders/nitro_flame.gdshader`).
- **Zvuky motorů**: všechny kromě BMW (to se hráči líbilo) jsou hlubší a hladší – měkčí náběh pulsů, menší rozdíly mezi válci,
  méně náhodného „poskakování“ (to dělalo dojem dvouválcové sekačky), nižší rezonance. Neověřeno poslechem.

- **Oprava (hlásil hráč u staré „osmičky“)**: pilíře mostů stály i na silnici pod mostem a daly se projet →
  pilíř nad jinou silnicí/chodníkem se nestaví (na nové mapě 18 takových), ostatní mají kolizi.
  Jízda „pod vodou“: na nové mapě žádná silnice pod hladinou není; `road_check` to nově hlídá (POD VODOU: 0).

## 8. kolo – 5 nových aut (modely dodal hráč přes Cowork, `assets/cars/`)
- **Auta** (klávesy 1–8 nebo N): Octavia, Mustang, Silvia, **Skyline R34** (AWD, 235 kW, stabilní, „Godzilla“),
  **Supra MK4** (RWD, 250 kW, nejrychlejší na rovince, na plyn přetáčí), **RX-7 FD** (RWD, 1280 kg, nejhbitější, snadno driftuje,
  křehčí), **Impreza WRX STI** (AWD, rallyová, drží i na mokru), **M3 E46** (RWD, motor bez turba do 8000 ot.).
  Naměřeno 0–100 km/h: Skyline 3,7 s, Impreza 3,9 s, M3 4,3 s, RX-7 4,4 s, Supra 4,6 s; max 241–258 km/h.
  Testovací jezdec objel okruh Centrum se všemi pěti bez tvrdého nárazu.
- **Zvuky**: 5 nových motorů v `tools/motor_synth.py`: `r6` (M3, šestiválec bez turba), `r6t` (Supra, hlubší s turbem),
  `r6s` (Skyline, chraplavý s turbem), `boxer` (Impreza, nepravidelné „bublání“), `rot` (RX-7, wankel).
- **Načítání modelů** (`car_model.gd`) umí nově:
  - `kola_vyrezat` – kola slitá s jinými díly (Skyline: všechna 4 kola v jedné síti; Supra: levé+pravé v jedné;
    BMW: kola součástí celé karoserie) se rozloží na souvislé kusy a kusy uvnitř válce kola se přesunou na otočný uzel kola.
    Výsledek se pamatuje (podruhé se auto postaví za pár ms).
  - `vycentrovat` – model posunutý stranou (Skyline, RX-7) se vycentruje podle kol.
  - přesný obrys karoserie u natočených dílů (RX-7 měl obrys 4,4 m vysoký → špatná kolize).
- Měřítka: Skyline 1,38, RX-7 1,485, Supra 1,0, Impreza 0,836, BMW 17,96 (model byl ve špatných jednotkách).
- BMW má celou karoserii v jedné textuře (černá s polepem) – barva laku se u něj nemění.
- Autorství modelů se podle přání hráče nikde neuvádí (soukromý projekt).

## 7. kolo – terén, mosty, kopce, magistrála, 2× větší mapa (přání hráče)
- **Mapa 2× větší**: poloměr města 3,9 km (plocha ~48 km²), **422 km silnic**, 1 268 křižovatek, 2 010 ulic,
  ~37 000 domů, ~7 200 lamp, ~29 000 stromů. Přibyl třetí okruh tříd a 6 vedlejších paprsků.
- **Nerovný terén**: každá ulice má výšky (generátor řeší výšky všech ulic najednou: blízko přírodního terénu,
  omezený sklon – ve městě do ~9 %, dálnice do 3 %, horské silnice do ~22 %). Teren mimo ulice je výšková mapa
  `data/teren.bin` (mřížka 16 m, int16 po 2 cm + maska dlažba/tráva), kreslí se shaderem `terrain.gdshader`.
  Řeka teče v korytě ~4 m pod městem, nábřeží má zeď až k vodě.
- **Magistrála** (19 km): velká „osmička“ napříč celou mapou, zatáčí na obě strany a sama sebe kříží mostem.
  **22 mimoúrovňových křížení** (12 mostů, 11 podjezdů) + 4 úrovňové nájezdy. Most min. 7,7 m nad spodní silnicí.
  Podjezd má opěrné zdi, most zábradlí, spodek mostovky a nad řekou/údolím pilíře.
- **Kopce za městem** (na severozápadě, jako v NFSU2): serpentiny se 6 vlásenkami, hřebenovka se dvěma sjezdy,
  vrcholy až ~700 m, výhled na celé město. Stromy, chalupy, svodidla.
- **Okruhy (6)**: Centrum 4,3 km · Nábřeží 9,0 · Dálnice 15,4 · Velký okruh 7,5 · **Magistrála 19,1** · **Kopce 10,4**.
  Testovací jezdec: Centrum 2:07 (Octavia), Magistrála 4:52 (Mustang, max 255 km/h), Kopce 4:06 (Silvia), všude 0 nárazů.
- **Fyzika**: silnice, chodníky, křižovatky, plochy a mostovky jsou jedna kolizní síť (dřív rovná zem).
  Zdi bloků sledují výšku ulice (2,5 m pod ní až 5,5 m nad ní – pod mostovku se vejdou). Hluboko pod mapou
  je záchranná rovina; když auto propadne, hra ho vrátí na nejbližší ulici.
- Načítání okolí za jízdy: nejdelší krok ~4 ms (modely rekvizit se načtou předem). Stavba města při startu ~13 s (cloud).
- Dohled domů 4,8 km, stromů 3,2 km, kamera do 9 km (z kopců je vidět celé město).
- Výběr auta: klávesy 1–8 nebo N (další auto) – připraveno pro 5 nových aut (čekají na stažení přes Cowork).
- Generátor: `python3 tools/generuj_mesto.py [nahled.png] [--cache]` (`--cache` = jen přepočet výšek, 4 s;
  celá síť ~90 s). Tvar magistrály `MAG`, kopců `terrain()` a `hill_roads()`.

## Oprava po 6. kole: hra po aktualizaci nenaběhla (nahlásil hráč)
- **Příčina:** `HRAT.bat` spouštěl přípravu Godotu (`--import`) jen úplně poprvé. Po aktualizaci s novými skripty
  (třídy `CityMap`, `Minimap`, `BigMap`) a novými zvuky/písmem tak zůstal starý seznam tříd v `.godot/`,
  hlavní skript se nepřeložil a otevřelo se jen prázdné okno. Zopakováno v cloudu (stará verze → nová bez importu).
- **Oprava:** `HRAT.bat` si pamatuje označení poslední stažené verze (`.git\FETCH_HEAD` → `.godot\nw_verze.txt`)
  a po každé aktualizaci spustí `--headless --import` (pár vteřin). Hra navíc zapisuje záznam do `hra_log.txt`
  (když něco nepůjde, hráč ho pošle) a při startu ukáže obrazovku „stavím město“ (stavba města: 3–5 s v cloudu).
- **Poučení:** po každé změně, která přidá třídu (`class_name`) nebo soubor k importu, je nutný import – řeší to HRAT.bat.
  .bat soubory pořád nejdou v cloudu spustit (jen Linux) – čeká na potvrzení hráče.

## Co je hotovo
- **Auta** (`scripts/car/car.gd`, `car_model.gd`): 3D modely .glb, nastavení modelů v `data/modely_aut.cfg`
  (kola, materiály, světla, díly pro demolici, opravy modelu). Lak s clearcoatem, brzdová světla, reflektory se stínem.
- **Fyzika**: raycast odpružení, plynulý model pneumatik (smyk, kruh přilnavosti), motor podle výkonu v kW,
  automatická převodovka s otáčkami, odpor vzduchu dopočítaný z max. rychlosti, nitro, drift s asistencí,
  brzdění motorem, samo se postaví na kola. Výchozí útlum Godotu je vypnutý (jinak auta jela max ~115 km/h).
- Naměřeno (bez nitra): Octavia 0–100 za 5,1 s, Mustang 4,6 s, Silvia 4,7 s; 0–200 za 19–22 s.
- **Ladění jízdy**: `tuning/auta.cfg` (česky okomentované), F6 = znovu načíst.
- **Poškození**: práh ~7 m/s, násobek 0.6 / odolnost; kouř od 50 %, černý kouř od 75 %, oheň od 90 %, výbuch 100 %.
- **Mapa**: viz 6. kolo výše (obří město z vygenerovaného plánu). Budovy s texturami, okny a výlohami (jeden shader,
  hodnoty na dům), neonové nápisy, reklamy na střechách, lampy (MultiMesh + světla s dosahem podle kvality).
  Silnice: jeden mesh a shader s vodorovným značením a kalužemi.
- **Kamera**: nízko za autem, při zrychlení zaostává, v rychlosti se vzdálí a chvěje, FOV roste, nitro přidá.
- **HUD**: digitální přístrojovka (vpravo dole), minimapa (vlevo dole), čas kola, body za drift, název auta, FPS.
- **Efekty**: radiální rozmazání v rychlosti, čáry při nitru, modré plameny z výfuku, kouř pneumatik, jiskry, výbuch.
- **Grafika**: Forward+, SDFGI, objemová mlha, SSR, SSAO/SSIL, bloom; předvolby NÍZKÁ–ULTRA (F5).

## Důležitá rozhodnutí
- **Vývoj běží v cloudu (Claude Code na webu)**, ne přímo na PC Monster. Kód se předává přes GitHub
  (repo `marty2427/NEW-NFSU2`). Hlavní větev = `claude/intelligent-pasteur-j1fblf` – tu stahuje `AKTUALIZOVAT.bat`,
  hráč chce, aby se do ní nahrávalo vždy (29. 11.). Pracovní větev sezení se do ní posílá jako fast-forward.
- V cloudu testuji Godot 4.7.2 (Linux): kontrola skriptů, automatický jízdní test, měření zrychlení,
  snímky obrazovky přes softwarové vykreslování (FPS tam nejde změřit).
- Cloud má plný přístup k internetu (nastavil hráč). Modely ze Sketchfabu stahuje Cowork (vyžaduje přihlášení).
- Vlastní fyzika auta (RigidBody3D + paprsky) místo VehicleBody3D – lépe se ladí arkádový drift.
- Scény se staví převážně v kódu (méně křehké .tscn soubory).
- Styl NFSU2 = inspirace atmosférou a pocitem, ne kopie mapy, HUD 1:1 ani obsahu původní hry.
- Textury v `assets/textures` mají v `.import` zapnuté mipmapy a VRAM kompresi (normal mapy jako normal map).
- **Auta = stažené modely, ne AI** (rozhodnuto s hráčem 29. 11.; hráči jde jen o kvalitu, ne o čas ani kredity).
  Modely od lidí mají přesný tvar, průhledná skla s interiérem a oddělené materiály (lak jde přebarvit, světla svítí).
  AI (Tripo) má sklo neprůhledné, kabinu plnou a texturu se zapečeným světlem, což naší demolici nevyhovuje.
  Plán: „dílna“ v Blenderu (skript v cloudu) dodělá každé auto: díly zvlášť (kapota, kufr, dveře, nárazníky, blatníky,
  zrcátka, spoiler), tloušťka plechu a vnitřní strana, pod kapotou motorový prostor, ve dveřích rám, každé okno zvlášť
  jako sklo, jednotné materiály, kola v souboru, jednodušší verze pro soupeře. Slabé modely (MR2, Silvia S14, Trabant,
  Impala, GTO) nahradit. Než začne, ověří se to testem Tripo vs. stažený Skyline (níže).
- **Tripo (předplatné hráče) se použije tam, kde dává smysl:**
  1. rekvizity a demolice okolí: bariéry, kontejnery, kužely, trosky, garáž,
  2. zbraně a nástrahy pro fázi 3 (tam se AI hodí nejvíc),
  3. interiér nebo motor pro auta, kterým chybí.

## Známé nedostatky / nápady na později
- Silvia: model je „výstavní“, dveře a kapota se zavírají v kódu (`transformace`, `reset_deti` v modely_aut.cfg).
- Promáčkliny karoserie a odpadávání dílů během jízdy – fáze 2 (díly jsou už v modelech označené).
- Skutečný motion blur (Compositor efekt) zvážit ve fázi 7.
- Výkon na PC Monster ověřit na obřím městě; ladit jde v `city_builder.gd`: `DETAIL_ON/OFF` (dosah lamp a cedulí),
  `BUILDING_VIEW` (dohled domů), a dosah světel lamp v `graphics.gd`.
- Okruhy „Dvě města“ a „Hory B“ – opravit body trasy v generátoru.
- Grafika aut a města (lepší materiály, detaily budov, odlesky) – hlavně fáze 7, levná vylepšení průběžně.
- Při exportu do .exe (fáze 7) přidat `data/*.json` a `tuning/*.cfg` do exportovaných souborů.
- Zatím bez provozu, chodců a bez výškových rozdílů (mosty, tunely) – nápad do fáze 5.

## Další krok
- Počkat na zpětnou vazbu k 9. kolu a na odpovědi na otázky, opravit chyby, pak fáze 2 (plná demolice).
- Dílna: Skyline hotový → podle ohlasu hráče další auta (nejdřív 7 původních, pak 50 nových). Motor by šel
  nahradit modelem z Tripa (motor RB26 apod.), pokud se jednoduchý motor nebude líbit.

## Vývojářské poznámky
- Automatický test: `godot --path . -- --autotest [--shots=SLOZKA] [--rychle]`
- Test řízení: `godot --headless --path . -- [--profil=arkada|sport] --handlingtest=octavia`
- Kontrola povrchu silnic (schody, neviditelné překážky): `godot --headless --path . res://scenes/dev/road_check.tscn`
  (výstup jde do stderr; při spuštění přes rouru použít `stdbuf -o0 -e0`); detail místa:
  `godot --headless --path . res://scenes/dev/road_probe.tscn -- --bod=x,z --r=14`
- Test okruhu s počítačovým jezdcem: `godot --headless --fixed-fps 120 --path . -- --lap=octavia --g=1.5 --okruh=0 --kol=1 --limit=420`
  (`--fixed-fps` = běží rychleji než skutečný čas, `--okruh=0..3`, `--analog` = plynulý volant, `--r=2` = odstup od obrubníku,
  `LAPDEBUG=1` = podrobný výpis; na konci vypíše i měření načítání okolí)
- Plán města znovu vygenerovat: `python3 tools/generuj_mesto.py [nahled.png]` (numpy, scipy)
- Kontrola plánu města: `godot --headless --path . -s res://scripts/dev/map_check.gd`; počty: `-- --statistika`
- Zvuky znovu vygenerovat: `python3 tools/generuj_zvuky.py` (numpy, scipy); motor se ladí v `tools/motor_synth.py` (slovník ENGINES),
  otáčky smyček musí sedět s tabulkou v `scripts/car/car_audio.gd`
- Nahrávka se zvukem: `godot --path . --write-movie slozka/f.png --fixed-fps 20 -- --kvalita=0 --lap=mustang`
- Noc místo dne: přidat `--noc`
- Měření zrychlení: `godot --headless --path . -- --speedtest=octavia`
- Prohlížeč modelu: `godot --path . res://scenes/dev/model_viewer.tscn -- --view=res://cesta.glb --out=/slozka/prefix`
  nebo s `--car=octavia` (hotové auto).
- Snímky města: `godot --path . -- --snapshot=SLOZKA [--pohledy=mapa,start,reka,stare,mrizka,dalnice,plocha,okruh0..7] [--tacho=otacky,rychlost,nitro] [--noc] [--mapa] [--auta=id,id] [--nitro=id,id]`
- Ladicí klávesa K = +25 % poškození.
- Dílna: `blender -b --python tools/dilna/dilna.py -- tools/dilna/auta/skyline.json [--nahled SLOZKA]`, rozbor modelu `tools/dilna/analyza.py`.
- Test demolice: `godot --path . -- --demotest=octavia [--shots=SLOZKA] [--detail]`; výpis dílů/skel modelu:
  `godot --headless --path . -s res://scripts/dev/part_names.gd -- id1 id2`, materiály: `-s res://scripts/dev/mat_names.gd -- id`
