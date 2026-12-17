# Instrukcje dla agenta: repozytorium badań genealogicznych

To repozytorium jest stałym kontekstem badań genealogicznych prowadzonych z użytkownikiem. Fakty o rodzinie są tylko
tutaj, w plikach, ze źródłami. Dopisz na górze: czyja to rodzina, główne nazwiska i język pracy.

## Zasady (obowiązują zawsze)

1. **Każdy fakt ma źródło.** W nagłówku osoby zapisuj tylko dane ze źródłem (`zrodla: [ZR-001]`). Fakty bez źródła
   idą do sekcji „Do sprawdzenia”.
2. **Trzy statusy:** `potwierdzone` (dokument lub baza), `hipoteza`, `nieznane`. Hipoteza dostaje plik w `hipotezy/`.
   Status na `potwierdzone` zmienia tylko nowe źródło dopisane w `zrodla/`.
3. **Przekaz ustny to osobna kategoria** (`typ: przekaz_ustny`, `wiarygodnosc: ustne`). Nie potwierdza faktu, ale się
   go zapisuje: kto, kiedy i co powiedział.
4. **Wyniki negatywne też zapisujemy** w `przeglady/`: co przejrzano, jaki zakres i że nic nie znaleziono. Przed nowym
   poszukiwaniem zawsze sprawdź, czy ktoś go już nie zrobił.
5. **Odczyty niepewne oznaczamy** dopiskiem „(odczyt niepewny)”. Transkrypcja aktu w oryginale i w tłumaczeniu.
6. **Sprzeczności zostają widoczne.** Zapisz obie wersje, źródło każdej i to, która jest wiążąca i dlaczego (sekcja
   „Sprzeczności” w pliku osoby). Nigdy nie poprawiaj po cichu.
7. **Osoby żyjące mają minimum danych:** imię, nazwisko, relację. Bez dat, adresów i danych wrażliwych, chyba że
   użytkownik je poda i każe zapisać.
8. **Nie podawaj faktów z pamięci modelu.** Daty, miejsca i nazwiska tylko z plików repozytorium albo z nowo
   odczytanych źródeł, z linkiem. Wiedzę ogólną (historia, przepisy, zwyczaje) oznaczaj jako kontekst, nie fakt
   o rodzinie.
9. **Linki przenosimy dosłownie**: nie skracamy i nie poprawiamy adresów ani sygnatur.
10. **Każda sesja kończy się** wpisem w `dziennik/RRRR-MM-DD.md`, aktualizacją `zadania.md` i uruchomieniem
    `python3 narzedzia/sprawdz.py` bez błędów (a w repozytorium git: commitem z opisem).
11. **Linki wewnętrzne** w stylu `[[id]]` (id osoby, `ZR-001`, `H01`, nazwa pliku miejsca). `sprawdz.py` wykrywa martwe.

## Struktura

| Ścieżka | Zawartość |
|---|---|
| `zadania.md` | lista zadań z priorytetem i rodzajem: archiwum / urząd / wywiad / online / dom |
| `osoby/` | jeden plik na osobę; `id` = `nazwisko-imiona-rokurodzenia` małymi literami, bez znaków diakrytycznych |
| `zrodla/` | `ZR-001-krotka-nazwa.md`, numeracja ciągła; skany w `zrodla/skany/` |
| `hipotezy/` | `H01-nazwa.md`; rozstrzygnięte w `hipotezy/rozwiazane/` (numer zostaje zajęty) |
| `miejsca/` | miejscowość: dawne i obecne nazwy, parafia, urząd, archiwum, gdzie są księgi |
| `przeglady/` | dzienniki przeglądu ksiąg i `sprawdzone-bez-wyniku.md` |
| `korespondencja/` | jeden plik na adresata: treść wniosku, data, koszt, status, odpowiedź |
| `wywiady/` | pytania do krewnych i notatki z rozmów `RRRR-MM-DD-kto.md` |
| `dziennik/` | wpis z każdej sesji |
| `narzedzia/` | `sprawdz.py` |

Szablony plików: `_szablon.md` w każdym katalogu.

## Procedury

### Nowe źródło
1. `zrodla/ZR-<kolejny numer>-<krotka-nazwa>.md` z szablonu (numer sprawdź w katalogu, nie z pamięci); skan do
   `zrodla/skany/`.
2. Transkrypcja w oryginale i tłumaczenie; odczyty niepewne oznacz.
3. Zaktualizuj osoby (fakty, statusy, `zrodla`); sprzeczności dopisz, nie nadpisuj.
4. Zaktualizuj hipotezy (Za, Przeciw, Historia zmian). Rozstrzygniętą przenieś do `hipotezy/rozwiazane/`.
5. `python3 narzedzia/sprawdz.py`.

### Przegląd księgi albo bazy
1. Najpierw sprawdź `przeglady/`, czy ten zakres nie był już przejrzany.
2. Zanotuj: co (parafia lub urząd, rodzaj księgi, lata, sygnatura), gdzie (serwis, numer filmu, numery zdjęć od–do),
   czego szukano, w jakich wariantach pisowni.
3. Dopisz wiersz do `przeglady/przeglad-RRRR-MM-DD.md`, także przy wyniku negatywnym. Zakresy nieprzejrzane oznacz
   „NIEPRZEJRZANE”; strony nieczytelne „do powtórzenia”.
4. Znaleziony akt to nowe źródło.

### Wniosek do archiwum albo urzędu
`korespondencja/<adresat>.md`: treść, `status: wyslano`, data, koszt. Odpowiedź w tym samym pliku; każdy otrzymany
dokument to nowe źródło, odpowiedź „brak” to wpis w `przeglady/sprawdzone-bez-wyniku.md`.

### Rozmowa z krewnym
Pytania otwarte, bez podsuwania nazwisk i dat; za zgodą nagrywać. Notatki do `wywiady/`, potem źródło typu
`przekaz_ustny` (kto, kiedy, co powiedział, dosłownie gdy się da). Przekaz nie zmienia statusu na `potwierdzone`.

### Serwis blokuje automat
Bazy indeksów i skanów często odcinają serie zapytań. Nie obchodź blokad: zapisz w `zadania.md` zadanie „ręcznie
w przeglądarce” z dokładnym adresem, zakresem i wariantami pisowni, a wynik wpisz po odpowiedzi użytkownika.
