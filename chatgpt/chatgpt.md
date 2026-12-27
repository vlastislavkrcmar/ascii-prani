# Přenosný kontext pro nový chat – ASCII přání 1.0.0

## Zadání pro asistenta

Pokračuj v českém projektu tvorby hravých textových přání pro jehličkovou tiskárnu. Nejde o rastrový obrázek ani Unicode/Braille Art, ale skutečný kopírovatelný ASCII TXT. Prostuduj tento kontext, `../dokumentace/tisk.md`, `../dokumentace/tvorba.md`, `../dokumentace/pojmenovani.md`, příslušné vzory a katalog. Při odlišnostech má aktuální pokyn uživatele přednost před staršími edicemi. Neprováděj akce na GitHubu bez příslušného pokynu a dostupného přístupu. Nepředstírej, že máš k dispozici přílohy či ověření, které nevidíš.

## Účel, vývoj a uživatelská zpětná vazba

- Účel: vkládaná ASCII přání k zakoupeným předtištěným přáním. Uživatel chce radost z tvorby sdílet na GitHubu. Motto projektu: **Standardizovat formát, nikoliv tvořivost.** A **Ať žije svoboda srdce a myšlení.**
- Původní papír 70 × 170 mm. Uživatel potvrdil úspěšný fyzický tisk podzimního stromu. Kmen se znaky `|:|`, větve `\`, `/`, `-`, přirozená nepravidelná koruna a různě natočené listí. Ocenil schematické zachycení přírodní rozmanitosti. Rozměry předtištěného přání a obálky nebyly zpočátku sladěné; staré 70 × 170 mm není projektový DL ani C5. Uživatel má obálky DL, řešil také C5 a různé rozměry zakoupených přání. Nechce nadbytečnou rozměrovou laboraci.
- První edice: 45 přání, hravost a spojení myšlenky s kresbou oceněny. Nejasný byl původně obrázek 25 (ptáček) a 38 (pomlázka). U pomlázky po úpravách uživatel motiv rozpoznal, ale upozornil na vliv předchozí znalosti námětu. Nepovažovat vysvětlení za slepý test.
- Pomlázka je dlouhá asi 1 m, vrbová, pružná, se zdobeným silnějším držadlem jen na délku dlaně (přibližně 1:15) a stuhami nebo mašlí na tenčím konci. Nezobrazovat ji jako rovný ozdobný sloup. Ptáček: zřetelný zobák, oko, křídlo, ocas, nohy na větvi.
- Edice 02: 50 přání, 25 motivů × dvě orientace, experiment s DL/C5 a okrajovou rezervou. Edice 03: pouze DL, dodatečná rezerva zrušena; 25 P, 10 panoramat L, 15 L s obrázkem vedle textu. Uživatel schválil obě kompozice na příkladu plachetnice.
- Uživatel výslovně doplnil, že u portrait má volný prostor být převážně dole: začít tisknout obsah hned nahoře, aby se celý obrázek s přáním mohl vejít i na kratší papír. Žádné zbytečné úvodní či koncové prázdné řádky. Vodorovně kompozici vyvážit. Toto pravidlo zavedené po edici 03 je součástí v1.0.0.
- Uživatel ocenil kolekci 50 a schémata, následně odsouhlasil rozšíření na 200 i nové kategorie podle vlastní úvahy asistenta. V1.0.0 obsahuje 100 motivů ve dvou orientacích, 18 kategorií. 50 dřívějších přání zachováno s korekcí úvodních prázdných řádků, 150 nových. Přibližně vyrovnané orientace byly žádoucí; není povinné v budoucnu každý motiv párovat.

## Výtvarné preference

- Schematická jednoduchost při zachování přirozené rozmanitosti, hravost, čitelnost a prostor pro představivost.
- Vystihovat typické proporce, materiál a fyzikální vlastnosti, nejen siluetu. Obrazová metafora je vítána. Názvem nevnucovat interpretaci při zkoušce rozpoznání.
- Obrázek může vyjadřovat myšlenku, například most = přátelství, maják = naděje. Text samostatně, tematicky propojený s kresbou. Nemusí být jen sváteční, může povzbudit, poděkovat nebo jen udělat radost. Česká přání, bez diakritiky v tiskovém TXT.
- Portrét: kresba nahoře, přání pod ní, nevyužitá plocha dole. Landscape: široký obrázek a právě jeden řádek přání pod ním, nebo obraz vedle víceřádkového a klidně osobnějšího textu. Podíl obou částí podle motivu. Nepřidávat povinné okrajové pásmo a neotáčet mechanicky hotový portrét.
- K 7. červnu (vzpomínka na Alana Turinga) přesné znění uživatelova motta **„Ať žije svoboda srdce a myšlení.“** V ASCII `At zije svoboda srdce a mysleni.`; zalomení lze. Nejde o historický citát Turinga. Binární iniciály `01000001` a `01010100` = A, T; schéma stroje je symbolické.

## Technická pravidla

- Aktuálně pouze DL: pracovní papír 99 × 210 mm, obálka 110 × 220 mm; žádná dodatečná projektová okrajová rezerva. Mechanické okraje tiskárny přesto platí. 10 CPI, 6 LPI; `dl-p` nejvýše 38 sloupců × 49 řádků, `dl-l` 82 × 23. Tiskové soubory ASCII znaky 32–126 a CRLF, bez tabulátorů, BOM, Unicode a ostatních řídicích znaků.
- Názvy `NNN-dl-p/l-motiv.txt` (001–200 v první veřejné edici); tematické adresáře, stabilní jedinečná ID. Nepřepisuj existující soubory bez pokynu. Pro nové motivy použij další volná ID. Při revizích zachovávej historii v Gitu.
- Programově ověř každé TXT. Prázdný prostor není povinnost vyplnit. Uživatel potvrdil fyzický tisk původního úzkého podzimního stromu a dalšího přání; doporučuje tisk z webového prohlížeče bez okrajů. Celá kolekce DL nebyla fyzicky prověřena. Uváděj pravdivě stav kontroly, neodvozuj estetickou kvalitu z technické validace.

## Nácvik a obnovení kontextu

`nacvik/textove_vzory/` obsahuje původní textový strom v2 a v3, pomlázku v2 a v3 a obě schválené landscape plachetnice. Historické vzory nejsou součástí 200 tiskových souborů a mohou mít starší mřížku. Pro další nácvik lze použít i samotnou kolekci, zvláště její katalog. Inspirační odkazy od uživatele: https://fsymbols.com/text-art/ a https://emojicombos.com/text-art.

Sedm uživatelem dodaných PNG předloh je v samostatném soukromém ZIP, nikoliv v budoucím veřejném repozitáři. Případně je rozbal a přilož k novému chatu; nešířit je veřejně bez ověření práv. Externí HTML zdroj nebyl do veřejné kolekce zahrnut. Uživatel zvolil CC0 1.0 Universal pro přání, texty, dokumentaci a vlastní textové vzory; 0BSD pro pomocný kód. Cílem je maximální svoboda využití pro každého a pro každý účel, i komerční, bez povinného uvedení autora. Viz `../LICENCE.md`, `../LICENSE` a `../nastroje/LICENSE`. Nepřidávej CHANGELOG.md; historii případně ponechávej Gitu. Tento balíček je připraven k publikaci, nikoliv potvrzením zveřejnění repozitáře.

Při založení nového chatu nahraj tento Markdown, tiskovou dokumentaci a vybrané TXT i případné soukromé obrazové předlohy. Pokud nový chat umí ZIP otevřít, lze mu předat celý archiv; jinak ho rozbal. Samotné nahrání souboru není zárukou trvalé paměti. Při dalších změnách udržuj kontext aktuální.

Vhodný pokyn pro nový chat: „Prostudujte přiložený kontext, dokumentaci a vybrané vzory. Navážeme na tvorbu ASCII přání pro jehličkovou tiskárnu. Zachovejte hravost, výtvarné zásady, formát DL a volný prostor dole u portrait; na šířku využijte vhodnou ze dvou schválených kompozic. V dalších tématech máte tvůrčí volnost.“
