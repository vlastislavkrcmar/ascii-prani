# Tiskový profil DL

Cílem je jednoduchý, přenosný a čitelný text pro jehličkovou tiskárnu. Vydání používá pouze DL. Rozměr obálky DL je 110 × 220 mm; pracovní rozměr vloženého papíru je 99 × 210 mm (třetina A4). Předtištěná přání mohou mít jiné rozměry. Od pracovní plochy již neodečítáme žádnou dodatečnou projektovou okrajovou rezervu.

| Profil | Papír (šířka × výška) | Max. sloupce × řádky | Nominální rozměr mřížky |
|---|---|---|---|
| `dl-p` | 99 × 210 mm | 38 × 49 | 96,52 × 207,43 mm |
| `dl-l` | 210 × 99 mm | 82 × 23 | 208,28 × 97,37 mm |

Výpočet: celá část (šířka v mm / 2,54), celá část (výška v mm / (25,4 / 6)). Základ je 10 CPI a 6 LPI; jiné nastavení změní fyzické rozměry. Jde o logickou mřížku, nikoli garantovanou tisknutelnou plochu libovolné tiskárny.

## Praktická pravidla

- Vlastní tiskové soubory: 7bitové ASCII (znaky 32–126 a CRLF), CRLF i na konci posledního řádku. Žádné BOM, tabulátory, diakritika, escape sekvence ani jiné řídicí znaky.
- Praktické doporučení uživatele: tisknout z webového prohlížeče, nastavit okraje na žádné, pokud to tiskárna umožňuje.
- Používat neproporcionální písmo. Vypnout automatické zalamování, změnu měřítka, záhlaví a zápatí. Zachovat levé mezery a vnitřní prázdné řádky.
- Portrét: začít kresbou hned na prvním řádku, přání umístit pod ni. Nevyužitý prostor ponechat na papíru hlavně dole; nepřidávat do TXT prázdné řádky na začátek ani na konec. Vodorovné vystředění zachovat. Toto usnadňuje tisk na kratší papír, pokud se do jeho skutečné tiskové plochy celý obsah vejde.
- Landscape: široký motiv s jedním řádkem přání pod ním, nebo kresba vedle delšího textu. Kompozici vyvážit podle motivu. Prázdná místa uvnitř obrázku jsou přirozenou součástí výtvarného návrhu, nikoliv pevně předepsanými okraji.
- TXT samo nenastavuje stránku ani orientaci. Nastavit tiskárnu/ovladač a papír dle potřeby. Širší text není příkazem k otočení tisku o 90°.
- Skutečné mechanické okraje a rozměr předtištěného přání mají přednost před teoretickými limity. Vyzkoušet nejprve jeden vzorek. Případně upravit hustotu nebo kresbu a zastřihnout vložený papír. Větší kresba se automaticky nevejde na užší papír.

## Ověření

Dřívější úzký formát 70 × 170 mm byl úspěšně použit u podzimního stromu. Uživatel následně ohlásil další povedený fyzický výtisk a doporučil tisk z prohlížeče bez okrajů. Celá kolekce DL nebyla fyzicky prověřena. Uživatel kladně hodnotil textové náhledy edice 03. Programová kontrola nenahrazuje vizuální posouzení ani zkušební tisk.

Kontrolu všech tiskových TXT lze spustit příkazem `python3 nastroje/kontrola.py`. Pro přesnou kontrolu inventáře vydání 1.0.0: `python3 nastroje/kontrola.py --vydani`. Výsledky jsou v `../kontrola.tsv`.
