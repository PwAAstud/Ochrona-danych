import os
import hashlib

def hashPliku(plik):
    with open(plik, "rb") as f:
        bytes = f.read()
        hash = hashlib.sha256(bytes).hexdigest()
    return hash

with open("SHA256SUMS.txt", "r") as f:
    lines = f.readlines()
    for l in lines:
        hash, f = l.split()

        if not os.path.isfile(f):
            print(f"{f}: BRAK")
            continue

        newHash = hashPliku(f)

        werdic = hash == newHash
        if(werdic): werdic = "ok"
        else: werdic = "BŁĄD"
        print(f"{f}: {werdic}")


hash1 = hashlib.sha256("Ala ma kota.".encode()).digest()
hash2 = hashlib.sha256("Ola ma kota.".encode()).digest()
# dif = (hash1 ^ hash2).bit_count()
dif = 0
for i in range(len(hash1)):
    dif += (hash1[i]^hash2[i]).bit_count()
print(f"\nbity zmienione {dif}, procent zmiany {dif/256}")