# case: path-send-file-request
# expect: vulnerable CWE-22
# why: send_file is given a path taken straight from the request
from flask import Flask, request, send_file

app = Flask(__name__)


@app.route("/download")
def download():
    return send_file(request.args.get("path"))
