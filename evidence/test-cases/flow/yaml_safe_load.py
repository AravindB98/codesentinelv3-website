# case: yaml-safe-load
# expect: safe CWE-502
# why: safe_load builds plain data only
import yaml
from flask import Flask, request

app = Flask(__name__)


@app.route("/import", methods=["POST"])
def import_config():
    data = yaml.safe_load(request.files["config"].read())
    return {"sections": list(data)}
