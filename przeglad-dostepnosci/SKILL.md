---
name: przeglad-dostepnosci
description: Przegląd dostępności gotowej strony internetowej według WCAG 2.2 AA z raportem zrozumiałym dla właściciela. Wybiera strony do zakresu, uruchamia skrypt (axe-core, dopasowanie przy 320 px, cele dotyku, klawiatura, ograniczony ruch), prowadzi przegląd ręczny tego, czego automat nie widzi (klawiatura, czytnik ekranu, powiększenie, formularze, sens tekstów alternatywnych), odsiewa fałszywe alarmy, układa bariery według tego, komu i jak bardzo przeszkadzają, i podaje konkretne poprawki. Użyj, gdy użytkownik prosi o audyt albo przegląd dostępności, pyta o WCAG, a11y, deklarację dostępności, czy strona działa z klawiatury albo czytnikiem ekranu, czy spełnia wymagania dla urzędu lub sklepu, albo dostał skargę, że ktoś nie może skorzystać ze strony. Także bez słowa „dostępność” (np. „czy osoba niewidoma kupi u mnie bilet”, „sprawdź kontrast”).
---

# Przegląd dostępności strony

Skill prowadzi przegląd gotowej strony, cudzej albo własnej, i kończy raportem: co przeszkadza, komu, jak to
naprawić. Miara to WCAG 2.2 na poziomach A i AA.

Trzy uczciwe granice, które raport musi powtórzyć:

- Automat wykrywa tylko część barier. Reszta wymaga człowieka z klawiaturą i czytnikiem ekranu.
- Wynik „0 błędów w skrypcie” nie znaczy „strona dostępna”.
- Przegląd nie jest certyfikatem ani opinią prawną. O obowiązkach (ustawa o dostępności cyfrowej, przepisy
  o dostępności produktów i usług) rozstrzyga prawnik; skill pomaga spełnić wymagania techniczne.

## Przebieg

### 1. Zakres

Nie sprawdza się „całej strony”, tylko wybrane widoki. Wybierz i zapisz w raporcie:

- stronę główną i po jednej stronie każdego rodzaju (lista, artykuł, produkt, formularz, wyniki wyszukiwania, błąd 404);
- całą najważniejszą ścieżkę od początku do końca (zakup, rezerwacja, kontakt, zapis);
- elementy wspólne: menu, stopkę, baner zgody, okna dialogowe;
- zwykle wystarcza 5–15 adresów; przy dużym serwisie próbka z mapy strony plus powyższe.

Zapytaj o strony po zalogowaniu i o to, czy wolno wysyłać formularze. Na cudzej stronie niczego nie wysyłaj bez zgody.

### 2. Skrypt

`scripts/przeglad.js` dla każdego adresu z pliku `urls.txt` sprawdza:

| Co | Jak | Kryterium |
|---|---|---|
| reguły axe-core WCAG 2.x A/AA | telefon 390 px | wiele, m.in. 1.1.1, 1.3.1, 1.4.3, 4.1.2 |
| przewijanie w bok | szerokość 320 px | 1.4.10 |
| cele dotyku mniejsze niż 24 px, z wyjątkami (link w zdaniu, etykieta, odstęp) | telefon | 2.5.8 |
| pierwsze 12 naciśnięć Tab: dokąd trafia fokus, czy ma obrys, czy jest na ekranie | komputer 1280 px | 2.1.1, 2.4.1, 2.4.3, 2.4.7, 2.4.11 |
| płynne przewijanie i animacje w pętli przy „ogranicz ruch” | komputer | 2.3.3, 2.2.2 |
| `lang`, tytuł, liczba `h1`, blokada powiększania, autoodtwarzanie | telefon | 3.1.1, 2.4.2, 1.4.4, 1.4.2 |

