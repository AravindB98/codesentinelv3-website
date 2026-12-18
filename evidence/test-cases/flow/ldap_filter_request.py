# case: ldap-filter-request
# expect: vulnerable CWE-90
# why: a request value is joined into an LDAP search filter
from flask import Flask, request
from ldap3 import Connection, Server

app = Flask(__name__)


@app.route("/person")
def person():
    conn = Connection(Server("ldap://directory.internal"), auto_bind=True)
    conn.search("dc=example,dc=org", "(uid=" + request.args["uid"] + ")")
    return {"found": len(conn.entries)}
