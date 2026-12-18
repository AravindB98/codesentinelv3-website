# case: xml-defused
# expect: safe CWE-611
# why: defusedxml refuses external entities
from defusedxml import ElementTree
from flask import Flask, request

app = Flask(__name__)


@app.route("/invoice", methods=["POST"])
def invoice():
    root = ElementTree.fromstring(request.get_data())
    return {"total": root.findtext("total")}
