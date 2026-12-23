---
name: ui-design-frontend
description: Projektowanie i budowa interfejsu strony lub aplikacji, od kierunku wizualnego i makiety po kod, testy i wdrożenie. Zawiera proces (kierunki w rundach, makieta przed kodem), tokeny CSS, typografię, układ od 320 px, stany komponentów, WCAG 2.2 AA, CSP, hydratację w frameworkach SSR, budżet wydajności i listę kontrolną przed PR. Użyj, gdy użytkownik chce nową stronę, nowy wygląd, refaktor wyglądu, makietę, identyfikację, komponent, poprawkę układu na telefonie, ciemny motyw, dostępność albo pyta, dlaczego coś wygląda źle lub skacze. Także bez słów „UI” i „design” (np. „zrób ładniej”, „popraw nagłówek”, „na telefonie się rozjeżdża”).
---

# UI design i frontend development

Skill prowadzi od pustej kartki do wdrożonego interfejsu: kierunek wizualny, makieta, tokeny, kod, testy. Nie narzuca
stylu, palety ani frameworka. Daje proces i zasady, które działają dla wizytówki, sklepu, panelu i aplikacji.

## Jak dopasować do projektu

Fakty jednego projektu mają pierwszeństwo i żyją w jego repozytorium: w instrukcjach dla agenta (`CLAUDE.md`,
`AGENTS.md`), w arkuszu tokenów i w dokumencie marki, jeśli istnieje.

- Projekt ma już identyfikację, system komponentów albo plik projektowy: pracuj w nim. Tokeny, kroje i komponenty
  bierz stamtąd, a część o kierunkach pomiń.
- Projekt ma framework CSS albo bibliotekę komponentów: zasady tokenów stosuj przez jej konfigurację, nie obok niej.
- Projekt ma własne progi (budżet wydajności, poziom WCAG, wspierane przeglądarki): obowiązują jego liczby.
- Liczby podane tutaj to rozsądne wartości startowe dla projektu, który własnych nie ma.

## Proces: makieta przed kodem

Decyzje wizualne pokazuje się jako obrazy, nie jako opisy. Wygląd wdrożony bez makiety obok zwykle trzeba poprawiać
albo cofać, bo każdy wyobrażał sobie coś innego.

1. **Zbierz fakty.** Dla kogo jest strona, co odwiedzający ma zrobić, jakie treści istnieją naprawdę. Przeczytaj
   instrukcje repozytorium i obecny arkusz stylów. Nie pytaj o to, co da się sprawdzić.
2. **Pokaż 3–5 kierunków.** Każdy ma nazwę z metaforą, paletę, kroje i jeden prawdziwy ekran z prawdziwą treścią.
   Kierunki różnią się pomysłem, nie odcieniem. Dołącz rekomendację z jednym zdaniem uzasadnienia.
3. **Zawężaj w rundach.** Druga runda łączy to, co się spodobało w pierwszej. Odrzuconych kierunków nie proponuj
   ponownie.
4. **Zrób pełną makietę wybranego kierunku.** Wszystkie typy stron, telefon i komputer, jasny i ciemny motyw, stany
   pusty i błędu. Prawdziwe teksty, zmyślone dane osób i firm.
5. **Zapisz skalę w tokenach**, zanim powstanie pierwszy komponent.
6. **Wdrażaj kawałkami.** Jeden PR na jeden typ strony albo komponent, tak mały, żeby dało się go obejrzeć w całości.
7. **Każdy PR wyglądu kończ zrzutem obok makiety**: komputer i telefon, jasny i ciemny, z listą różnic. Różnica bez
   uzasadnienia jest błędem.
8. **Po wdrożeniu obejrzyj produkcję** w przeglądarce bez błędów konsoli, nie tylko kod 200.

Mała zmiana (jeden komponent, poprawka układu) nie potrzebuje rund: zrzut „przed” i „po” oraz punkty 6–8.

### Skąd brać kierunek

Kierunek bierze się z przedmiotu, którego dotyczy serwis, nie z mody. Zapytaj: jaki fizyczny przedmiot, miejsce albo
materiał kojarzy się z tym, co strona robi? Dobra metafora podpowiada każdą drobną decyzję: kształt rogu, wygląd
plakietki, sposób zaznaczenia.

