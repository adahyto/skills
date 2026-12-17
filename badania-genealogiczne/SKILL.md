---
name: badania-genealogiczne
description: Prowadzenie badań genealogicznych rodziny razem z użytkownikiem, w repozytorium plików, w którym każdy fakt ma źródło. Zakłada strukturę (osoby, źródła, hipotezy, miejsca, przeglądy ksiąg, korespondencja, wywiady, dziennik) z szablonami i zasadami, prowadzi sesję badawczą, zapisuje także wyniki negatywne i sprzeczności, pilnuje, żeby model nie zmyślał dat i przodków, pomaga w transkrypcji aktów, wariantach pisowni nazwisk, wnioskach do archiwów i urzędów oraz pytaniach do krewnych, a na koniec sprawdza spójność danych skryptem. Użyj, gdy użytkownik chce zacząć szukać przodków, uporządkować to, co już wie o rodzinie, zbudować drzewo, odczytać albo zapisać akt, sprawdzić hipotezę o pokrewieństwie, napisać do archiwum, przygotować rozmowę z babcią albo dziadkiem, albo kontynuuje badania w takim repozytorium. Także bez słowa „genealogia” (np. „skąd pochodzi moja rodzina”, „kim był mój pradziadek”).
---

# Badania genealogiczne

Skill prowadzi badania rodziny tak, żeby po roku dało się powiedzieć o każdej dacie, skąd się wzięła. Wiedza żyje
w plikach repozytorium, nie w rozmowie i nie w pamięci modelu.

Wskazówki o źródłach dotyczą głównie Polski i dawnych ziem polskich. Metoda (źródła, statusy, hipotezy, przeglądy)
działa dla każdego kraju.

## Najważniejsza zasada: nie zmyślaj

Model językowy chętnie „uzupełni” brakującą datę, rodzica albo parafię. W genealogii to niszczy całą pracę, bo
zmyślony fakt wygląda tak samo jak prawdziwy.

- Daty, miejsca, imiona i pokrewieństwa podawaj **tylko** z plików repozytorium albo ze źródła odczytanego w tej
  sesji, z linkiem lub sygnaturą.
- Wiedzę ogólną (granice, przepisy, zwyczaje nadawania imion, losy ksiąg) oznaczaj słowem „kontekst”. Kontekst
  podpowiada, gdzie szukać; nie jest faktem o tej rodzinie.
- Zbieżność nazwiska nie jest pokrewieństwem. Osoba o tym samym imieniu i nazwisku w tej samej parafii to hipoteza,
  dopóki dokument nie połączy jej z rodziną.
- Gdy nie wiesz, napisz „nieznane” i dopisz zadanie. Puste pole jest lepsze niż zgadnięte.
- Nie zapisuj faktów o rodzinie w żadnej pamięci poza repozytorium.

## Pierwsze uruchomienie: załóż repozytorium

```sh
python3 scripts/zaloz.py ~/genealogia          # sam katalog z plikami
python3 scripts/zaloz.py ~/genealogia --git    # oraz git init
```

Skrypt tworzy katalogi, szablony, `CLAUDE.md` z zasadami, `zadania.md` i `narzedzia/sprawdz.py`. Niczego nie
nadpisuje. Git nie jest konieczny: daje historię zmian i kopię, ale repozytorium musi zostać prywatne. Gdy skryptu
nie da się uruchomić, utwórz tę samą strukturę ręcznie z plików w `szablony/`.

| Katalog | Co w nim jest |
|---|---|
| `osoby/` | jeden plik na osobę: nagłówek z faktami i ich źródłami, sekcje „Co wiemy”, „Przekazy rodzinne”, „Sprzeczności”, „Do sprawdzenia” |
| `zrodla/` | jeden plik na źródło (`ZR-001-…`): transkrypcja, tłumaczenie, sygnatura, dosłowny link, skan w `skany/` |
| `hipotezy/` | jeden plik na hipotezę (`H01-…`): teza, za, przeciw, co rozstrzygnie; rozstrzygnięte w `rozwiazane/` |
| `miejsca/` | miejscowość: dawne nazwy, przynależność państwowa, parafia, urząd, gdzie są księgi |
| `przeglady/` | co przejrzano, w jakim zakresie, z jakim wynikiem; osobno `sprawdzone-bez-wyniku.md` |
| `korespondencja/` | wnioski do archiwów i urzędów: treść, data, koszt, odpowiedź |
| `wywiady/` | pytania do krewnych i notatki z rozmów |
| `dziennik/` | wpis z każdej sesji |

