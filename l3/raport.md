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
## Texty i ich kryptogramy
b''
16: b'\x13\xf5\xe5o1\xf5^/e\x05T\x88\xd7\xaa\x16T'

b'0123456789ABCDEF'
32: b'\x12\x1e\xb4\x99\x89\x88 \x9apW)\x81\xc3\x7f\xe1\x11s:\x04\x9f\xd3\xc3\r0\\\xd3R\x81By{-'

b'Laboratorium 3: AES-CBC i klucz z has\xc5\x82a.\nZa\xc5\xbc\xc3\xb3\xc5\x82\xc4\x87 g\xc4\x99\xc5\x9bl\xc4\x85 ja\xc5\xba\xc5\x84. Plik musi wr\xc3\xb3ci\xc4\x87 bez zmiany cho\xc4\x87by jednego bajtu.\nS\xc3\xb3l i IV zapisujemy razem z kryptogramem. Has\xc5\x82o pozostaje poza plikiem.\nTo \xc4\x87wiczenie nie zapewnia integralno\xc5\x9bci danych.'
256: b'\n\xc5\xd6\x10\x0bG~\x897\xc0\xb2@\x14\xdbi\xac\xe0\x02\xe3}\x17H\xb4\x90\xe9\xa1\x98\\\xd0\xad\xf6\xb4NV\xac\xce\xdez\xc0\x89B\x9f\x00~(\x802\x0ex\x96\x052\x99%<\x01S\xf4d\x90\x85y\x85]\x15O[_\xe4\xa50X\x89ny\xf6O\xd1\x1e\xcb5\xd7_S\xf5\x96B3\xa5|v\xa5\xf1^1\xbc\xfc4\x081E\x9bhi\xfb+\xc0k\xfdb\x83\x94\xdc\x1e\x85\x84\xc8\xc2\x08|\x9c\x18\x10\x01\xf5\xc7Q+R+\xd3\xa8s\xd9o\xdcd\xd0S\xddo\xc0\xa3i\xe2>_\xff\xe8"\xc2\x8f\xe1m\x0c\\;%\xa0\x16=G\x04y\xaf\xbf\x89\xd4\x8c\xde\x8b\x06\xf0\xb2\xa3m\xd1\xfcq\n\x1a[\x97\x7f\xa0\xfeC\xfc\\\xf70\x0b\xf1\x8d\xfa\xea;1\x15{@\xeb\x83A{\xbaEWF&\xb6?\xd5\xc2p6\x1cK;\xa7P\x03<\xfbZ\xa0\x87\xa8\x04\xca\t!6\xa6\xd4\xa2\x80\xae#\x8c>k\xa7\x03\x12\xe3\x07\x86_/\xb9\xa3\xa7\xe3\\Q'

## zmina IV i soli
b'0123456789ABCDEF'
32: b'\x12\x1e\xb4\x99\x89\x88 \x9apW)\x81\xc3\x7f\xe1\x11s:\x04\x9f\xd3\xc3\r0\\\xd3R\x81By{-'

b'0123456789ABCDEF'
32: b'\xd1J\xfa\x88\x9b\xd3\xcc\xa9K\x1d\xd7#\xed$\xae"\xab\xbbK\x88\x1c9\x11+j~\'\xaaf\xa3\xdb\xd1'

Zmiana IV i soli drastychnie zmieniła otrzymany kryptogram.
IV i sul muszą być jawne z tego powodu że aby muc popwranie odszyfrować wiadomość musimy je znać.
Sul jest wykorzystywana przy tworzenu klucza gdzie IV jest stosowanie przy szyfrowanu.

CBC nie zapewni integralności z tego poworzu że jeśli ktoś odszyfruje naszą wiadomość, zmieni jej zawartość
i zaszyfruje ponowie nie będziemy wstanie określić czy wiadomość została zmieniona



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
