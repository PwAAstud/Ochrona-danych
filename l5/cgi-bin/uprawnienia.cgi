#!/usr/bin/python3

import os

print("Content-Type: text/plain; charset=utf-8")
print("")
print(":)")

print("UID:", os.geteuid())
print("GID:", os.getegid())
print()

for plik in ["/lab-data/ogolny.txt","/lab-data/poufny.txt"]:
    print(plik)

    try:
        with open(plik, "r", encoding="utf-8") as f:
            print(f.read())
    except Exception as e:
        print(e)

    print()