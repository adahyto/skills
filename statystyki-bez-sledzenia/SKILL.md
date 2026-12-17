---
name: statystyki-bez-sledzenia
description: Pomiar odwiedzin strony bez ciasteczek, bez adresów IP i bez zewnętrznej analityki, tak żeby polityka prywatności mówiła prawdę, a baner zgody nie był potrzebny. Zawiera projekt licznika (sumy dzienne, klucze, rodzaj źródła zamiast adresu), log serwera bez IP (Apache, nginx), oznaczanie własnych testów, odróżnianie ludzi od robotów, okres przechowywania, zdania do polityki prywatności, przegląd wszystkiego, co strona przetwarza, i postępowanie, gdy wyjdzie, że coś zapisywało więcej, niż obiecano. Użyj, gdy użytkownik chce statystyk, licznika odsłon, „ile osób wchodzi”, analityki bez Google Analytics, pozbyć się banera cookies, sprawdzić zgodność polityki prywatności z tym, co robi serwer, albo dodaje cokolwiek, co zapisuje dane o odwiedzających (log, localStorage, formularz, zewnętrzna usługa).
---

# Statystyki bez śledzenia

Do decyzji o stronie wystarczą sumy: ile razy otwarto którą stronę, skąd mniej więcej przyszli ludzie, co kliknięto.
Nie trzeba wiedzieć, kto. Ten skill pokazuje, jak liczyć bez danych o osobach i jak utrzymać zgodność między
polityką prywatności a tym, co serwer robi naprawdę.

To nie jest porada prawna. Skill pomaga nie zbierać danych, których nie potrzebujesz, i opisać uczciwie resztę;
ocenę prawną konkretnego przypadku robi administrator danych albo prawnik.

## Zasada: polityka prywatności = rzeczywistość

- Każda zmiana przetwarzania (nowy licznik, pole w logu, klucz w localStorage, formularz, zewnętrzna usługa, nowy
  parametr API, który ląduje w logach) zmienia politykę prywatności **w tym samym PR**.
- Polityka opisuje to, co strona robi, zdanie po zdaniu sprawdzalne w kodzie i konfiguracji. Bez wzorów z internetu.
- Najtańsza zgodność to nie zbierać. Zanim coś zapiszesz, zapytaj, jaką decyzję ta liczba zmieni.

## Zanim dodasz pomiar: przegląd tego, co już jest

Najczęstszy błąd to nie nowy licznik, tylko stary log, o którym nikt nie pamięta. Sprawdź i zapisz w repozytorium:

1. **Logi serwera WWW**: każdy vhost i log globalny (w Apache `other_vhosts_access.log`, w nginx `access_log`
   w `http {}`). Domyślny format zapisuje adres IP każdego odwiedzającego, także stron, których polityka mówi „nie
   zapisujemy adresów”.
2. **Logi aplikacji i kontenerów**: czy wypisują adres, e-mail, treść zapytań, parametry z adresu.
3. **Strony diagnostyczne**: `/server-status`, `/nginx_status`, panele metryk, strony debugowania frameworka.
   Pokazują bieżące zapytania z adresami IP. Sprawdź z zewnątrz, że zwracają 403 albo 404.
4. **CDN i pośrednicy**: co logują i co wstrzykują (skrypty pomiarowe, ochrona przed botami).
5. **Przeglądarka**: ciasteczka, localStorage, sessionStorage, IndexedDB, service worker.
6. **Zewnętrzne zasoby**: czcionki, mapy, wideo, ikony, skrypty. Każdy przekazuje adres IP odwiedzającego dalej.
7. **Kopie zapasowe**: co z powyższego trafia do kopii i jak długo tam leży.

Kolejność reguł bywa zdradliwa: reguła dostępu dodana w jednym miejscu konfiguracji potrafi nadpisać ograniczenie
„tylko lokalnie” ustawione w innym. Sprawdzaj wynik zapytaniem z zewnątrz, nie czytaniem konfiguracji.

## Licznik w aplikacji: sumy dzienne

Projekt, który wystarcza małym i średnim serwisom:

