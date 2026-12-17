#!/usr/bin/env python3
"""Zakłada przestrzeń planowania podróży w podanym katalogu.

  python3 zaloz.py <katalog> [--git]

Tworzy profil/, wiedza/, proces/, szablony/, narzedzia/, plany/ i CLAUDE.md z zasadami. Niczego nie nadpisuje.
Z --git robi też `git init` (repozytorium trzymaj jako prywatne; rezerwacje są w .gitignore).
"""
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
TPL = HERE.parent / 'szablony'
RENAME = {'instrukcje.md': 'CLAUDE.md', 'gitignore.txt': '.gitignore'}
TOOLS = ['nowy-plan.py', 'kurs.py', 'pogoda.py', 'odleglosci.py']


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if len(args) != 1:
        sys.exit(__doc__)
    root = pathlib.Path(args[0]).expanduser()
    made = 0
    pairs = [(f, root / f.relative_to(TPL).parent / RENAME.get(f.name, f.name)) for f in sorted(TPL.rglob('*')) if f.is_file()]
    pairs += [(HERE / t, root / 'narzedzia' / t) for t in TOOLS]
    for src, dst in pairs:
        if dst.exists():
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
        made += 1
    (root / 'plany' / '_archiwum').mkdir(parents=True, exist_ok=True)
    if '--git' in sys.argv and not (root / '.git').exists():
        subprocess.run(['git', 'init', '-q', str(root)], check=False)
    print(f'{root}: utworzono plików: {made}' + ('' if made else ' (wszystko już było)'))
    print('Dalej: wypełnij profil/ (osoby, baza wypadowa), potem python3 narzedzia/nowy-plan.py RRRR-MM-miejsce')


main()
