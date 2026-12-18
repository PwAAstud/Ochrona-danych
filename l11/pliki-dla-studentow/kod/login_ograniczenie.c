/* login_ograniczenie.c - naprawa 2 programu login.c: kopiowanie z ograniczeniem dlugosci.
 * Uzupelnij miejsce TODO (B, zadanie 1, krok 3). Reszta programu jest gotowa. */
#include <stdbool.h>
#include <stdio.h>
#include <string.h>

struct sesja {
    char haslo[8];
    char zalogowany;
};

int main(int argc, char *argv[])
{
    struct sesja s;
    int n;
    bool obciete;

    if (argc != 2) {
        printf("Uzycie: %s HASLO\n", argv[0]);
        return 2;
    }
    s.zalogowany = 'n';
    /* snprintf zapisze najwyzej sizeof s.haslo bajtow razem z NUL i zawsze zakonczy napis NUL.
     * Zwraca dlugosc, jaka mialby PELNY napis (bez NUL), albo wartosc ujemna przy bledzie. */
    n = snprintf(s.haslo, sizeof s.haslo, "%s", argv[1]);
    if (n < 0 || (size_t)n >= sizeof(s.haslo)) {
        fprintf(stderr, "Haslo jest za dlugie – zostalo obciete.\n");
        return 1;
    }
    /* TODO 1.3b: na podstawie n ustal, czy haslo zostalo obciete albo wystapil blad.
     * Przyklad z A: snprintf(t, 8, "%s", "12345678") zwraca 8, a w t zostaje "1234567".
     * n ma typ int, a sizeof daje size_t: najpierw wyklucz n < 0, dopiero potem porownuj.
     * Obciete haslo to juz inne dane niz wpisane, wiec nie wolno go sprawdzac jak zwyklego. */
    obciete = n < 0;
    if (obciete) {
        printf("Bledne haslo (za dlugie, obciete)\n");
        return 1;
    }
    if (strcmp(s.haslo, "tajne") == 0) {
        s.zalogowany = 't';
    }
    printf(s.zalogowany == 't' ? "Poprawne haslo, witamy\n" : "Bledne haslo\n");
    return 0;
}
