from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

with open("key.bin", "rb") as f:
    key = f.read()

with open("txt.txt", "rb") as f:
    data = f.read()

# print(key)
print("ECB")
cipher = AES.new(key, AES.MODE_ECB)
ciphertext = cipher.encrypt(data)

for i in range(0, 64, 16):
    print(ciphertext[i:i+16])

cipher = AES.new(key, AES.MODE_ECB)
decode = cipher.decrypt(ciphertext)
print(decode)

print("CBC")
vi = get_random_bytes(16)
cipher = AES.new(key, AES.MODE_CBC, vi)
ciphertext = cipher.encrypt(data)

for i in range(0, 64, 16):
    print(ciphertext[i:i+16])

cipher = AES.new(key, AES.MODE_CBC, vi)
decode = cipher.decrypt(ciphertext)
print(decode)