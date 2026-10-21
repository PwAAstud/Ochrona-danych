from Crypto.Cipher import AES
from math import log2

def entropy(data:list[bytes]) -> float:
    count = [0 for i in range(256)]
    for d in data: count[d]+=1
    prob = [count[i]/len(data) for i in range(256)]
    ent = 0
    for p in prob:
        if(p==0): continue
        ent -= log2(p)*p
    return ent

with open("slaby_ecb.bin", "rb") as f:
    data = f.read()

option = []
for key in "abcdefghijklmnopqrstuvwxyz0123456789":
    # print(key*16)
    s = key*16
    s = s.encode() # "utf-8"
    # print(s)
    cipher = AES.new(s, AES.MODE_ECB)
    decode = cipher.decrypt(data[:4096])
    option.append((s, entropy(decode)))
    # print(decode[:10])

option.sort(key= lambda x:x[1])
print(option[:5])
for a, b in option[:5]:
    print(f"{a}: {b:.5}")

cipher = AES.new(option[0][0], AES.MODE_ECB)
decode = cipher.decrypt(data)

while decode[-1] == 0x0b:
    decode = decode[:-1]

print(decode)