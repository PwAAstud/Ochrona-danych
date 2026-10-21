# C1
Dla trybu ECB blocki które zawierają te samą informacje będą takie same po zaszywrowanu. Dzieje się to poniwasz ECB bierze pod uwage tylko kluch i obecny block a kluch jest stały pomiędzy blokami. Gdzie CBC bierze równiesz blok poprzedni co sprawnia że powtarzające się block nie powtarzają się po zaszyfrowanu
Oba tryby ECB i CBC odszywrowały poprawnie wiadomość.

Bloki zaszywrowanie:
- ECB
    b'\xa5\xba+b\x80\xd43\xbc\xcf\xe6\xa0F\x1c\xb8\x8cN'
    b'\xa5\xba+b\x80\xd43\xbc\xcf\xe6\xa0F\x1c\xb8\x8cN'
    b'\xa5\xba+b\x80\xd43\xbc\xcf\xe6\xa0F\x1c\xb8\x8cN'
    b'\xa5\xba+b\x80\xd43\xbc\xcf\xe6\xa0F\x1c\xb8\x8cN'
- CBC
    b'\xc4%xJ<\x9c\xaa\xd1{m\xa3\xc1\t\xac\xd07'
    b'\x13Zof^O\xfb\xe4\xf0\xfdr^)@\xd9\xbe'
    b'\xb4\xe3\xf2 K\xdaK\xd7\xcc\xe5p\xf1V\xbf@\xe7'
    b'\x0e1\xa2\x1e\x8e\xf1\xb0\xf2\xcb\xd6\x98e+\xc1\xdf4'

# C2

# C3
pięciu kandydatów z H do 4 miejsc po przecinku, odzyskany znak klucza i pierwszy wiersz tekstu.
Dodaj jedno zdanie: dlaczego jest tylko 36 kluczy i czemu ranking może zawieść dla danych
skompresowanych

kandydat           : H
b'mmmmmmmmmmmmmmmm': 4.4536
b'bbbbbbbbbbbbbbbb': 7.9472
b'xxxxxxxxxxxxxxxx': 7.949
b'oooooooooooooooo': 7.9493
b'2222222222222222': 7.9502

Znak klucza który doszyfrował wiadomość jest 'm'. Poniwasz klucz składa się z tych samych liter a ich 
licha jest ograniczona w efecie potencjalnych kluczy jest jedyni 36. 
Pruba odszyfrowania danych skompresowanych za pomocą metody entropy nie przyniesie pozytywnych rezultatów
z tego powodu że skompresowanie dane z definicji posidaję entropie możliwe bliską 8

Pierwsza odszyfrowana linijka
Record 000. The archive contains laboratory notes about symmetric encryption and careful handling of binary files.
