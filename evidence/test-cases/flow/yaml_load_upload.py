# case: yaml-load-upload
# expect: vulnerable CWE-502
# why: an uploaded file is parsed with the full YAML loader, which can build any object
import yaml
from flask import Flask, request

app = Flask(__name__)


@app.route("/import", methods=["POST"])
def import_config():
    data = yaml.load(request.files["config"].read(), Loader=yaml.Loader)
    return {"sections": list(data)}
