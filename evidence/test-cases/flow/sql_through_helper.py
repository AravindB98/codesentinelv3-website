# case: sql-through-helper
# expect: vulnerable CWE-89
# why: the request value reaches the SQL text through a helper function
import sqlite3
from flask import Flask, request

app = Flask(__name__)


def build_query(column, value):
    return "SELECT * FROM orders WHERE " + column + " = '" + value + "'"


@app.route("/orders")
def orders():
    query = build_query("customer", request.args["customer"])
    cur = sqlite3.connect("shop.db").cursor()
    cur.execute(query)
    return {"orders": cur.fetchall()}
