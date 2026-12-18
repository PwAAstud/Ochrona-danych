# Laboratorium 11 - Bezpieczeństwo programów w języku C

**3 zadania po 1 pkt. 90 minut (2 × 45).** Plan: 10 minut wprowadzenia, 25 + 20 + 20 minut na zadania, 15 minut na raport; raport oddajesz do piątku 18 grudnia. Na początku zajęć uruchom przygotowany kontener z GCC 14 i sanityzerami według `START.md`. Analizujesz trzy celowo błędne programy z katalogu `kod/` i naprawiasz je w przygotowanych szkieletach. W miejscach oznaczonych `TODO` komentarze podpowiadają, co sprawdzić. Poprawki piszesz samodzielnie.

Dozwolone: ISOD, dokumentacja, własne notatki i własny wcześniej napisany kod. Podczas zajęć wyłącz czaty i podpowiedzi LLM. Przy odbiorze wyjaśniasz wyniki i poprawki.

## Uruchomienie i tryby kompilacji

Wszystkie polecenia wykonuj w katalogu `pliki-dla-studentow`. Powłokę w kontenerze otworzysz poleceniem `docker compose run --rm c bash`; katalogiem roboczym jest `/praca`, czyli `kod/` na Twoim komputerze. Na Linuksie możesz zamiast kontenera użyć własnego GCC 12 lub nowszego. Używane są cztery tryby kompilacji:

- zwykły: `gcc -O0 -o login login.c`;
- FORTIFY: `gcc -O2 -D_FORTIFY_SOURCE=3 -o login_fortify login.c`;
- sanityzery: `gcc -g -O1 -fsanitize=address,undefined -fno-omit-frame-pointer -o login_asan login.c`;
- ostrzeżenia: `-Wall -Wextra -Wconversion -Wformat=2 -Wformat-signedness` dodane do polecenia kompilacji.

Skrypt `sh testy.sh 1` (także `2`, `3` i `koniec`) kompiluje programy zadania w tych trybach i uruchamia wejścia z B. Dla każdego wejścia wypisuje polecenie kompilacji, kod wyjścia i wyjście programu albo rodzaj błędu zgłoszonego przez FORTIFY lub sanityzery. Pliki wykonywalne zapisuje w `bin/`; pełny komunikat zobaczysz, uruchamiając program ręcznie, np. `./bin/raport_asan kwartalny`. Skrypt nie interpretuje wyników. W typowej powłoce Linuksa kod 139 oznacza zakończenie sygnałem SIGSEGV, a 134 sygnałem SIGABRT. Błędne programy mają niezdefiniowane zachowanie: zapisuj rzeczywisty wynik, nie oczekuj konkretnego komunikatu ani kodu. Rozmieszczenie pól struktury nie czyni zapisu poza tablicę dozwolonym.

## Pomoc i zapis wyników

Pomoc podczas zajęć: `pliki-dla-studentow/PRZEWODNIK.md`. Raport ma jedną stronę: zwięzłe wyniki i wnioski. Długie polecenia, ładunki i logi możesz zapisać w `dowody.md` w repozytorium, wskazując sekcje w raporcie. Skracaj tokeny; nie zapisuj haseł ani kluczy prywatnych. Część dodatkowa nie jest wymagana na pełne 3 pkt.

## Zadanie 1 - Bufor i terminator NUL (25 min, 1 pkt)

Program `login.c` przechowuje hasło i znacznik zalogowania obok siebie w jednej strukturze.

1. Uruchom `sh testy.sh 1`. Dla trybu zwykłego zapisz komunikat i kod wyjścia dla wejść: brak argumentu, `tajne`, `abcdefg` (7 znaków), `abcdefgh` (8), `abcdefght` (9) i 32 litery `A`. Dla każdego wejścia wyjaśnij, ile bajtów zapisuje `strcpy` i które z nich trafiają poza tablicę `haslo`.
2. Porównaj wyniki w trybach FORTIFY i sanityzery. Zapisz, który tryb wykrywa które przepełnienie. Sprawdź, czy AddressSanitizer zgłasza wejście 8-znakowe. Jeśli nie, wyjaśnij ograniczenie wykrywania zapisów pomiędzy polami tego samego obiektu.
3. Uzupełnij dwie naprawy w osobnych plikach. `login_odrzucenie.c` (TODO 1.3a) odrzuca hasło, które nie mieści się w buforze razem z NUL. `login_ograniczenie.c` (TODO 1.3b) kopiuje z ograniczeniem długości przez `snprintf`, które zawsze kończy napis znakiem NUL, i wykrywa obcięcie. Kontrola liczby argumentów jest w obu szkieletach gotowa. Hasło dłuższe niż bufor, także `tajneXYZ`, nie może zostać uznane za poprawne.
4. Uruchom ponownie `sh testy.sh 1`. Obie wersje są kompilowane z ostrzeżeniami i sanityzerami i uruchamiane z wejściami z kroku 1 oraz `tajneXYZ`.

**W raporcie:** tabela wejść z wynikami w trzech trybach przed naprawą, wyniki obu napraw oraz jedno zdanie: która naprawa jest bezpieczniejsza i dlaczego obcięcie danych może zmienić ich znaczenie.

## Zadanie 2 - Typy i konwersje (20 min, 1 pkt)

Program `pin.c` sprawdza czterocyfrowy PIN i blokuje wejścia zaczynające się od minusa.

