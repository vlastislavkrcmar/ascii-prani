#!/usr/bin/env python3
"""Kontrola tiskových TXT bez externích knihoven. --vydani kontroluje též v1.0.0."""
from pathlib import Path
import argparse
import collections
import csv
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
LIMITY = {'p': (38, 49), 'l': (82, 23)}
NAZEV = re.compile(r'(\d{3})-dl-(p|l)-[a-z0-9]+(?:-[a-z0-9]+)*\.txt')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--vydani', action='store_true', help='ověřit inventář a počty vydání v1.0.0')
    args = parser.parse_args()
    chyby = []
    ids = set()
    obsah = set()
    metrika = {}
    orientace = collections.Counter()
    files = sorted((ROOT / 'obrazky').rglob('*.txt'))
    for path in files:
        rel = path.relative_to(ROOT).as_posix()
        m = NAZEV.fullmatch(path.name)
        if not m:
            chyby.append(f'{rel}: chybný název')
            continue
        ident, ori = m.groups()
        if ident == '000' or ident in ids:
            chyby.append(f'{rel}: neplatné nebo duplicitní ID')
        ids.add(ident)
        orientace[ori] += 1
        raw = path.read_bytes()
        if raw in obsah:
            chyby.append(f'{rel}: totožný tiskový obsah')
        obsah.add(raw)
        if not raw.endswith(b'\r\n'):
            chyby.append(f'{rel}: chybí závěrečné CRLF')
        lines = raw.split(b'\r\n')
        if lines[-1] == b'':
            lines.pop()
        if not lines or not any(x.strip() for x in lines):
            chyby.append(f'{rel}: prázdný soubor')
            continue
        if any(c < 32 or c > 126 for line in lines for c in line):
            chyby.append(f'{rel}: neplatný ASCII znak nebo konce řádků')
        if any(x.endswith(b' ') for x in lines):
            chyby.append(f'{rel}: koncové mezery')
        w, h = max(map(len, lines)), len(lines)
        max_w, max_h = LIMITY[ori]
        if w > max_w or h > max_h:
            chyby.append(f'{rel}: {w}×{h} překračuje {max_w}×{max_h}')
        if not lines[0].strip():
            chyby.append(f'{rel}: prázdný úvodní řádek')
        if not lines[-1].strip():
            chyby.append(f'{rel}: zbytečný závěrečný prázdný řádek')
        metrika[rel] = (ident, ori, w, h, lines)
    if not files:
        chyby.append('Nenalezen žádný tiskový soubor.')
    if args.vydani:
        if ids != {f'{i:03d}' for i in range(1,201)}:
            chyby.append('Vydání musí obsahovat ID 001–200 bez mezer.')
        if orientace != {'p':100,'l':100}:
            chyby.append('Vydání musí obsahovat 100 portrait a 100 landscape.')
        with (ROOT / 'kontrola.tsv').open(encoding='utf-8', newline='') as f:
            zaznamy = list(csv.DictReader(f, delimiter='\t'))
        if len(zaznamy) != len(files) or {r['soubor'] for r in zaznamy} != set(metrika):
            chyby.append('Nesoulad inventáře a TXT souborů.')
        kompozice = collections.Counter()
        for r in zaznamy:
            rel = r['soubor']
            if rel not in metrika:
                continue
            ident, ori, w, h, lines = metrika[rel]
            if (r['id'],r['orientace'],int(r['sloupce']),int(r['radky'])) != (ident,ori,w,h):
                chyby.append(f'{rel}: nesoulad rozměrů nebo ID s inventářem')
            if r['kategorie'] != Path(rel).parent.name:
                chyby.append(f'{rel}: nesoulad kategorie s inventářem')
            mode = r['kompozice']
            kompozice[mode] += 1
            if mode == 'panorama, jeden radek prani':
                # Technicky ověřit oddělený poslední řádek. Význam textu posuzuje člověk.
                if ori != 'l' or len(lines) < 3 or lines[-2].strip() or not lines[-3].strip():
                    chyby.append(f'{rel}: panorama nemá přání oddělené prázdným řádkem')
            elif mode == 'obrazek nad textem':
                if ori != 'p':
                    chyby.append(f'{rel}: nesprávná orientace portrait')
            elif mode == 'obrazek vedle textu':
                if ori != 'l':
                    chyby.append(f'{rel}: nesprávná orientace landscape')
            else:
                chyby.append(f'{rel}: neznámý typ kompozice')
        if kompozice != {'obrazek nad textem':100,'panorama, jeden radek prani':40,'obrazek vedle textu':60}:
            chyby.append('Nesoulad počtů kompozic v inventáři.')
    for err in chyby:
        print(err)
    print(f'{len(files)} souborů; {orientace["p"]} p, {orientace["l"]} l; {len(chyby)} chyb.')
    return int(bool(chyby))

if __name__ == '__main__':
    sys.exit(main())
