#!/usr/bin/env python3
"""Sprawdza spójność repozytorium badań genealogicznych. Uruchom w katalogu repozytorium:

  python3 narzedzia/sprawdz.py

Błędy (kod wyjścia 1): zły nagłówek, id inne niż nazwa pliku, odwołanie do nieistniejącej osoby, źródła albo hipotezy,
fakt lub rodzic „potwierdzone” bez źródła, małżeństwo wpisane tylko u jednej osoby, zły numer Kekulégo, martwy [[link]].
Ostrzeżenia: puste imię lub nazwisko, chronologia (śmierć przed urodzeniem, rodzic młodszy niż 14 lat przy urodzeniu dziecka), osoba żyjąca
z datami, hipoteza bez pliku. Wymaga PyYAML (`pip install pyyaml`).
"""
import pathlib
import re
import sys

try:
    import yaml
except ImportError:
    sys.exit('Brakuje PyYAML: pip install pyyaml')

ROOT = pathlib.Path.cwd()
errors, warnings = [], []


def blad(plik, tekst):
    errors.append(f'BŁĄD   {plik}: {tekst}')


def ostrz(plik, tekst):
    warnings.append(f'uwaga  {plik}: {tekst}')


def wczytaj(katalog):
    """{id: (ścieżka, nagłówek, treść)} dla plików .md katalogu (bez szablonów)"""
    out = {}
    for p in sorted((ROOT / katalog).rglob('*.md')) if (ROOT / katalog).is_dir() else []:
        if p.name.startswith('_'):
            continue
        rel = p.relative_to(ROOT)
        text = p.read_text(encoding='utf-8')
        m = re.match(r'---\n(.*?)\n---\n?(.*)', text, re.S)
        if not m:
            continue  # zwykła notatka bez nagłówka
        try:
            head = yaml.safe_load(m.group(1)) or {}
        except yaml.YAMLError as e:
            blad(rel, f'nagłówek nie jest poprawnym YAML ({str(e).splitlines()[0]})')
            continue
        if not isinstance(head, dict) or 'id' not in head:
            blad(rel, 'nagłówek bez pola id')
            continue
        ident = str(head['id'])
        if ident in out:
            blad(rel, f'id {ident} jest już w {out[ident][0]}')
        out[ident] = (rel, head, m.group(2))
    return out


def rok(data):
    m = re.search(r'\d{4}', str(data)) if data else None
    return int(m.group()) if m else None


def lista(x):
    return x if isinstance(x, list) else ([] if x is None else [x])


