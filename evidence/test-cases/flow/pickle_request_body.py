# case: pickle-request-body
# expect: vulnerable CWE-502
# why: the request body is unpickled
import pickle
from flask import Flask, request

app = Flask(__name__)


@app.route("/restore", methods=["POST"])
def restore():
    state = pickle.loads(request.get_data())
    return {"keys": list(state)}
