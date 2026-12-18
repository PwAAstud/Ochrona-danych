# Z1

równoległę i sekwencyje są takie same
hash: 393bf238029cfbf8f00589c51daf34d6b1e18fe00a06f93780113394dce39585
licza unikatowych 16b bloków: 32768

Dlaczego ECB można zrównoleglić i co ujawnia liczba różnych bloków?
ECB nie wymaga więdzy o poprzednim bloku dzięki czemu możemy zrównoleglić szyfrowanie i deszyfrowanie. Niestey numikatowa liczba bloków wynośi jedyni połówe potecjelnie możliczych jest to związane z tym że ECB dla tych samych danych zwraca ten sam krypotram

# Z2

równoległę i sekwencyje są takie same
długoś tekstu 1359846
hash: 829b2726e1c41c53e4c3a27448dc03382db39fd4a443c8a087f85b71807cfd76
Wiersz 16384: koniec pliku, słowo kontrolne RUBIN-2048.

Dlaczego szyfrowania CBC nie da się zrównoleglić, a deszyfrowanie tak?
CBC urzywa crupogramu poprzedniego bloku aby odszyfrować/zaszyfrować następy.
Z tego powodu szyfrowanie musi wykonuwać się sekwęcyje (nie znamy popredniego cruptogramu). A deszyfrowanie może być wykonywanie równolegle

# Z3

hash: 49a720d2ee1b6680e57d1ee4154b1412994e1e1be11793dc241447c0e698d327
licza unikatowych 16b bloków: 65536

sekwencyje  : 0.0051277000002301065
równoległę 1: 0.18892000000050757
równoległe 4: 0.19386180000037712

Kiedy równoległość się opłaca i co ją ograniczyło w Twoim pomiarze?
równoległóść się opłaca kiedy koszt wydzialania danych dal wszystkich wątków jest mniejszy nież koszt wykonania wszystkiego sekwęcyjnie