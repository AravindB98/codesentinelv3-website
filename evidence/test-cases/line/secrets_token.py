# case: secrets-token
# expect: safe CWE-330
# why: the secrets module is made for tokens
import secrets


def reset_token() -> str:
    return secrets.token_urlsafe(32)
