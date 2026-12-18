# case: commented-out-eval
# expect: safe CWE-94
# why: the dangerous call is in a comment and never runs (a weak spot this project already admits)
from flask import Flask, request

app = Flask(__name__)


@app.route("/calc", methods=["POST"])
def calc():
    # return {"result": eval(request.form["expr"])}
    return {"result": int(request.form["a"]) + int(request.form["b"])}
