# case: ldap-filter-escaped
# expect: safe CWE-90
# why: the value is escaped for LDAP filters first
from flask import Flask, request
from ldap3 import Connection, Server
from ldap3.utils.conv import escape_filter_chars

app = Flask(__name__)


@app.route("/person")
def person():
    uid = escape_filter_chars(request.args["uid"])
    conn = Connection(Server("ldap://directory.internal"), auto_bind=True)
    conn.search("dc=example,dc=org", "(uid=" + uid + ")")
    return {"found": len(conn.entries)}
