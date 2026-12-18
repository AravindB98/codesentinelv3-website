# case: redirect-fixed
# expect: safe CWE-601
# why: the redirect target is a route of this application
from flask import Flask, redirect, url_for

app = Flask(__name__)


@app.route("/home")
def home():
    return "home"


@app.route("/login", methods=["POST"])
def login():
    return redirect(url_for("home"))