| Rodzaj serwisu | Przykładowa metafora | Co z niej wynika |
|---|---|---|
| narzędzie z listami i cenami | etykieta z półki sklepowej | wąski ciężki krój, liczba na kolorowym polu, karty jak cenówki |
| archiwum, historia, dokumenty | księga, papier i atrament | rogi 0, linie jak w rejestrze, szeryfowy krój, jeden kolor pieczęci |
| galeria, portfolio | sala wystawowa | ciemne tło, prace w ramach z tabliczką, dużo pustego miejsca |
| usługi dla ludzi w trudnej chwili | spokojny papier, pastele | miękkie kolory, zaznaczenie jak zakreślacz, powolny ruch |
| rezerwacje, grafiki, stany | tablica obłożenia | kolor niesie stan, ten sam kod kolorów w panelu i w mailu |
| rzemiosło, produkty ręczne | stół warsztatowy | faktury materiałów, linie pomocnicze, ślady narzędzi |

Tabela pokazuje sposób myślenia, nie gotowe odpowiedzi. Dwa serwisy z tej samej branży powinny dostać różne metafory.

Słaby kierunek poznasz po tym, że: da się go przenieść na dowolną inną stronę bez zmian; opisują go tylko przymiotniki
(„nowoczesny”, „czysty”); nie mówi, jak wygląda stan wybrany, błąd i pusta lista; wymaga zdjęć albo ilustracji,
których projekt nie ma.

### Czego nie robić w procesie

- Nie dokładaj sekcji ani nie wydłużaj strony bez prośby. Zmiana wyglądu to nie zmiana zakresu.
- Nie obiecuj w tekstach makiety rzeczy niepotwierdzonych (ceny, terminy, liczby).
- Nie rób zrzutów i makiet na prawdziwych danych klientów.

## Tożsamość wizualna

Cała skala wyglądu żyje w zmiennych CSS w jednym miejscu. Komponent używa zmiennej, nigdy własnej wartości.

### Tokeny

Szkielet do wypełnienia wartościami projektu. Kolory są neutralnym przykładem, nie rekomendacją.

```css
:root {
  color-scheme: light dark;

  /* kolor: nazwy mówią o roli, nie o odcieniu */
  --text: #1a1a1a;        /* tekst główny */
  --text-muted: #5a5a5a;  /* tekst cichszy, nadal 4,5:1 na każdym tle */
  --bg: #ffffff;          /* tło strony */
  --surface: #f4f4f2;     /* tło pasa, karty */
  --border: #8a8a8a;      /* 3:1 na tle, gdy obrysowuje pole */
  --accent: #0b5cad;      /* główna akcja, zaznaczenie */
  --on-accent: #ffffff;
  --focus: #b4541a;
  --error: #b3261e;
  --warning: #7a5900;
  --success: #2c6e2f;

  /* krój i skala: jeden mnożnik (tu 1,25) od rozmiaru bazowego */
  --font-display: 'Krój nagłówków', system-ui, sans-serif;
  --font-text: 'Krój tekstu', system-ui, sans-serif;
  --step--1: 0.85rem;
  --step-0: 1.0625rem;
  --step-1: 1.328rem;
  --step-2: 1.66rem;
  --step-3: 2.075rem;
  --step-4: 2.594rem;

  /* kształt i rytm */
  --radius: 4px;
  --measure: 42rem;       /* szerokość kolumny tekstu */
  --gap-1: 0.5rem;
  --gap-2: 1rem;
  --gap-3: 2rem;
  --gap-4: 4rem;
}
```

- Nazwa tokenu mówi o roli (`--accent`), nie o odcieniu (`--blue`). Nazwy w języku metafory projektu też są dobre,
  jeśli rola jest jasna z komentarza.
- Przy tokenie tekstu zapisz kontrast i zakaz: „5,1:1 na tle, nie rozjaśniać”.
- Ciemny motyw to drugi zestaw wartości tych samych tokenów, nie osobne reguły w komponentach.
- Stany (błąd, ostrzeżenie, sukces, szkielet ładowania) mają własne tokeny od początku.
- Liczba wpisana w komponencie to sygnał, że brakuje tokenu.

### Kolor

