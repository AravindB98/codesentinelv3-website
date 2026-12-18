# case: cookie-secure
# expect: safe CWE-614
# why: the cookie is marked secure and HTTP-only
from flask import Flask, make_response

app = Flask(__name__)


@app.route("/start")
def start():
    resp = make_response("started")
    resp.set_cookie("session", "abc123", secure=True, httponly=True, samesite="Lax")
    return resp
