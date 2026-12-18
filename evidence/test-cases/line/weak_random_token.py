# case: weak-random-token
# expect: vulnerable CWE-330
# why: a password-reset token is made with the predictable random module
import random
import string


def reset_token() -> str:
    return "".join(random.choice(string.ascii_letters) for _ in range(32))
