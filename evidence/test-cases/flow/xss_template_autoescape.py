# case: xss-template-autoescape
# expect: safe CWE-79
# why: the value goes through a template file, where Flask escapes it
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/hello")
def hello():
    return render_template("hello.html", name=request.args.get("name", "world"))