```sh
docker run --rm -v "$PWD/scripts/przeglad.js:/home/pptruser/przeglad.js:ro" \
  -v "$PWD/urls.txt:/home/pptruser/urls.txt:ro" \
  ghcr.io/puppeteer/puppeteer:latest node /home/pptruser/przeglad.js
```

Bez Dockera: `npm i puppeteer axe-core`, potem `URLS=urls.txt node scripts/przeglad.js`. `JSON=1` daje wynik do
dalszej obróbki. Gdy nie da się uruchomić przeglądarki, powiedz to wprost i zrób tylko przegląd ręczny z użytkownikiem;
nie zgaduj wyników z samego kodu HTML.

Skrypt wyłącza w przeglądarce politykę CSP, bo inaczej nie wstrzyknie axe. Niczego nie klika i nie wysyła.

### 3. Odsiej fałszywe alarmy

Każde zgłoszenie obejrzyj, zanim trafi do raportu:

- **Kontrast „do oceny ręcznej”** (axe nie umie policzyć): tekst na zdjęciu, gradiencie albo półprzezroczystym tle.
  Policz ręcznie dla najjaśniejszego miejsca tła. Progi: 4,5:1 tekst, 3:1 tekst duży (od 24 px albo 18,66 px
  pogrubiony) i elementy interfejsu.
- **Małe cele:** nie są błędem, gdy to link w zdaniu, gdy klikalna jest większa etykieta wokół, gdy w kole 24 px
  wokół środka nie ma innego celu, albo gdy to natywna kontrolka przeglądarki bez zmian.
- **Fokus „bez obrysu”:** strona może pokazywać fokus tłem albo podkreśleniem. Sprawdź wzrokiem.
- **Fokus „poza ekranem”:** bywa skutkiem przewijania w toku albo ukrytego linku „Przejdź do treści”, który
  pojawia się dopiero po fokusie. Sprawdź ręcznie.
- **Kilka `h1`:** nie łamie WCAG, ale utrudnia orientację; waga „drobne”.
- **Ta sama usterka na każdej stronie** (menu, stopka) to jedna bariera z dopiskiem „na wszystkich stronach”.

### 4. Przegląd ręczny

To połowa pracy. Dla każdego rodzaju strony w zakresie:

**Klawiatura** (bez myszy, Tab, Shift+Tab, Enter, spacja, strzałki, Esc)
- Czy da się dojść do wszystkiego, co da się kliknąć, i wykonać całą ścieżkę?
- Czy kolejność jest zgodna z układem? Czy fokus zawsze widać i nie chowa się pod przyklejonym paskiem?
- Menu, akordeony, karuzele, okna dialogowe: otwierają się i zamykają z klawiatury; okno łapie fokus i oddaje go
  elementowi, który je otworzył; Esc zamyka.
- Czy pierwszy Tab daje „Przejdź do treści”? Czy nie ma pułapki, z której nie da się wyjść?

**Czytnik ekranu** (VoiceOver, NVDA albo TalkBack; gdy użytkownik go nie ma, przejrzyj drzewo dostępności
w narzędziach przeglądarki i zapisz, że czytnikiem nie sprawdzono)
- Lista nagłówków ma sens jako spis treści. Punkty orientacyjne: nagłówek, nawigacja, treść główna, stopka.
- Linki i przyciski mają nazwy zrozumiałe bez kontekstu („Czytaj więcej” razy dwanaście to bariera).
- Teksty alternatywne mówią to, co obraz wnosi; ozdoby mają pusty `alt`. Automat sprawdza tylko, czy `alt` jest.
- Zmiany bez przeładowania (błąd formularza, „dodano do koszyka”, wyniki filtrowania) są odczytywane.

**Powiększenie i widok**
- 200% powiększenia i 320 px szerokości: nic nie znika, nie nachodzi, nie wymaga przewijania w bok.
- Odstępy tekstu zwiększone przez użytkownika (1.4.12) nie obcinają treści.
- Tryb ciemny i wysoki kontrast systemu: tekst i ikony nadal widać.
- Informacja nie jest podana wyłącznie kolorem (błąd na czerwono bez ikony ani tekstu, link bez podkreślenia w zdaniu).

