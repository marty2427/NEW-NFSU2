# Test Tripo – Skyline R34

Cíl: postavit vedle sebe Skyline vygenerovaný v Tripu a stažený model, který už ve hře je.
Obě auta se porovnají ve stejném nočním i denním světle a projedou stejným testem demolice.

Hotový prompt pro Cowork, který to celé udělá sám: `PROMPT_COWORK.md`.
Obrázky ke stažení jako ZIP:
https://github.com/marty2427/NEW-NFSU2/raw/claude/fervent-archimedes-bu9k3a/assets/test_tripo/skyline_tripo_vstup.zip

## 1. Vstupní obrázky (složka `vstup/`, totéž je v `skyline_tripo_vstup.zip`)
Jsou to snímky našeho staženého Skyline na světlém pozadí. Všechny mají stejné měřítko, takže Tripo dostane nejlepší možný vstup.
- `1_predek.png` = **Front**
- `2_levy_bok.png` = **Left** (levý bok auta, tedy strana, která je vlevo, když v autě sedíte a díváte se dopředu)
- `3_zad.png` = **Back**
- `4_pravy_bok.png` = **Right**
- `5_tri_ctvrte.png` = jeden obrázek pro režim „jeden obrázek“

## 2. Generování v Tripu
1. **Varianta A (hlavní):** pokud Tripo nabídne víc obrázků (Multiview / Multiple images),
   nahrajte obrázky 1–4 do políček Front, Left, Back, Right.
   **Varianta B:** pokud ne, použijte jen `5_tri_ctvrte.png`.
2. Zvolte **Best Quality** (nejnovější model) se zapnutou texturou, **PBR** a nejvyšším rozlišením textur, jaké jde.
3. Po vygenerování spusťte **Segmentation** (rozdělení na díly) v nejvyšší přesnosti.
   Potom **Fill Parts / doplnění dílů** v režimu **AI Completion**.
4. Export: **GLB** s texturami (PBR). Díly nespojovat.
   - `skyline-tripo.glb` = model před rozdělením
   - `skyline-tripo-dily.glb` = model po rozdělení a doplnění dílů

Volitelně (varianta C): stejný postup z jedné skutečné fotky Skyline z internetu. To ukáže, jak by dopadlo
auto, které ještě nemáme a pro které nemáme vlastní snímky.

## 3. Jak model předat
- Pošlete GLB do chatu s Claudem (pokud aplikace .glb nevezme, zabalte ho do .zip), nebo
- nahrajte soubory do této složky (`assets/test_tripo/`) na GitHubu ve větvi Clauda.

## 4. Co se pak udělá (Claude)
Model se zapojí jako auto `skyline_tripo` (měřítko, kola, materiály). Pak se vyfotí oba Skyliny:
3/4 zepředu a zezadu, bok, předek, shora, detail světlometu, detail kola, interiér oknem.
Potom následují snímky po 3, 6 a 9 nárazech a po výbuchu, ve dne i v noci.
Výsledek bude jeden obrázek s oběma auty vedle sebe:
```
godot --path . -- --demotest=skyline --detail --noc --shots=A
godot --path . -- --demotest=skyline_tripo --detail --noc --shots=B
python3 tools/porovnani_aut.py A B porovnani.png --nazvy "Stažený model,Tripo"
```
