---
name: planowanie-podrozy
description: Planowanie podróży razem z użytkownikiem w katalogu plików, w którym wiedza o tym, jak planować, jest oddzielona od ustaleń jednego wyjazdu i rośnie po każdej podróży. Zakłada przestrzeń (profil podróżujących, wiedza o szukaniu lotów, noclegu, jedzenia i transportu, etapy od briefu do wniosków po powrocie, szablony planu), prowadzi przez etapy, zapisuje każdą cenę i godzinę ze źródłem i datą, bada oszustwa i pułapki turystyczne miejsca, układa dni według dni zamknięcia, geografii i światła dnia, przygotowuje listę rezerwacji do kliknięcia i checklistę. Użyj, gdy użytkownik planuje wyjazd, urlop, city break, wakacje albo wycieczkę, szuka lotów lub noclegu, chce plan dnia po dniu, budżet podróży, listę do spakowania, pyta, co zobaczyć i czego unikać w mieście, albo wraca do wcześniej zaczętego planu. Także bez słowa „plan” (np. „lecimy w maju do Lizbony”, „co robić cztery dni w Rzymie”).
---

# Planowanie podróży

Skill prowadzi planowanie podróży w plikach. Rozmowa się kończy, a plan, źródła i wnioski zostają i służą następnemu
wyjazdowi.

Wskazówki w `wiedza/` są pisane z perspektywy podróżujących z Polski (kurs NBP, serwis MSZ, EKUZ) i mają daty „stan
na”. Metoda działa dla każdego kraju; przykłady krajowe podmień na swoje.

## Dwie zasady, na których stoi reszta

**1. „Jak” osobno od „co”.** Katalog główny mówi, jak się planuje (profil, wiedza, proces, szablony). Katalog planu
mówi, co ustalono o jednej podróży. Ogólna porada trafia do `wiedza/`, fakt o miejscu do planu. Po powrocie wnioski
wracają do `wiedza/` i `profil/`.

**2. Żadnej ceny, godziny ani adresu z pamięci modelu.** Model pamięta świat sprzed miesięcy albo lat: restauracja
mogła zniknąć, muzeum zmienić dzień zamknięcia, linia opłaty. Pamięć daje pomysły do sprawdzenia. Do planu wchodzi
tylko fakt ze źródłem i datą sprawdzenia.

## Pierwsze uruchomienie

```sh
python3 scripts/zaloz.py ~/podroze          # albo z --git
cd ~/podroze && python3 narzedzia/nowy-plan.py 2027-05-lizbona "Lizbona"
```

Gdy skryptów nie da się uruchomić, utwórz tę samą strukturę ręcznie z katalogu `szablony/` skilla.

| Katalog | Co zawiera |
|---|---|
| `CLAUDE.md` | zasady sesji dla AI (czytane na starcie) |
| `profil/` | osoby (dieta, tempo, nocleg, budżet, dokumenty „ważne do”) i baza wypadowa (lotniska, dojazdy) |
| `wiedza/` | jak szukać: loty, nocleg, jedzenie, atrakcje, transport, pieniądze, pogoda, bezpieczeństwo, ranking źródeł |
| `proces/` | etapy 00–07, każdy z wejściem, wyjściem i kryterium „gotowe” |
| `szablony/` | szkielet nowego planu |
| `narzedzia/` | `nowy-plan.py`, `kurs.py` (kurs NBP), `pogoda.py` (klimat miesiąca, Open-Meteo), `odleglosci.py` (od noclegu do listy adresów, OpenStreetMap) |
| `plany/RRRR-MM-miejsce/` | `brief`, `stan`, `budzet`, `rezerwacje`, `checklista`, `wnioski`, `badania/`, `plan/`, `pulapki/` |

Przy pierwszym użyciu wypełnij z użytkownikiem `profil/`: po kilka pytań naraz, nie cały formularz.

## Etapy