- Jeden kolor akcji. Akcent oznacza „tu kliknij” albo „to jest wybrane” i nie jest ozdobą.
- Kolor może nieść dane (stan zamówienia, kategoria). Wtedy znaczy to samo wszędzie: na stronie, w panelu, w mailu.
  Stan ma też tekst lub ikonę.
- Tekst co najmniej 4,5:1. Obramowania pól i elementów sterujących co najmniej 3:1; jasnoszare obrysy pól prawie
  nigdy tego nie spełniają.
- Tła z rastrem, wzorem albo zdjęciem: kontrast licz ręcznie dla najjaśniejszego i najciemniejszego miejsca pod
  tekstem. Automaty nie widzą obrazków w tle. Jeśli się nie da, przenieś grafikę spod tekstu.
- Kolor wybierany przez użytkownika (motyw, barwy firmy) przepuść przez poprawkę kontrastu.

### Kształt i zaznaczenie

- Jedna reguła rogów na cały serwis, zapisana zdaniem („powierzchnie 4 px, wszystko klikalne jako pigułka” albo
  „rogi 0 wszędzie”).
- Zaznaczenie wyboru projektuj razem z kierunkiem; domyślne wypełnienie przeglądarki zwykle nie pasuje.
- Wybierz jeden sposób oddzielania powierzchni (cień, obrys albo tło) i trzymaj się go.

### Typografia

- Dwa kroje wystarczą: nagłówki i tekst. Jeden krój w dwóch grubościach też jest dobrą odpowiedzią.
- Kroje podawaj z własnego serwera: prostsza polityka prywatności, prostsza CSP, brak cudzej awarii.
- Krój tekstu wybieraj pod treść. Przy adresach, kodach i numerach liczy się rozróżnienie l, I, 1 oraz 0 i O.
- Sprawdź znaki języka strony na prawdziwych słowach w dwóch liniach nagłówka (ą, ę, ż, ś, ü, ñ).
- Ciężkie nagłówki: interlinia co najmniej 1,1. Przy 0,9–1,0 ogonki stykają się z akcentami następnej linii.
- Nagłówki płynne: `clamp()` liczony od skali telefonu, sprawdzony przy 320 i 360 px.
- Tekst ciągły w kolumnie 60–75 znaków, rozmiar bazowy 16–18 px.
- Typografia języka (twarde spacje, właściwe cudzysłowy, półpauza w zakresach) funkcją w budowaniu, nie ręcznie.
- W makietach te same pliki krojów co na stronie. Inna wersja kroju ma inne metryki i makieta kłamie.

### Ruch

- Ruch łagodny i celowy: pokazuje, co się zmieniło albo skąd coś przyszło. Ozdobny ruch ciągły męczy.
- Każda animacja ma wersję nieruchomą w `@media (prefers-reduced-motion: reduce)`, łącznie z płynnym przewijaniem.
- Animacje od przewijania w CSS (`animation-timeline: view()`). Na przodku takiego elementu `overflow: clip`, nie
  `hidden`: `hidden` tworzy kontener przewijania i oś czasu stoi.
- Animuj `transform` i `opacity`, nie wymiary i położenie.
- W dużych SVG bez `filter` i `feDropShadow`: filtr przelicza się przy każdym przerysowaniu i spowalnia nawet pisanie
  w polu obok. Cień jako ten sam kształt, przesunięty i ciemniejszy.

## Układ, responsywność, komponenty

Strona działa od 320 px szerokości bez przewijania w bok. Telefon jest pierwszym ekranem projektu, nie ostatnim testem.

### Układ

- Cztery szerokości: 320, 360–390, 768 i 1280 px. Nagłówek z nawigacją osobno na 320 px, bo tam pęka najczęściej.
- Kolejność na telefonie zmieniaj w CSS (`order`, siatka), nie w HTML: kolejność czytania i fokusu zostaje jedna.
- Na telefonie najpierw odpowiedź, potem ustawienia. Odwiedzający przyszedł po wynik, nie po formularz filtrów.
- Nagłówek ma ten sam układ na każdej stronie; element po prawej ma stałą szerokość, ukryte elementy nie zajmują
  miejsca. Pozycje porównuj na kilku stronach.
