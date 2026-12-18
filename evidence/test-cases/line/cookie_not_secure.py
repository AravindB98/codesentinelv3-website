# case: cookie-not-secure
# expect: vulnerable CWE-614
# why: the session cookie is set with secure switched off
from flask import Flask, make_response

app = Flask(__name__)


@app.route("/start")
def start():
    resp = make_response("started")
    resp.set_cookie("session", "abc123", secure=False, httponly=False)
    return resp