def main():
    osoby, zrodla, hipotezy = wczytaj('osoby'), wczytaj('zrodla'), wczytaj('hipotezy')
    miejsca, listy = wczytaj('miejsca'), wczytaj('korespondencja')

    for ident, (plik, o, _) in osoby.items():
        if plik.stem != ident:
            blad(plik, f'id „{ident}” inne niż nazwa pliku')
        for pole in ('imiona', 'nazwisko'):
            if not o.get(pole):
                ostrz(plik, f'puste pole {pole} (nieznane? zapisz to w „Do sprawdzenia”)')
        for nazwa in ('urodzenie', 'smierc'):
            f = o.get(nazwa)
            if not isinstance(f, dict):
                continue
            for z in lista(f.get('zrodla')):
                if z not in zrodla:
                    blad(plik, f'{nazwa}: nie ma źródła {z}')
            if f.get('status') == 'potwierdzone' and not lista(f.get('zrodla')):
                blad(plik, f'{nazwa}: status potwierdzone bez źródła')
            if o.get('zyje') and f.get('data'):
                ostrz(plik, f'osoba żyjąca ma datę w polu {nazwa}')
        u, s = rok((o.get('urodzenie') or {}).get('data')), rok((o.get('smierc') or {}).get('data'))
        if u and s and s < u:
            ostrz(plik, f'śmierć ({s}) przed urodzeniem ({u})')
        for rola in ('ojciec', 'matka'):
            r = o.get(rola)
            if not isinstance(r, dict):
                continue
            rid = r.get('id')
            if rid not in osoby:
                blad(plik, f'{rola}: nie ma osoby {rid}')
                continue
            for z in lista(r.get('zrodla')):
                if z not in zrodla:
                    blad(plik, f'{rola}: nie ma źródła {z}')
            if r.get('status') == 'potwierdzone' and not lista(r.get('zrodla')):
                blad(plik, f'{rola}: status potwierdzone bez źródła')
            if r.get('status') == 'hipoteza':
                if not r.get('hipoteza'):
                    ostrz(plik, f'{rola} jako hipoteza bez pliku hipotezy')
                elif r['hipoteza'] not in hipotezy:
                    blad(plik, f'{rola}: nie ma hipotezy {r["hipoteza"]}')
            ru = rok((osoby[rid][1].get('urodzenie') or {}).get('data'))
            if u and ru and u - ru < 14:
                ostrz(plik, f'{rola} {rid} ({ru}) ma mniej niż 14 lat przy urodzeniu dziecka ({u})')
            k, rk = o.get('kekule'), osoby[rid][1].get('kekule')
            if k and rk and rk != 2 * k + (rola == 'matka'):
                blad(plik, f'{rola} {rid} ma numer {rk}, powinien mieć {2 * k + (rola == "matka")}')
        for m in lista(o.get('malzonkowie')):
            mid = m.get('id') if isinstance(m, dict) else m
            if mid not in osoby:
                blad(plik, f'małżonek: nie ma osoby {mid}')
                continue
            drugie = [x.get('id') if isinstance(x, dict) else x for x in lista(osoby[mid][1].get('malzonkowie'))]
            if ident not in drugie:
                blad(plik, f'małżeństwo z {mid} nie jest wpisane u {mid}')
            if isinstance(m, dict):
                for z in lista(m.get('zrodla')):
                    if z not in zrodla:
                        blad(plik, f'małżeństwo z {mid}: nie ma źródła {z}')

    for ident, (plik, z, _) in zrodla.items():
        if not plik.stem.startswith(ident):
            blad(plik, f'nazwa pliku nie zaczyna się od id {ident}')
        for o in lista(z.get('osoby')):
            if o not in osoby:
                blad(plik, f'nie ma osoby {o}')
    for ident, (plik, h, _) in hipotezy.items():
        if not plik.stem.startswith(ident):
            blad(plik, f'nazwa pliku nie zaczyna się od id {ident}')
        for o in lista(h.get('osoby')):
            if o not in osoby:
                blad(plik, f'nie ma osoby {o}')
        rozw = 'rozwiazane' in plik.parts
        if rozw and h.get('status') == 'otwarta':
            blad(plik, 'hipoteza otwarta leży w rozwiazane/')
        if not rozw and h.get('status') in ('potwierdzona', 'obalona'):
            ostrz(plik, 'hipoteza rozstrzygnięta poza rozwiazane/')
    for ident, (plik, k, _) in listy.items():
        for o in lista(k.get('dotyczy')):
            if o not in osoby:
                blad(plik, f'nie ma osoby {o}')

    znane = set(osoby) | set(zrodla) | set(hipotezy) | set(miejsca) | set(listy)
    znane |= {p.stem for p in ROOT.rglob('*.md') if '.git' not in p.parts}
    for p in sorted(ROOT.rglob('*.md')):
        if '.git' in p.parts or p.name.startswith('_') or p.name == 'CLAUDE.md':
            continue
        for link in re.findall(r'\[\[([^\]|#]+)', p.read_text(encoding='utf-8')):
            if link.strip() not in znane:
                blad(p.relative_to(ROOT), f'martwy link [[{link.strip()}]]')

    for line in warnings + errors:
        print(line)
    print(f'osoby {len(osoby)}, źródła {len(zrodla)}, hipotezy {len(hipotezy)}, miejsca {len(miejsca)}; '
          f'błędy {len(errors)}, uwagi {len(warnings)}')
    sys.exit(1 if errors else 0)


main()
