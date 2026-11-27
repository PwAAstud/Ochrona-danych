import time

def invMod(a:int, m:int) -> int:
    lm = [m, 0]
    la = [a%m, 1]
    
    while la[0]:
        q = lm[0] // la[0]
        lm[0] %= la[0]
        lm[1] = (lm[1] - q*la[1])%m
        la, lm = lm, la
    
    assert lm[0] == 1
    return lm[1]

def powmod(a:int, b:int, m:int) -> int:
    v = 1
    while b:
        if b&1: v=(a*v)%m
        b //= 2
        a=(a*a)%m 
    return v

def factor(n:int) -> tuple[int, int]:
    for p in range(2, n):
        if n%p != 0: continue
        q = n//p
        return p,q

def intToBytes(a:int) -> bytes: return a.to_bytes((a.bit_length() + 7) // 8, byteorder='big')

def bytesToInt(a:bytes) -> int: return int.from_bytes(a, byteorder='big')

def isPrime(a:int) -> bool:
    for i in range(2,a):
        if i*i > a: break
        if a%i == 0: return False
    return True

n = 1466056398307
now = time.time()
p,q = factor(n)
print(f'czas faktoryzacji {time.time()-now:.4f}s')
assert isPrime(p)
assert isPrime(q)

e = 65537
phi = (p-1)*(q-1)
d = invMod(e, phi)

print(f"{p=}, {q=}, {d=}")

c = [1276399951879, 106940793212, 684046625666, 960092665163, 364786929191, 1264904338683, 166227478096, 35014330973, 1420987870609, 499336535119, 227818277782, 1130954112845, 190462688288, 63550420202, 369305189176, 623354059250, 1179166008663, 944014363107, 214643169131, 726491477478, 22133939293, 330565705661, 1400101629899, 755925812857, 713851579523, 1191852064143, 514596226329, 491636820274, 255288661822, 317915037793]
# .decode("utf-8")
print("\nOdszyfrowany tekst")
for s in c:
    s = powmod(s, d, n)
    print(intToBytes(s).decode("utf-8"), end="")

