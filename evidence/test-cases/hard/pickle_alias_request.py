# case: pickle-alias-request
# expect: vulnerable CWE-502
# why: pickle is imported under another name and fed the request body
import pickle as codec
from flask import Flask, request

app = Flask(__name__)


@app.route("/load", methods=["POST"])
def load():
    return {"type": type(codec.loads(request.data)).__name__}