- **Co zapisujesz**: dzień, klucz, liczba. Nic o tym, kto. Jeden plik JSON na miesiąc albo jedna tabela.
- **Klucze** z prefiksem rodzaju, z góry ustalone:
  - `view:<strona>`: odsłona (nazwa strony, nie pełny adres z parametrami),
  - `src:<rodzaj>`: skąd wejście, jako rodzaj (`search`, `ai`, `social`, `messenger`, `own`, `other`), nigdy adres,
  - `ev:<zdarzenie>`: kliknięcie albo akcja, na którą patrzysz (`ev:copy-link`, `ev:signup`),
  - `test:<klucz>`: to samo, gdy zapytanie było Twoim testem.
- **Liczenie w pamięci, zapis co minutę** i przy zamykaniu procesu. Licznik nigdy nie wstrzymuje odpowiedzi; błąd
  zapisu idzie do logu, nie do użytkownika.
- **Okres przechowywania w kodzie**: zadanie dzienne kasuje miesiące starsze niż ustalony okres (np. 13 miesięcy,
  żeby dało się porównać rok do roku). Okres w polityce i w kodzie to ta sama liczba.
- **Roboty odsiewasz przed liczeniem** po User-Agencie (niżej). User-Agenta nie zapisujesz.
- **Adres IP** bywa potrzebny chwilowo (limit zapytań, rozpoznanie własnych testów). Używasz go w pamięci i nie
  zapisujesz. Jeśli limit wymaga zapisu, trzymaj skrót z solą zmienianą codziennie i opisz to w polityce.

```ts
// szkic: sumy dzienne w pamięci, zapis okresowy
const months = new Map<string, Record<string, Record<string, number>>>();

export function count(key: string, isTest: boolean, now = new Date()) {
  const day = now.toISOString().slice(0, 10);
  const month = months.get(day.slice(0, 7)) ?? {};
  months.set(day.slice(0, 7), month);
  const counts = (month[day] ??= {});
  const k = isTest ? `test:${key}` : key;
  counts[k] = (counts[k] ?? 0) + 1;
}
```

### Źródło wejścia jako rodzaj

Z nagłówka `Referer` bierzesz tylko nazwę hosta, zamieniasz ją na rodzaj i zapominasz. Parametry `utm_*` traktuj tak
samo: zamień na rodzaj z krótkiej listy, nie zapisuj dowolnego tekstu z adresu (ktoś może tam wpisać cokolwiek,
także dane osobowe).

### Zdarzenia z przeglądarki

Jeśli musisz liczyć coś, co dzieje się tylko w przeglądarce: jedno zapytanie `POST` z nazwą zdarzenia z ustalonej
listy (`navigator.sendBeacon`), bez identyfikatora, bez ciasteczka. Serwer odrzuca nazwy spoza listy. To nadal
przetwarzanie do opisania w polityce.

## Log serwera bez adresu IP

Gdy strona jest statyczna albo nie chcesz ruszać aplikacji, wystarczy własny format logu: kiedy, która strona,
kod odpowiedzi, host strony odsyłającej, User-Agent (do odsiania robotów), znacznik testu.

Apache:

```apache
SetEnvIf Request_URI "\.[A-Za-z0-9]{1,8}$" is_file
SetEnvIf Referer "^https?://([^/:?#]+)" ref_host=$1
SetEnvIf X-Site-Test "^1" site_test=header
LogFormat "%t \"%m %U\" %>s \"%{ref_host}e\" \"%{User-Agent}i\" \"%{site_test}e\"" visits
CustomLog ${APACHE_LOG_DIR}/example_visits.log visits env=!is_file
```

nginx:

```nginx
map $http_referer $ref_host { default ""; "~^https?://(?<h>[^/:?#]+)" $h; }
log_format visits '$time_iso8601 "$request_method $uri" $status "$ref_host" "$http_user_agent" "$http_x_site_test"';
access_log /var/log/nginx/example_visits.log visits;
```

