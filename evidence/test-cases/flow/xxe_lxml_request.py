# case: xxe-lxml-request
# expect: vulnerable CWE-611
# why: request XML is parsed with external entities switched on
from flask import Flask, request
from lxml import etree

app = Flask(__name__)


@app.route("/invoice", methods=["POST"])
def invoice():
    parser = etree.XMLParser(resolve_entities=True, no_network=False)
    root = etree.fromstring(request.get_data(), parser)
    return {"total": root.findtext("total")}
