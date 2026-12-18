# case: jwt-signature-off
# expect: vulnerable CWE-347
# why: the token is decoded with signature checking switched off (a weak spot this project already admits)
import jwt


def current_user(token: str) -> str:
    claims = jwt.decode(token, options={"verify_signature": False})
    return claims["sub"]
