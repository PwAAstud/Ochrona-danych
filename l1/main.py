import sys
import string
import hashlib

passwd = hashlib.sha256(sys.argv[1].encode()).hexdigest()

chars = string.ascii_letters
trial = ''

for a in chars:
    for b in chars:
        for c in chars:
            trial = a + b + c
            crypted = hashlib.sha256(trial.encode()).hexdigest()

            if crypted == passwd:
                break
        if crypted == passwd:
            break
    if crypted == passwd:
        break

if crypted == passwd:
    print("Hasło złamane: " + trial)
else:
    print("Nie złamano hasła")