# Skille dla Claude od doner.cloud

Skille, których używamy przy budowie naszych serwisów i którymi się dzielimy. Każdy skill to katalog z plikiem `SKILL.md`,
czasem także z szablonami i skryptami. Po polsku.

## Budowa stron

Dla osób, które projektują i programują strony albo aplikacje.

| Skill | Do czego |
|---|---|
| [ui-design-frontend](ui-design-frontend/SKILL.md) | Projektowanie i budowa interfejsu: kierunek wizualny i makieta przed kodem, tokeny CSS, typografia, układ od 320 px, stany komponentów, WCAG 2.2 AA, CSP, hydratacja w frameworkach SSR, testy i lista kontrolna przed PR. |
| [przeglad-dostepnosci](przeglad-dostepnosci/SKILL.md) | Przegląd dostępności gotowej strony według WCAG 2.2 AA: skrypt (`scripts/przeglad.js`: axe-core, 320 px, cele dotyku, klawiatura, ograniczony ruch), lista przeglądu ręcznego, odsiewanie fałszywych alarmów, raport dla właściciela z poprawkami według wagi. |

## Widoczność i pomiar

Jak sprawić, żeby stronę dało się znaleźć, i jak liczyć odwiedziny uczciwie.

| Skill | Do czego |
|---|---|
| [seo-i-asystenci-ai](seo-i-asystenci-ai/SKILL.md) | SEO przy każdej zmianie i widoczność w asystentach AI: lista kontrolna strony, `llms.txt`, `robots.txt` i roboty AI, mapa strony, IndexNow, Search Console, strony z danymi „na dziś”, pomiar bez oszukiwania się. |
| [statystyki-bez-sledzenia](statystyki-bez-sledzenia/SKILL.md) | Odwiedziny bez ciasteczek, adresów IP i zewnętrznej analityki: licznik sum dziennych, log serwera bez IP (Apache, nginx), własne testy, ludzie a roboty, polityka prywatności zgodna z tym, co robi serwer. |

## Poza programowaniem

Praca z asystentem w katalogu plików; nie trzeba być programistą.

| Skill | Do czego |
|---|---|
| [badania-genealogiczne](badania-genealogiczne/SKILL.md) | Badania genealogiczne rodziny w repozytorium plików, w którym każdy fakt ma źródło: zakłada strukturę z szablonami (`scripts/zaloz.py`), prowadzi sesję, zapisuje wyniki negatywne i sprzeczności, pilnuje, żeby model nie zmyślał przodków, sprawdza spójność (`sprawdz.py`). |
| [planowanie-podrozy](planowanie-podrozy/SKILL.md) | Planowanie podróży w katalogu plików: profil podróżujących, wiedza „jak szukać” oddzielona od planu jednego wyjazdu, etapy od briefu do wniosków po powrocie, każda cena i godzina ze źródłem i datą, badanie pułapek turystycznych, plan dni (`scripts/zaloz.py`, `nowy-plan.py`, kurs, klimat, odległości). |

## Instalacja

Claude Code, dla wszystkich projektów:

```sh
git clone https://github.com/adahyto/skills.git
mkdir -p ~/.claude/skills
cp -r skills/ui-design-frontend ~/.claude/skills/   # albo inny katalog skilla
```

Dla jednego projektu skopiuj katalog skilla do `.claude/skills/` w repozytorium. W claude.ai skill dodaje się
w ustawieniach jako plik ZIP z katalogiem skilla.

Skill nie narzuca stylu ani frameworka. Fakty Twojego projektu (identyfikacja, tokeny, progi) mają pierwszeństwo:
zapisz je w `CLAUDE.md` repozytorium.

## Licencja

MIT. Autor: [doner.cloud](https://doner.cloud/).
