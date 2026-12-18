# case: tls-verify-off
# expect: vulnerable CWE-295
# why: certificate checking is switched off
import requests


def fetch_rates():
    return requests.get("https://rates.internal/api", verify=False, timeout=5).json()
