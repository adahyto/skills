#!/usr/bin/env python3
"""Zakłada repozytorium badań genealogicznych w podanym katalogu.

  python3 zaloz.py <katalog> [--git]

Tworzy katalogi, szablony, CLAUDE.md z zasadami, zadania.md i narzedzia/sprawdz.py. Niczego nie nadpisuje: plik,
który już istnieje, zostaje. Z --git robi też `git init` i .gitignore (repozytorium trzymaj jako prywatne).
"""
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
TPL = HERE.parent / 'szablony'
DIRS = ['osoby', 'zrodla', 'zrodla/skany', 'hipotezy', 'hipotezy/rozwiazane', 'miejsca', 'przeglady',
        'korespondencja', 'wywiady', 'dziennik', 'narzedzia']
FILES = {  # szablon -> miejsce w repozytorium
    'instrukcje-repo.md': 'CLAUDE.md',
    'osoba.md': 'osoby/_szablon.md',
    'zrodlo.md': 'zrodla/_szablon.md',
    'hipoteza.md': 'hipotezy/_szablon.md',
    'miejsce.md': 'miejsca/_szablon.md',
    'korespondencja.md': 'korespondencja/_szablon.md',
    'przeglad.md': 'przeglady/_szablon.md',
    'sprawdzone-bez-wyniku.md': 'przeglady/sprawdzone-bez-wyniku.md',
    'pytania-do-krewnych.md': 'wywiady/pytania-do-krewnych.md',
    'zadania.md': 'zadania.md',
}
README = '''# Badania genealogiczne

Repozytorium badań rodziny. Zasady pracy są w `CLAUDE.md`, lista zadań w `zadania.md`.

- Każdy fakt ma źródło w `zrodla/`; to, czego nie potwierdza dokument, jest hipotezą albo przekazem ustnym.
- Po każdej sesji: wpis w `dziennik/`, aktualne `zadania.md`, `python3 narzedzia/sprawdz.py` bez błędów.
- Dane osób żyjących ograniczamy do minimum. Tego katalogu nie publikuj.
'''


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if len(args) != 1:
        sys.exit(__doc__)
    root = pathlib.Path(args[0]).expanduser()
    root.mkdir(parents=True, exist_ok=True)
    made = []
    for d in DIRS:
        (root / d).mkdir(parents=True, exist_ok=True)
    for src, dst in FILES.items():
        out = root / dst
        if not out.exists():
            shutil.copyfile(TPL / src, out)
            made.append(dst)
    for src, dst in ((HERE / 'sprawdz.py', 'narzedzia/sprawdz.py'),):
        if not (root / dst).exists():
            shutil.copyfile(src, root / dst)
            made.append(dst)
    if not (root / 'README.md').exists():
        (root / 'README.md').write_text(README, encoding='utf-8')
        made.append('README.md')
    if '--git' in sys.argv:
        if not (root / '.gitignore').exists():
            (root / '.gitignore').write_text('__pycache__/\n.DS_Store\n', encoding='utf-8')
            made.append('.gitignore')
        if not (root / '.git').exists():
            subprocess.run(['git', 'init', '-q', str(root)], check=False)
            made.append('.git (git init)')
    print(f'{root}: utworzono {len(made)}' + (': ' + ', '.join(made) if made else ' (wszystko już było)'))
    print('Dalej: dopisz na górze CLAUDE.md, czyja to rodzina; pierwszą osobę załóż z osoby/_szablon.md.')


main()
