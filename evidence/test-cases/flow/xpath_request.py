# case: xpath-request
# expect: vulnerable CWE-643
# why: a request value is joined into an XPath query
from flask import Flask, request
from lxml import etree

app = Flask(__name__)
TREE = etree.parse("users.xml")


@app.route("/lookup")
def lookup():
    name = request.args["name"]
    hits = TREE.xpath("//user[@name='" + name + "']/email/text()")
    return {"emails": hits}
