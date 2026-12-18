import multiprocessing
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import hashes

BLOCKSIZE = 65536

def encrypt_block(args):
    key, block = args

    cipher = Cipher(
        algorithms.AES(key),
        modes.ECB()
    )

    encryptor = cipher.encryptor()
    return encryptor.update(block) + encryptor.finalize()

if __name__ == "__main__":
    key = bytes.fromhex('603deb1015ca71be2b73aef0857d77811f352c073b6108d72d9810a30914dff4')

    with open("pliki-dla-studentow/dane.bin", "rb") as f:
        dane = f.read()
    daneList = [dane[i:i+BLOCKSIZE] for i in range(0,len(dane),BLOCKSIZE)]
    tasks = [(key, i) for i in daneList]

    with multiprocessing.Pool(processes=4) as pool:
        encryptedList = pool.map(encrypt_block, tasks)
    encryptedPool = b''.join(encryptedList)

    encryptedOnes = encrypt_block((key, dane))

    assert encryptedPool == encryptedOnes
    print("równoległę i sekwencyje są takie same")

    digest = hashes.Hash(hashes.SHA256())
    digest.update(encryptedOnes)
    sha256_hash = digest.finalize().hex()
    print(f"hash: {sha256_hash}")

    minBlock = [encryptedOnes[i:i+16] for i in range(0,len(encryptedOnes),16)]
    minBlockSet = set(minBlock)
    print(f"licza unikatowych 16b bloków: {len(minBlockSet)}")