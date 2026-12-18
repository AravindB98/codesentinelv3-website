# case: xpath-variable
# expect: safe CWE-643
# why: the value is passed as an XPath variable, the query text is constant
from flask import Flask, request
from lxml import etree

app = Flask(__name__)
TREE = etree.parse("users.xml")


@app.route("/lookup")
def lookup():
    hits = TREE.xpath("//user[@name=$n]/email/text()", n=request.args["name"])
    return {"emails": hits}
