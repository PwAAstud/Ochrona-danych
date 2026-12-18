/* pin_poprawiony.c - naprawa programu pin.c (B, zadanie 2, krok 3).
 * Uzupelnij miejsca TODO. Reszta programu jest gotowa.
 *
 * TODO 2.3a: zapisz ponizej jawne reguly wejscia, ktore sprawdza parsuj_pin:
 * ile cyfr, czy wolno znak + lub -, spacje i inne biale znaki, inne znaki, zakres wartosci.
 */
#include <errno.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define TAJNY_PIN 1234L

/* Zwraca true i zapisuje wartosc w *pin tylko dla wejscia zgodnego z regulami. */
static bool parsuj_pin(const char *tekst, long *pin)
{
    char *end;
    long wartosc;

    /* TODO 2.3b: dlugosc 1-4 i same cyfry 0-9 */
    size_t dlugosc = strlen(tekst);

    if (dlugosc < 1 || dlugosc > 4) return false;
    if (strspn(tekst, "0123456789") != dlugosc) return false;

    /* TODO 2.3c: konwersja i kontrola bledu */
    errno = 0;
    wartosc = strtol(tekst, &end, 10);

    if (errno == ERANGE) return false;
    if (*end != '\0') return false;
    if (wartosc < 0 || wartosc > 9999) return false;

    *pin = wartosc;
    return true;
}

int main(int argc, char *argv[])
{
    long pin;
    bool poprawny;

    if (argc != 2) {
        printf("Uzycie: %s PIN\n", argv[0]);
        return 2;
    }
    /* Bledny format to osobny wynik z osobnym kodem wyjscia: nie staje sie ani sukcesem, ani "PIN bledny". */
    if (!parsuj_pin(argv[1], &pin)) {
        printf("Niepoprawny format PIN\n");
        return 3;
    }
    /* Decyzja w osobnej zmiennej logicznej. W pin.c sukces oznaczala wartosc -1 w zmiennej z danymi. */
    poprawny = (pin == TAJNY_PIN);
    printf(poprawny ? "PIN poprawny\n" : "PIN bledny\n");
    return poprawny ? 0 : 1;
}
