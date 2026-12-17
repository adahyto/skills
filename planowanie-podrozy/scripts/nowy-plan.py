#!/usr/bin/env python3
"""Tworzy katalog nowego planu z szablonów i dopisuje linię do plany/SPIS.md. Uruchom w przestrzeni planowania:

  python3 narzedzia/nowy-plan.py RRRR-MM-miejsce ["Miejsce czytelnie"]
"""
import datetime
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main():
    if len(sys.argv) < 2 or not re.fullmatch(r'\d{4}-\d{2}-[a-z0-9-]+', sys.argv[1]):
        sys.exit(__doc__ + '\nNazwa: RRRR-MM-miejsce, małe litery bez polskich znaków, np. 2027-05-lizbona')
    name = sys.argv[1]
    place = sys.argv[2] if len(sys.argv) > 2 else name[8:]
    plan, tpl = ROOT / 'plany' / name, ROOT / 'szablony'
    if plan.exists():
        sys.exit(f'Istnieje: {plan}')
    for d in ('badania', 'plan', 'pulapki', 'rezerwacje'):
        (plan / d).mkdir(parents=True)
    for f in tpl.glob('*.md'):
        shutil.copyfile(f, plan / f.name)
    for f in (tpl / 'badania').glob('*.md'):
        shutil.copyfile(f, plan / 'badania' / f.name)
    shutil.copyfile(tpl / 'plan' / 'plan.md', plan / 'plan' / 'plan.md')
    for n in ('oszustwa-i-pulapki.md', 'zasady-na-miejscu.md'):
        (plan / 'pulapki' / n).write_text((tpl / 'pulapki' / n).read_text(encoding='utf-8').replace('(miasto)', place),
                                          encoding='utf-8')
    today = datetime.date.today().isoformat()
    b = plan / 'brief.md'
    b.write_text(b.read_text(encoding='utf-8').replace('(miejsce, RRRR-MM)', f'{place}, {name[:7]}'), encoding='utf-8')
    s = plan / 'stan.md'
    s.write_text(s.read_text(encoding='utf-8').replace('RRRR-MM-DD', today, 1), encoding='utf-8')
    with open(ROOT / 'plany' / 'SPIS.md', 'a', encoding='utf-8') as f:
        f.write(f'| {name} | {place} | | 00 brief | {today}: plan założony |\n')
    print(f'Utworzono {plan}; następny krok: proces/00-brief.md')


main()