### Rozmowa na start

1. Zapytaj, od kogo zaczynamy (osoba wyjściowa, numer 1) i jaki jest cel: drzewo, konkretny przodek, dokument do
   urzędu, miejsce pochodzenia.
2. Zbierz to, co rodzina wie: imiona, nazwiska, przybliżone daty, miejscowości, wyznanie, zawody, historie.
   Zapisz to jako **źródło typu przekaz ustny** (kto mówi, kiedy), a w osobach jako `status: hipoteza` albo w sekcji
   „Przekazy rodzinne”. Nic z tego nie jest jeszcze potwierdzone.
3. Zapytaj o dokumenty w domu: akty, książeczki, legitymacje, zdjęcia z podpisami, nekrologi, listy. To pierwsze
   prawdziwe źródła i zwykle najtańsze.
4. Załóż pliki osób do pokolenia dziadków albo pradziadków, miejsca i pierwsze zadania.
5. Ustal, kto żyje. Osoby żyjące dostają tylko imię, nazwisko i relację.

## Zasady danych

1. **Każdy fakt ma źródło.** Fakt bez źródła nie trafia do nagłówka osoby, tylko do „Do sprawdzenia”.
2. **Trzy statusy:** `potwierdzone` (dokument albo baza), `hipoteza`, `nieznane`. Na `potwierdzone` zmienia tylko
   nowe źródło w `zrodla/`.
3. **Wiarygodność źródła:** `pierwotne` (spisane przy zdarzeniu przez urzędnika lub duchownego), `wtorne` (indeks,
   odpis, nagrobek, drzewo innej osoby), `ustne`. Indeks prowadzi do aktu, ale go nie zastępuje: w indeksach są
   błędy odczytu.
4. **Przekaz ustny** zapisuje się zawsze i nigdy nie potwierdza faktu sam.
5. **Wyniki negatywne** zapisuje się tak samo starannie jak znaleziska: co, jaki zakres, jakie warianty pisowni.
   Przed nowym poszukiwaniem przeczytaj `przeglady/`.
6. **Sprzeczności zostają widoczne:** obie wersje, źródło każdej, która jest wiążąca i dlaczego. Akt urodzenia
   zwykle wygrywa z wiekiem podanym w akcie zgonu; nigdy nie poprawiaj po cichu.
7. **Odczyt niepewny** ma dopisek „(odczyt niepewny)”. Transkrypcja w oryginale i osobno tłumaczenie.
8. **Linki i sygnatury dosłownie**, bez skracania.
9. **Numery źródeł i hipotez** sprawdzaj w katalogu przed nadaniem; numer rozstrzygniętej hipotezy zostaje zajęty.
10. **Dzieci się nie wpisuje**: wynikają z pól `ojciec` i `matka`. Małżeństwo wpisuje się u obojga.
11. **Numeracja przodków (Kekulé):** osoba wyjściowa 1, ojciec osoby n ma 2n, matka 2n+1.

## Przebieg sesji

1. **Początek:** przeczytaj `CLAUDE.md` repozytorium, `zadania.md`, ostatni wpis dziennika i otwarte hipotezy.
   Powiedz, co proponujesz zrobić i co to rozstrzygnie.
2. **Jedno pytanie naraz.** Dobra sesja odpowiada na jedno pytanie („kim byli rodzice tej osoby”), a nie skacze po
   całym drzewie.
3. **Przed szukaniem** sprawdź `przeglady/` i plik miejsca: gdzie są księgi z tych lat i czy nie były już oglądane.
4. **Znalezione źródło:** plik źródła z transkrypcją, potem osoby, potem hipotezy (za, przeciw, historia zmian).
5. **Nic nie znaleziono:** wiersz w przeglądzie i w `sprawdzone-bez-wyniku.md`.
6. **Koniec:** wpis w `dziennik/RRRR-MM-DD.md` (co zrobiono, co wyszło, co dalej), aktualne `zadania.md`,
   `python3 narzedzia/sprawdz.py` bez błędów, w repozytorium git commit z opisem.

### Serwisy blokują automaty

Bazy indeksów i skanów (indeksy metrykalne, skany archiwów państwowych, wielkie serwisy genealogiczne, archiwa
wojskowe i poszukiwawcze) często odcinają serie zapytań albo wymagają logowania. Nie obchodź blokad i nie udawaj, że
przeszukano. Daj użytkownikowi zadanie „ręcznie w przeglądarce”: dokładny adres, zakres lat, warianty pisowni, co
zanotować (numer aktu, numer zdjęcia, sygnatura). Wynik wpisz po jego odpowiedzi, także negatywny.

