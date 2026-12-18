# case: md5-not-for-security
# expect: safe CWE-328
# why: MD5 is declared as a non-security checksum for cache keys
import hashlib


def cache_key(chunk: bytes) -> str:
    return hashlib.md5(chunk, usedforsecurity=False).hexdigest()
