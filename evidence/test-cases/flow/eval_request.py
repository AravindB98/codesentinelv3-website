# case: eval-request
# expect: vulnerable CWE-94
# why: a form value is evaluated as Python
from flask import Flask, request

app = Flask(__name__)


@app.route("/calc", methods=["POST"])
def calc():
    return {"result": eval(request.form["expr"])}
