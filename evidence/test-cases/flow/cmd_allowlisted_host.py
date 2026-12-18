# case: cmd-allowlisted-host
# expect: safe CWE-78
# why: the request value is checked against a fixed list and passed as one argument without a shell
import subprocess
from flask import Flask, abort, request

app = Flask(__name__)
ALLOWED = {"db1.internal", "db2.internal"}


@app.route("/check")
def check():
    host = request.args.get("host", "")
    if host not in ALLOWED:
        abort(400)
    done = subprocess.run(["ping", "-c", "1", host], capture_output=True, text=True)
    return {"up": done.returncode == 0}