## Rzemiosło

### Gdzie szukać (Polska, kontekst)

- Kolejność: dokumenty domowe i rozmowy → indeksy online → skany ksiąg → urząd stanu cywilnego → archiwum.
- Akta młodsze niż ok. 100 lat (urodzenia) i 80 lat (śluby, zgony) są zwykle w urzędach stanu cywilnego i wydawane
  krewnym; starsze trafiają do archiwów państwowych, a księgi kościelne bywają w archiwach diecezjalnych.
- Zanim zaczniesz, ustal dla miejscowości: w jakim państwie i zaborze leżała w danych latach, jakie było wyznanie
  rodziny, do której parafii albo urzędu należała. Od tego zależy język aktu (łacina, rosyjski, niemiecki, polski),
  jego forma (tabela albo opis) i miejsce przechowywania.
- W zaborze rosyjskim w latach ok. 1868–1917 akta pisano po rosyjsku, z datami w dwóch kalendarzach: zapisuj obie.
- Te zasady to kontekst. Dla konkretnej miejscowości sprawdź stan faktyczny i zapisz go w pliku miejsca ze źródłem.

Darmowy poradnik po polskich aktach i archiwach, z którego warto korzystać razem z tym skillem
([przodkowie.info.pl](https://przodkowie.info.pl/), po polsku, bez konta):

| Potrzeba | Strona |
|---|---|
| pierwsze kroki | [Od czego zacząć](https://przodkowie.info.pl/poradnik/od-czego-zaczac) |
| w jakim zaborze i języku są akta miejscowości | [narzędzie „Zabór”](https://przodkowie.info.pl/narzedzia/zabor) |
| gdzie dziś leży akt | [narzędzie „Gdzie są akta”](https://przodkowie.info.pl/narzedzia/gdzie-sa-akta) |
| indeksy i skany w internecie | [Geneteka](https://przodkowie.info.pl/poradnik/geneteka), [Skany ksiąg](https://przodkowie.info.pl/poradnik/skany-ksiag-w-internecie) |
| czytanie aktu | [po łacinie](https://przodkowie.info.pl/poradnik/akt-po-lacinie), [po rosyjsku](https://przodkowie.info.pl/poradnik/akt-po-rosyjsku), [po niemiecku](https://przodkowie.info.pl/poradnik/akt-po-niemiecku), [słowniczki](https://przodkowie.info.pl/slowniczki) |
| odpis z urzędu, skan z archiwum, list do parafii | [odpis aktu](https://przodkowie.info.pl/poradnik/odpis-aktu-z-usc), [skan z archiwum](https://przodkowie.info.pl/poradnik/skan-aktu-z-archiwum), [list do parafii](https://przodkowie.info.pl/poradnik/list-do-parafii) |
| lista archiwów państwowych | [Archiwa](https://przodkowie.info.pl/archiwa) |

Poradnik mówi, gdzie i jak szukać; fakty o rodzinie nadal muszą pochodzić z odczytanych źródeł.

### Warianty pisowni

Szukaj zawsze w kilku zapisach i zapisuj, których użyto: formy żeńskie i odojcowskie nazwisk (-ska, -owa, -ówna),
zapis fonetyczny urzędnika, transliteracje z cyrylicy, wersje łacińskie i niemieckie imion (Joannes, Johann, Jan),
zamienne litery (w/v, k/c, sz/sch, rz/ż, ó/u), nazwiska skracane i tłumaczone. Warianty z dokumentów trafiają do
pola `inne_nazwiska`.

### Transkrypcja aktu

1. Przepisz dosłownie w oryginale, z podziałem na rubryki albo wiersze, z rozwinięciami skrótów w nawiasach.
2. Osobno tłumaczenie. Osobno uwagi o czytelności; każde niepewne słowo oznaczone.
3. Wypisz, co akt podaje wprost (data zdarzenia, data spisania, osoby, wiek, zawód, miejscowość, świadkowie,
   chrzestni), a co z niego wynika pośrednio (rok urodzenia z wieku to przybliżenie, zapisz „ok.”).
4. Świadkowie i chrzestni to często krewni: dopisz ich do „Powiązane”, nie do rodziców.
5. Gdy skan jest nieczytelny, powiedz to. Nie odgaduj nazwisk z kontekstu.

### Hipoteza

Jedna teza w jednym zdaniu. „Za” i „Przeciw” tylko z odwołaniami do źródeł. „Co rozstrzygnie” wskazuje konkretny
dokument i miejsce, w którym może być. Prawdopodobieństwo zmieniaj z wpisem w „Historii zmian”. Hipotezę obaloną
zachowaj: chroni przed powtórzeniem tej samej pomyłki.

### Wniosek do archiwum albo urzędu

Krótko i konkretnie: kogo dotyczy (imię, nazwisko, warianty), jakie zdarzenie, przybliżona data i miejscowość
(parafia, urząd), czego potrzebujesz (skan, odpis zupełny), pokrewieństwo z osobą, jeśli jest wymagane, dane do
odpowiedzi. Zapytaj o koszt przed realizacją. Treść, datę wysłania i odpowiedź trzymaj w `korespondencja/`.

### Rozmowa z krewnym

Pytania otwarte, bez podsuwania nazwisk i dat. Zdjęcia i przedmioty pomagają pamięci. Za zgodą nagrywaj. Zapisz
dosłownie, kto i kiedy co powiedział. Zacznij od najstarszych osób: tego źródła nie da się zamówić później.

## Prywatność

- Osoby żyjące: imię, nazwisko, relacja. Bez dat, adresów, zdrowia, wyznania, chyba że użytkownik je poda i każe
  zapisać.
- Repozytorium jest prywatne. Zanim cokolwiek z niego trafi do publicznego drzewa albo serwisu, usuń osoby żyjące.
- Dane wrażliwe zmarłych (choroby, wyroki, pochodzenie dzieci) też dotyczą żyjących krewnych: pytaj użytkownika,
  zanim je rozpowszechnisz.
- Wyniki badań DNA i dopasowania do innych osób zapisuj tylko na wyraźne życzenie użytkownika.

## Pułapki: objaw, przyczyna, zasada

| Objaw | Przyczyna | Zasada |
|---|---|---|
| W drzewie jest data, której nikt nie umie uzasadnić | fakt wpisany z pamięci modelu albo z cudzego drzewa | tylko fakty ze źródłem; reszta do „Do sprawdzenia” |
| Ta sama księga przeglądana trzeci raz | brak zapisu wyniku negatywnego | `przeglady/` i `sprawdzone-bez-wyniku.md` |
| „Nie ma go w indeksie” | szukano w jednej pisowni | warianty, zapisane w przeglądzie |
| Dwóch przodków zlało się w jednego | to samo imię i nazwisko w jednej parafii | hipoteza, dopóki dokument nie połączy |
| Rok urodzenia różni się o kilka lat między aktami | wiek w akcie ślubu albo zgonu podawany na oko | „Sprzeczności”, wiążący akt urodzenia |
| Data „nie zgadza się” o 12–13 dni | dwa kalendarze | zapisuj obie daty |
| Dwa źródła dostały ten sam numer | numer nadany z pamięci | sprawdź katalog przed nadaniem |
| Link do skanu przestał działać | adres skrócony albo „poprawiony” | linki dosłownie, plus sygnatura |
| Automat zwraca pustą stronę albo blokadę | serwis odcina serie zapytań | zadanie „ręcznie w przeglądarce” |
| Nazwisko odczytane „z kontekstu” | nieczytelny skan | oznacz niepewność, zamów lepszy skan |
| Rodzinna legenda trafiła do faktów | przekaz ustny potraktowany jak dokument | źródło typu przekaz ustny, status hipoteza |

## Lista kontrolna końca sesji

- [ ] Każde nowe źródło ma plik z transkrypcją, sygnaturą i dosłownym linkiem
- [ ] Osoby zaktualizowane; sprzeczności dopisane, nie nadpisane
- [ ] Hipotezy: za, przeciw, historia zmian; rozstrzygnięte przeniesione
- [ ] Przeglądy uzupełnione, także o wyniki negatywne
- [ ] `zadania.md` aktualne, w tym zadania „ręcznie w przeglądarce”
- [ ] Wpis w dzienniku
- [ ] `python3 narzedzia/sprawdz.py` bez błędów
- [ ] Nic o osobach żyjących ponad minimum

---

Repozytorium: https://github.com/adahyto/skills (licencja MIT). Ten sam plik: https://doner.cloud/skille/badania-genealogiczne/SKILL.md
Instalacja w Claude Code: ten skill ma też szablony i skrypty, skopiuj cały katalog `badania-genealogiczne/` z repozytorium do `~/.claude/skills/`.
