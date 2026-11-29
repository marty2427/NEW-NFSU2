Úkol: V Tripu (tripo3d.ai, jsem přihlášený a mám předplatné) vygeneruj 3D model auta Nissan Skyline GT-R R34 z mých obrázků, rozděl ho na díly a výsledné soubory nahraj na GitHub. Je to test kvality pro moji hru, takže všude vol nejvyšší kvalitu. Kredity neřeš.

1) Stáhni vstupní obrázky jako ZIP a rozbal ho:
https://github.com/marty2427/NEW-NFSU2/raw/claude/fervent-archimedes-bu9k3a/assets/test_tripo/skyline_tripo_vstup.zip
Obsahuje: 1_predek.png, 2_levy_bok.png, 3_zad.png, 4_pravy_bok.png, 5_tri_ctvrte.png. Je na nich modrý Skyline na světlém pozadí, všechny pohledy ve stejném měřítku.

2) Generování na tripo3d.ai (3D Workspace / Image to 3D):
- Pokud jde nahrát víc obrázků najednou (Multiview / Multi-image), nahraj: Front = 1_predek.png, Left = 2_levy_bok.png (levý bok auta, příď je na obrázku vlevo), Back = 3_zad.png, Right = 4_pravy_bok.png.
- Pokud víc obrázků nejde, nahraj jen 5_tri_ctvrte.png.
- Nastavení: Best Quality (ne Clean Topology), nejnovější verze modelu, textura zapnutá, PBR zapnuté, nejvyšší rozlišení textury (HD/4K), pokud jde vybrat.
- Vygeneruj. Pokud výsledek nevypadá jako auto (je rozteklý nebo chybí kola), zkus to jednou znovu. Když to nepomůže, zkus variantu s jedním obrázkem 5_tri_ctvrte.png a nech si oba výsledky.

3) Exportuj celý model: formát GLB, s texturami (PBR). Pojmenuj ho skyline-tripo.glb.

4) Rozdělení na díly: spusť Segmentation (nejnovější verze, nejvyšší přesnost). Potom doplnění dílů (Fill Parts / Complete) v režimu AI Completion, ne Quick Cap. Udělej screenshot se seznamem dílů. Exportuj GLB s texturami a díly nespojuj, ať zůstanou samostatné objekty. Pojmenuj ho skyline-tripo-dily.glb.

5) Nahraj na GitHub do této složky:
https://github.com/marty2427/NEW-NFSU2/tree/claude/fervent-archimedes-bu9k3a/assets/test_tripo
Použij Add file → Upload files. Nahraj oba GLB a screenshoty z Tripa (náhled modelu a seznam dílů). Commitni přímo do větve claude/fervent-archimedes-bu9k3a se zprávou „Tripo Skyline test“. Ne do main a nevytvářej pull request. Žádné jiné soubory neměň ani nemaž.
Pokud má soubor víc než 25 MB, GitHub ho přes web nevezme. Pak ho zabal do ZIP. Když je pořád moc velký, ulož ho do složky Stažené soubory a napiš mi to.

6) Na konci mi napiš krátkou zprávu: jaký režim jsi použil (4 obrázky, nebo 1), jaké nastavení a verzi modelu, kolik kreditů to stálo, jak velké jsou soubory, jaké díly vznikly po rozdělení a jestli se něco nepovedlo.
