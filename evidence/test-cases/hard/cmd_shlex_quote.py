# case: cmd-shlex-quote
# expect: safe CWE-78
# why: the request value is quoted for the shell before it is used
import shlex
import subprocess
from flask import Flask, request

app = Flask(__name__)


@app.route("/lookup")
def lookup():
    host = shlex.quote(request.args.get("host", "localhost"))
    out = subprocess.run("nslookup " + host, shell=True, capture_output=True, text=True)
    return {"output": out.stdout}
