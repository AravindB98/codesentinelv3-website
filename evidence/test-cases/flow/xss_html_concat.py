# case: xss-html-concat
# expect: vulnerable CWE-79
# why: a request value is returned inside HTML without escaping
from flask import Flask, request

app = Flask(__name__)


@app.route("/hello")
def hello():
    name = request.args.get("name", "world")
    return "<h1>Hello " + name + "</h1>"
