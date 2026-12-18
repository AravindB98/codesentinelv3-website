# case: path-open-request
# expect: vulnerable CWE-22
# why: a request value picks the file to open, so ../ walks out of the folder
import os
from flask import Flask, request

app = Flask(__name__)
BASE = "/srv/reports"


@app.route("/report")
def report():
    name = request.args["name"]
    with open(os.path.join(BASE, name)) as fh:
        return fh.read()
