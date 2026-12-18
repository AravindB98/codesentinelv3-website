# case: sql-allowlisted-table
# expect: safe CWE-89
# why: the table name comes from a fixed dictionary, never from the request text itself
import sqlite3
from flask import Flask, request

app = Flask(__name__)
TABLES = {"a": "accounts", "o": "orders"}


@app.route("/count")
def count():
    table = TABLES.get(request.args.get("t"), "accounts")
    cur = sqlite3.connect("shop.db").cursor()
    cur.execute("SELECT COUNT(*) FROM " + table)
    return {"count": cur.fetchone()[0]}
