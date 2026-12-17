---
name: seo-i-asystenci-ai
description: SEO techniczne i widoczność strony w wyszukiwarkach oraz asystentach AI (ChatGPT, Claude, Perplexity), robione przy każdej zmianie, a nie osobnym projektem. Zawiera listę kontrolną strony (tytuł, opis, kanoniczny, hreflang, og:image, JSON-LD), llms.txt, robots.txt z polityką dla robotów AI, mapę strony, IndexNow, pracę z Search Console (limit próśb, mapa z lastmod), opisy stron z danymi „na dziś”, uczciwy pomiar (ludzie a roboty) i pułapki. Użyj, gdy użytkownik dodaje albo zmienia stronę publiczną, pyta o SEO, indeksowanie, „dlaczego nie ma mnie w Google”, widoczność w ChatGPT lub innych asystentach, robots.txt, sitemap, llms.txt, meta opisy, dane strukturalne albo o to, skąd przychodzi ruch. Także bez słowa „SEO” (np. „nikt nie wchodzi na stronę”, „zgłoś to do Google”).
---

# SEO i widoczność w asystentach AI

SEO nie jest osobnym etapem. Każda zmiana strony publicznej niesie swoje SEO w tym samym PR: tytuł, opis, dane
strukturalne, mapa, zgłoszenie. Ten skill mówi, co zrobić, w jakiej kolejności i jak nie oszukiwać się w pomiarze.

Fakty projektu (frazy, języki, polityka wobec robotów AI) mają pierwszeństwo i żyją w jego repozytorium.

## Zanim zaczniesz

1. **Ustal miarę.** Celem są odsłony ludzi i kliknięcia z wyszukiwarek, nie „zapytania” z panelu CDN. Zapisz stan
   wyjściowy z datą, zanim cokolwiek zmienisz.
2. **Sprawdź, co już jest**: `robots.txt`, `sitemap.xml`, `llms.txt`, nagłówki `X-Robots-Tag`, stan w Search Console.
   Nie pytaj użytkownika o to, co da się pobrać.
3. **Jedna strona, jedno pytanie.** Każda strona odpowiada na jedno zapytanie, które ktoś naprawdę wpisuje. Strona
   bez takiego zapytania nie potrzebuje SEO, tylko `noindex` albo usunięcia.

## Lista kontrolna każdej strony publicznej

- **Tytuł** pod frazę, do ok. 60 znaków, fraza na początku, nazwa serwisu na końcu. Każda strona ma inny.
- **Opis** do ok. 160 znaków: co odwiedzający tu dostanie, konkretnie. Bez wartości, które jutro będą nieprawdą.
- **h1** jeden, zgodny z tytułem; może być pytaniem odwiedzającego. Potem h2 bez przeskakiwania poziomów.
- **Adres kanoniczny** bezwzględny, zawsze ten sam dla tej samej treści (ze slashem albo bez, nigdy oba).
- **hreflang** dla każdej wersji językowej plus `x-default`; wersje wskazują na siebie nawzajem.
- **og:title, og:description, og:image** 1200×630 w stylu serwisu, generowany skryptem w repozytorium; `twitter:card`.
- **JSON-LD** właściwego typu (Article, FAQPage, Product, LocalBusiness, WebApplication, BreadcrumbList,
  CollectionPage). Tylko to, co widać na stronie: dane strukturalne o treści, której nie ma, szkodzą.
- **alt** dla obrazków z treścią, **linki wewnętrzne** do i ze stron powiązanych (strona bez linku do niej nie istnieje).
- **Treść w HTML z serwera.** To, co pojawia się dopiero po skrypcie, wyszukiwarka zobaczy późno albo wcale,
  a większość robotów AI nie zobaczy nigdy.
- **Wpis w mapie strony** z prawdziwym `lastmod` i liczniki w testach SEO poprawione w tym samym PR.

Strony robocze, panele, wyniki wyszukiwania wewnętrznego i szkice: `noindex` (meta albo `X-Robots-Tag`), poza mapą
strony, i bez zgłaszania gdziekolwiek.

## Pliki całego serwisu

### robots.txt

- Wskazuje mapę strony pełnym adresem (`Sitemap: https://…/sitemap.xml`).
- Nie blokuj w nim stron, które mają zniknąć z indeksu: zablokowanej strony robot nie pobierze, więc nie zobaczy
  `noindex`. Do usuwania z indeksu służy `noindex`, nie `Disallow`.
- CDN potrafi trzymać starą wersję godzinami. Po zmianie wyczyść jego pamięć dla tego adresu i sprawdź z zewnątrz.

### Roboty AI: zdecyduj świadomie

Są trzy różne rodzaje robotów AI i jedna reguła na wszystkie zwykle jest błędem:

