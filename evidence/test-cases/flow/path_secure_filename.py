# case: path-secure-filename
# expect: safe CWE-22
# why: the name is reduced to a bare file name before it is joined to the folder
import os
from flask import Flask, request
from werkzeug.utils import secure_filename

app = Flask(__name__)
BASE = "/srv/reports"


@app.route("/report")
def report():
    name = secure_filename(request.args["name"])
    with open(os.path.join(BASE, name)) as fh:
        return fh.read()
