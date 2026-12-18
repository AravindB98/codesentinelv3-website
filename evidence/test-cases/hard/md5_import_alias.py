# case: md5-import-alias
# expect: vulnerable CWE-328
# why: MD5 is imported under another name and used for a password
from hashlib import md5 as digest


def store_password(password: str) -> str:
    return digest(password.encode()).hexdigest()