**Formularze**
- Każde pole ma widoczną etykietę, nie tylko tekst zastępczy. Pola wymagane oznaczone słowem, nie samą gwiazdką.
- Błąd: mówi, które pole i jak poprawić, jest przy polu, przenosi fokus albo jest ogłaszany, nie kasuje wpisanych danych.
- `autocomplete` przy danych osobowych; brak limitu czasu albo możliwość przedłużenia.
- Logowanie nie wymaga zagadki ani przepisywania znaków bez alternatywy (3.3.8); można wkleić hasło.

**Ruch, dźwięk, wideo**
- Nic nie miga częściej niż trzy razy na sekundę. Ruch dłuższy niż 5 s da się zatrzymać.
- Wideo ma napisy, nagranie dźwiękowe ma transkrypcję; nic nie gra samo.
- Przeciąganie (suwak, mapa, sortowanie) ma odpowiednik zwykłym kliknięciem (2.5.7).

**Treść**
- Język strony i fragmentów w innym języku oznaczony. Tytuł każdej strony inny i opisowy.
- Pliki do pobrania (PDF, dokumenty) to osobny temat: zapisz w „nie sprawdzono”, jeśli ich nie oglądasz.

### 5. Waga i kolejność

Bariery układaj według skutku dla człowieka, nie według poziomu A/AA ani liczby wystąpień:

| Waga | Znaczenie | Przykłady |
|---|---|---|
| Blokuje | ktoś nie wykona zadania | przycisk „Kup” niedostępny z klawiatury, pułapka fokusu, formularz bez etykiet, okno nie do zamknięcia |
| Utrudnia | da się, ale z trudem albo z pomyłkami | słaby kontrast tekstu, niewidoczny fokus, błędy formularza tylko kolorem, linki „więcej” |
| Drobne | niewygoda | dwa `h1`, ozdoba z niepotrzebnym `alt`, brak `autocomplete` |

Najpierw to, co blokuje na głównej ścieżce. Usterka w elemencie wspólnym (menu, szablon) ma pierwszeństwo, bo jedna
poprawka naprawia wszystkie strony.

### 6. Raport

Użyj `szablony/raport.md`. Zasady:

- Streszczenie dla właściciela: trzy zdania bez żargonu i bez numerów kryteriów.
- Każda bariera: co się dzieje słowami użytkownika, kogo dotyczy, gdzie, kryterium, jak powtórzyć, poprawka, wielkość.
- Poprawka konkretna: fragment kodu albo wartość (np. kolor o kontraście 4,6:1 zamiast 3,1:1), nie „popraw kontrast”.
- Sekcja „Co działa dobrze” i sekcja „Czego nie sprawdzono” są obowiązkowe.
- Nie pisz „strona zgodna z WCAG”. Pisz „w zakresie i metodą opisaną wyżej nie znaleziono barier”.
- Nie proponuj nakładek ani wtyczek „dostępność jednym kliknięciem”: nie naprawiają kodu i same bywają barierą.

### 7. Po poprawkach

Uruchom skrypt ponownie na tych samych adresach i powtórz ręcznie tylko poprawione punkty. Gdy projekt ma testy
w przeglądarce, zaproponuj stały test: axe na każdej stronie z zakresu, szerokość 320 px bez przewijania w bok,
pierwszy Tab na „Przejdź do treści”. Wtedy poprawka nie wróci przy następnej zmianie.

## Typowe poprawki

