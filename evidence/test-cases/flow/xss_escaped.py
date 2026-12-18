# case: xss-escaped
# expect: safe CWE-79
# why: the value is escaped for HTML before it is returned
from flask import Flask, request
from markupsafe import escape

app = Flask(__name__)


@app.route("/hello")
def hello():
    name = request.args.get("name", "world")
    return "<h1>Hello " + str(escape(name)) + "</h1>"
