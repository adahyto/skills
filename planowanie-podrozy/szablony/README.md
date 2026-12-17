# Planowanie podróży

Przestrzeń do planowania podróży z asystentem AI. Zasady pracy są w `CLAUDE.md`.

- Katalog główny odpowiada na pytanie „jak się planuje podróż”: `profil/` (kto jedzie), `wiedza/` (jak szukać lotów, noclegu, jedzenia), `proces/` (etapy 00–07), `szablony/`, `narzedzia/`.
- Katalog `plany/RRRR-MM-miejsce/` odpowiada na pytanie „co ustaliliśmy o tej podróży”.
- Po powrocie wnioski wracają do `wiedza/` i `profil/`, a plan idzie do `plany/_archiwum/`. Każda następna podróż zaczyna z wiedzą poprzednich.

Nowy plan: `python3 narzedzia/nowy-plan.py 2027-05-lizbona "Lizbona"`.
