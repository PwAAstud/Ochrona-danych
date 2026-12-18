import multiprocessing
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import hashes
import time
import statistics
import os

BLOCKSIZE = 65536

def encrypt_block(args):
    key, nonce, block = args

    cipher = Cipher(
        algorithms.AES(key),
        modes.CTR(nonce)
    )

    encryptor = cipher.encryptor()
    return encryptor.update(block) + encryptor.finalize()

def encrypt_sequential(arg):
    key, nonce, data = arg
    cipher = Cipher(
        algorithms.AES(key),
        modes.CTR(nonce + int(0).to_bytes(8, "big"))
    )

    encryptor = cipher.encryptor()
    return encryptor.update(data) + encryptor.finalize()

def encrypt_parallel(arg):
    key,nonce, dane, workPool = arg

    daneList = [dane[i:i+BLOCKSIZE] for i in range(0,len(dane),BLOCKSIZE)]
    tasks = [(key, nonce+(i*BLOCKSIZE//16).to_bytes(8), daneList[i]) for i in range(len(daneList))]

    with multiprocessing.Pool(processes=workPool) as pool:
        encryptedList = pool.map(encrypt_block, tasks)

    return b"".join(encryptedList)

def measure(function, arg):
    times = []

    for _ in range(3):
        start = time.perf_counter()

        result = function(arg)

        elapsed = time.perf_counter() - start
        times.append(elapsed)

    return statistics.median(times)

def p1():
    key = bytes.fromhex('603deb1015ca71be2b73aef0857d77811f352c073b6108d72d9810a30914dff4')
    Nonce = bytes.fromhex('f0f1f2f3f4f5f6f7')

    with open("pliki-dla-studentow/dane.bin", "rb") as f:
        dane = f.read()
    daneList = [dane[i:i+BLOCKSIZE] for i in range(0,len(dane),BLOCKSIZE)]
    tasks = [(key, Nonce+(i*BLOCKSIZE//16).to_bytes(8), daneList[i]) for i in range(len(daneList))]

    with multiprocessing.Pool(processes=4) as pool:
        encryptedList = pool.map(encrypt_block, tasks)
    encrypted = b''.join(encryptedList)

    digest = hashes.Hash(hashes.SHA256())
    digest.update(encrypted)
    sha256_hash = digest.finalize().hex()
    print(f"hash: {sha256_hash}")

    minBlock = [encrypted[i:i+16] for i in range(0,len(encrypted),16)]
    minBlockSet = set(minBlock)
    print(f"licza unikatowych 16b bloków: {len(minBlockSet)}")

if __name__ == "__main__":
    p1()

    print("")

    key = bytes.fromhex('603deb1015ca71be2b73aef0857d77811f352c073b6108d72d9810a30914dff4')
    nonce = bytes.fromhex('f0f1f2f3f4f5f6f7')
    dane = os.urandom(8388608)
    print(f"sekwencyje  : {measure(encrypt_sequential, (key, nonce, dane))}")
    print(f"równoległę 1: {measure(encrypt_parallel, (key, nonce, dane, 1))}")
    print(f"równoległe 4: {measure(encrypt_parallel, (key, nonce, dane, 4))}")