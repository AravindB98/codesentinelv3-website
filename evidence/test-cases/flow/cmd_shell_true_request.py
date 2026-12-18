# case: cmd-shell-true-request
# expect: vulnerable CWE-78
# why: a form value is placed in a command line run through the shell
import subprocess
from flask import Flask, request

app = Flask(__name__)


@app.route("/thumb", methods=["POST"])
def thumb():
    name = request.form["name"]
    subprocess.run(f"convert uploads/{name} -resize 200x200 thumbs/{name}", shell=True, check=False)
    return "ok"
