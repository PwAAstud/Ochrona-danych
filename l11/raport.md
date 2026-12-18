# Z1

(brak argumentu)                     kod 139  Segmentation fault (core dumped)
"tajne"                              kod 0    Poprawne haslo, witamy
"abcdefg"                            kod 0    Bledne haslo
"abcdefgh"                           kod 0    Bledne haslo
"abcdefght"                          kod 0    Poprawne haslo, witamy
"AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"   kod 139  Segmentation fault (core dumped)

hasło | zapisane byty | poza tablice
-|-|-
(brak argumentu)                    | 0  | ''
"tajne"                             | 6  | ''
"abcdefg"                           | 8  | ''
"abcdefgh"                          | 9  | '\0'
"abcdefght"                         | 10 | 't\0'
"AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"  | 33 | 'AAAAAAAAAAAAAAAAAAAAAAAA\0'

$ gcc -O2 -D_FORTIFY_SOURCE=3 -o bin/login_fortify login.c
  (brak argumentu)                     kod 139  Segmentation fault (core dumped)
  "tajne"                              kod 0    Poprawne haslo, witamy
  "abcdefg"                            kod 0    Bledne haslo
  "abcdefgh"                           kod 134  buffer overflow detected
  "abcdefght"                          kod 134  buffer overflow detected
  "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"   kod 134  buffer overflow detected
$ gcc -g -O1 -fsanitize=address,undefined -fno-omit-frame-pointer -o bin/login_asan login.c
  (brak argumentu)                     kod 1    runtime error: null pointer passed as argument 2, which is declared to n
  "tajne"                              kod 0    Poprawne haslo, witamy
  "abcdefg"                            kod 0    Bledne haslo
  "abcdefgh"                           kod 0    Bledne haslo
  "abcdefght"                          kod 1    AddressSanitizer: stack-buffer-overflow
  "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"   kod 1    AddressSanitizer: stack-buffer-overflow

FORTIFY wykrywa kidy zapisujemy moza bufferm haslo.
gdzie sanityzery wykrywa jedynie czy zapisujemy poza zalokowaną pamięć z tego powodu nie wykrywa czy mażemy po mamięci tego samego obiektu

$ gcc -Wall -Wextra -Wconversion -Wformat=2 -Wformat-signedness -g -O1 -fsanitize=address,undefined -fno-omit-frame-pointer -o bin/login_odrzucenie_asan login_odrzucenie.c
  (brak argumentu)                     kod 2    Uzycie: ./bin/login_odrzucenie_asan HASLO
  "tajne"                              kod 0    Poprawne haslo, witamy
  "abcdefg"                            kod 0    Bledne haslo
  "abcdefgh"                           kod 1    Haslo za dlugie
  "abcdefght"                          kod 1    Haslo za dlugie
  "tajneXYZ"                           kod 1    Haslo za dlugie
  "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"   kod 1    Haslo za dlugie
$ gcc -Wall -Wextra -Wconversion -Wformat=2 -Wformat-signedness -g -O1 -fsanitize=address,undefined -fno-omit-frame-pointer -o bin/login_ograniczenie_asan login_ograniczenie.c
  (brak argumentu)                     kod 2    Uzycie: ./bin/login_ograniczenie_asan HASLO
  "tajne"                              kod 0    Poprawne haslo, witamy
  "abcdefg"                            kod 0    Bledne haslo
  "abcdefgh"                           kod 1    Haslo jest za dlugie – zostalo obciete.
  "abcdefght"                          kod 1    Haslo jest za dlugie – zostalo obciete.
  "tajneXYZ"                           kod 1    Haslo jest za dlugie – zostalo obciete.
  "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"   kod 1    Haslo jest za dlugie – zostalo obciete.
pliki-dla-studentow $ 

Która naprawa jest bezpieczniejsza i dlaczego obcięcie danych może zmienić ich znaczenie?
obcięcie hasła może sprawić że nawet podająć częściowo poprawne hasło może dalej być zakceptowane

# Z2

pin.c:18:23: warning: format '%u' expects argument of type 'unsigned int *', but argument 3 has type 'int *' [-Wformat=]
ostrzeżenie oznacza że scanf zapisuje odczytaną wartość do niepoprawnego typu
bez -Wformat-signedness ostrzeżenie by się nie pojawiło

  "1234"                               kod 0    PIN poprawny
  "1235"                               kod 0    PIN bledny
  "4294967295"                         kod 0    PIN poprawny | błąd związany z przekroczeniem zakresu
  " -1"                                kod 0    PIN poprawny | błąd związany z logiką sprawdzania poprawności
  "1234abc"                            kod 0    PIN poprawny | błąd związany z obcięciem abc
  "abc"                                kod 0    PIN bledny
  "99999999999999999999"               kod 0    PIN poprawny | błąd związany z przekroczeniem zakresu

Zadanie 2: naprawa z ostrzezeniami i sanityzerami
gcc -Wall -Wextra -Wconversion -Wformat=2 -Wformat-signedness -g -O1 -fsanitize=address,undefined -fno-omit-frame-pointer -o bin/pin_poprawiony_asan pin_poprawiony.c
"1234"                               kod 0    PIN poprawny
"1235"                               kod 1    PIN bledny
"4294967295"                         kod 3    Niepoprawny format PIN
" -1"                                kod 3    Niepoprawny format PIN
"1234abc"                            kod 3    Niepoprawny format PIN
"abc"                                kod 3    Niepoprawny format PIN
"99999999999999999999"               kod 3    Niepoprawny format PIN
""                                   kod 3    Niepoprawny format PIN
" 1234"                              kod 3    Niepoprawny format PIN

Dlaczego oznaczenie sukcesu wartością -1 w zmiennej `pin` było błędem projektowym?
Dlateog że sscanf był wstanie zapisać wartość -1 to pin co czyni ją niewskazaną do oznaczania stanu

# Z3

gcc -O0 -o bin/raport raport.c
"kwartalny"                          kod 0    Raport: kwartalny | Dlugosc tytulu: 5
podana długość nie jest poprawna "Raport: kwartalny" jest zdecydowanie dłusze niż 5

WRITE of size 10 at 0x503000000051 thread T0
    #0 0x70c7771b0b55 in strcat ../../../../src/libsanitizer/asan/asan_interceptors.cpp:515
    #1 0x5ff2d30472bd in naglowek /praca/raport.c:13
    #2 0x5ff2d30472bd in main /praca/raport.c:25

Czy brak zgłoszeń sanityzera dowodzi, że program nie ma błędów pamięci?
Nie, sanityzera nie sprawcza czy program wychodzi poza buffer jednej struktury