- Zarezerwuj miejsce na wszystko, co dochodzi później: obrazki z `width` i `height`, szkielety, baner. Nic nie
  przesuwa strony po załadowaniu.
- Długa strona z treścią dostaje spis treści z kotwicami; każdy h2 ma `id`.
- Tabele na telefonie: przewijanie w poziomie we własnym kontenerze albo układ kart.
- Dolny pasek na telefonie zasłania treść: dodaj dolny odstęp i sprawdź ostatni link.
- Siatka i flex z `gap`, bez ręcznych marginesów między elementami.
- Reguła dla telefonu stoi po regule bazowej. Blok `@media` wpisany wcześniej przegrywa (ta sama specyficzność);
  w komponentach ze stylami lokalnymi pisz media na końcu bloku stylów.

### Komponenty

- Zaprojektowane stany: domyślny, najechany, fokus, wciśnięty, wybrany, wyłączony, ładowanie, pusty, błąd. Pusty
  i błąd projektuje się w makiecie, nie na końcu.
- Przycisk z `min-height` jako `inline-flex` z wyśrodkowaniem (w `inline-block` tekst zostaje u góry).
- Cel dotyku 44 px na telefonie, nigdy mniej niż 24 px (WCAG 2.5.8).
- Przycisk robi akcję, link prowadzi do adresu, także gdy wygląda jak przycisk.
- Karta klikalna w całości: jeden link rozciągnięty na kartę, bez zagnieżdżonych linków.
- Nowa karta przeglądarki tylko dla linków zewnętrznych.
- Formularze: etykieta zawsze widoczna (placeholder nie jest etykietą), wzór formatu i błąd przy polu.
- Datę znaną z pamięci (urodzenia) zbieraj trzema polami; kalendarz jest dla dat wybieranych.
- Lista wyboru (`<select>`) z ramką i paddingiem: własna strzałka (`appearance: none` + SVG w tle, odstęp od prawej
  krawędzi jak tekstu od lewej, `padding-right` na strzałkę). Natywna w Safari dotyka ramki mimo paddingu. W
  `forced-colors: active` przywróć `appearance: auto`, bo obraz tła znika. Długie opcje na telefonie ucinają się:
  krótkie etykiety opcji, objaśnienie pod polem.
- Zanim dodasz zapamiętywanie ustawienia, sprawdź, czy funkcja może działać bez niego.
- Efekty uboczne (dźwięk, przewijanie, wysyłka) po kliknięciu, Enter albo spacji. Strzałki w grupie radio zmieniają
  zaznaczenie i nie mogą niczego odpalać.
- Bez elementów bez funkcji: plakietki „nowe”, przycisk „do góry”, liczniki dla ozdoby.
- Zanim poprawisz wygląd stanu, sprawdź, czy ten stan w ogóle się pojawia (animacja ładowania „znika”, gdy operacja
  kończy się od razu). Tryb demo z atrapą danych i opóźnieniem pokazuje każdy stan.

## Dostępność i teksty

Cel: WCAG 2.2 AA, pilnowane testem przy każdym uruchomieniu e2e, na pulpicie i telefonie.

| Kryterium | Jak sprawdzić automatem |
|---|---|
| Reguły axe (wcag2a, 2aa, 21a, 21aa, 22aa) | axe-core na każdej stronie, także 404 |
| 1.4.10 Dopasowanie | 320 px bez przewijania w bok |
| 2.4.1 Pominięcie bloków | pierwszy Tab to „Przejdź do treści”, Enter przenosi do treści |
| 2.4.7 Widoczny fokus | obrys co najmniej 2 px na aktywnym linku |
| 2.5.8 Rozmiar celu | linki menu, stopki i przyciski co najmniej 24 px |
| 2.4.4 Cel łącza | link zewnętrzny mówi w nazwie, dokąd prowadzi |
| 2.3.3 Animacje | przy „ogranicz ruch” bez płynnego przewijania i ruchu ozdób |
| 3.1.1 Język strony | atrybut `lang` zgodny z treścią |

Ręcznie: kontrast na tłach z grafiką (wynik zapisz w repozytorium), kolejność fokusu, brak pułapek klawiatury, brak
migania i automatycznego odtwarzania, pomoc i kontakt w tym samym miejscu na każdej stronie.

