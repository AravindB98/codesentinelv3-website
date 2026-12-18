# case: hash-sha256
# expect: safe CWE-328
# why: SHA-256 is not a broken hash
import hashlib


def fingerprint(document: bytes) -> str:
    return hashlib.sha256(document).hexdigest()
