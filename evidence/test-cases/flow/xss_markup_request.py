# case: xss-markup-request
# expect: vulnerable CWE-79
# why: Markup marks a string holding a request value as safe HTML
from flask import Flask, request
from markupsafe import Markup

app = Flask(__name__)


@app.route("/search")
def search():
    q = request.args.get("q", "")
    return Markup("<p>Results for <b>%s</b></p>" % q)