- `%U` i `$uri` to ścieżka bez parametrów. Parametry zapytania nie trafiają do logu.
- Pliki (czcionki, obrazki) pomijasz: mniej szumu i mniej danych.
- Rotacja kasuje logi po ustalonym czasie (np. 30 dni); ten okres jest w polityce.
- Wyłącz log domyślny i globalny, inaczej adresy i tak się zapisują obok.
- Log błędów zwykle zawiera adres IP klienta. Ogranicz poziom, skróć rotację i napisz o tym w polityce.
- User-Agent z samą godziną rzadko wskazuje osobę, ale to nadal dane o urządzeniu: krótka rotacja, sumowanie do
  liczb, bez łączenia z innymi źródłami.

## Własne testy nie są odwiedzinami

- Skrypty i testy wysyłają ustalony nagłówek (np. `X-Site-Test: 1`). Zapytania z adresu własnego serwera też
  liczą się jako test, tak samo znane narzędzia obciążeniowe w User-Agencie.
- Testy **oznaczasz, nie ukrywasz**: idą do `test:<klucz>`, więc widać, że pomiar działa, a liczby ludzi są czyste.
- Bez tego pierwszy tydzień po każdym wdrożeniu wygląda jak sukces.

## Ludzie a roboty

- Odsiewaj po User-Agencie: `bot`, `crawl`, `spider`, podglądy komunikatorów, `curl`, `python`, biblioteki HTTP,
  przeglądarki bez okna, monitory, pusty User-Agent.
- To nie wystarcza. Skanery udają przeglądarki. Dodatkowe sygnały, liczone przy sumowaniu, bez zapisywania osób:
  - seria wielu odsłon z identycznym User-Agentem w tej samej minucie (np. 6 i więcej),
  - ten sam rzadki User-Agent w tych samych minutach na wielu Twoich domenach,
  - odsłony stron bez pobrania czegokolwiek innego i bez strony odsyłającej, falami.
- Dzień co najmniej 3 razy wyższy od mediany pozostałych oznacz jako nietypowy i pokaż obie liczby: z nim i bez.
  Niczego po cichu nie odejmuj.
- Liczby z panelu CDN („zapytania”, „unikalni odwiedzający”) to głównie roboty. Nie podawaj ich jako ludzi.
- Strony dla programów (opis API, strona „dla AI”, dokumentacja serwera MCP) odwiedzają głównie automaty katalogów.
- Po zmianie filtra liczby sprzed zmiany są nieporównywalne. Zapisz datę zmiany przy danych i w raportach.
- Mów uczciwie, co mierzysz: „odsłony stron”, nie „ilu ludzi”. Osób nie da się policzyć bez śledzenia.

## Co napisać w polityce prywatności

Zdania konkretne i sprawdzalne. Wzór do dopasowania:

> Liczymy, ile razy dziennie otwarto każdą stronę i z jakiego rodzaju źródła przyszło wejście (wyszukiwarka,
> asystent AI, komunikator, inna strona). Zapisujemy tylko sumy dzienne. Nie zapisujemy adresu IP, nie używamy
> ciasteczek ani niczego w Twojej przeglądarce i nie korzystamy z zewnętrznej analityki. Sumy starsze niż 13 miesięcy
> usuwamy. Ruch przechodzi przez [dostawca CDN], który przetwarza adresy IP, żeby dostarczyć stronę i chronić ją
> przed atakami.

- Wymień każdego pośrednika, który widzi adres IP (hosting, CDN, poczta), i każdą rzecz w przeglądarce (np.
  „zapamiętujemy wybór motywu w localStorage”), nawet jeśli nie wymaga zgody.
- Formularz z danymi osobowymi: jakie dane, po co, jak długo, komu przekazywane, jak je usunąć.
- Data ostatniej zmiany na górze i test, który pilnuje, że stopka linkuje do aktualnej wersji.
- Baner zgody nie jest potrzebny tylko wtedy, gdy naprawdę nic nie zapisujesz u odwiedzającego poza tym, co
  niezbędne do działania strony. Jedno ciasteczko analityczne zmienia tę odpowiedź.

Dla serwisu z kontami albo treściami użytkowników prowadź w repozytorium prostą tabelę: jakie dane, po co, gdzie
leżą, jak długo, kto ma dostęp. Polityka jest jej wersją dla ludzi.

