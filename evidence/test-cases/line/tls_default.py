# case: tls-default
# expect: safe CWE-295
# why: certificate checking is left on
import requests


def fetch_rates():
    return requests.get("https://rates.internal/api", timeout=5).json()