| Rodzaj | Przykłady | Co daje wpuszczenie |
|---|---|---|
| asystent działający na prośbę człowieka | ChatGPT-User, Claude-User, Perplexity-User | odpowiedź z linkiem do Twojej strony w rozmowie |
| wyszukiwarka AI | OAI-SearchBot, PerplexityBot, Claude-SearchBot | obecność w wynikach i cytowaniach |
| zbieranie danych do treningu | GPTBot, ClaudeBot, CCBot, Google-Extended | nic bezpośrednio; treść trafia do modeli |

Dwie rozsądne polityki do wyboru dla każdego serwisu osobno:

- **Wszyscy wpuszczeni**: gdy zależy Ci na zasięgu, a treść i tak jest darmowa.
- **Trening zablokowany, asystenci i wyszukiwarki AI wpuszczeni**: gdy treść jest Twoim produktem.

Zapisz wybór w repozytorium. Uwaga na gotowe przełączniki CDN typu „blokuj roboty AI”: często blokują też asystentów
działających na prośbę człowieka, czyli wycinają Cię z odpowiedzi.

Jak sprawdzać: nie podszywaj się pod robota `curl`-em z własnym User-Agentem. CDN-y rozpoznają i blokują podszywanie,
więc wynik nic nie mówi. Stan pokazują panel CDN (ruch robotów AI) i własne logi.

### llms.txt

Plik Markdown pod `/llms.txt` dla asystentów AI: krótko, czym jest serwis i gdzie co znaleźć.

```markdown
# Nazwa serwisu

> Jedno–dwa zdania: co to jest, dla kogo, w jakim języku, czy płatne.

## Strony

- [Tytuł](https://adres/strona): co tam jest i na jakie pytanie odpowiada.

## Dane i API

- [Opis API](https://adres/docs): jakie zapytania, jakie limity.

## Kontakt i zasady

kontakt, polityka prywatności, licencja treści
```

- Pisz dla kogoś, kto wybiera, którą stronę otworzyć: przy każdym linku jedno zdanie o tym, na co odpowiada.
- Mów prawdę o ograniczeniach (język, zasięg danych, brak prognoz). Asystent powtórzy to użytkownikowi.
- Aktualizuj przy każdej zmianie nazwy, adresu albo tego, co serwis robi. Stary `llms.txt` jest gorszy niż brak.
- Sieć kilku serwisów: plik zbiorczy mówi, który serwis pasuje do jakiego pytania, a szczegóły zostawia ich plikom.
- Strona „dla AI” z opisem API albo serwera MCP przyciąga głównie automaty katalogów. Jej odsłon nie licz jako ludzi.

### sitemap.xml

- Tylko adresy kanoniczne, indeksowalne, zwracające 200. `lastmod` zmienia się tylko, gdy zmieniła się treść.
- Na odświeżenie wielu stron naraz lepsza jest mapa z prawdziwym `lastmod` niż ręczne prośby o indeksowanie.
- Test pilnuje liczby adresów: nowa strona, której nie ma w mapie, to częsty błąd.

## Zgłaszanie zmian

- **IndexNow** (Bing, Yandex, Seznam i inni; Google go nie używa): klucz jako plik w katalogu głównym, skrypt
  w repozytorium, uruchamiany po wdrożeniu, które zmieniło strony. Zgłaszaj tylko zmienione adresy.
- **Search Console**: usługa typu „Domena” (rekord TXT w DNS zostaje na stałe), mapa zgłoszona pełnym adresem.
- **Prośby o zindeksowanie w Search Console mają dzienny limit, ok. 10 na konto.** Używaj ich dla stron nowych
  i ważnych, w jednej porcji najwyżej 9–10 adresów. Przed kliknięciem sprawdź, czy w polu jest właściwy adres.
- **Bing Webmaster Tools**: import usług z Search Console wystarczy.
- Po wdrożeniu poczekaj, aż CDN poda nową wersję, i dopiero wtedy zgłaszaj.

## Strony z danymi „na dziś”

Strony, których treść zmienia się codziennie (pogoda, kursy, godziny, terminy), mają osobną pułapkę: wyszukiwarka
trzyma opis kilka dni i pokazuje wczorajszą wartość jako dzisiejszą.

- W `meta description`, `og:description` i tytule nie podawaj wartości dnia. Opisz, co strona pokazuje.
- Wartości dnia na stronie oznacz `data-nosnippet` (działa na `span`, `div`, `section`), w HTML z serwera.
- Strona sezonowa (zmiana czasu, święto, wydarzenie) powinna istnieć i być w indeksie na kilka tygodni przed datą.

## Treść

