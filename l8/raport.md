# Z1

czas faktoryzacji 0.0517s
p=1048601, q=1398107, d=1396416556673

Odszyfrowany tekst
Klucz RSA o długości 41 bitów rozkładasz na czynniki w ułamku sekundy. Bezpieczne RSA ma co najmniej 2048 bitów. 

ta sama metoda aby z faktoryzować `n` zajeła by dużo dłurzej dla wartośći większych

# Z2

faktura: BŁĄD
protokol: OK
regulamin: BŁĄD
umowa: OK

podpis: OK
podpis: BŁĄD

Jeśli klucz publicznyy nie pochodzi z zaufanego źródła weryfikacja tym kluczem nie powie nam czy plki który sprawdzamy był podpisany poprawnym kluczem prywatnym

# Z3

paczka.bin: L=256 \
odpowiedz.bin: L=384

odszyfrowany wiersz `Gratulacje, paczka odszyfrowana poprawnie.`

Jeśli zmienimy byte
```python
PS C:\Users\Artur\Desktop\Ochrona-danych\l8> python Z3.py
L=256
Traceback (most recent call last):
  File "C:\Users\Artur\Desktop\Ochrona-danych\l8\Z3.py", line 37, in <module>
    plaintext = aesgcm.decrypt(nonce, ciphertext, None)
cryptography.exceptions.InvalidTag
```

Dane szyfrujemy AES poniwasz AES jest szybszą i lepszą metodą kodowania durzej liczby danych,
natomiasz klucz AES jest szyfrowany RSA poniwszas RSA gwarantuje większe bezpieczeństwo oraz pozwala na sworzenie pary kluczy (publiczny i prywatny) oraz RSA jest wolniejsze dla dużych plików 