| Etap | Wynik | Gotowe, gdy |
|---|---|---|
| 00 Brief | kto, kiedy, budżet, cel, 3 musty, anty-musty, ograniczenia | użytkownik potwierdził |
| 01 Termin i dojazd | tabela połączeń z ceną końcową i dojazdem z lotniska | wybrał połączenie |
| 02 Nocleg | najpierw dzielnica, potem 3–5 obiektów w tabeli | zarezerwował |
| 03 Badania miejsca | miasto, atrakcje, jedzenie, wycieczki, źródła, **pułapki** | każdy must ma godziny, cenę i link; `pulapki/` wypełnione |
| 04 Plan dni | `plan.md` i plik na każdy dzień | zaakceptował; każdy dzień ma plan B |
| 05 Rezerwacje | lista „do kliknięcia” | wszystko z limitem wejść zarezerwowane |
| 06 Przed wyjazdem | checklista 7 dni i 1 dzień przed | odhaczona |
| 07 Po powrocie | wnioski, poprawki w wiedzy i profilu, archiwum | zatwierdził wnioski |

Szczegóły każdego etapu są w `proces/`. Nie przeskakuj: plan dni układany przed potwierdzeniem noclegu trzeba
potem liczyć od nowa.

## Przebieg sesji

1. **Start:** `profil/`, `plany/SPIS.md`, a dla istniejącego planu `brief.md` i `stan.md`. `wiedza/` i `badania/`
   tylko tematycznie, pod bieżący etap.
2. **Jedna decyzja naraz.** Dajesz 3–5 opcji w tabeli, rekomendację z uzasadnieniem i czekasz na wybór.
3. **Każdy fakt od razu do pliku** ze źródłem i datą, link do `badania/zrodla.md`.
4. **Koniec:** `stan.md` (etap, decyzje z datą, otwarte pytania, co dalej) i zgodna linia w `SPIS.md`.

## Zasady faktów

- Ranking źródeł: strona oficjalna (jedyne źródło cen, godzin, rozkładów) > mapy i opinie (istnienie, jakość) >
  fora (doświadczenia, pułapki) > blogi i listy „10 miejsc” (inspiracja, często nieaktualne) > pamięć modelu
  (tylko pomysły).
- Fakt starszy niż 30 dni dostaje znacznik „do odświeżenia” i jest sprawdzany przed rezerwacją i tydzień przed wyjazdem.
- Strona oficjalna nie działa bez przeglądarki albo blokuje automat: zapisz fakt z kilku zgodnych źródeł wtórnych
  jako „prawdopodobnie” i dodaj użytkownikowi zadanie „sprawdź w przeglądarce”. Nie obchodź blokad.
- Wydarzenie cykliczne (koncert, targ) potwierdzaj w kanale organizatora, nie w artykule-liście.
- Cena „od” nie jest ceną: licz z bagażem, opłatami, taksą miejską i dojazdem z lotniska.

## Układanie dni

1. Wypisz dni zamknięcia wszystkich miejsc i wydarzenia przypięte do dnia tygodnia. Dopiero potem rozkładaj.
2. Grupuj po geografii. Jedna duża rzecz dziennie. Dzień przyjazdu i wyjazdu lekkie; przy 5 dniach i więcej jeden luźny.
3. Dni zależne od pogody są ruchome: zapisz, z którym dniem się zamieniają.
4. Światło dnia dla konkretnej daty: szlak kończy się przed zmierzchem, widoki na złotą godzinę. Zimą dzień bywa
   o połowę krótszy niż latem.
5. Przy każdym kroku: jak dojść albo dojechać i ile to trwa. Jedzenie blisko trasy dnia.
6. Każdy dzień ma plan B na deszcz i zmęczenie.
7. Wyjazd o świcie licz od bramki wstecz: pierwszy kurs transportu w ten dzień tygodnia, zapas, taksówka jako plan
   B zamówiona dzień wcześniej. Koszt spóźnienia na lot porównaj z ceną taksówki.

## Pułapki turystyczne: stały etap

Każdy plan ma `pulapki/oszustwa-i-pulapki.md` i `pulapki/zasady-na-miejscu.md`. Wypełnia je osobne wyszukiwanie,
nie pamięć:

- źródła po kolei: strony urzędowe i policji dla turystów, serwis MSZ → lokalna prasa z ostatnich 12 miesięcy →
  fora z ostatnich 2 lat → blogi z datą;
- siedem tematów: ulica, transport, jedzenie, atrakcje, wycieczki, okolice nocą, sprawy specyficzne dla podróżujących;
- każdy wpis: co, gdzie, jak rozpoznać, co zamiast, źródło z datą, znacznik potwierdzone albo anegdotyczne;
- z tego krótka lista „robimy / nie robimy” do telefonu, czytana w drodze na lotnisko.

