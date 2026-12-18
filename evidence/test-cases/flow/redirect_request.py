# case: redirect-request
# expect: vulnerable CWE-601
# why: the redirect target is taken from the request
from flask import Flask, redirect, request

app = Flask(__name__)


@app.route("/login", methods=["POST"])
def login():
    return redirect(request.args.get("next", "/"))
