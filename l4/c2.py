import hashlib
from Crypto.Random import get_random_bytes

def weryfikuj(login, hasło:str, data):
    dat = data[login]
    testHash = hashlib.pbkdf2_hmac('sha256',hasło.encode('utf-8'), dat[1], dat[0], dklen=32)

    return dat[2] == testHash

def dodaj(login, hasło:str, data):
    sul = get_random_bytes(16)
    testHash = hashlib.pbkdf2_hmac('sha256',hasło.encode('utf-8'), sul, 600000, dklen=32)
    data[login] = (600000, sul, testHash)

with open("hasla.txt", "r") as f:
    lines = f.readlines()
    data = {}
    for l in lines:
        login, iter, sul, hash = l.split(":")
        # data[login] = (int(iter), sul.encode('utf-8'), hash.encode('utf-8'))
        data[login] = (int(iter), bytes.fromhex(sul), bytes.fromhex(hash))
        

print(weryfikuj("anna", "Kasztan-2026", data))
print(weryfikuj("anna", "kasztan-2026", data))
print(weryfikuj("piotr", "Żółw na łące", data))
print(weryfikuj("marek", "Kasztan-2026", data))

print()
dodaj("test1", "aaa", data)
dodaj("test2", "aaa", data)
print("sól")
print(f"test1: {data["test1"][1].hex()}")
print(f"test2: {data["test2"][1].hex()}")
print("hash")
print(f"test1: {data["test1"][2].hex()}")
print(f"test2: {data["test2"][2].hex()}")
print(weryfikuj("test1", "aaa", data))
print(weryfikuj("test2", "aaa", data))