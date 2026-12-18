# case: eval-literal-eval
# expect: safe CWE-94
# why: ast.literal_eval only reads literals and cannot run code
import ast
from flask import Flask, request

app = Flask(__name__)


@app.route("/calc", methods=["POST"])
def calc():
    return {"result": ast.literal_eval(request.form["expr"])}