1. Uruchom `sh testy.sh 2`. Zapisz ostrzeżenie kompilatora dla `pin.c` i wyjaśnij, czego dotyczy. Skrypt pokazuje też, czy pojawia się ono bez `-Wformat-signedness`.
2. Zapisz wyniki wersji zwykłej dla wejść: `1234`, `1235`, `4294967295`, ` -1` (ze spacją na początku), `1234abc`, `abc` i `99999999999999999999`. Wyjaśnij przyczynę obserwowanego wyniku i wskaż, które przypadki mają niezdefiniowane zachowanie (niezgodny typ wskaźnika w `sscanf`, przekroczenie zakresu lub odczyt niezainicjowanej wartości). Nie przedstawiaj ich jako przenośnych reguł konwersji. Wskaż, dlaczego blokada minusa nie działa.
3. Uzupełnij `pin_poprawiony.c`. Zapisz w komentarzu jawne reguły wejścia, np. od 1 do 4 cyfr dziesiętnych, bez znaku i białych znaków (TODO 2.3a). Sprawdź długość i dozwolone znaki (TODO 2.3b). Parsuj przez `strtol` ze sprawdzeniem `errno`, wskaźnika końca i zakresu (TODO 2.3c). Osobna zmienna logiczna z wynikiem weryfikacji oraz osobny komunikat i kod wyjścia dla błędnego formatu są w szkielecie gotowe.
4. Uruchom ponownie `sh testy.sh 2`. Wersja poprawiona dostaje 7 wejść z kroku 2 oraz pusty napis i ` 1234` i kompiluje się bez ostrzeżeń.

**W raporcie:** treść ostrzeżenia, tabela wejść z wynikami przed naprawą i po niej, reguły wejścia oraz jedno zdanie: dlaczego oznaczenie sukcesu wartością -1 w zmiennej `pin` było błędem projektowym.

## Zadanie 3 - Sanityzery i ostrzeżenia (20 min, 1 pkt)

Program `raport.c` tworzy na stercie napis z nagłówkiem raportu. Poprawki wprowadzasz w `raport_poprawiony.c`, kopii `raport.c` o tych samych numerach wierszy. Miejsc do poprawy celowo nie oznaczono.

1. Uruchom `sh testy.sh 3`. Zapisz wynik `raport.c` w trybie zwykłym dla argumentu `kwartalny` i oceń, czy wygląda poprawnie.
2. Uruchom `./bin/raport_asan kwartalny`. Z raportu AddressSanitizer odczytaj rodzaj błędu, wiersz z błędnym dostępem i wiersz przydziału pamięci. Popraw przyczynę w `raport_poprawiony.c` i uruchom ponownie `sh testy.sh 3` oraz `./bin/raport_poprawiony_asan kwartalny`. Powtarzaj, aż sanityzery nie zgłoszą żadnego błędu.
3. Usuń przyczynę każdego ostrzeżenia wypisanego przez `sh testy.sh 3`; nie wyłączaj ostrzeżeń i nie dodawaj rzutowań ukrywających problem.
4. Uruchom `sh testy.sh koniec`. Cztery poprawione programy są kompilowane z ostrzeżeniami, `-Werror` i sanityzerami i uruchamiane ze wszystkimi wejściami z zadań 1-3.

**W raporcie:** rodzaj i wiersz każdego zgłoszenia sanityzera, lista ostrzeżeń z przyczynami, wynik końcowych testów oraz jedno zdanie: czy brak zgłoszeń sanityzera dowodzi, że program nie ma błędów pamięci.

## Dodatkowo - dla chętnych, poza zakresem 90 minut

Te ćwiczenia nie są wymagane do uzyskania pełnych 3 pkt ani do raportu.

- Rozbuduj `testy.sh` o porównanie wyjść i kodów wyjścia z oczekiwanymi, tak aby działał jak test regresji.
- Przeanalizuj program `atm.c` z ISOD: co się stanie dla kwoty większej niż saldo? Zaproponuj typy i kontrolę zakresu.
- Zapisz trzecią wersję `login.c`, która porównuje argument bez kopiowania go do bufora. Porównaj ją z dwiema naprawami.

## Oddanie - jeden plik PDF do piątku 18 grudnia

Oddaj **jeden plik PDF z raportem** (PDF z tekstem, nie skan). **Nazwa pliku jest dowolna. Termin oddania: piątek 18 grudnia**, w miejscu wskazanym przez prowadzącego. Raport do jednej strony zawiera imię i nazwisko, numer indeksu, wybrany wariant, link do repozytorium GitHub, identyfikator commitu oraz wyniki i krótkie odpowiedzi z trzech zadań. Uzupełniaj go podczas pracy; oddaj również ukończone części.

W repozytorium umieść poprawione programy `login_odrzucenie.c`, `login_ograniczenie.c`, `pin_poprawiony.c` i `raport_poprawiony.c` oraz README z poleceniami kompilacji. Nie dodawaj plików wykonywalnych. Repozytorium musi być dostępne dla prowadzącego. Nie oddawaj ZIP-a, osobnych załączników z kodem ani samych zrzutów ekranu.

## Punktacja

Za każde zadanie: **0,50 pkt** za samodzielne poprawki w repozytorium, które kompilują się bez ostrzeżeń i przechodzą testy z sanityzerami (`sh testy.sh koniec`), **0,25 pkt** za wymagane wyniki w raporcie i **0,25 pkt** za poprawne wyjaśnienie. Łącznie **3 pkt**. Instalacja środowiska nie jest osobnym zadaniem punktowanym.
