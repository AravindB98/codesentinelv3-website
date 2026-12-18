# case: ssrf-request-url
# expect: vulnerable CWE-918
# why: the server fetches whatever URL the request names
import requests
from flask import Flask, request

app = Flask(__name__)


@app.route("/preview")
def preview():
    page = requests.get(request.args["url"], timeout=5)
    return {"length": len(page.text)}
