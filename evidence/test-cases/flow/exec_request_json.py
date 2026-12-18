# case: exec-request-json
# expect: vulnerable CWE-94
# why: code from the request body is compiled and executed
from flask import Flask, request

app = Flask(__name__)


@app.route("/run", methods=["POST"])
def run():
    source = request.get_json()["code"]
    scope = {}
    exec(compile(source, "<job>", "exec"), scope)
    return {"names": sorted(scope)}