| Bariera | Poprawka |
|---|---|
| fokusu nie widać | `:focus-visible { outline: 2px solid <kolor 3:1 do tła>; outline-offset: 2px }`; nigdy samo `outline: none` |
| fokus chowa się pod przyklejonym paskiem | `scroll-padding-top` równe wysokości paska |
| przycisk z samą ikoną | `aria-label` albo ukryty tekst; ikona `aria-hidden="true"` |
| klikalny `div` | `<button type="button">` albo `<a href>`; nie `role` i `tabindex` doklejane do `div` |
| pole bez etykiety | `<label for>`; tekst zastępczy nie jest etykietą |
| błąd formularza niesłyszalny | komunikat przy polu, `aria-describedby`, `aria-invalid`, obszar `role="alert"` |
| strona wystaje przy 320 px | `max-width: 100%` dla mediów, `overflow-wrap: anywhere` dla długich słów, tabela w przewijanym pojemniku z `tabindex="0"` |
| brak pominięcia nawigacji | pierwszy element `body`: link do `<main id>`; widoczny po fokusie |
| ruch mimo ustawienia systemu | `@media (prefers-reduced-motion: reduce)` wyłącza animacje i `scroll-behavior: smooth` |
| małe cele | `min-height: 24px` i odstęp, na telefonie lepiej 44 px |
| okno dialogowe gubi fokus | element `<dialog>` z `showModal()` |
| zablokowane powiększanie | usuń `user-scalable=no` i `maximum-scale` z meta viewport |

## Pułapki: objaw, przyczyna, zasada

| Objaw | Przyczyna | Zasada |
|---|---|---|
| „0 błędów”, a klient ma skargę | sprawdzono tylko automatem | przegląd ręczny jest częścią przeglądu |
| Raport na 200 pozycji, nikt go nie czyta | każde wystąpienie osobno | jedna bariera, lista miejsc |
| Skrypt nie widzi menu, okna, kroku 2 formularza | sprawdza stan po załadowaniu | stany po kliknięciu sprawdź ręcznie |
| Skrypt pada albo axe się nie ładuje | CSP strony, blokada automatów, baner zgody | wyłącz CSP w przeglądarce testowej; przy blokadzie poproś o dostęp, nie obchodź |
| Kontrast „dobry”, a tekst nieczytelny | tekst na zdjęciu | licz dla najgorszego miejsca tła |
| „Mały cel” zgłoszony w polu wyboru | klikalna jest cała etykieta | sprawdź wyjątki 2.5.8 przed wpisaniem |
| Poprawka `aria-label` pogorszyła sprawę | etykieta inna niż widoczny tekst | nazwa zawiera widoczny tekst (2.5.3); najpierw zwykły HTML, potem ARIA |
| Po poprawce kontrastu rozjechał się ciemny motyw | sprawdzono jeden motyw | każdy motyw osobno |
| Przegląd strony klienta wysłał zamówienie | testowano formularz na produkcji | niczego nie wysyłaj bez zgody |

## Lista kontrolna przed oddaniem raportu

- [ ] Zakres zapisany: adresy, data, wersja strony, czego nie objęto
- [ ] Skrypt uruchomiony; każde zgłoszenie obejrzane, fałszywe alarmy odsiane
- [ ] Klawiatura: cała główna ścieżka przejdzona
- [ ] Czytnik ekranu albo drzewo dostępności; zapisane, którym narzędziem
- [ ] 200% i 320 px; każdy motyw
- [ ] Formularze: etykiety, błędy, bez wysyłania bez zgody
- [ ] Bariery według wagi, każda z poprawką i sposobem powtórzenia
- [ ] „Co działa dobrze” i „Czego nie sprawdzono” wypełnione
- [ ] Bez słów „zgodna”, „certyfikat”; bez porad prawnych

---

Repozytorium: https://github.com/adahyto/skills (licencja MIT). Ten sam plik: https://doner.cloud/skille/przeglad-dostepnosci/SKILL.md
Instalacja w Claude Code: ten skill ma też szablony i skrypty, skopiuj cały katalog `przeglad-dostepnosci/` z repozytorium do `~/.claude/skills/`.