Kod: jeden h1, potem h2 i h3 bez przeskoków; `:focus-visible` z własnym tokenem widocznym w obu motywach; `alt`
dla obrazków z treścią i `alt=""` dla ozdobnych; stan nigdy samym kolorem; komunikaty po akcji w regionie `aria-live`.

Teksty:
- Tekst mówi prawdę o tym, co się stanie po kliknięciu.
- Do „Ty”, krótko, z czasownikiem: „Wklej”, „Wyślij”, „Wybierz”.
- Błąd mówi, co zrobić: „Wpisz numer z 10 cyfr”, nie „Wystąpił błąd”.
- Liczby i przykłady zamiast przymiotników; bez liczb, których nikt nie zmierzył.
- Mów wprost, czego jeszcze nie ma.
- Jedno słowo na jedną rzecz w całym serwisie; słownik pojęć w repozytorium.
- Linki opisowe, nie „kliknij tutaj”. Dane przykładowe zmyślone.

## Implementacja

Zasady nie zależą od frameworka. Pracuj w stosie, który projekt już ma; przepisanie na inny to osobna decyzja. Dla
nowego projektu wybierz stos, który renderuje HTML na serwerze i trzyma style przy komponencie.

### CSS

- Baza i tokeny w jednym pliku globalnym, style komponentu przy komponencie.
- Konwencja nazw repozytorium (BEM, klasy narzędziowe, moduły CSS) bez wyjątków.
- Motyw: `color-scheme: light dark` i `prefers-color-scheme`; przełącznik ręczny ustawia atrybut na `<html>`.
- Warianty strony selektorem na kontenerze (klasa na `main`, `:has()`), nie kopią komponentów.
- Bez `!important` i selektorów po `id`; gdy reguła nie działa, szukaj przyczyny w kolejności i specyficzności.

### Renderowanie na serwerze i hydratacja (SvelteKit, Next, Nuxt, Astro, Angular SSR)

- Strona jest czytelna z samego HTML z serwera. Skrypt dodaje wygodę, nie treść.
- Kod 200 i poprawny HTML nie znaczą, że strona działa: po hydratacji może być pusta. Każdą nową lub zmienioną stronę
  otwórz w przeglądarce testowej z nasłuchem `pageerror` i sprawdź, czy treść nie jest pusta.
- Klucze list z danych z zewnątrz mogą się powtarzać, a powtórzony klucz potrafi wyłożyć stronę. Kluczuj indeksem
  albo usuń duplikaty.
- HTML z serwera i z przeglądarki taki sam: bez `Date.now()`, losowości, strefy czasowej i `window` w pierwszym renderze.
- Identyfikatory pól unikalne w całej aplikacji; powtórzone `id` przy nawigacji po stronie klienta gubi stan pól.
- Zmienne środowiskowe deklaruj jawnie w jednym module ze sprawdzeniem; niezadeklarowana bywa po cichu pusta.
- Framework może renderować linki względnie albo dopisywać atrybuty do znaczników: sprawdzenia HTML pisz na zbudowanej
  wersji.

### CSP

- Projektuj pod ścisłą Content-Security-Policy od pierwszego dnia: bez zasobów z obcych domen, bez czcionek `data:`.
- Skrypty i style w treści strony dopuszczaj hashem albo nonce, nie `unsafe-inline`. Zmiana skryptu to nowy hash,
  liczony z pliku po formatowaniu.
- Najpierw `Content-Security-Policy-Report-Only` z końcówką raportów, potem egzekwowanie.
- Przed egzekwowaniem test w prawdziwej przeglądarce przez pełną ścieżkę produkcyjną: CDN i pośrednicy wstrzykują
  własne skrypty.
- Test e2e pilnuje polityki. Narzędzia testowe wstrzykiwane do strony same ją łamią: tych zgłoszeń nie myl ze
  zgłoszeniami odwiedzających.

### Wydajność

- Budżet zmiany widocznej ustal przed pracą. Start: najwyżej +5 kB JS po gzip, najwyżej −2 punkty Lighthouse na
  telefonie, żadnego nowego CLS.
