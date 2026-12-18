# case: json-request-body
# expect: safe CWE-502
# why: json.loads builds plain data and cannot run code
import json
from flask import Flask, request

app = Flask(__name__)


@app.route("/restore", methods=["POST"])
def restore():
    state = json.loads(request.get_data())
    return {"keys": list(state)}
