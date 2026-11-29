# Dílna – příprava 3D modelů aut pro demolici

Skript pro Blender (5.2 LTS), který ze staženého modelu udělá auto připravené pro demolici.
Původní soubor zůstane beze změny a vznikne nový `*-dilna.glb`.

```
blender -b --python tools/dilna/dilna.py -- tools/dilna/auta/skyline.json [--nahled SLOZKA]
```
`--nahled` uloží obrázky auta s díly obarvenými podle druhu: kapota červeně, kufr oranžově,
dveře modře, blatníky zeleně, nárazníky žlutě, zrcátka fialově, karoserie šedě.
V cloudu: Blender je ve scratchpadu a pro náhled je potřeba `xvfb-run -a`.

## Co dílna udělá
1. Srovná model: metry, předek +Z, levý bok +X, zem y = 0, střed mezi koly v x = z = 0.
2. Z karoserie vyřízne díly „vyplněním“ od zadaných bodů (`seed`). Plocha se šíří přes sousední
   trojúhelníky a zastaví se na spáře (otevřená hrana modelu), na ostré hraně (`max_uhel`, výchozí 50°)
   nebo na hranici krabice dílu (`box`). K dílu přibere i samostatné kousky celé uvnitř krabice
   (klika, spoiler, zrcátko).
3. Dílům dá tloušťku plechu. Karoserie dostane i vnitřní obložení (materiál `interier`).
4. Kola rozdělí na 4 objekty `kolo_pl`, `kolo_pp`, `kolo_zl`, `kolo_zp`.
5. Skla rozdělí na okna. Okna uvnitř `okno_box` dílu patří k dílu (dveře odpadnou i s oknem).
6. Pod kapotu postaví jednoduchý motorový prostor: vanu, blok motoru, víko ventilů, sání,
   vzduchový filtr, chladič, věže tlumičů a baterii.
7. Materiály přejmenuje na předvolby hry (`lak`, `sklo`, `svetlo_kryt`, `zadni_svetlo`, …).

Hra pak díly, kola i materiály najde sama podle názvů. V `data/modely_aut.cfg` stačí:
```
[skyline]
soubor = "res://assets/cars/nissan-skyline-r34/skyline-dilna.glb"
otoceni = 180.0
polomer_kola = 0.324
svetla_predni = [Vector3(0.723, 0.628, 2.588), Vector3(-0.712, 0.628, 2.588)]
```

## Nastavení auta (`tools/dilna/auta/<auto>.json`)
Souřadnice jsou v metrech v souřadnicích auta: x = doleva +, y = nahoru, z = dopředu +.
- `zdroj`, `vystup` – cesty od kořene projektu.
- `otoceni`, `meritko`, `kola_pozice`, `polomer_kola` – jako v původním `modely_aut.cfg`
  (středy kol v původních souřadnicích modelu). `otoceni` je ve stupních a otočí model
  tak, aby předek mířil na +Z.
- `karoserie` – název objektu s lakem, ze kterého se řežou díly.
- `kola` – objekty s koly (mohou být všechna 4 v jednom). `sklo` je objekt se skly.
- `materialy` – přejmenování materiálů na předvolby hry.
- `skryt` – objekty, které se zahodí.
- `tloustka_dilu`, `tloustka_karoserie` – tloušťka plechu v metrech.
- `motor` – motorový prostor:
  - `od_skla` – odstup od spodní hrany kapoty u skla,
  - `od_predku` – odstup od přední hrany kapoty,
  - `polosirka` – polovina šířky prostoru,
  - `dno` – výška dna prostoru.

  Bez klíče `motor` se motor nestaví.
- `dily` – seznam dílů (pořadí = přednost: dřív uvedený díl si plochy vezme dřív). Každý díl má:
  - `nazev` – klíč dílu ve hře: `kapota`, `kufr`, `dvere_lp`/`pp`/`lz`/`pz`, `naraznik_predni`/`zadni`,
    `blatnik_l`/`p`, `zrcatko_l`/`p`,
  - `seed` – body uvnitř dílu, odkud se vyplňuje (bez `seed` se díl skládá jen ze samostatných kousků),
  - `box` – krabice `[[min],[max]]` nebo seznam krabic,
  - `max_uhel` – nejostřejší hrana, přes kterou se ještě vyplňuje,
  - `okno_box` – okna uvnitř této krabice patří k dílu,
  - `zrcadlit: true` – vytvoří i díl pro pravou stranu (x → -x, `_l` → `_p`, `_lp` → `_pp`).

## Jak připravit další auto
1. Rozbor modelu: `blender -b --python tools/dilna/analyza.py -- tools/dilna/auta/<auto>.json SLOZKA`.
   Vypíše objekty a jejich rozměry v souřadnicích auta a nakreslí spáry a ostré hrany karoserie
   (`hrany_bok.png`, `hrany_shora.png`, mřížka po 0,25 m). Podle nich se nastaví `seed` a `box`.
   Pro rozbor stačí v JSON `zdroj`, `otoceni`, `meritko`, `kola_pozice`, `polomer_kola` a `karoserie`.
2. Zkopírovat `skyline.json`, upravit názvy objektů a materiálů, polohy `seed` a krabice.
3. Spustit s `--nahled` a obarvené díly zkontrolovat. Když díl „přeteče“, zúžit krabici,
   snížit `max_uhel` nebo změnit pořadí dílů.
4. Zapsat auto do `data/modely_aut.cfg` a projet `--demotest=auto --detail`.