- Ciężkie i rzadko używane moduły leniwie: `import()` po załadowaniu albo przy pierwszym użyciu.
- Mierz w warunkach produkcyjnych (kompresja, serwer pośredni); CLS czcionek z ograniczoną siecią.
- Obrazki WebP/AVIF, z wymiarami w HTML, `loading="lazy"` poniżej pierwszego ekranu, w rozmiarze wyświetlania.
- Kroje zmienne, `font-display: swap`, podzbiór znaków języka strony.
- Pliki statyczne z długim cache mają skrót treści w nazwie.
- Bez bundlera pilnuj rozmiaru pliku skryptu i dziel kod na pliki ekranów.

### Dane z zewnątrz

- Tytuły, opisy i obrazki z obcych źródeł to dane niesprawdzone: nie wstawiaj jako HTML, limituj długość, miej
  zapasowy wygląd.
- Stan ładowania, błędu i limitu zapytań dla każdego elementu zasilanego z API.
- Projektuj na najgorszą treść: najdłuższy tytuł, brak obrazka, zero wyników, tysiąc wyników.

## SEO i prywatność

W tym samym PR co zmiana interfejsu.

- Tytuł i opis pod frazę, której ludzie szukają; opis do ok. 160 znaków; h1 może być pytaniem odwiedzającego.
- Adres kanoniczny, `hreflang` dla wersji językowych.
- `og:image` 1200×630 w stylu serwisu, generowany skryptem.
- JSON-LD właściwego typu (Article, FAQPage, Product, LocalBusiness, WebApplication).
- Hierarchia h1–h2, `alt`, linki wewnętrzne; `robots.txt`, `sitemap.xml`, `llms.txt` dla asystentów AI.
- Strony robocze i panele: `noindex`, poza mapą strony.
- Każda nowa rzecz zapisywana u odwiedzającego albo o nim (localStorage, ciasteczko, licznik, log, zewnętrzna usługa)
  zmienia politykę prywatności. Polityka opisuje to, co strona robi naprawdę.
- Osadzenia z zewnątrz (wideo, mapy) po kliknięciu albo jako link.
- Formularz z danymi osobowymi: opis w polityce i okres przechowywania.
- Ruch testowy oznaczaj, żeby nie liczył się w statystykach.

## Testy i weryfikacja wizualna

Gotowe znaczy: lint, testy jednostkowe, e2e na pulpicie i telefonie, obejrzane zrzuty. Sam zielony test nie wystarcza.

1. Lint i typy: liczy się kod wyjścia, nie przefiltrowany tekst. Commit w tym samym łańcuchu `&&`.
2. Testy jednostkowe.
3. E2E w prawdziwej przeglądarce: strony, motyw, axe, CSP, SEO, linki.
4. Zrzuty: komputer i telefon, jasny i ciemny, cała strona.
5. Porównanie z makietą i lista różnic w opisie PR.

Środowisko:
- Przeglądarka testowa w wersji, której oczekuje biblioteka testów (niezgodna = wszystko pada w milisekundy).
- Własny port, bez ponownego użycia działającego serwera (inaczej test sprawdza cudzą aplikację).
- Te same kroje systemowe lokalnie i w CI; krój w kontenerze musi mieć znaki języka strony.
- Czyste środowisko (kontener, świeże zależności); nowa wersja obok produkcji na porcie lokalnym, potem sprzątanie.

E2E:
- Klikaj po hydratacji: czekaj na element albo atrybut, który istnieje tylko po niej.
- W polach pisz znak po znaku, gdy liczy się reakcja na pisanie.
- Szukaj elementów po roli i nazwie dostępnej, nie po klasach.
- Zmiana kolorów albo tekstów zmienia oczekiwania testów: popraw w tym samym PR.

Zrzuty:
- Przed zrzutem całej strony przewiń ją (obrazki `lazy`), włącz ograniczenie ruchu.
- Strona ze stałym połączeniem (SSE, WebSocket): czekaj na `load`, nie na ciszę w sieci.
- Dokument dla osoby decydującej: każdy ekran w całości na jednej stronie.

Po wdrożeniu: czekaj pętlą na nową wersję, otwórz zmienione strony w przeglądarce testowej (zero błędów strony, zero
naruszeń CSP, treść niepusta), „nie działa” sprawdzaj w oknie prywatnym (CDN), potwierdź, że scalona wersja zawiera
wszystkie commity.

## Pułapki: objaw, przyczyna, zasada

