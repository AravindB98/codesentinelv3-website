# case: weak-cipher-des
# expect: vulnerable CWE-327
# why: DES is a broken cipher
from Crypto.Cipher import DES


def seal(key: bytes, block: bytes) -> bytes:
    return DES.new(key, DES.MODE_ECB).encrypt(block)