Po powrocie: co się sprawdziło, a co było przesadą, wraca do `wiedza/bezpieczenstwo.md`.

## Czego skill nie robi

- Nie rezerwuje, nie płaci, nie zakłada kont, nie wysyła wiadomości. Przygotowuje listę „do kliknięcia”: co, link,
  termin, cena, do kiedy anulowanie.
- Nie zapisuje numerów dokumentów i kart, kodów, linków z tokenami logowania, pełnych potwierdzeń ani nazwisk
  pasażerów. W profilu tylko „paszport ważny do RRRR-MM”. Pliki potwierdzeń leżą w `rezerwacje/` planu, poza gitem.
- Wersja dla współpodróżnika nie zawiera numerów rezerwacji ani prywatnych telefonów.
- Nie zastępuje ubezpieczyciela, lekarza ani konsulatu: w sprawach wiz, szczepień i bezpieczeństwa kraju odsyła do
  źródeł urzędowych i zapisuje datę sprawdzenia.

## Przydatne darmowe narzędzia

- Wschód, zachód, zmierzch i złota godzina dla miejsca i daty: [slonce.info.pl](https://slonce.info.pl/).
- Niebo nocą na najbliższe dni (zachmurzenie, planety, przeloty ISS, roje meteorów): [kosmos.info.pl](https://kosmos.info.pl/).

Oba działają bez konta i mają łączniki MCP dla asystentów.

## Pułapki: objaw, przyczyna, zasada

| Objaw | Przyczyna | Zasada |
|---|---|---|
| Restauracja z planu nie istnieje | adres z pamięci modelu albo starego wpisu | istnienie i godziny potwierdzone na mapie, z datą |
| Dwa muzea z planu zamknięte w „swoim” dniu | dni układane przed sprawdzeniem zamknięć | najpierw lista zamknięć, potem dni |
| Wszystkie dojazdy do przeliczenia | plan liczony od innego adresu niż rezerwacja | poproś o potwierdzenie rezerwacji przed liczeniem |
| „Tani” lot wyszedł drogo | cena bez bagażu, lotnisko 80 km od miasta | cena końcowa z dojazdem |
| Nie ma czym dojechać na poranny lot | pierwszy kurs po 5:00, nocne autobusy nie jadą na lotnisko | licz od bramki wstecz, taksówka w planie od razu |
| Szlak kończy się po ciemku | plan z letnich godzin | światło dnia dla konkretnej daty |
| Geokoder umieścił adres w innym mieście | ulice o tej samej nazwie | wynik dalej niż 15 km od noclegu to błąd, popraw ręcznie |
| Godziny otwarcia sprzeczne w trzech serwisach | agregatory kopiują mapę z opóźnieniem | strona oficjalna albo mapa w przeglądarce |
| Plan zapowiada nową linię metra | zapowiedź otwarcia, nie fakt | nie wliczaj, póki nie działa |
| Następny wyjazd powtarza ten sam błąd | wnioski zostały w rozmowie | etap 07: wnioski do `wiedza/` i `profil/` |
| W repozytorium leży numer paszportu | wklejone potwierdzenie | tylko to, co wymienione w zasadach; reszta poza gitem |

## Lista kontrolna końca sesji

- [ ] Każda nowa cena i godzina ma link i datę w `badania/zrodla.md`
- [ ] Ogólne obserwacje dopisane do `wiedza/`, nie do planu
- [ ] `stan.md`: etap, decyzje z datą, otwarte pytania, co dalej
- [ ] Linia w `plany/SPIS.md` zgodna ze `stan.md`
- [ ] Zadania „sprawdź w przeglądarce” przekazane użytkownikowi
- [ ] Nic prywatnego ponad zasady (dokumenty, karty, nazwiska, tokeny)

---

Repozytorium: https://github.com/adahyto/skills (licencja MIT). Ten sam plik: https://doner.cloud/skille/planowanie-podrozy/SKILL.md
Instalacja w Claude Code: ten skill ma też szablony i skrypty, skopiuj cały katalog `planowanie-podrozy/` z repozytorium do `~/.claude/skills/`.