- Fakty ze sprawdzonych źródeł, z linkiem i datą sprawdzenia. Niesprawdzonych linków nie podawaj.
- Jedna strona na jedno pytanie, odpowiedź w pierwszym akapicie, szczegóły niżej. Tak czytają i ludzie, i modele.
- Długi poradnik: spis treści z kotwicami, h2 z `id`. Sekcje bywają cytowane osobno.
- Strony generowane z danych (miasta, daty, warianty) indeksuj tylko wtedy, gdy każda ma własną wartość. Tysiąc
  prawie identycznych stron obniża ocenę całego serwisu; słabsze oznacz `noindex, follow`.
- Bez kupowania linków i bez tekstów pisanych pod roboty.

## Pomiar bez oszukiwania się

- **Zapytania i „unikalni odwiedzający” z panelu CDN to głównie roboty.** Bywa, że z tysięcy adresów IP w ciągu dnia
  ślad człowieka (wejście z wyszukiwarki albo przejście między stronami) zostawia kilkadziesiąt.
- Miarą ludzi są kliknięcia z Search Console i odsłony z własnego licznika po odfiltrowaniu robotów.
- Oznaczaj własne testy (nagłówek albo parametr), żeby nie liczyły się jako odwiedziny.
- Dzień kilka razy wyższy od mediany oznacz jako nietypowy i sprawdź w logu, zanim się ucieszysz. Zwykle to skaner.
- Po zmianie sposobu liczenia nie porównuj liczb sprzed zmiany. Zapisz datę zmiany przy danych.
- Stan indeksu sprawdzaj okresowo tym samym sposobem (raport Search Console albo URL Inspection API) i trzymaj
  wyniki z datą: spadek udziału stron w indeksie przy poprawnej technice zwykle oznacza ocenę jakości, nie błąd.
- Pomiar nie wymaga ciasteczek ani zewnętrznej analityki: wystarczą sumy dzienne bez danych o osobach.

## Pułapki: objaw, przyczyna, zasada

| Objaw | Przyczyna | Zasada |
|---|---|---|
| W wynikach wczorajsza godzina albo cena | wartość dnia w opisie strony | opis bez wartości dnia, `data-nosnippet` |
| Strona nie znika z indeksu | zablokowana w `robots.txt`, robot nie widzi `noindex` | `noindex` bez `Disallow` |
| Po zmianie `robots.txt` roboty dalej blokowane | CDN podaje starą wersję | wyczyść pamięć CDN, sprawdź z zewnątrz |
| Asystent AI „nie może otworzyć strony” | przełącznik CDN blokuje wszystkie roboty AI | osobne reguły dla asystentów i treningu |
| Test „robot zablokowany” przy poprawnych regułach | podszywanie się `curl`-em, CDN je odrzuca | patrz w panel i logi, nie w `curl` |
| Prośba o indeksowanie poszła na zły adres | pole w Search Console miało poprzedni adres | sprawdź adres przed kliknięciem |
| „Limit przekroczony” w Search Console | ponad ok. 10 próśb dziennie na konto | porcje po 9–10, reszta przez mapę |
| Ruch rośnie, kliknięć z Google brak | liczone roboty i automaty katalogów | mierz kliknięcia i odsłony ludzi |
| Nowa strona tygodniami poza indeksem | brak w mapie albo brak linków wewnętrznych | mapa, linki, test liczby adresów |
| Udział stron w indeksie spada | wiele podobnych stron generowanych z danych | `noindex` dla słabych wariantów |
| Karta linku bez obrazka | `og:image` względny albo w złym rozmiarze | adres bezwzględny, 1200×630 |
| Wersje językowe konkurują ze sobą | brak albo niesymetryczny `hreflang` | pary wskazujące na siebie, `x-default` |

## Po każdym wdrożeniu zmieniającym strony

- [ ] Tytuł, opis, h1, kanoniczny, hreflang, og, JSON-LD na zmienionych stronach (z produkcji, nie z kodu)
- [ ] Strona czytelna z samego HTML z serwera
- [ ] Mapa strony zawiera nowe adresy, `lastmod` się zgadza
- [ ] `llms.txt` aktualny
- [ ] IndexNow dla zmienionych adresów, odpowiedź 200 albo 202
- [ ] Ważne nowe strony: prośba w Search Console (w limicie)
- [ ] Data i stan wyjściowy zapisane, żeby było z czym porównać za 2–4 tygodnie

---

Repozytorium: https://github.com/adahyto/skills (licencja MIT). Ten sam plik: https://doner.cloud/skille/seo-i-asystenci-ai/SKILL.md
Instalacja w Claude Code: zapisz ten plik jako `~/.claude/skills/seo-i-asystenci-ai/SKILL.md`.
