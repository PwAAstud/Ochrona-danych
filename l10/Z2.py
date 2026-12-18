import multiprocessing
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives import padding

BLOCKSIZE = 65536

def decrypt_block(args):
    key, iv, block = args

    cipher = Cipher(
        algorithms.AES(key),
        modes.CBC(iv)
    )

    decryptor = cipher.decryptor()
    return decryptor.update(block) + decryptor.finalize()

def remove_padding(data):
    unpadder = padding.PKCS7(128).unpadder()
    return unpadder.update(data) + unpadder.finalize()


if __name__ == "__main__":
    key = bytes.fromhex('603deb1015ca71be2b73aef0857d77811f352c073b6108d72d9810a30914dff4')
    IV = bytes.fromhex('000102030405060708090a0b0c0d0e0f')

    with open("pliki-dla-studentow/cbc.bin", "rb") as f:
        cyphertest = f.read()
    cypherList = [IV] + [cyphertest[i:i+BLOCKSIZE] for i in range(0,len(cyphertest),BLOCKSIZE)]
    tasks = [(key, cypherList[i-1][-16:], cypherList[i]) for i in range(1,len(cypherList))]

    with multiprocessing.Pool(processes=4) as pool:
        encryptedList = pool.map(decrypt_block, tasks)
    encryptedPool = b''.join(encryptedList)

    encryptedOnes = decrypt_block((key, IV, cyphertest))
    assert encryptedPool == encryptedOnes
    print("równoległę i sekwencyje są takie same")

    encrypted = remove_padding(encryptedPool)

    print(f"długoś tekstu {len(encrypted)}")
    digest = hashes.Hash(hashes.SHA256())
    digest.update(encrypted)
    sha256_hash = digest.finalize().hex()
    print(f"hash: {sha256_hash}")
    # print(encrypted)
    print(encrypted.decode('utf-8', errors='replace').splitlines()[-1])
    