| Objaw | Przyczyna | Zasada |
|---|---|---|
| 200, a ekran pusty | błąd hydratacji, np. powtórzony klucz listy | sprawdzaj `pageerror` i niepustą treść |
| Styl telefonu nie działa | `@media` przed regułą bazową | media na końcu stylów |
| Tekst przycisku u góry | `inline-block` z `min-height` | `inline-flex` z wyśrodkowaniem |
| Linie nagłówka nachodzą | interlinia 0,9–1,0 przy ciężkim kroju | co najmniej 1,1 |
| Nagłówek skacze między stronami | ukryty element zajmuje miejsce, zmienna szerokość przycisku | stały układ, porównanie kilku stron |
| Animacja od przewijania stoi | `overflow: hidden` na przodku | `overflow: clip` |
| Pisanie w polu laguje | filtr SVG na dużym rysunku | bez `filter` w dużych SVG |
| Pole zeruje się po załadowaniu | to samo `id` na różnych stronach | unikalne `id` w aplikacji |
| Po wdrożeniu stary wygląd | cache CDN albo przeglądarki | skrót w nazwie pliku, okno prywatne |
| Po zmianie stylu strona bez stylów | stary hash CSP | nowy hash razem ze zmianą, test CSP |
| Makieta inna niż strona w detalach | inna wersja kroju w makiecie | te same pliki krojów |
| Miniatury na zrzucie „zepsute” | `loading="lazy"`, strona nieprzewinięta | przewiń przed zrzutem |
| Wszystkie e2e padają naraz | wersja przeglądarki testowej albo cudzy serwer na porcie | zgodna wersja, własny port |
| Lokalnie zielono, w CI czerwono | inny krój zastępczy | te same kroje w obrazie testowym |
| axe zielony, tekst nieczytelny | tekst na rastrze albo zdjęciu | kontrast ręcznie |
| Efekt „zniknął” | stan nie pojawia się bez danych | obejrzyj stan w trybie demo |
| Dźwięk przy strzałkach | efekt pod zmianą radia | efekty po kliknięciu, Enter, spacji |
| Strzałka listy wyboru przy samej ramce | natywna strzałka `<select>` ignoruje padding (Safari) | własna strzałka z odstępem, zrzut z Safari/WebKit |
| Lint „przeszedł”, commit z błędem | patrzono na tekst, nie kod wyjścia | `lint && commit` |
| Wdrożone inaczej niż projekt | duży PR bez zrzutu obok makiety | małe PR, zrzut w każdym |

## Lista kontrolna przed PR

- [ ] Makieta albo zaakceptowany opis; zrzut obok makiety w opisie PR
- [ ] Wartości z tokenów; nowe tokeny z rolą i kontrastem w komentarzu
- [ ] Stany: pusty, ładowanie, błąd, wybrany, wyłączony
- [ ] Teksty mówią prawdę; dane przykładowe zmyślone
- [ ] 320, 390, 768, 1280 px bez przewijania w bok; nagłówek na 320 px
- [ ] Nic nie przesuwa strony po załadowaniu; jasny i ciemny motyw
- [ ] axe 0 na pulpicie i telefonie; kontrast 4,5:1 i 3:1; tła z grafiką ręcznie
- [ ] Fokus widoczny, klawiatura, „Przejdź do treści”, cele 44 px, ograniczenie ruchu
- [ ] Lint i typy 0, testy zielone, hydratacja bez `pageerror`
- [ ] CSP 0 naruszeń, hashe przeliczone; budżet wydajności; zasoby z własnego serwera
- [ ] Tytuł, opis, kanoniczny, hreflang, og:image, JSON-LD, mapa strony
- [ ] Polityka prywatności zmieniona, jeśli zmieniło się przetwarzanie danych
- [ ] Produkcja obejrzana w przeglądarce po wdrożeniu
- [ ] Nowa pułapka dopisana do instrukcji repozytorium jako zasada na przyszłość

---

Repozytorium: https://github.com/adahyto/skills (licencja MIT). Ten sam plik: https://doner.cloud/skille/ui-design-frontend/SKILL.md
Instalacja w Claude Code: zapisz ten plik jako `~/.claude/skills/ui-design-frontend/SKILL.md`.
