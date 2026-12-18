# case: weak-hash-md5-password
# expect: vulnerable CWE-328
# why: MD5 is used to store a password
import hashlib


def store_password(password: str) -> str:
    return hashlib.md5(password.encode()).hexdigest()