## Gdy wyjdzie, że coś zapisywało więcej

Zdarza się każdemu: zapomniany log globalny, publiczna strona diagnostyczna, logi kontenera z adresami.

1. **Zatrzymaj** źródło i sprawdź z zewnątrz, że jest zamknięte.
2. **Ustal zakres** z logów: od kiedy, jakie dane, kto odczytał (adresy, programy), ile razy.
3. **Usuń** dane zebrane wbrew polityce, także z kopii, jeśli to możliwe; zapisz, czego usunąć się nie dało.
4. **Zapisz wpis** w wewnętrznym rejestrze: co się stało, okres, jakie dane, kto miał dostęp, ocena ryzyka,
   działania, decyzja i jej data. Rejestr prowadzi się także wtedy, gdy zgłoszenie do urzędu nie jest wymagane.
5. **Decyzję o zgłoszeniu** podejmuje administrator danych (w UE termin na zgłoszenie do organu nadzorczego to
   72 godziny od stwierdzenia naruszenia, o ile nie jest mało prawdopodobne, że powoduje ryzyko dla osób).
6. **Dodaj sprawdzenie**, które złapie to następnym razem (test z zewnątrz, punkt przeglądu).

## Pułapki: objaw, przyczyna, zasada

| Objaw | Przyczyna | Zasada |
|---|---|---|
| Polityka mówi „bez IP”, a adresy są w logu | globalny albo domyślny log serwera | przegląd wszystkich logów, wyłącz globalny |
| Strona diagnostyczna dostępna publicznie | reguła dostępu nadpisana inną | sprawdzaj z zewnątrz po każdej zmianie reguł |
| Po wdrożeniu skok odwiedzin | własne testy liczone jako ludzie | nagłówek testu, klucze `test:` |
| Jednego dnia dziesięć razy więcej odsłon | skaner udający przeglądarkę | serie w minucie, oznacz dzień, pokaż obie liczby |
| „Tysiące odwiedzających” w panelu CDN, zero kliknięć | CDN liczy roboty | licz własne odsłony i kliknięcia z wyszukiwarek |
| Dane osobowe w statystykach | zapisywany dowolny tekst z adresu albo `utm` | tylko klucze z ustalonej listy |
| Liczby nie zgadzają się rok do roku | zmiana filtra bez zapisu daty | data zmiany przy danych |
| Baner zgody „na wszelki wypadek” | nikt nie sprawdził, co strona zapisuje | przegląd; bez zapisu baner jest zbędny |
| Zewnętrzna czcionka albo mapa | adres IP idzie do dostawcy | zasoby z własnego serwera, osadzenia po kliknięciu |
| Ostatnia minuta statystyk ginie przy wdrożeniu | brak zapisu przy zamykaniu | zapis w obsłudze zamknięcia procesu |

## Lista kontrolna

- [ ] Przegląd: logi serwera i aplikacji, strony diagnostyczne, CDN, przeglądarka, zasoby zewnętrzne, kopie
- [ ] Licznik albo log zapisuje tylko sumy lub wpisy bez adresu IP i bez identyfikatorów
- [ ] Klucze z ustalonej listy; źródło jako rodzaj
- [ ] Testy oznaczone i liczone osobno
- [ ] Roboty odsiane; nietypowe dni oznaczane, nie odejmowane po cichu
- [ ] Okres przechowywania ten sam w kodzie, rotacji logów i polityce
- [ ] Polityka zmieniona w tym samym PR, z datą
- [ ] Sprawdzenie z zewnątrz: strony diagnostyczne zamknięte, brak ciasteczek, brak zapytań do obcych domen
- [ ] Raporty mówią „odsłony”, nie „osoby”

---

Repozytorium: https://github.com/adahyto/skills (licencja MIT). Ten sam plik: https://doner.cloud/skille/statystyki-bez-sledzenia/SKILL.md
Instalacja w Claude Code: zapisz ten plik jako `~/.claude/skills/statystyki-bez-sledzenia/SKILL.md`.
