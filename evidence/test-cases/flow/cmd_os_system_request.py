# case: cmd-os-system-request
# expect: vulnerable CWE-78
# why: a request value is joined into a shell command
import os
from flask import Flask, request

app = Flask(__name__)


@app.route("/ping")
def ping():
    host = request.args.get("host", "localhost")
    os.system("ping -c 1 " + host)
    return "sent"
